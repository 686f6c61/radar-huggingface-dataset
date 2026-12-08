# ultra-labs/Ultra-135M-Instruct-MLX-8bit

## Resumen

Ultra-135M-Instruct-MLX-8bit es una version cuantizada a 8 bits del modelo ultra-labs/Ultra-135M-Instruct, publicada por el colectivo ultra-labs. Se trata de una conversion del modelo base al formato MLX con cuantizacion afin de 8 bits, disenada especificamente para inferencia eficiente en hardware Apple Silicon (chips M1, M2, M3 y posteriores). El modelo base es un transformer tipo Llama de 134.515.008 parametros (aproximadamente 135 millones), orientado a generacion de texto y conversacion en ingles.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de instrucciones de 135M en Macs con memoria unificada de forma casi sin perdida de calidad respecto al modelo original, gracias a la cuantizacion de 8 bits. Es un modelo muy pequeno, adecuado para tareas ligeras, prototipado rapido y entornos con recursos limitados, no para razonamiento complejo ni cargas de produccion exigentes.

La informacion publicada por el autor es minima: la model card solo incluye el comando de generacion con mlx-lm y los metadatos basicos. No se detallan datos de entrenamiento, composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada del modelo base) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine (MLX); el modelo base dispone de otras variantes no detalladas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de 8 bits del modelo base ultra-labs/Ultra-135M-Instruct, que a su vez emplea una arquitectura transformer de tipo Llama con aproximadamente 135 millones de parametros. La cuantizacion es de tipo affine a 8 bits, implementada con la libreria MLX de Apple, lo que permite ejecutar el modelo en GPUs integradas de Apple Silicon con memoria unificada. El autor describe la conversion como "near-lossless" (casi sin perdida), aunque no aporta mediciones que lo respalden.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Todos estos datos deben considerarse no disponibles.

## Capacidades

- Generacion de texto en ingles y respuesta a instrucciones conversacionales.
- Soporte de conversaciones multi-turno (pipeline text-generation / conversational).
- Capacidad limitada de razonamiento y codigo, propia de un modelo de 135M de parametros; no hay datos publicados que lo cuantifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado rapido en Mac: permite validar pipelines de generacion de texto con mlx-lm en un portatil Apple Silicon sin necesidad de GPU dedicada, gracias a sus 135M de parametros y cuantizacion de 8 bits.
- Generacion de texto ligera en local: resumenes cortos, respuestas a preguntas simples y reescritura de frases en ingles, ejecutables en memoria unificada de 8 GB o menos.
- Clasificacion y etiquetado de texto: uso como modelo auxiliar para tareas de NLP simples (categorizacion, extraccion de entidades basicas) en entornos con recursos muy limitados.
- Educacion y experimentacion: modelo didactico para estudiar cuantizacion MLX, comparar el comportamiento de un modelo de 135M frente a versiones mas grandes y entender el impacto de la cuantizacion de 8 bits.
- Pruebas de integracion con mlx-lm: validar flujos de despliegue en Apple Silicon antes de migrar a modelos mayores del mismo ecosistema.
- Generacion de texto embebida en aplicaciones de escritorio macOS: al ser un modelo pequeno y cuantizado, puede integrarse en apps nativas con requisitos de memoria reducidos.
- Filtrado o preprocesado en pipelines: generacion de borradores o respuestas candidatas que luego se refinan con un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa aproximadamente 0,1 GB, por lo que la inferencia en 8 bits requiere del orden de 0,15-0,3 GB de memoria, mas el overhead del runtime MLX.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada. No aplica a GPUs NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; tambien seria viable en GPUs de consumo mediante otras variantes del modelo base (no confirmadas en la informacion disponible).
- Opciones de despliegue: mlx-lm (libreria oficial para MLX). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ultra-135M-Instruct-MLX-8bit | 134,5M | no disponible | apache-2.0 | MLX safetensors 8-bit | Hugging Face (0 descargas) |
| Ultra-135M-Instruct (base) | 134,5M | no disponible | apache-2.0 | safetensors | Hugging Face |
| SmolLM-135M-Instruct | 135M | 2.048 tokens (aprox., segun familia) | apache-2.0 | safetensors, GGUF, MLX | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens | apache-2.0 | safetensors, GGUF, MLX | Hugging Face |

La comparativa con SmolLM-135M-Instruct y Qwen2.5-0.5B-Instruct se ofrece como referencia de categoria (modelos pequenos de instrucciones); los datos de contexto de esos modelos deben verificarse en sus respectivas model cards, ya que no proceden de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Modelo muy pequeno (135M): capacidad de razonamiento, conocimiento factual y coherencia limitadas; propenso a errores en tareas complejas.
- Riesgo elevado de alucinacion, especialmente en preguntas factuales y generacion de codigo.
- Solo soporta ingles segun los metadatos; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada; no debe asumirse una ventana amplia.
- La cuantizacion de 8 bits, aunque el autor la describe como casi sin perdida, no cuenta con mediciones publicadas que la respalden.
- Licencia apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- Modelo practicamente sin adopcion (0 descargas, 0 likes en el momento de la consulta): sin comunidad, sin issues documentados y sin garantias de mantenimiento.
- Formato MLX: no es portable directamente a ecosistemas CUDA/ROCm sin conversion.
- No hay informacion sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultra-labs/Ultra-135M-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/ultra-labs/Ultra-135M-Instruct
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
