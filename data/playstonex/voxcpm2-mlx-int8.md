# playstonex/VoxCPM2-MLX-int8

## Resumen

VoxCPM2-MLX-int8 es una cuantización de 8 bits del modelo de síntesis de voz openbmb/VoxCPM2, adaptada al framework MLX de Apple para su ejecución sobre Apple Silicon. El modelo original es un TTS difusión-autorregresivo de aproximadamente 2.380 millones de parámetros que genera audio a 48 kHz con capacidades de clonación de voz, diseño de voz por instrucciones en lenguaje natural y síntesis multilingüe. Esta variante concreta la publica playstonex como parte del ecosistema soniqo.audio, un toolkit de voz on-device para macOS e iOS consumido por la librería de código abierto speech-swift.

La relevancia de esta ficha radica en que permite ejecutar un TTS de calidad de estudio directamente en hardware de Apple sin depender de servicios en la nube, con un bundle de 2,95 GB que reduce un 40 % el tamaño respecto a la variante bf16 (unos 5,0 GB). La cuantización por grupos de 64 elementos mantiene una fidelidad alta: el error relativo L2 medio frente a bf16 es del 0,53 %, con un peor caso del 0,78 % en la capa stop_head.

El modelo hereda la licencia Apache 2.0 del modelo base y está pensado para desarrolladores que integren síntesis de voz en aplicaciones nativas de Apple mediante MLX, la librería speech-swift o la CLI speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS difusión-autorregresivo (LM backbone base + residual, estimador DiT, VAE de audio) |
| Parametros totales | 2.383.791.364 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 por grupos (group size 64, escalas y sesgos en float16); variante bf16 disponible |
| Idiomas soportados | 30 idiomas, entre ellos en, zh, id, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX QuantizedLinear) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis de voz difusión-autorregresiva. Según la model card, incluye dos backbones de lenguaje (base_lm y residual_lm), un estimador de difusión DiT que decodifica las representaciones latentes, un codificador de características (feat_encoder) y un VAE de audio (audio_vae) que reconstruye la forma de onda a 48 kHz. La generación se realiza a nivel de parche (patch-level decoding), lo que habilita síntesis en streaming con baja latencia.

En esta variante int8 se cuantizan todas las capas Linear de los backbones LM, el decodificador DiT, el codificador de características y las proyecciones superiores (enc_to_lm_proj, lm_to_dit_proj, res_to_dit_proj, fusion_concat_proj, stop_proj, stop_head, fsq_layer y los MLP de tiempo/delta-tiempo). Permanecen en bfloat16 los pesos del audio_vae, las ganancias de RMSNorm y LayerNorm, las tablas de RoPE, el parámetro alpha de Snake, las tablas de embeddings y los parámetros 1-D. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Síntesis de voz cero-shot a partir de texto, sin referencia de audio.
- Salida de audio a 48 kHz, descrita por el autor como calidad de estudio.
- Clonación de voz a partir de un único clip de referencia.
- Clonación "ultimate": audio de referencia más transcripción para preservar la prosodia.
- Diseño de voz mediante instrucciones en lenguaje natural (por ejemplo, "voz femenina joven, cálida y suave").
- Soporte multilingüe de 30 idiomas, con etiquetas explícitas para inglés, chino, indonesio, japonés y coreano.
- Generación en streaming mediante decodificación a nivel de parche para baja latencia.
- Integración con la librería speech-swift (módulo VoxCPM2TTS) y con la CLI speech.

## Casos de uso

- Audiolibros y narración automatizada: el modelo genera voz a 48 kHz con control de estilo mediante instrucciones, lo que permite ajustar el tono y el carácter de la narración por capítulo sin reentrenar.
- Asistentes de voz en aplicaciones iOS y macOS: al ejecutarse sobre MLX en Apple Silicon, permite síntesis on-device sin enviar texto a servidores externos, útil para privacidad y para funcionamiento sin conexión.
- Clonación de voz para accesibilidad: usuarios con pérdida de habla pueden crear una voz personalizada a partir de un clip de referencia y usarla en herramientas de comunicación aumentativa.
- Localización de contenidos multimedia: con soporte de 30 idiomas, se puede doblar un mismo texto a inglés, chino, japonés, coreano o indonesio manteniendo una voz de referencia clonada.
- Prototipado de videojuegos y experiencias interactivas: la generación en streaming a nivel de parche reduce la latencia, lo que encaja en diálogos dinámicos de NPCs.
- Integración en pipelines de accesibilidad web: la CLI speech permite generar ficheros WAV por lotes para convertir artículos o documentación en audio de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la fidelidad de la cuantización frente a bf16:

| Metrica | Valor |
|---|---|
| Error relativo L2 medio vs bf16 | 0,53 % |
| Peor capa (stop_head) | 0,78 % |
| Reduccion de tamano vs bf16 | 40 % (2,95 GB frente a ~5,0 GB) |

## Requisitos de hardware

- VRAM/unified memory estimada: el bundle ocupa 2,95 GB en disco; en memoria se requiere espacio para los pesos int8 más las activaciones y el VAE en bfloat16, por lo que conviene reservar al menos 4-5 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer de Apple: MacBook Air o Pro con chip M-series con 8 GB o más de memoria unificada, así como iPhone y iPad recientes compatibles con MLX.
- Despliegue: framework MLX, librería speech-swift (módulo VoxCPM2TTS) y CLI speech. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada; la model card solo indica que la decodificación por parches permite streaming de baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida de audio | Licencia | Plataforma |
|---|---|---|---|---|---|
| VoxCPM2-MLX-int8 (esta ficha) | 2,38 B | no disponible | 48 kHz | Apache 2.0 | Apple Silicon (MLX) |
| VoxCPM2-MLX-bf16 | 2,38 B | no disponible | 48 kHz | Apache 2.0 | Apple Silicon (MLX) |
| openbmb/VoxCPM2 (original) | 2,38 B | no disponible | 48 kHz | Apache 2.0 | PyTorch (GPU/CPU) |

No se dispone de datos de benchmarks para comparar el rendimiento cualitativo frente a otras alternativas de TTS en la información proporcionada.

## Limitaciones y advertencias

- La clonación de voz conlleva riesgo de suplantación de identidad, desinformación y fraude; el autor exige consentimiento explícito de la persona cuya voz se clona.
- No se dispone de información sobre sesgos demográficos, acentos o calidad por idioma más allá de la lista de 30 idiomas soportados.
- Riesgo de alucinación o artefactos de audio en textos largos o fuera de dominio: no cuantificado en la información disponible.
- La cuantización int8 introduce un error relativo L2 de hasta el 0,78 % en la peor capa, lo que puede degradar ligeramente la calidad frente a bf16 en casos límite.
- Restricción de plataforma: solo funciona sobre Apple Silicon con MLX; no es portable a CUDA ni a CPU x86 sin conversión adicional.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado y las voces clonadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del bundle.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/playstonex/VoxCPM2-MLX-int8
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Variante bf16: https://huggingface.co/aufklarer/VoxCPM2-MLX-bf16
- Variante int8 de referencia: https://huggingface.co/aufklarer/VoxCPM2-MLX-int8
- Toolkit soniqo.audio: https://soniqo.audio
- Librería speech-swift: https://github.com/soniqo/speech-swift
- Documentación de generación de voz: https://soniqo.audio/speech-generation/
- Documentación de clonación de voz: https://soniqo.audio/voice-cloning/
- Referencia de CLI: https://soniqo.audio/cli/
- Guía de inicio: https://soniqo.audio/getting-started/
