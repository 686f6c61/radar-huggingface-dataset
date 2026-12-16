# robrrrrt/Inkling-2-Mini-oQ3.5h-v2-mtp

## Resumen

Inkling-2-Mini-oQ3.5h-v2-mtp es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario robrrrrt. Se trata de una cuantizacion mixta de precision (oQ) en formato oQh trellis v2, generada con la herramienta oMLX y orientada a la ejecucion en Apple silicon mediante la libreria MLX. El checkpoint pesa 13,7 GB e incluye la cabeza MTP (multi-token prediction) del modelo original, lo que permite decodificacion especulativa con un drafter acoplado.

El modelo resuelve el problema de desplegar un modelo de razonamiento de gran contexto (hasta 1024K tokens segun la model card) en hardware de consumo con memoria limitada, manteniendo una calidad cercana a la del modelo original a un coste medio de 4,154 bits por peso. Es relevante porque combina cuantizacion trellis de baja precision con decodificacion especulativa integrada, una combinacion poco frecuente en el ecosistema MLX.

La model card advierte de que es una version beta construida con un conversor CUDA independiente de oMLX, con pruebas limitadas a carga y generacion en Apple M5 Max y sin benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la referencia a "routed experts" en la model card; detalles completos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; la model card solo desglosa pesos logicos por formato de almacenamiento) |
| Parametros activos | No disponible |
| Longitud de contexto | 1024K tokens (limite del modelo); en la practica limitado por la memoria disponible |
| Tipos de cuantizacion | oQ mixta: affine 3-bit grupo 64, oQh v2 trellis 3-bit y 3,5-bit, affine 4-bit grupo 64; media efectiva de 4,154 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, oQh v2 trellis); requiere oMLX 0.8.6rc2 o superior |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, del que no se dispone de detalles de arquitectura ni de datos de entrenamiento en la informacion proporcionada. La model card del checkpoint cuantizado menciona "routed experts", lo que indica una arquitectura de mezcla de expertos, y una cabeza MTP (multi-token prediction) incluida, que actua como drafter para decodificacion especulativa. El checkpoint es solo de texto: no incluye torre de vision ni de audio.

El proceso de cuantizacion se realizo con el escritor oQh v2 de oMLX sobre Linux con CUDA (GPU NVIDIA H200, 140 GiB), usando matrices de Gram y retroalimentacion de error del backend CUDA de MLX, busqueda trellis en un helper CUDA y factorizaciones en CPU con NumPy. La calibracion empleo 128 muestras de 512 tokens. Las matmuls en float32 se ejecutaron a precision completa (MLX_ENABLE_TF32=0). La distribucion de bits del checkpoint es: 53,049% de los pesos logicos en affine 3-bit (5,704 GiB), 3,862% en oQh v2 trellis 3-bit (0,358 GiB), 3,862% en oQh v2 trellis 3,5-bit (0,418 GiB) y 0,027% en affine 4-bit (0,004 GiB).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: en una prueba con un parser de duraciones ISO-8601, el codigo generado paso sus propios tests en 2 de 4 ejecuciones a temperatura 1.0.
- Decodificacion especulativa mediante cabeza MTP integrada: el drafter DSpark/MTP se carga automaticamente y acepta entre el 76% y el 79% de los tokens propuestos.
- Contexto largo de hasta 1024K tokens (limitado por memoria; ver requisitos de hardware).
- Solo texto: no soporta vision ni audio en este checkpoint.
- Tool calling, function calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 610K tokens en un Mac de 48 GB) gracias a su ventana de 1024K y su formato MLX optimizado para Apple silicon.
- Generacion de codigo en local con decodificacion especulativa: la cabeza MTP acelera la generacion aceptando cerca del 78% de tokens propuestos, util en tareas de autocompletado o generacion de scripts en entornos sin GPU dedicada.
- Procesamiento de documentos extensos: con 963K tokens de contexto en un Mac de 64 GB, el modelo puede analizar libros tecnicos, bases de codigo o contratos completos en una sola pasada.
- Razonamiento de varios pasos en local: el modelo base esta orientado a razonamiento (tag base_model:thinkingmachines/Inkling-2-Mini y etiquetas think mencionadas en la ficha del modelo base), adecuado para tareas de analisis que requieren cadenas de pensamiento.
- Prototipado de pipelines de IA en Apple silicon: al ser un checkpoint MLX con licencia Apache 2.0, sirve para experimentar con cuantizacion trellis y MTP antes de pasar a produccion.
- Evaluacion de tecnicas de cuantizacion: el desglose de bits por tensor y el formato oQh v2 lo convierten en un caso de estudio para investigadores que comparan cuantizacion mixta frente a cuantizacion uniforme.
- Despliegue en servidores con memoria limitada: el checkpoint de 13,7 GB cabe en GPUs de 24 GB o menos con cuantizacion de 3,5 bits, aunque requiere el runtime oMLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "No quality benchmarks yet". Las unicas mediciones reportadas son de carga y generacion en un Apple M5 Max (48 GB, macOS 27.2.1): tamano cargado de 13,74 GB y velocidad de decodificacion de aproximadamente 100-115 tokens/s con batch 1.

