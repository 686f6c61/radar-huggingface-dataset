# nvidia/Nemotron-Labs-Sigma-3B-instruct

## Resumen

Nemotron-Labs-Sigma-3B-instruct es un modelo de lenguaje de 3.834 millones de parametros desarrollado por NVIDIA Labs que emplea difusion continua en lugar de la generacion autorregresiva token a token. El modelo parte de la arquitectura del base Nemotron-Labs-Sigma-3B y se ha afinado con supervision (SFT) para seguir instrucciones. En vez de predecir el siguiente token, denoisa ruido gaussiano en un espacio continuo de embeddings de tokens de 16 dimensiones, donde el denoiser y los embeddings se aprenden conjuntamente mediante optimizacion de verosimilitud.

La generacion se realiza en bloques paralelos de tokens (64 por defecto) que se refinan durante un numero configurable de pasos de denoising, usando muestreadores DDPM o DDIM con self-conditioning y reutilizacion de tokens ya comprometidos mediante cache KV estandar. Esta aproximacion permite reducir el numero de pasos para acelerar la inferencia a cambio de una ligera perdida de calidad, y abre la puerta a destilacion en pocos pasos y a la manipulacion de trayectorias de muestreo.

El modelo es relevante porque demuestra que la difusion continua en el espacio de embeddings puede competir en precision de razonamiento con modelos de difusion enmascarada (discretos) de ultima generacion a escala 3B, manteniendo una integracion sencilla con `transformers` mediante `trust_remote_code` y sin necesidad de kernels personalizados ni flash-attention. Su ventana de contexto es de 8192 tokens y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Ministral (GQA, SwiGLU, RoPE) con cabeza de generacion por difusion continua (espacio de embeddings de 16 dimensiones) |
| Parametros totales | 3.834.051.618 (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (prompt mas generacion) |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (carga via `transformers` con `trust_remote_code`) |

## Arquitectura y entrenamiento

La red es un Transformer decoder-only con atencion de consultas agrupadas (GQA), activacion SwiGLU y embeddings posicionales rotatorios (RoPE), al estilo Ministral. La diferencia clave frente a un LM autorregresivo convencional es la cabeza de generacion: un denoiser que opera sobre un espacio continuo de embeddings de tokens de 16 dimensiones, aprendido conjuntamente con los propios embeddings mediante optimizacion de verosimilitud. La decodificacion es en bloques paralelos: cada bloque de tokens se refina durante un numero configurable de pasos de denoising (NFE = pasos + 1 por bloque), con muestreadores DDPM o DDIM, self-conditioning y guiado sin clasificador opcional. Los tokens ya comprometidos se reutilizan a traves de una cache KV estandar.

Esta variante es la SFT, afinada para seguir instrucciones sobre el modelo base Nemotron-Labs-Sigma-3B. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible. La implementacion de los muestreadores esta escrita en PyTorch puro dentro del repositorio, sin kernels personalizados, lo que simplifica el despliegue. El modelo esta optimizado para GPUs NVIDIA Ampere, Hopper, Lovelace y Blackwell en bfloat16; la inferencia en CPU no esta soportada porque el muestreador de difusion se degrada numericamente y produce salidas inutilizables.

## Capacidades

- Generacion de texto en ingles con decodificacion por difusion en bloques paralelos.
- Razonamiento y respuesta a preguntas, con precision declarada como competitiva frente a LMs de difusion enmascarada de ultima generacion.
- Generacion de codigo en cargas de trabajo de instrucciones.
- Seguimiento de instrucciones conversacionales mediante la plantilla de chat incluida (`chat_template.jinja`).
- Muestreo configurable: numero de pasos de denoising por bloque ajustable para intercambiar calidad por velocidad.
- Muestreadores DDPM y DDIM con self-conditioning y guiado sin clasificador opcional.
- Destilacion en pocos pasos y manipulacion de trayectorias de muestreo por la suavidad del espacio continuo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistentes conversacionales de instrucciones en ingles: el modelo se puede desplegar con la plantilla de chat incluida para gestionar dialogos multi-turno dentro de la ventana de 8192 tokens, con la ventaja de que el muestreo en bloques permite ajustar la latencia segun el presupuesto de computo.
- Respuesta a preguntas y razonamiento: adecuado para tareas de QA y razonamiento donde la precision declarada frente a LMs de difusion enmascarada es suficiente, con la posibilidad de reducir pasos de denoising para entornos de baja latencia.
- Generacion de codigo: el modelo esta afinado para instrucciones y contempla cargas de codigo; se puede integrar en herramientas de autocompletado o generacion de fragmentos donde el ingles sea el idioma de trabajo.
- Investigacion en generacion eficiente de texto: su naturaleza de difusion continua y la posibilidad de destilacion en pocos pasos lo hacen idoneo para estudiar tecnicas de aceleracion y muestreo.
- Estudio de trayectorias de muestreo y guiado: la suavidad del espacio continuo permite manipular trayectorias y aplicar guiado sin clasificador, util en laboratorios que investigan control de generacion.
- Prototipado en hardware NVIDIA de sobremesa o servidor: al cargarse en bfloat16 con `transformers` y requerir solo PyTorch y CUDA, sirve para validar pipelines de difusion de texto en GPUs Ampere, Hopper, Lovelace o Blackwell.
- Evaluacion comparativa de paradigmas de decodificacion: util para equipos que quieran contrastar difusion continua frente a autorregresivo o difusion enmascarada en tareas de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que la precision en razonamiento es competitiva con LMs de difusion enmascarada de ultima generacion, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 7,7 GB solo para pesos (3.834 millones de parametros a 2 bytes), mas overhead de cache KV y activaciones; en la practica se recomienda al menos 16 GB para contexto largo.
- GPU recomendadas: NVIDIA Ampere (A100, A10), Hopper (H100), Lovelace (RTX 4090, L40S) y Blackwell. La model card declara compatibilidad con estas microarquitecturas.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM en bfloat16 (por ejemplo RTX 4090, RTX 4080); no se documentan cuantizaciones alternativas.
- Inferencia en CPU: no soportada; el muestreador de difusion se degrada numericamente y produce salidas inutilizables.
- Opciones de despliegue: `transformers` (>= 4.55) con `trust_remote_code` y PyTorch (>= 2.4) sobre CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste depende del numero de pasos de denoising por bloque (NFE = pasos + 1) y del tamano de bloque (64 tokens por defecto); reducir pasos acelera la generacion a costa de calidad.
- Sistema operativo: Linux.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables de difusion de texto de tamano similar, por lo que no es posible establecer una comparativa rigurosa con cifras.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su uso en otros idiomas.
- Ventana de contexto limitada a 8192 tokens en total (prompt mas generacion).
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; se desconoce el riesgo de alucinacion mas alla de lo habitual en modelos de 3B.
- La inferencia en CPU no es viable: el muestreador de difusion produce salidas inutilizables fuera de GPU NVIDIA con CUDA.
- La licencia NVIDIA Nemotron Open Model License es distinta de las licencias open source estandar; es necesario revisar sus terminos antes de un uso comercial, aunque la model card declara que el modelo esta listo para uso comercial y no comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- El numero de pasos de denoising introduce un compromiso explicito entre calidad y velocidad que debe calibrarse por caso de uso.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware con poca VRAM.
- La integracion de modelos en sistemas de IA requiere pruebas adicionales con datos especificos del caso de uso, segun indica la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-3B-instruct
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Sigma-3B
- Paper: https://arxiv.org/abs/2610.02665 (Large Language Continuous Diffusion Models, arXiv:2610.02665, 2026)
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
