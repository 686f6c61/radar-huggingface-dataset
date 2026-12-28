# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated

## Resumen

Tess v2 Abliterated Qwen4-35B-A3B es una cuantizacion GGUF publicada por sirfyyn (`sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated`) sobre el modelo base `ukisai/Swift-Qwen4-35B-A3B`, una variante post-entrenada de Qwen4-35B-A3B con arquitectura MoE de 35.896.231.808 parametros totales. El repositorio ocupa 60,6 GB y se distribuye como pesos GGUF para llama.cpp con cuantizaciones optimizadas por tamano de tarjeta grafica (recetas para 32, 24 y 16 GB de VRAM), pensadas para una unica GPU de consumo o profesional.

El modelo incorpora un ajuste fino con LoRA sobre atencion, atencion lineal y experto compartido, entrenado con trayectorias de agentes y herramientas, conversaciones en aleman y respuestas de DeepSeek-V4.1-Flash, fusionado posteriormente con Tess v1 al 50 % y sometido a un proceso de abliteracion que elimina la direccion de rechazo (layer 24, fuerza 0,65, capas 6-39). Segun la model card, las peticiones daninas en ingles pasan de ser rechazadas en un 54 % de los casos a un 3 %. El pipeline declarado es `image-text-to-text`, por lo que el modelo soporta entrada de imagen y texto.

