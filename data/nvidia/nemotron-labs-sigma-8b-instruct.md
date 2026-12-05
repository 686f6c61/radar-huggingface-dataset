# nvidia/Nemotron-Labs-Sigma-8B-instruct

## Resumen

Nemotron-Labs-Sigma-8B-instruct es un modelo de lenguaje de 8.492 millones de parámetros desarrollado por NVIDIA dentro de su línea Nemotron Labs. Su particularidad es que no genera texto token a token de forma autorregresiva, sino mediante difusión continua: parte de ruido gaussiano en un espacio de embeddings de tokens de baja dimensión (16-D) y lo va denoizando en bloques paralelos. La red denoiser y los embeddings de tokens se aprenden conjuntamente por optimización de verosimilitud. Esta variante es la versión SFT (supervised fine-tuning) del modelo base Nemotron-Labs-Sigma-8B, ajustada para seguir instrucciones.

El modelo resuelve el problema de la generación de texto secuencial lenta típica de los transformers autorregresivos, permitiendo decodificar bloques de tokens (64 por defecto) en paralelo y ajustar el número de pasos de denoising por bloque (samplers DDPM o DDIM con self-conditioning). Menos pasos implican más velocidad a costa de algo de calidad, lo que abre la puerta a destilación a pocos pasos y a la manipulación de trayectorias de generación. Es relevante ahora porque explora una alternativa práctica a la difusión discreta enmascarada a escala de 8B, con precisión de razonamiento competitiva según el autor.

