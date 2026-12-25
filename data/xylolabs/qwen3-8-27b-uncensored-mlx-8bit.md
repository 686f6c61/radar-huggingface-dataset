# Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen
Qwen3.8-27B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para MLX de Qwen/Qwen3.8-27B, un modelo denso de 27.000 millones de parametros con codificador de vision nativo, publicado por el usuario Xylolabs. La modificacion que justifica la variante "uncensored" es la eliminacion de rechazos del modelo de lenguaje mediante una proyeccion sin entrenamiento, mientras que el codificador de vision se mantiene sin cambios en BF16. El repo pesa 29,5 GB repartidos en 7 ficheros y se ejecuta con `mlx-vlm` en Apple Silicon.

El modelo subyacente combina atencion lineal del tipo Gated DeltaNet con atencion con compuerta en una disposicion hibrida de 64 capas, lo que le permite sostener 262.144 tokens de contexto de forma nativa y hasta 1 millon en extension. Resuelve tareas de razonamiento, codigo, trabajo profesional y agentes de largo horizonte, admite control flexible del modo de pensamiento y entiende imagenes y videos.

La relevancia practica es doble: por un lado, ofrece una ruta de despliegue local en equipos con memoria unificada de 48 GB o mas para un modelo de 27B con vision y contexto muy largo; por otro, permite evaluar una version sin rechazos conservando el rendimiento del original, cuya diferencia en MMLU, GSM8K e IFEval es minima (menos de 1 punto en las pruebas publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model hibrido con Vision Encoder: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (modelo base); recuento del respositorio sin verificar |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | MLX 8-bit (esta variante); existe tambien una MLX 4-bit de 17,74 GB; pesos BF16 completos en hletrd/Qwen3.8-27B-Uncensored |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 7 ficheros, 29,50 GB); vision encoder en BF16 |

## Arquitectura y entrenamiento
El modelo es una variante cuantizada a 8 bits para MLX de Qwen3.8-27B. La disposicion interna utiliza 64 capas organizadas en 16 bloques, cada uno con tres subbloques de Gated DeltaNet (atencion lineal) seguidos de uno de Gated Attention con compuerta. Los detalles de cabecera: 48 cabezas de atencion lineal para V y 16 para QK con dimension 128, y 24 cabezas de atencion con compuerta para Q y 4 para KV con dimension 256 y RoPE de dimension 64. La dimension oculta es 5120, la dimension intermedia del FFN 17.408 y el vocabulario (embeddings y salida) 248.320 entradas con relleno. Se entreno con Multi-Token Prediction en varios pasos.

El proceso de "uncensored" aplica una proyeccion sin entrenamiento (training-free) para eliminar rechazos del modelo de lenguaje, sin tocar el codificador de vision. El autor indica que la version actual (22-12-2026) se reconstruyo con una pasada mas cercana al modelo original. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. En el modelo base si se documenta un modo de pensamiento activado por defecto, desactivable por peticion, con control de profundidad mediante `reasoning_effort` y retencion del contexto de razonamiento en mensajes historicos con `preserve_thinking`.

## Capacidades
- Generacion de texto, razonamiento y codigo con un modelo denso de 27B.
- Comprension nativa de imagen y video, incluidos diagramas STEM, documentos y videos de hasta una hora.
- Razonamiento de multiples pasos para tareas agenticas de largo horizonte.
- Modo de pensamiento con control flexible: activado por defecto, desactivable por peticion, ajustable en profundidad y conservado entre turnos.
- Integracion con harnesses y herramientas de desarrollo populares (segun el autor, mayor compatibilidad con el ecosistema).
- Eliminacion de rechazos en el modelo de lenguaje para responder a peticiones que el modelo original rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agentes de codigo de largo horizonte: el contexto de 262.144 tokens y la capacidad de razonar en varios pasos permiten mantener estado de proyecto, ejecutar herramientas y corregir errores a lo largo de sesiones largas.
- Analisis de documentos con vision: diagramas STEM, capturas de pantalla y PDFs se pueden procesar directamente porque el codificador de vision va incluido y sin cuantizar (BF16), lo que reduce el riesgo de degradacion perceptiva.
- Procesamiento de video de larga duracion: el soporte nativo de video y la ventana extensible hasta 1M tokens encajan con resumenes y analisis de videos de hasta una hora.
- Asistencia de investigacion: combinacion de lectura de articulos, extraccion de datos de figuras y razonamiento sobre hipotesis en un unico turno, gracias al modo de pensamiento ajustable.
- Automatizacion de atencion al cliente de dominio tecnico: el modelo sin rechazos y con contexto largo gestiona conversaciones multi-turno con historial extenso y documentacion adjunta.
- Evaluacion de seguridad y alineacion en investigacion: al existir una pareja BF16, 8-bit y 4-bit con el mismo proceso de eliminacion de rechazos, permite medidas controladas de como cambia el comportamiento al cuantizar.
- Inferencia local en portatiles o estaciones Apple Silicon: despliegue privado de un 27B multimodal con 48 GB de memoria unificada sin depender de servicio en la nube.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion MLX 8-bit frente al modelo BF16 sin censura (evaluado en PyTorch sobre NVIDIA H200, ventanas de 512 tokens; 80 de WikiText-2, 39 de chat y 40 held-out):

