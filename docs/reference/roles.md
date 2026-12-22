# Roles

| Role | Owns | Model tier |
|---|---|---|
| [Producer](../../roles/producer.md) | The issues, the daily brief and the release notes | frontier |
| [Gameplay](../../roles/gameplay.md) | The bike, the encounters, the chases and the money | frontier |
| [Engine and speed](../../roles/engine.md) | The rendering tiers, the platforms and the size of the game | frontier |
| [3D mesh](../../roles/mesh.md) | The recipes and scripts that turn a concept image into a mesh | frontier |
| [Photography](../../roles/photography.md) | Colour, reference photos, photo mode and store captures | frontier |
| [Visuals](../../roles/visuals.md) | Concept images, the art guide, the interface and effects | standard |
| [Story](../../roles/story.md) | The scenario, jokes, passengers, mood and layout of the zone | frontier |
| [Sound](../../roles/sound.md) | Engine, street and radio sounds | standard |
| [Test](../../roles/test.md) | The bots that ride at night, and the balance of the game | standard |
| [Release](../../roles/release.md) | Store texts, builds, privacy forms and desktop updates | standard |

`models.toml` says which model serves each tier. Blender needs a frontier model, so the 3D
mesh role never moves to the standard tier.

## Review

| Rule | Detail |
|---|---|
| Other vendor | Codex reviews what Claude Code wrote, and the reverse |
| Images and meshes | Photography judges, a person approves |
| Dialogue | A team member approves each line |
| Money, updates, signing, workflows | The code owner reviews |

## Commit trailers

Each commit by an agent ends with these lines. The cost report reads them.

| Trailer | Value |
|---|---|
| `Agent` | The file name of the role, without `.md` |
| `Model` | The model id |
| `Cost-USD` | The cost of the work, as a number |