## Requisitos de hardware

- VRAM/memoria estimada: 13,7 GB de pesos en disco; 13,74 GB cargados con MTP activo, 12,33 GB con MTP desactivado. La cache KV consume aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- Contexto maximo segun memoria del Mac (guardia de memoria balanceada de oMLX): 21K tokens en 24 GB (limite 2/3) u 80K (limite 75%); 256K en 36 GB (2/3) o 345K (75%); 610K en 48 GB; 963K en 64 GB; 1024K completo en 96 GB y 128 GB.
- GPU recomendadas: Apple silicon con al menos 24 GB de memoria unificada; probado en Apple M5 Max de 48 GB. La cuantizacion se genero en una NVIDIA H200, pero el checkpoint esta pensado para MLX en Apple silicon.
- Cabe en GPU de consumo: si, en Macs de 24 GB o mas con contexto reducido; en GPUs NVIDIA consumer no esta verificado (el runtime oMLX es para MLX).
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (obligatorio para leer oQh v2); mlx-lm y mlx-vlm estandar no pueden cargarlo. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 100-115 tokens/s en Apple M5 Max con batch 1; la decodificacion trellis es "unos pocos por ciento mas lenta" que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ3.5h-v2-mtp | No disponible (repo 13,7 GB) | 1024K | 100-115 tok/s en M5 Max; sin benchmarks de calidad | Apache 2.0 | MLX via oMLX |
| Inkling-2-Mini (original, bfloat16) | No disponible | 1024K | Sin datos; la model card del original lista razonamiento repetitivo como limitacion conocida | No disponible | Hugging Face |
| Version NVFP4 de Inkling-2-Mini | No disponible | No disponible | Paso sus propios tests en 4 de 4 ejecuciones a temperatura 1.0 en la misma prueba | No disponible | No disponible |

## Limitaciones y advertencias

- Version beta: construida con un conversor CUDA independiente que no forma parte de una release de oMLX; solo se ha probado carga y generacion en Apple silicon.
- Sin benchmarks de calidad publicados; la unica evaluacion es una prueba indicativa con un prompt y pocas ejecuciones.
- Tendencia a bucles de repeticion: en una ejecucion con decodificacion greedy (temperatura 0) el modelo entro en un bucle de repeticion. La model card recomienda usar el muestreo de generation_config.json (temperatura 1.0).
- Perdida de calidad por cuantizacion: en la prueba del parser ISO-8601, la version oQ3.5h paso sus tests en 2 de 4 ejecuciones frente a 4 de 4 de la version NVFP4, lo que apunta a perdida por cuantizacion y no al runtime.
- Dependencia de runtime: requiere oMLX 0.8.6rc2 o superior; mlx-lm y mlx-vlm estandar no pueden cargar el formato oQh v2.
- Solo texto: sin torre de vision ni audio.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus limitaciones (razonamiento repetitivo documentado) se heredan.
- La cuantizacion se genero en CUDA con matmuls en float32 completo, por lo que no es byte-identica a una conversion en Mac con TF32.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ3.5h-v2-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Pull request oQh trellis: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Commit del conversor CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Imagen del helper CUDA: https://hub.docker.com/r/jundot/omlx-cuda-helper
