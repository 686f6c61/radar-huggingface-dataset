# Xylolabs/Qwen2.5-7B-MLX-8bit

## Resumen

Xylolabs/Qwen2.5-7B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen2.5-7B de Qwen (Alibaba Cloud), publicada por Xylolabs especificamente para el framework MLX de Apple. El modelo esta pensado para ejecutarse de forma local en hardware Apple Silicon (chips M1 a M4 y sus variantes Pro, Max y Ultra), aprovechando la memoria unificada de estos sistemas y la libreria mlx-lm.

Se trata de una cuantizacion afin de 8 bits con grupo de 64 y normas, escalas y sesgos mantenidos en BF16, lo que reduce el tamano del repositorio a 8,1 GB (8,09 GB segun la model card) con una divergencia KL media de 0,001196 frente a la referencia BF16 en WikiText-2 y una coincidencia top-1 del 97,73 %. El modelo base Qwen2.5-7B es un transformer denso de 7.000 millones de parametros con soporte de contexto nativo de 32K tokens y capacidad de generacion de texto, razonamiento, codigo y matematicas.

Su relevancia radica en que permite desplegar un modelo de 7B en un MacBook Air o Mac mini con 16 GB de memoria unificada (aunque con contexto limitado a 8K), algo inviable con la version BF16 completa. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizado en 8 bits con MLX |
| Parametros totales | 7B (modelo base Qwen2.5-7B; recuento de parametros sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (8K en equipos con 16 GB de memoria unificada) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible (la model card no detalla idiomas; hereda los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen2.5-7B original, que emplea una arquitectura transformer densa con atencion por ventana deslizante y atencion completa combinadas, RoPE, RMSNorm y SwiGLU. La cuantizacion se ha realizado con el framework MLX de Apple, usando cuantizacion affine de 8 bits con grupo de 64 y manteniendo normas, escalas y sesgos en BF16. El tamano resultante de los pesos es de 8,09 GB.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card solo documenta la evaluacion de la cuantizacion mediante divergencia KL media y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y texto held-out, con los resultados de 0,001196 KL y 97,73 % top-1 en WikiText-2, y 0,000872 KL y 97,99 % top-1 en held-out.

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline text-generation).
- Razonamiento, codigo y matematicas heredados del modelo base Qwen2.5-7B.
- Soporte de contexto largo de hasta 32K tokens (limitado a 8K en equipos de 16 GB).
- Capacidades multilingues del modelo base (no detalladas en la model card).
- Ejecucion local en Apple Silicon mediante mlx-lm.
- No se documenta soporte explicito de tool calling, function calling, agentes ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Pro con 24 GB o mas, ofreciendo generacion y autocompletado de codigo sin enviar datos a la nube, con 32K de contexto para archivos y repositorios medianos.
- Procesamiento de documentos largos en local: con 32K tokens de contexto en equipos de 24 GB o mas, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos sin depender de APIs externas.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: al integrarse con mlx-lm, permite a desarrolladores probar prompts, evaluar respuestas y ajustar flujos conversacionales en su propio portatil antes de pasar a produccion.
- Atencion al cliente en entornos con requisitos de privacidad: el despliegue 100 % local evita el envio de conversaciones a servidores externos, lo que resulta adecuado para sectores con datos sensibles (sanidad, legal, finanzas) que necesitan un asistente conversacional multi-turno.
- Generacion de texto y redaccion asistida offline: en un MacBook Air con 16 GB se puede usar con contexto de 8K para tareas de redaccion, reescritura y correccion de textos en entornos sin conexion (aviones, zonas rurales, instalaciones aisladas).
- Educacion e investigacion: investigadores pueden reproducir experimentos de cuantizacion y evaluar la degradacion de calidad (KL, top-1) frente al modelo BF16 usando los datos publicados en la model card, sin necesidad de GPU dedicada.
- Clasificacion y etiquetado de texto por lotes: con scripts de mlx-lm se pueden procesar lotes de documentos para categorizacion, analisis de sentimiento o extraccion de entidades en un Mac Studio con 64 GB o mas.

## Benchmarks y rendimiento

La model card publica evaluaciones de la cuantizacion frente a la referencia BF16 (no benchmarks estandar como MMLU o HumanEval):

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 8,09 GB | 4,39 GB |
| WikiText-2 KL | 0,001196 | 0,032929 |
| WikiText-2 top-1 | 97,73 % | 91,15 % |
| Held-out KL | 0,000872 | 0,015313 |
| Held-out top-1 | 97,99 % | 93,55 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,09 GB de pesos; con overhead de contexto y runtime, se recomienda al menos 16 GB de memoria unificada para contexto de 8K y 24 GB o mas para 32K.
- GPU recomendadas: hardware Apple Silicon exclusivamente (MLX no funciona en GPU NVIDIA ni AMD). La model card detalla compatibilidad con MacBook Air, MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y 16 GB o mas de memoria unificada (MacBook Air, Mac mini). No es compatible con GPUs consumer NVIDIA/AMD mediante MLX.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), con soporte de servidor local via mlx-lm; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI en su formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-MLX-8bit | 7B | 32K (8K en 16 GB) | MLX, Apple Silicon | Apache 2.0 | KL 0,0012 vs BF16; 8,09 GB |
| Xylolabs/Qwen2.5-7B-MLX-4bit | 7B | 32K | MLX, Apple Silicon | Apache 2.0 | KL 0,0329; 4,39 GB |
| Qwen/Qwen2.5-7B (BF16) | 7B | 32K | safetensors, GPU/CPU | Apache 2.0 | Referencia sin cuantizar; ~15 GB |
| Qwen2.5-7B en GGUF 8-bit (llama.cpp) | 7B | 32K | GGUF, CPU/GPU | Apache 2.0 | Alternativa para hardware no Apple; no disponible en esta busqueda |

## Limitaciones y advertencias

- Exclusividad de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es utilizable en GPUs NVIDIA, AMD ni en servidores Linux x86 sin adaptacion.
- Contexto reducido en equipos de 16 GB: la model card limita el contexto a 8K en MacBook Air y Mac mini con 16 GB, frente a los 32K del modelo base.
- Riesgo de alucinacion: como cualquier modelo de 7B, puede generar informacion incorrecta o inventada, especialmente en tareas factuales o de razonamiento complejo.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible; hereda los del modelo base Qwen2.5-7B.
- Idiomas: la model card no especifica la lista de idiomas soportados; conviene verificar el comportamiento en castellano antes de usarlo en produccion.
- Sin datos de benchmarks estandar: no hay resultados de MMLU, HumanEval ni GSM8G en la informacion disponible, por lo que la calidad en tareas especificas no esta cuantificada.
- Recuento de parametros sin verificar: la plataforma advierte que el recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el modelo base Qwen2.5-7B tiene su propia licencia Apache 2.0 que debe respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Version 4-bit emparejada: https://huggingface.co/Xylolabs/Qwen2.5-7B-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