Su relevancia actual radica en el rendimiento declarado en decodificacion sobre hardware de consumo: 361 tok/s en una tarjeta de 32 GB, 368 tok/s en 24 GB y 317 tok/s en 16 GB en tareas de agente con el motor FLE 2.1.0, ademas de un modo de razonamiento reducido a la mitad respecto a Tess v1 (50 % menos tokens de pensamiento y 29 % menos tiempo por respuesta en las tareas de agente del autor). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y mecanismo MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | 64k (segun la receta de 16 GB de la model card) |
| Tipos de cuantizacion | GGUF con tensor types elegidos por tamano mediante divergencia KL: `g23-hc16` (learned rounding, 32 GB), `iq4xs-r6-hc16` (learned rounding, 24 GB) y cuantizacion donante `D` (16 GB) |
| Idiomas soportados | no disponible (la model card menciona conversaciones en aleman en el conjunto de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos, y se ajusta sobre la variante Swift-Qwen4-35B-A3B de ukisai, que difiere de Qwen4 solo en los pesos de atencion y reduce a la mitad la longitud del razonamiento. Sobre esa base se entrenaron adaptadores LoRA en atencion, atencion lineal y el experto compartido, con trayectorias de agente y llamadas a herramientas puntuadas con 4 o 5 sobre 5 por un juez, conversaciones en aleman y respuestas generadas por DeepSeek-V4.1-Flash (MIT). Los adaptadores se fusionaron en los pesos.

Posteriormente, el modelo se fusiono al 50 % con Tess v1 para recuperar el razonamiento cuando el bloque de pensamiento se desactiva (etiquetas think), ya que el modelo entrenado solo razonaba dentro de dicho bloque. La abliteracion se aplico tras la fusion, midiendo la direccion de rechazo sobre el propio modelo fusionado (capa 24, fuerza 0,65, capas 6-39). La cuantizacion final emplea tipos de tensor seleccionados por tamano segun mediciones de divergencia KL y redondeo aprendido en las variantes de 32 y 24 GB. El repositorio incluye ademas una cabeza de borrador MTP v3 (desde FLE 2.1.0) que aumenta la tasa de aceptacion de la decodificacion especulativa sin modificar los ficheros del modelo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento configurable mediante etiquetas think (activable o desactivable).
- Entrada multimodal imagen-texto (`pipeline: image-text-to-text`).
- Soporte de agentes y razonamiento multi-paso, orientado a trayectorias de agente y llamadas a herramientas.
- Decodificacion especulativa mediante cabeza MTP v3 integrada en el ecosistema FLE.
- Ejecucion de expertos en memoria del sistema con cache en GPU para configuraciones de 16 GB.
- Capacidades multilingues: no disponibles de forma detallada; se cita entrenamiento con conversaciones en aleman.

## Casos de uso

- Agentes locales en una sola GPU de consumo: con 361 tok/s en 32 GB o 368 tok/s en 24 GB, el modelo puede ejecutar bucles de razonamiento multi-paso con llamadas a herramientas en tiempo real sobre una RTX 5090 o RTX 4090.
- Automatizacion de escritorio y asistentes personales sin conexion: las recetas de 16 GB caben en tarjetas como RTX 4080 o RTX 4060 Ti manteniendo 317 tok/s en tareas de agente, lo que permite asistentes conversacionales privados en local.
- Procesamiento de documentos con imagenes: al aceptar entrada imagen-texto, sirve para extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos junto con texto.
- Generacion de codigo asistida en IDE local: el modo de razonamiento reducido a la mitad y la decodificacion especulativa reducen la latencia por respuesta, adecuado para autocompletado y refactorizacion interactiva.
- Analisis de contextos largos de hasta 64k tokens: la receta de 16 GB mantiene 64k de contexto con parte de los expertos en RAM, util para resumir repositorios o contratos extensos.
- Investigacion sobre alineacion y seguridad: al estar abliterado, permite estudiar el comportamiento de modelos sin direccion de rechazo y comparar tasas de cumplimiento de peticiones daninas (54 % frente a 3 % segun el autor).
- Despliegue en entornos con RAM abundante y GPU modesta: la receta `16gb-quality` con 48 GB o mas de RAM ofrece una divergencia KL de 0,0363 frente a 0,0961 de la receta por defecto, adecuada cuando prima la fidelidad sobre la latencia del primer token.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tokens de pensamiento en tareas de agente (frente a Tess v1) | -50 % |
| Tiempo por respuesta en tareas de agente (frente a Tess v1) | -29 % |
| Decodificacion en 32 GB (FLE 2.1.0, tareas de agente) | 361 tok/s |
| Decodificacion en 24 GB | 368 tok/s |
| Decodificacion en 16 GB | 317 tok/s |
| Velocidad frente a cuantizacion de unsloth del mismo tamano en 32 GB | 1,9x |
| Divergencia KL, receta 16 GB por defecto | 0,0961 |
| Divergencia KL, receta 16 GB quality | 0,0363 |
| Lectura de prompt, receta 16 GB quality | 2.739 tok/s (frente a 3.392 tok/s) |
| Rechazo de peticiones daninas en ingles | 54 % antes de abliterar, 3 % despues |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB para el fichero `32GB` (22,95 GiB, todo en tarjeta), 24 GB para el fichero `24GB` (19,06 GiB, vision en CPU), 16 GB para el fichero `16GB` (14,47 GiB, parte de los expertos en RAM del sistema y vision en CPU).
- GPU recomendadas: RTX 5090 o RTX PRO 4500 Blackwell para la receta de 32 GB; RTX 4090 o RTX 3090 para la de 24 GB; tarjetas de 16 GB con 32 GB de RAM del sistema para la receta por defecto.
- RAM del sistema: 32 GB para las recetas de 32 y 16 GB por defecto; 48 GB o mas para la receta `16gb-quality`.
- Almacenamiento: NVMe rapido para la tabla de n-gramas y los ficheros de expertos.
- Caben en GPU de consumo: si, en RTX 5090, RTX 4090, RTX 3090 y GPUs de 16 GB con RAM suficiente.
- Opciones de despliegue: llama.cpp (`llama-server --recipe ... --recipe-models`), FLE 2.1.0 (Linux y Windows) con `flelink` para descarga y arranque; el camino Basalt requiere GPU NVIDIA Blackwell (sm_120) en Linux.
- Latencia y throughput: decodificacion de 317 a 368 tok/s en tareas de agente segun VRAM; lectura de prompt de 2.739 a 3.392 tok/s segun receta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess v2 Abliterated Qwen4-35B-A3B (este) | 35.896.231.808 totales (MoE) | 64k | 361 tok/s en 32 GB; 368 tok/s en 24 GB; 317 tok/s en 16 GB | apache-2.0 | Hugging Face, GGUF |
| Tess v1 (`Tess-Qwen4-35B-A3B-FLE-GGUF`) | no disponible | no disponible | Referencia: +50 % tokens de pensamiento y +29 % tiempo por respuesta frente a este modelo | no disponible | Hugging Face |
| Tess v2 SpedUp (`Tess-Qwen4-35B-A3B-GGUF-SpedUp`) | no disponible | no disponible | Variante no abliterada de la misma linea | no disponible | Hugging Face |
| Swift-Qwen4-35B-A3B (modelo base) | no disponible | no disponible | Razonamiento el doble de largo que Swift segun la model card | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es una cuantizacion con perdida de un modelo abliterado y ajustado: no equivale a Qwen4 ni a Swift en BF16.
- La abliteracion elimina la direccion de rechazo de los pesos, por lo que el modelo no rechaza peticiones que el original rechazaba por seguridad; el usuario es responsable del uso.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones estandar que lo cuantifiquen.
- La receta de 16 GB por defecto presenta mayor divergencia KL (0,0961) que la receta quality (0,0363), con mayor degradacion respecto al modelo de origen.
- El camino acelerado Basalt solo funciona en GPU NVIDIA Blackwell (sm_120) bajo Linux; en otras GPUs y en Windows el rendimiento es menor.
- La vision se ejecuta en CPU en la receta de 24 GB y en la de 16 GB, lo que afecta a la latencia de tareas multimodales.
- La licencia Apache-2.0 no impone restricciones de uso comercial, pero el autor advierte explicitamente de las implicaciones de usar un modelo sin rechazo de contenido danino.
- No hay informacion detallada sobre sesgos ni sobre el conjunto completo de idiomas soportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Tess v2 SpedUp: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Tess v1: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- FLE 2.1.0 (releases): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.1.0
- Instalador FLE Link: https://flelink.run/install.sh
