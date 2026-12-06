# walston/X-MDD

## Resumen

X-MDD es un modelo especializado en detección y diagnóstico de errores de pronunciación (mispronunciation detection and diagnosis, MDD) construido sobre el modelo de reconocimiento de voz Qwen3-ASR-1.7B. Lo desarrolla el autor walston (Xintong Wang y colaboradores, según la cita del paper) y se presenta como el checkpoint principal del trabajo "X-MDD: LLM-Based Mispronunciation Detection and Diagnosis for Unseen Languages with Canonical References" (arXiv:2610.23079). El problema que aborda es la evaluación automática de pronunciación en lenguas para las que no se dispone de datos de entrenamiento supervisados específicos, apoyándose en referencias canónicas y aprendizaje en contexto.

El modelo parte de una arquitectura transformer (la de Qwen3-ASR) y añade una cabeza CTC que, según la model card, no se utiliza en inferencia. Cuenta con aproximadamente 2.349 millones de parámetros totales y un repositorio de 4,7 GB en formato safetensors (bf16). Está etiquetado para chino, inglés y árabe, y emplea una técnica de decodificación restringida sobre un vocabulario fonético de 242 símbolos (teléfonos tonales del chino más los 39 teléfonos CMU).

Su relevancia actual radica en que aplica modelos de lenguaje al análisis fonético fino con un enfoque de aprendizaje en contexto y ajuste mediante GRPO, lo que permite extender la detección de errores de pronunciación a idiomas no vistos durante el entrenamiento. La licencia Apache 2.0 facilita su uso comercial y su integración en sistemas de evaluación de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basada en Qwen3-ASR) con cabeza CTC adicional no usada en inferencia |
| Parametros totales | 2.349.465.458 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | chino (zh), ingles (en), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

X-MDD se construye sobre Qwen3-ASR-1.7B, un modelo de reconocimiento automático del habla basado en transformer. El checkpoint incluye los pesos del ASR bajo las claves `asr.*` y una cabeza CTC bajo `ctc_head.*` que, según la model card, se ignora en inferencia. El modelo incorpora tokens de frontera de prompt añadidos al processor y tokenizer, y utiliza un vocabulario fonético de 242 teléfonos (teléfonos tonales del chino más los 39 teléfonos del CMU) para la tarea de diagnóstico.

El entrenamiento combina aprendizaje en contexto (in-context learning) con referencias canónicas y ajuste mediante GRPO, según las etiquetas del repositorio. El objetivo es detectar y diagnosticar errores de pronunciación en idiomas no vistos, sin depender de datos supervisados específicos por lengua. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Para árabe se emplea decodificación restringida sobre un conjunto de símbolos fonéticos específico (QuranMB), definido en `arabic_phone_symbols.txt`.

## Capacidades

- Detección de errores de pronunciación (mispronunciation detection) a partir de audio y una referencia canónica.
- Diagnóstico de errores: identifica qué teléfono o segmento se ha pronunciado incorrectamente.
- Reconocimiento automático del habla heredado de Qwen3-ASR-1.7B.
- Aprendizaje en contexto: admite referencias canónicas en el prompt para lenguas no vistas en entrenamiento.
- Decodificación restringida sobre un vocabulario fonético de 242 teléfonos.
- Soporte multilingüe para chino, inglés y árabe.
- No se documenta soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Evaluación de pronunciación en aprendizaje de idiomas: el modelo compara la producción del alumno con una referencia canónica y señala los teléfonos erróneos, útil en aplicaciones de tutoría de chino, inglés o árabe.
- Diagnóstico fonético para logopedas: permite identificar segmentos problemáticos en grabaciones de pacientes y orientar la intervención.
- Investigación en fonética y lingüística computacional: facilita el análisis automatizado de corpus de habla con anotación de errores de pronunciación.
- Evaluación de hablantes no nativos en exámenes de idiomas: sirve como componente de puntuación objetiva de pronunciación en plataformas de certificación.
- Adaptación a lenguas de bajos recursos: gracias al aprendizaje en contexto con referencias canónicas, puede aplicarse a idiomas no vistos sin reentrenamiento específico.
- Verificación de calidad en doblaje y locución: detecta desviaciones de pronunciación respecto a una referencia antes de publicar material de audio.
- Investigación en docencia del árabe coránico: la decodificación restringida sobre símbolos fonéticos específicos (QuranMB) permite evaluar la recitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 4,7 GB solo para pesos, más overhead de activaciones y del processor; se recomienda al menos 8-10 GB de VRAM para inferencia cómoda.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 6 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repositorio remite al código de X-MDD en GitHub (github.com/oshindow/xmdd); no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| X-MDD | 2.349 M | no disponible | zh, en, ar | Apache 2.0 | MDD sobre Qwen3-ASR con ICL y GRPO |
| Qwen3-ASR-1.7B | ~1.700 M | no disponible | multilingue | no disponible en la informacion | ASR base |
| Whisper large-v3 | ~1.550 M | no disponible | multilingue | MIT | ASR generalista, sin diagnóstico fonético |

La comparación con alternativas específicas de MDD no está disponible en la información proporcionada. Frente a Qwen3-ASR-1.7B, X-MDD añade la tarea de diagnóstico de pronunciación y el vocabulario fonético; frente a Whisper, se orienta a la evaluación de pronunciación en lugar de la transcripción general.

## Limitaciones y advertencias

- La model card solo declara soporte para chino, inglés y árabe; el rendimiento en otras lenguas, aunque el paper proponga generalización a idiomas no vistos, no está validado en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje: puede generar diagnósticos fonéticos plausibles pero incorrectos.
- La cabeza CTC incluida en los pesos no se usa en inferencia; ignorarla es obligatorio para evitar resultados inconsistentes.
- No se documentan sesgos específicos ni evaluación de robustez ante ruido, acentos o habla espontánea.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen3-ASR.
- Requiere el código externo del repositorio GitHub para la inferencia; no hay integración documentada con frameworks estándar de despliegue.
- El modelo tiene pocas descargas (80) y ningún like, lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/walston/X-MDD
- Paper: https://arxiv.org/abs/2610.23079
- Código: https://github.com/oshindow/xmdd
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