La arquitectura es un transformer decoder-only estilo Ministral (grouped-query attention, SwiGLU, rotary position embeddings) con una cabeza de generación de difusión continua. El contexto máximo es de 8.192 tokens (prompt más generación) y solo soporta inglés. Se distribuye con licencia NVIDIA Nemotron Open Model License y requiere GPU NVIDIA con CUDA en bfloat16; la inferencia en CPU no está soportada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de difusión continua (espacio de embeddings de tokens 16-D) |
| Parametros totales | 8.492.044.322 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (prompt más generación) |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 para inferencia) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License (nvidia-nemotron-open-model-license) |
| Formato de pesos | safetensors (repo de 52,1 GB; requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atención de consultas agrupadas (GQA), activación SwiGLU y rotary position embeddings, al estilo Ministral. La diferencia clave está en la cabeza de generación: en lugar de predecir el siguiente token de forma autorregresiva, el modelo opera en un espacio continuo de embeddings de tokens de 16 dimensiones. El denoiser y los embeddings se aprenden conjuntamente mediante optimización de verosimilitud. La decodificación es por bloques paralelos: cada bloque de tokens (64 por defecto) se refina durante un número configurable de pasos de denoising usando samplers DDPM o DDIM con self-conditioning, mientras los tokens ya comprometidos se reutilizan mediante una caché KV estándar. El número de evaluaciones de función (NFE) por bloque es igual a pasos más uno.

Esta variante instruct se obtiene por SFT sobre el modelo base Nemotron-Labs-Sigma-8B para seguir instrucciones, y debe formatearse con la plantilla de chat incluida (chat_template.jinja). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información no está disponible. Como innovaciones destacables, el modelo implementa samplers DDPM/DDIM con self-conditioning y guiado sin clasificador opcional en PyTorch puro, sin kernels personalizados ni flash-attention, y la representación continua facilita la destilación a pocos pasos y la manipulación de trayectorias.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas en inglés.
- Razonamiento: el autor declara precisión de razonamiento competitiva con los mejores modelos de difusión discreta enmascarada.
- Generación de código: incluida entre las cargas de trabajo objetivo (chat, QA, razonamiento y código).
- Decodificación paralela por bloques con número de pasos de denoising configurable (compromiso velocidad/calidad).
- Samplers DDPM y DDIM con self-conditioning y guiado sin clasificador opcional.
- Ajuste fino por instrucciones (SFT) con plantilla de chat incluida.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; no disponible.

## Casos de uso

- Asistente conversacional en inglés: el modelo gestiona diálogos multi-turno dentro de su ventana de 8.192 tokens, formateando las conversaciones con la plantilla de chat incluida, adecuado para prototipos de asistentes sobre hardware propio.
- Respuesta a preguntas sobre documentación: con 8.192 tokens de contexto puede ingerir fragmentos de documentación o manuales y responder preguntas concretas, ejecutándose en local sin depender de servicios externos.
- Generación de código en flujos de desarrollo: la model card incluye la generación de código entre sus cargas de trabajo, por lo que puede emplearse para autocompletar funciones o explicar fragmentos en pipelines internos.
- Investigación sobre generación de texto eficiente: su decodificación por bloques con pasos de denoising configurables permite estudiar el compromiso entre latencia y calidad, y experimentar con destilación a pocos pasos.
- Evaluación comparativa de difusión continua frente a difusión discreta: sirve como referencia de 8B para reproducir experimentos del paper asociado y comparar con modelos de difusión enmascarada.
- Razonamiento y matemáticas básicas en entornos aislados: al ejecutarse offline en hardware del usuario, encaja en escenarios con requisitos de privacidad donde no se permite enviar datos a la nube.
- Manipulación de trayectorias de generación: la representación continua permite experimentar con guiado y control de la generación, útil en investigación sobre control de estilo o contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma de forma cualitativa que la precisión de razonamiento es competitiva con los modelos de difusión discreta enmascarada de referencia; no se aportan cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8.492 millones de parámetros en bfloat16 (2 bytes por parámetro) se necesitan aproximadamente 17 GB solo para los pesos, más memoria para la caché KV y el estado del sampler de difusión.
- GPU recomendadas: el autor indica compatibilidad con microarquitecturas NVIDIA Ampere, Hopper, Blackwell y Lovelace; se requiere una GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, en principio, en tarjetas con al menos 24 GB de VRAM como la RTX 4090 (Lovelace), aunque el margen para contexto largo y bloques de denoising es limitado.
- Opciones de despliegue: PyTorch (>= 2.4) con Hugging Face Transformers (>= 4.55) y trust_remote_code. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y llama.cpp no soportaría el sampler de difusión en su forma actual.
- Inferencia en CPU: no soportada; el sampler de difusión se degrada numéricamente en CPU y produce salidas inutilizables.
- Latencia y throughput: no disponibles; dependen del número de pasos de denoising por bloque y del tamaño de bloque configurados.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La model card solo menciona comparaciones cualitativas con modelos de difusión discreta enmascarada no identificados. Por tanto, la comparativa cuantitativa se considera no disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nemotron-Labs-Sigma-8B-instruct | 8,49B | 8.192 | NVIDIA Nemotron Open Model License | Difusión continua, solo inglés, requiere GPU NVIDIA |
| Alternativas de difusión discreta enmascarada | no disponible | no disponible | no disponible | Mencionadas cualitativamente por el autor, sin cifras |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Ventana de contexto limitada a 8.192 tokens en total (prompt más generación).
- Inferencia exclusivamente en GPU NVIDIA con CUDA en bfloat16; la CPU produce salidas inutilizables.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor no documenta tasas ni mitigaciones específicas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El número de pasos de denoising introduce un compromiso explícito entre calidad y velocidad; con pocos pasos la calidad disminuye.
- La licencia NVIDIA Nemotron Open Model License es de tipo "other" y debe revisarse antes de uso comercial; la model card afirma que el modelo está listo para uso comercial o no comercial, pero las condiciones concretas están en el enlace de la licencia.
- Requiere trust_remote_code y código de inferencia propio del repositorio, lo que implica revisar el código antes de ejecutarlo en producción.
- El autor recomienda pruebas adicionales específicas del caso de uso antes del despliegue en sistemas de IA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B-instruct
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-8B
- Paper: https://arxiv.org/abs/2610.02665 (Large Language Continuous Diffusion Models, arXiv:2610.02665, 2026)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Web de NVIDIA: https://www.nvidia.com/
