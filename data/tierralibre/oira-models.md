# tierralibre/oira-models

## Resumen

Oira Models es el repositorio oficial de pesos y manifiestos del proyecto Oira (oira.cc), un sistema operativo robótico expresivo de código abierto escrito en Elixir/OTP y Rust, con verificación formal en Lean 4, orientado al robot humanoide Pollen Robotics Reachy Mini Wireless. El repositorio lo mantiene la organización tierralibre y no contiene un modelo de lenguaje en sentido estricto, sino un conjunto de artefactos ligeros para inferencia en el borde (edge) y un catálogo fijado por commit de los modelos que consume la aplicación de escritorio Oira Companion.

El artefacto principal propio es `spatial_attention.json`, un perceptrón multicapa (MLP) de dos capas con activación SiLU y arquitectura 8 → 32 → 32 → 3, con aproximadamente 1.400 parámetros, que fusiona la dirección de llegada (DoA) del array de 4 micrófonos XMOS XVF3800, el rumbo facial de la cámara Pi Cam v3, la profundidad métrica de Apple SHARP y la pose de cabeza y cuerpo en una mirada conversacional suavizada. Se ejecuta en Elixir puro sobre la BEAM con una latencia de unos 484 µs en una Raspberry Pi CM4, sin dependencias de Python.

El repositorio es relevante ahora por su enfoque poco habitual: separa la percepción de baja latencia (ejecutada en el propio robot, en BEAM) de la cognición pesada (ejecutada en Apple Silicon vía MLX), y fija cada modelo externo por commit SHA para garantizar reproducibilidad. La licencia es Apache 2.0 y el pipeline declarado es robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 2 capas con activacion SiLU (8 -> 32 -> 32 -> 3) para atencion espacial; manifiesto de modelos externos MLX para el resto del pipeline |
| Parametros totales | ~1,4K parametros en `spatial_attention.json`; el resto son referencias a modelos externos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos propios en JSON; modelos externos referenciados en 4bit (brain), 8bit (STT y TTS) y bf16 (Kokoro TTS) |
| Idiomas soportados | no disponible en la model card; el sistema se describe como bilingue EN/ES |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`spatial_attention.json`, `models.json`) |

## Arquitectura y entrenamiento

El componente propio es una red neuronal muy pequena: un MLP de dos capas ocultas de 32 neuronas cada una y salida de 3 dimensiones, con activacion SiLU, que recibe 8 entradas (DoA de 4 microfonos, rumbo facial, profundidad metrica y pose de cabeza/cuerpo) y produce una mirada conversacional suavizada. La model card indica que esta entrenada, pero no detalla el numero de tokens, la composicion del dataset ni si se uso RLHF o DPO; esa informacion no esta disponible.

El resto del repositorio no entrena modelos: es un manifiesto (`models.json`) que fija por commit SHA los modelos que usa Oira Companion y Oira Studio. Para el cerebro (vision y profesor socratico EN/ES) se referencia `mlx-community/gemma-4-e4b-it-OptiQ-4bit` (commit `6be2eaf5`); para reconocimiento de voz bilingue en campo lejano, `mlx-community/cohere-transcribe-2.0-nano-8bit` (`a672c2ff`); para sintesis de voz de baja latencia (~180 ms), `mlx-community/Kokoro-82M-bf16` (`a71e4d38`); para voz bilingue calida, `mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit` (`049ef77f`); y para splats gaussianos 3D y profundidad metrica, `apple/Sharp`. La innovacion tecnica destacable es la ejecucion de la atencion espacial en Elixir/BEAM puro sobre Raspberry Pi CM4 con latencia de ~484 µs, lo que evita un proceso Python en el bucle de percepcion del robot.

## Capacidades

- Fusion multisensorial de audio (DoA de 4 microfonos), vision (rumbo facial y profundidad metrica) y propriocepcion (pose de cabeza y cuerpo) para generar mirada conversacional.
- Inferencia en el borde en Elixir/BEAM puro, sin Python, con latencia de ~484 µs en Raspberry Pi CM4.
- Orquestacion de un pipeline cognitivo completo mediante manifiesto: vision y razonamiento (Gemma 4 E4B IT), STT bilingue EN/ES, TTS de baja latencia (Kokoro 82M) y TTS bilingue (Qwen3-TTS 0.6B).
- Percepcion 3D con splats gaussianos y profundidad metrica mediante Apple SHARP.
- Comportamiento de companero de curiosidad bilingue EN/ES con rol de profesor socratico.
- Soporte de tool calling, agentes multi-paso, thinking mode, vision o audio: no disponible en la informacion proporcionada para el componente propio; las capacidades dependen de los modelos externos referenciados.

## Casos de uso

