# rhinos0608/cohere-transcribe-2b-skyrimnet-adapters

## Resumen

Los adaptadores SkyrimNet son un conjunto de cinco adaptadores LoRA (ranks 64, 96, 128, 192 y 256) entrenados por el usuario rhinos0608 sobre el modelo base CohereLabs/cohere-transcribe-2.0, un modelo de reconocimiento automático del habla (ASR) de 2.000 millones de parámetros. El objetivo es la adaptación de dominio al reconocimiento de diálogo en inglés del videojuego Skyrim, mejorando la transcripción de nombres propios y entidades específicas del juego (como "Brynjolf" o "Riften") que el modelo base tiende a omitir o confundir.

El problema que resuelven es la degradación de precisión en vocabulario fuera de dominio: los sistemas ASR genéricos fallan con nombres poco frecuentes y jerga específica. El autor entrenó los adaptadores combinando voz sintética y grabaciones públicas, reservando el audio original del juego para evaluación. Es relevante ahora como ejemplo práctico de adaptación de dominio ligera (0,7 GB de repo) sobre un modelo ASR moderno, aplicable a cualquier vertical con vocabulario cerrado (videojuegos, atención al cliente, terminología médica o legal).

El modelo base es un transformer de 2B parámetros con 88 capas de decoder, según la documentación del cargador proporcionado. Los adaptadores son pesos LoRA personalizados, no un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer decoder (base de 88 capas) |
| Parametros totales | 2B (modelo base Cohere Transcribe 2.0); adaptadores LoRA de rango variable (64-256) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el script limita a clips de 30 segundos y 192 tokens generados) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (LoRA custom; p. ej. `rank-256/adapter-step-01486.safetensors`) |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre el decoder del modelo base Cohere Transcribe 2.0, que cuenta con 88 capas según el cargador del script. Se trata de LoRA (Low-Rank Adaptation) de rango variable: se publican cinco variantes con ranks 64, 96, 128, 192 y 256, lo que permite intercambiar capacidad de adaptación sin reinstalar dependencias. Los pesos se distribuyen por carpeta de rango junto con un `adapter-manifest.json` y un `run-config.json` por release, y el script verifica checksums antes de aplicar los pesos.

El entrenamiento combina voz sintética y grabaciones públicas de diálogo en inglés de Skyrim (datos sintéticos y dominio específico), dejando el audio original del juego como conjunto de prueba. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se usó RLHF/DPO. La innovación técnica destacable es la adaptación de dominio ligera con verificación de integridad por manifest y la posibilidad de elegir el rango de LoRA según el equilibrio precisión/tamaño.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con foco en vocabulario y nombres propios de Skyrim.
- Transcripción de clips de audio cortos (menos de 30 segundos, convertidos automáticamente a mono y 16 kHz).
- Mejora de la transcripción de entidades específicas del dominio frente al modelo base.
- Cinco variantes de adaptador (ranks 64, 96, 128, 192, 256) para ajustar capacidad y tamaño.
- Decodificación greedy en el script autónomo; los benchmarks de +2 y +5 corresponden a un decodificador de cuatro haces (beam search) para desarrolladores.
- No soporta tool calling, agentes, visión, audio de salida ni modo de razonamiento: es un modelo ASR puro.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Transcripción de diálogo de Skyrim para mods y herramientas de accesibilidad: el modelo transcribe clips de voz del juego con nombres propios correctos (p. ej. "Meet Brynjolf in Riften"), útil para generar subtítulos o registros de partida.
- Integración en pipelines de SkyrimNet: procesar archivos de audio guardados para alimentar sistemas de IA conversacional del juego, usando el adaptador de rango adecuado según recursos disponibles.
- Evaluación comparativa de adaptación de dominio: usar los cinco ranks para medir el impacto del rango LoRA en la precisión de transcripción de entidades, con el modelo base (`--base-only`) como referencia.
- Prototipado de ASR especializado en vocabulario cerrado: replicar el flujo (datos sintéticos + grabaciones públicas) para otros dominios con jerga propia, como terminología médica o nombres de productos.
- Despliegue en CPU o GPU consumer: el script funciona en Windows con GPU NVIDIA y en CPU, lo que permite transcripción local sin subir audio a servicios externos (privacidad).
- Generación de datasets etiquetados: transcribir grabaciones públicas de diálogo para construir corpus de entrenamiento o evaluación en inglés con vocabulario de videojuego.
- Herramientas de subtitulado para contenido de gaming: transcribir clips cortos de partidas o streams con nombres de personajes y localizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona valores de benchmark "+2" y "+5" asociados a un decodificador de cuatro haces, pero no se incluyen las métricas numéricas completas (WER, etc.) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 2B parámetros y el repo de adaptadores ocupa 0,7 GB. El script requiere "varios GB de espacio libre en disco".
- GPU recomendadas: el autor probó en Windows con GPU NVIDIA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, según la prueba del autor con GPU NVIDIA y soporte explícito de CPU (`--device cpu`).
- Opciones de despliegue: script Python autónomo `transcribe_skyrim.py` con PyTorch (CUDA o CPU), descarga automática vía `hf download` o manual con `--base` y `--adapters`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta un límite de 30 segundos por clip y 192 tokens generados.
- Requisitos de entorno: Git, Python 3.12, PyTorch (build CUDA o CPU) y `requirements-asr.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (base) | 2B | No disponible | Referencia base; falla más en nombres de Skyrim | Apache 2.0 | Hugging Face |
| SkyrimNet adapters (este) | 2B + LoRA (64-256) | No disponible (clips <30 s) | Mejora en entidades de dominio según el autor (sin métricas publicadas) | Apache 2.0 | Hugging Face + GitHub |
| Whisper (familia OpenAI) | Variable (small/medium/large) | 30 s por ventana | Benchmark estándar ASR multilingüe | MIT (según variante) | Hugging Face / OpenAI |

No se dispone de datos comparativos numéricos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Dominio muy restringido: entrenado para diálogo de Skyrim; el rendimiento fuera de ese dominio no está documentado y podría degradarse.
- Riesgo de alucinación de nombres: el autor advierte de que el modelo puede añadir nombres que no se dijeron; conviene revisar transcripciones.
- Límite de audio: clips de menos de 30 segundos; el script rechaza archivos más largos y limita la salida a 192 tokens.
- Decodificación greedy en el script: los valores de benchmark (+2, +5) requieren un decodificador de cuatro haces no incluido como opción de línea de comandos.
- Los adaptadores son pesos LoRA personalizados: el servidor Apple Silicon del proyecto espera pesos fusionados antiguos y no puede cargar estos cinco adaptadores directamente.
- Verificación de integridad obligatoria: un desajuste de checksum entre manifest, configuración y pesos provoca error; hay que descargar de nuevo el rango afectado.
- Sin datos de benchmarks publicados: no se puede verificar objetivamente la mejora frente al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (audio del juego) pueden tener restricciones adicionales no detalladas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/rhinos0608/cohere-transcribe-2b-skyrimnet-adapters
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio GitHub: https://github.com/rhinos0608/cohere-context-2b
- Script de transcripción: https://github.com/rhinos0608/cohere-context-2b/blob/main/transcribe_skyrim.py
- Guía de configuración: https://github.com/rhinos0608/cohere-context-2b#transcribe-a-file-with-the-public-skyrimnet-adapters
- Servidor Apple Silicon: https://github.com/rhinos0608/cohere-context-2b#quick-start-for-the-apple-silicon-server
- Issues: https://github.com/rhinos0608/cohere-context-2b/issues