| Compilacion | Tamano | Wiki KL | Chat KL | Held-out KL | Media KL | Media top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |

Rendimiento del modelo base antes de la cuantizacion (evaluado en BF16, con el modo de pensamiento desactivado):

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 82,63% | 88,63% | 72,78% | 76,07% | 80,41% |
| Uncensored | 82,92% | 87,95% | 72,44% | 78,13% | 82,62% |

Los datos de tasas de rechazo antes y despues y la metodologia completa estan en `BENCHMARKS.md` del repositorio. No se publican resultados especificos de tareas de vision ni de agentes en la informacion disponible.

## Requisitos de hardware
- Memoria: el autor recomienda un Mac con Apple Silicon y al menos 48 GB de memoria unificada para los 29,50 GB de pesos en 8 bits, mas el estado KV.
- Objetivo de ejecucion: esta variante es MLX y se lanza con `mlx-vlm>=0.8.6`; no esta pensada para GPU CUDA.
- Alternativas CUDA: si se necesita NVIDIA, existe la version BF16 sin censura (hletrd/Qwen3.8-27B-Uncensored) y el modelo base Qwen/Qwen3.8-27B, compatibles con Transformers, vLLM, SGLang y TokenSpeed.
- Cuantizacion mas ligera: la variante MLX 4-bit de 17,74 GB reduce el requisito de memoria, a costa de un aumento de la divergencia KL (media 0,0256 frente a 0,0012) y una caida de top-1 al 93,35%.
- Despliegue: `python -m mlx_vlm.generate` para inferencia desde linea de comandos; no se documentan opciones de servidor o API para esta variante.
- Latencia y throughput: no disponibles. Tampoco se publican estimaciones de VRAM para ejecucion en cuantizacion 8-bit sobre GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---:|---|---|---|
| Qwen3.8-27B-Uncensored-MLX-8bit | 27B | 262.144 (hasta 1M) | Si | Apache-2.0 | MLX safetensors, 29,50 GB |
| Qwen3.8-27B-Uncensored-MLX-4bit | 27B | 262.144 (hasta 1M) | Si | Apache-2.0 | MLX safetensors, 17,74 GB |
| Qwen3.8-27B-Uncensored (BF16) | 27B | 262.144 (hasta 1M) | Si | Apache-2.0 | safetensors BF16 |
| Qwen/Qwen3.8-27B (original) | 27B | 262.144 (hasta 1M) | Si | Apache-2.0 | Transformers, vLLM, SGLang |

Las cuatro variantes comparten arquitectura y solo difieren en cuantizacion o en la eliminacion de rechazos. El autor no compara con modelos de otras familias, por lo que no hay referencias de rendimiento frente a modelos de tamano equivalente ajenos a Qwen.

## Limitaciones y advertencias
- Modelo "uncensored": al eliminar los rechazos, deja de existir la barrera por defecto contra peticiones peligrosas o con contenido sensible. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Sesgos: no hay informacion publicada sobre sesgos de genero, etnia o ideologicos; procede evaluarlos antes de usar el modelo en produccion.
- Alucinaciones: el autor no publica evaluaciones especificas de factualidad; con un modo de pensamiento desactivable, el riesgo aumenta si se desactiva en tareas que requieren verificacion.
- Idiomas: no hay lista de idiomas soportados en la informacion disponible; el uso en castellano no esta verificado por benchmarks publicados.
- Contexto: los 262.144 tokens nativos y el millon extensible exigen memoria adicional para el estado KV; en un Mac de 48 GB hay que presupuestar espacio ademas de los 29,50 GB de pesos.
- Licencia: Apache-2.0, compatible con uso comercial, pero el autor no añade clausulas; conviene revisar `LICENSE` y `NOTICE` del repositorio.
- Alcance: esta cuantizacion solo funciona en Apple Silicon con MLX; no se puede llevar tal cual a un entorno cuantizado estandar o a servidores CUDA.
- Recuento de parametros sin verificar: el tag indica 27B, pero el propio autor avisa de que el recuento no esta verificado.

## Enlaces
- Repositorio principal: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Pesos BF16 sin censura: https://hletrd/Qwen3.8-27B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Tamano de modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
- Documentacion de benchmarks del autor: BENCHMARKS.md en el repositorio
- Revision de fidelidad por tamano: accuracy-by-size.csv en el repositorio
- Comprobaciones de integridad: MANIFEST en el repositorio