- Robot social de compania educativa: el MLP de atencion espacial convierte la DoA del array de microfonos y el rumbo facial en una mirada suavizada, de modo que Reachy Mini mantiene contacto visual natural durante una conversacion socratica en ingles o espanol.
- Interaccion en campo lejano: la combinacion de DoA con 4 microfonos y el modelo STT bilingue referenciado permite captar al hablante a distancia y transcribir en EN/ES sin depender de la nube.
- Respuesta conversacional de baja latencia: el TTS Kokoro 82M referenciado a ~180 ms se usa para que el robot conteste rapidamente tras la percepcion, manteniendo el ritmo de una conversacion natural.
- Percepcion espacial para navegacion y manipulacion ligera: la profundidad metrica de Apple SHARP y los splats gaussianos 3D permiten al robot estimar distancias y modelar el entorno cercano.
- Prototipado educativo en Elixir/OTP: el repositorio sirve como ejemplo de inferencia neuronal en BEAM puro, util para docencia de sistemas concurrentes y robotica sin Python.
- Reproducibilidad de pipelines de IA: el manifiesto `models.json` con commits SHA fijados permite reconstruir exactamente el stack de modelos de Oira Companion y Oira Studio en cualquier maquina Apple Silicon.
- Investigacion en sistemas verificados: la verificacion formal en Lean 4 del sistema Oira ofrece un caso de estudio para integrar garantias formales en un SO robotico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la latencia de inferencia del MLP de atencion espacial: ~484 µs en Raspberry Pi CM4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el MLP propio (es despreciable, ~1,4K parametros); los modelos externos referenciados requieren Apple Silicon con MLX.
- GPU recomendadas: el pipeline cognitivo esta pensado para Apple Silicon (MLX); el MLP de percepcion corre en CPU sobre Raspberry Pi CM4.
- Cabe en consumer GPU: si, el componente propio cabe en cualquier CPU; los modelos externos (Gemma 4 E4B en 4bit, Cohere Transcribe Nano 8bit, Kokoro 82M bf16, Qwen3-TTS 0.6B 8bit) estan dimensionados para equipos Apple Silicon de consumo.
- Opciones de despliegue: runtime Oira en Elixir/BEAM, aplicaciones Oira Companion.app y Oira Studio, y descarga de pesos con la CLI de Hugging Face (`hf download tierralibre/oira-models --local-dir ./oira-models`).
- Latencia y throughput estimados: ~484 µs para la atencion espacial en Raspberry Pi CM4; ~180 ms para el TTS Kokoro referenciado. Resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oira Models (tierralibre) | ~1,4K (MLP propio) + manifiesto | no disponible | Percepcion espacial en BEAM + orquestacion de modelos MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Modelos de atencion social para robots (p. ej. stacks ROS 2) | no disponible | no disponible | Fusion multisensorial en Python/C++ | variable | no disponible |
| Gemma 4 E4B IT (referenciado como brain) | no disponible | no disponible | LLM multimodal | no disponible | mlx-community |
| Kokoro 82M (referenciado como TTS) | 82M | no disponible | TTS ligero | no disponible | mlx-community |

La comparativa directa con alternativas equivalentes no esta disponible: no se conocen en la informacion proporcionada otros repositorios que ejecuten atencion espacial neuronal en BEAM puro para un robot humanoide.

## Limitaciones y advertencias

- El repositorio no contiene un LLM propio: quien busque un modelo de lenguaje generativo no lo encontrara aqui, solo un MLP de percepcion y un manifiesto de dependencias externas.
- El MLP de ~1,4K parametros esta especializado en fusionar senales de sensores concretos (XMOS XVF3800, Pi Cam v3, Apple SHARP, pose); no es reutilizable fuera de ese hardware sin reentrenamiento.
- Dependencia fuerte de Apple Silicon y MLX para el pipeline cognitivo; el componente de percepcion depende de Raspberry Pi CM4 y de Reachy Mini Wireless.
- Riesgo de alucinacion: no evaluable para el componente propio; los modelos de lenguaje referenciados (Gemma, TTS, STT) conservan sus sesgos y riesgos habituales.
- Idiomas: la model card describe el sistema como bilingue EN/ES, pero no se declaran idiomas soportados por el componente propio.
- Licencia Apache 2.0 para los artefactos del repositorio; las licencias de los modelos externos referenciados deben verificarse por separado antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 2026-12-12: madurez y soporte comunitario no verificables.
- No hay datos publicados de benchmarks, sesgos medidos ni evaluaciones de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tierralibre/oira-models
- Sitio oficial de Oira: https://oira.cc
- Modelo brain referenciado: https://huggingface.co/mlx-community/gemma-4-e4b-it-OptiQ-4bit
- Modelo STT referenciado: https://huggingface.co/mlx-community/cohere-transcribe-2.0-nano-8bit
- Modelo TTS Kokoro referenciado: https://huggingface.co/mlx-community/Kokoro-82M-bf16
- Modelo TTS Qwen3 referenciado: https://huggingface.co/mlx-community/Qwen3-TTS-12Hz-0.6B-CustomVoice-8bit
- Modelo de profundidad y splats referenciado: https://huggingface.co/apple/Sharp
- Robot Reachy Mini: https://www.pollen-robotics.com/reachy-mini/
