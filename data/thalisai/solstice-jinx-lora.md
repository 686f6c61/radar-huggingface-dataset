# ThalisAI/solstice-jinx-lora

## Resumen

Solstice Jinx LoRA es un adaptador LoRA de bajo rango para generación de sprites pixel art de 32×32, entrenado sobre el modelo base Solstice 62M pixel art de ThalisAI. El adaptador permite reproducir al personaje Jinx (League of Legends) en cinco conjuntos de ropa distintos, tanto en cuerpo completo como en retrato, con control de proporciones (game o film) y de ángulo de vista.

La relevancia práctica esta en que el LoRA funciona con los modos Regular (normal) y Turbo del modelo base sin reentrenar, y que pesa muy poco: el repositorio ocupa 0.0 GB y se distribuye en dos ficheros safetensors (fp32 y bf16). El entrenamiento se hizo con sprites sinteticos generados con Krea 2, con un 50% de prior preservation para limitar el drift sobre prompts no relacionados con el personaje.

Es un modelo de nicho orientado a la generacion de assets pixel art coherentes para videojuegos, con licencia Apache 2.0 sobre los pesos del adaptador, aunque el personaje subyacente pertenece a Riot Games.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de bajo rango (rank 6 tras reduccion; entrenado en rank/alpha 16 sobre capas de atencion y MLP) |
| Parametros totales | No disponible (adaptador LoRA; no se indica el numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | fp32 y bf16 (ficheros `jinx.safetensors` y `jinx.bf16.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se inyecta en el modelo base text-to-image Solstice 62M pixel art (`ThalisAI/solstice-62m-pixel-art`, ruta de checkpoints `pytorch/d62-1224/teacher.safetensors`). Segun la model card, la version 1.0 se entreno con rank y alpha 16 en capas de atencion y MLP, con un 50% de prior preservation sobre sprites ordinarios generados por el modelo base sin el nombre del personaje. Posteriormente se redujo a rank 6 con el comando `reduce` del trainer de publicacion.

Los datos de entrenamiento fueron sprites sinteticos generados con Krea 2, de los cuales aproximadamente una octava parte se reservo para validacion. El optimizador fue AdamW con learning rate 2e-4 (100 pasos de warmup y despues constante), batch 16 y mirroring activado. Se ejecutaron 5,000 de 5,000 pasos, seleccionando el ultimo checkpoint por inspeccion visual en hojas con semillas fijas. La perdida de validacion paso de 0.1685 a 0.1005 (con minimo de 0.0977 en el paso 3,000). Sobre sprites ordinarios procedentes del modelo base sin el nombre del personaje, la perdida cambio un +0.3% respecto al base; el autor senala que esta metrica mide drift y no parecido.

Existe ademas una version beta (`d62-1211/`) entrenada hasta el paso 1,750 de 2,000, con su propia configuracion en `d62-1211/train-config.json`.

## Capacidades

- Generacion text-to-image de sprites pixel art de 32×32 y retratos de personaje.
- Reproduccion del personaje Jinx en cinco conjuntos de ropa predefinidos (ver tabla de outfits).
- Control de proporciones mediante los modificadores `game proportions` (cabeza mas grande, cuerpo mas corto) y `film proportions` (figura mas alta); sin modificador genera retratos.
- Control de pose y vista: `full body, standing, front view`, `three-quarter view facing left`, vistas traseras, y poses especificas como correr.
- Compatibilidad con los modos Regular (normal) y Turbo del modelo base.
- Funciona con una fuerza (strength) inicial recomendada de 1.0 y el token `Jinx` al inicio del prompt.
- Integracion con un nodo LoRA de ComfyUI (`comfyui-pixel-art-nodes`) y con el script `generate.py` del modelo base (argumentos `--lora`, `--prompt`, `--seed`, `--output`).

## Casos de uso

- Generacion de hojas de sprites para videojuegos indie: el LoRA produce sprites coherentes de 32×32 en cuerpo completo para animar o componer en un tileset, con cinco variantes de ropa listas para distintos estados de un personaje.
- Produccion de retratos de personaje para dialogos o interfaz: los prompts de retrato (head-and-shoulders) permiten generar bustos coherentes con el mismo personaje y outfit, utiles como avatares en menus de dialogo.
- Prototipado rapido de personajes con control de proporciones: los modificadores `game proportions` y `film proportions` permiten iterar sobre el estilo estilizado o realista del personaje sin reentrenar, comparando el mismo seed.
- Generacion de assets para fan art o proyectos personales no comerciales: al estar disponible con Apache 2.0 sobre los pesos del adaptador y pesar pocos megas, es facil de usar en pruebas locales de difusion de pixel art.
- Comparativas de estilos en pipelines de generacion: el LoRA funciona tanto con Regular como con Turbo, lo que permite evaluar el mismo prompt en dos regimenes de calidad/velocidad con un unico adaptador.
- Integracion en nodos de ComfyUI para flujos de trabajo graficos: el nodo LoRA de `comfyui-pixel-art-nodes` permite insertar el adaptador en un grafo de generacion junto al modelo base Solstice 62M y variar strength, seed y prompt.
- Generacion de variantes de vestuario para un mismo personaje: la tabla de outfits del README documenta cinco conjuntos de ropa (top negro con tirantes cruzados, chaqueta marron, vestido de escenario magenta, chaqueta biker morada y bikini con shorts rotos), lo que facilita crear sets de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos numericos de rendimiento son los del entrenamiento: perdida de validacion de 0.1685 a 0.1005 (minimo 0.0977 en el paso 3,000) y variacion de +0.3% en perdida sobre sprites ordinarios generados por el modelo base sin el nombre del personaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un LoRA sobre un modelo base de 62M de parametros, los requisitos reales dependen casi por completo del modelo base Solstice 62M; el adaptador en si pesa pocos megabytes (repo de 0.0 GB).
- GPU recomendadas: no disponible. Un modelo base de 62M esta muy por debajo de los modelos de difusion tipicos, por lo que cabe previsiblemente en cualquier GPU consumer, aunque el autor no publica mediciones.
- ¿Cabe en GPU consumer? Si, segun el tamano del modelo base (62M); no se indican modelos concretos.
- Opciones de despliegue: el script `generate.py` del modelo base (con `--lora`), el nodo LoRA de ComfyUI `comfyui-pixel-art-nodes`, y carga directa de `jinx.safetensors` (fp32) o `jinx.bf16.safetensors` (bf16, la mitad de tamano).
- Latencia y throughput estimados: no disponibles. El readme menciona que el adaptador funciona tanto con Regular como con Turbo, lo que sugiere dos regimenes de velocidad, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Jinx LoRA (este) | LoRA sobre Solstice 62M | No disponible | No aplica | Sin benchmarks; validacion 0.1005 | Apache 2.0 | Hugging Face |
| Solstice 62M pixel art (base) | Modelo base text-to-image | 62M | No disponible | Sin benchmarks publicados en esta informacion | No disponible | Hugging Face |
| Krea-2-Pixel-Art-LoRAs | LoRA pixel art sobre Krea 2 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa relevante se limita al modelo base Solstice 62M pixel art y a los LoRA de pixel art de Krea 2 mencionados en la model card. El Microsoft adaptador se distingue por estar especializado en un personaje concreto (Jinx) y cinco conjuntos de ropa, frente al modelo base, que genera sprites genericos. No se han encontrado en la informacion proporcionada otros modelos comparables con datos de parametros, contexto o benchmarks.

## Limitaciones y advertencias

- Licencia: la Apache 2.0 cubre los pesos del adaptador, pero Jinx es un personaje de League of Legends propiedad de Riot Games; este repositorio no esta afiliado ni respaldado por Riot Games y la licencia no otorga derechos sobre el personaje, el nombre ni la imagen.
- Uso comercial: el autor advierte explicitamente de que se consulten las normas aplicables antes de cualquier uso comercial, y las licencias de Krea 2 y de Krea-2-Pixel-Art-LoRAs aplican de forma separada.
- Tamano de salida muy limitado: los sprites son de 32×32, por lo que detalles finos (por ejemplo, un vestido en pose sentada que puede parecer de pie) pueden perderse; el autor recomienda vistas laterales para poses con flexion de rodillas.
- Poses:
  - En poses de correr, comprobar que las trenzas y la armadura se leen por separado.
  - El README no recomienda una fuerza distinta de 1.0 como punto de partida.
- Drift: aunque la variacion de perdida sobre sprites ordinarios es de +0.3%, el autor aclara que esa metrica mide drift y no parecido con el personaje.
- Sin datos de benchmarks ni de sesgos: no se han publicado evaluaciones de calidad, sesgos ni alucinacion; el repositorio indica 0 descargas y 0 likes en el momento de la consulta.
- Idioma: no se especifican idiomas soportados; los prompts de la model card estan en ingles y usan un prefijo pixel art anadido por `generate.py`.
- Compatibilidad: la version beta (`d62-1211/`) tiene su propia configuracion y solo llego al paso 1,750 de 2,000; la version 1.0 se entreno con 5,000 pasos completos.
- No se usaron frames de juego ni material con copyright en el repositorio; todos los sprites de entrenamiento son sinteticos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThalisAI/solstice-jinx-lora
- Modelo base Solstice 62M pixel art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=jinx
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art de Krea 2 referenciado: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
