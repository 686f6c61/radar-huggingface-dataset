# ThalisAI/solstice-sarah-kerrigan-lora

## Resumen

Solstice Sarah Kerrigan LoRA es un adaptador LoRA de bajo rango para generacion de imagenes de pixel art, desarrollado por ThalisAI y entrenado sobre el modelo base Solstice 62M Pixel Art. Su proposito es incorporar un personaje concreto, Sarah Kerrigan (de la franquicia StarCraft), a la generacion text-to-image del modelo base, con soporte para cinco atuendos distintos y dos proporciones de figura (game proportions y film proportions), en sprites de 32x32 y retratos.

El adaptador se publica como pesos safetensors en fp32 y bf16, con rango y alpha 16 aplicados a capas de atencion y MLP, y un 50% de preservacion previa (prior preservation) para reducir el olvido de las capacidades del modelo base. Se entrenó durante 1.750 pasos de 2.000 previstos sobre 224 sprites sinteticos (incluidos 70 retratos) generados con Krea 2, con 32 imagenes reservadas para validacion.

Su relevancia radica en que ilustra un flujo de trabajo completo de personalizacion de un modelo generativo pequeno (62M de parametros) mediante LoRA, con documentacion de prompts, configuracion de entrenamiento y evaluacion de deriva (drift) sobre prompts no relacionados. La licencia del adaptador es Apache 2.0, aunque el personaje subyacente pertenece a Blizzard Entertainment.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base text-to-image Solstice 62M Pixel Art |
| Parametros totales | No disponible (adaptador LoRA con rango y alpha 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | Pesos en fp32 y bf16 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (los pesos del adaptador; el personaje pertenece a Blizzard Entertainment) |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado a las capas de atencion y MLP del modelo base Solstice 62M Pixel Art. El entrenamiento se realizo sobre 256 sprites sinteticos generados con Krea 2, de los cuales 224 se usaron para entrenamiento (70 de ellos retratos) y 32 quedaron reservados para validacion. Se aplico un 50% de preservacion previa (prior preservation) para limitar la deriva sobre prompts ajenos al personaje.

El entrenamiento se detuvo en el paso 1.750 de 2.000. La perdida de validacion descendio de 0.1189 a 0.0815. Sobre 256 sprites ordinarios sin el nombre del personaje, la perdida cambio un +3.78% respecto al modelo base; el autor indica explicitamente que esta metrica mide deriva y no fidelidad de parecido. La configuracion completa de entrenamiento esta publicada en el archivo `train-config.json` del repositorio.

## Capacidades

- Generacion text-to-image de sprites pixel art a 32x32 y retratos del personaje Sarah Kerrigan.
- Soporte de cinco atuendos predefinidos: armadura zerg completa como Reina de las Cuchillas, traje Ghost gris-azul con coleta roja, chaqueta militar Terran verde, mono de cuero negro ajustado y conjunto con top morado y placas de caparazon zerg.
- Control de proporciones mediante palabras clave en el prompt: `game proportions` (cabeza mas grande y cuerpo mas corto), `film proportions` (figura mas alta) o ninguna para retratos.
- Compatibilidad con los modos Regular (normal) y Turbo del modelo base; fuerza de LoRA recomendada de 1.0.
- Activacion condicionada por el nombre del personaje al inicio del prompt (`Sarah Kerrigan`).
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI y con el script `generate.py` del modelo base.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo generativo de imagen, no de texto).

## Casos de uso

- Generacion de sprites para videojuegos 2D: el adaptador produce sprites de 32x32 en vistas frontal, trasera y retratos, adecuados para prototipado rapido de assets de personaje en un proyecto indie sin necesidad de artistas dedicados.
- Creacion de hojas de personaje (character sheets): con un seed fijo y variando el atuendo en el prompt se obtienen las cinco variantes del personaje con consistencia de identidad, util para documentacion de diseno o referencias de animacion.
- Prototipado de mods y fan games: al estar entrenado sobre sprites sinteticos y no incluir frames de juego ni material con copyright, el adaptador permite generar variantes del personaje para proyectos personales o de investigacion respetando la licencia Apache 2.0 del adaptador.
- Pruebas de comparacion de proporciones: las palabras clave `game proportions` y `film proportions` permiten generar la misma pose con dos proporciones distintas para evaluar cual encaja mejor en un estilo visual concreto.
- Evaluacion de tecnicas LoRA: el repositorio publica configuracion de entrenamiento, curvas de perdida y metricas de deriva, lo que lo convierte en un caso de estudio reproducible para quien quiera medir el efecto de prior preservation y rango en adaptadores de personaje.
- Integracion en pipelines de ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede encadenar la generacion de sprites con otros nodos de postprocesado o de montaje de hojas de sprites en un flujo automatizado.
- Generacion de retratos para dialogos: el adaptador soporta retratos de cabeza y hombros en vista de tres cuartos, utiles para cuadros de dialogo en juegos de rol o aventuras conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score, etc.) en la informacion disponible. El autor solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion (inicio) | 0.1189 |
| Perdida de validacion (paso 1.750) | 0.0815 |
| Deriva sobre 256 sprites sin el nombre | +3.78% respecto al modelo base |
| Pasos de entrenamiento | 1.750 de 2.000 |
| Imagenes de entrenamiento | 224 (70 retratos) |
| Imagenes de validacion | 32 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M de parametros, el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada. Un modelo de 62M de parametros es lo suficientemente pequeno para ejecutarse en GPU consumer, pero el autor no publica requisitos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo base (62M), aunque no se especifican modelos concretos.
- Opciones de despliegue: nodo LoRA de Pixel Art Nodes para ComfyUI, o el script `generate.py` del modelo base con el flag `--lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de personaje sobre modelo text-to-image de pixel art de 62M). El unico modelo relacionado citado es el modelo base ThalisAI/solstice-62m-pixel-art y el LoRA ThalisAI/Krea-2-Pixel-Art-LoRAs, pero no se ofrecen datos comparativos de rendimiento.

## Limitaciones y advertencias

- El personaje Sarah Kerrigan pertenece a Blizzard Entertainment. El repositorio no esta afiliado ni respaldado por Blizzard, y la licencia Apache 2.0 del adaptador no concede derechos sobre el personaje, su nombre ni su imagen. Es responsabilidad del usuario comprobar las normas aplicables, especialmente en uso comercial.
- El adaptador se entreno exclusivamente con imagenes sinteticas generadas con Krea 2; no se incluyen frames de juego ni material con copyright en el repositorio.
- La metrica de deriva (+3.78%) mide el cambio de perdida sobre prompts no relacionados, no la fidelidad del parecido del personaje. El autor lo advierte explicitamente.
- El entrenamiento se detuvo en el paso 1.750 de 2.000, por lo que el adaptador no esta completamente convergido segun el plan de entrenamiento.
- El adaptador solo se activa si el prompt empieza por `Sarah Kerrigan`; sin ese disparador, el comportamiento sobre prompts no relacionados puede diferir del modelo base.
- La licencia de Krea 2 y la del LoRA Krea-2-Pixel-Art-LoRAs aplican por separado a esas herramientas; no se uso ningun adaptador de personaje de terceros.
- No se dispone de informacion sobre sesgos, alucinacion en el sentido textual, ni limitaciones de idioma, al ser un modelo generativo de imagen.
- El tamano del repositorio figura como 0.0 GB en los metadatos, lo que puede indicar que los pesos no estan subidos o que el calculo de tamano no se ha actualizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-sarah-kerrigan-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
