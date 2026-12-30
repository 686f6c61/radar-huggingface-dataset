# Xylolabs/Qwen3.6-27B-NVFP4

## Resumen

Qwen3.6-27B-NVFP4 es una cuantizacion en NVFP4 (pesos de 4 bits en formato flotante de NVIDIA, esquema W4A16) del modelo multimodal Qwen3.6-27B, publicada por Xylolabs como proyecto de comunidad independiente y sin afiliacion con Alibaba ni con Tenstorrent. Su proposito es reducir el peso del modelo base de ~27.000 millones de parametros nominales a un repo de 21,9 GB que quepa en una GPU de 32 GB manteniendo una divergencia KL media de 0,0232 frente al modelo en BF16 y una coincidencia top-1 del 94,4% sobre WikiText-2, chat y texto reservado.

La pieza clave es el pipeline: pesos FP4 (NVFP4) con activaciones en FP8/FP16 gestionados mediante compressed-tensors y servidos con vLLM (0.35.0) sobre CUDA, lo que permite cargar el modelo en una sola NVIDIA H200 con `--max-model-len 32768`. El modelo es de tipo imagen-texto-a-texto, por lo que hereda de su base tanto generacion de texto como comprension de imagenes, y la cuantizacion incluye shards revisados el 23 de diciembre de 2026 (shards 1 a 4 de 5), lo que exige volver a descargar si se tiene una copia anterior.

Es relevante ahora porque las GPU consumer de 24-32 GB no pueden cargar el BF16 original, y esta cuantizacion compite directamente con el paquete NVFP4 de NVIDIA a un tamano practicamente identico (21,86 GB frente a 21,92 GB) con una KL ligeramente mejor. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador multimodal (heredada de Qwen/Qwen3.6-27B; arquitectura interna del base no disponible). Esquema de cuantizacion W4A16 con compressed-tensors |
| Parametros totales | 18.519.880.432 parametros en los metadatos del Hub (el nombre del repo indica 27B; la discrepancia puede deberse al empaquetado en FP4) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de vLLM (el modelo base puede soportar mas; no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits), W4A16, activaciones FP8/FP16; etiquetas 8-bit y quantized |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (ver LICENSE y NOTICE del repo) |
| Formato de pesos | safetensors, libreria compressed-tensors (5 shards; shards 1 a 4 reemplazados el 2026-12-23) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3.6-27B original: no se ha reentrenado ni hecho fine-tuning durante el proceso de cuantizacion, sino que se han convertido los pesos del modelo base a NVFP4 (formato FP4 con escala por bloque) y se han dejado las activaciones en 8/16 bits, siguiendo el convenio W4A16. La distribucion usa el formato compressed-tensors, compatible con vLLM, y la model card indica que las capas que vLLM fusiona comparten una misma escala, lo que garantiza consistencia tras la fusion de operaciones.

La informacion sobre la arquitectura interna (tipos de atencion, atencion lineal, decodificacion especulativa) y sobre el entrenamiento del modelo base Qwen3.6-27B no esta disponible en los datos proporcionados. Tampoco se detalla el proceso de calibracion de escalas: la model card solo adelanta que el metodo de cuantizacion junto con los datos de calibracion se documenta en el archivo BENCHMARKS.md del repo, sin que su contenido aparezca en la informacion disponible.

## Capacidades

- Generacion de texto multilingue (idiomas no listados en la model card).
- Comprension de imagenes y entrada multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto con texto.
- Razonamiento sobre texto e imagenes en conversaciones de varios turnos (pipeline `conversational`).
- Ventana efectiva de 32.768 tokens en la configuracion de vLLM recomendada por el autor.
- Compatibilidad con vLLM 0.35.0 sobre CUDA, lo que habilita uso servido con batching.
- Uso de etiquetas think: no se mencionan de forma explicita en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio multimodal en produccion con una sola GPU: con 21,9 GB de pesos y 2,1 GB de cache KV para 32K tokens, el modelo cabe en una NVIDIA H200 o en una GPU de 32 GB, permitiendo desplegar un asistente imagen-texto sin estaciones de trabajo de 80 GB.
- Atencion al cliente con imagenes: las conversaciones multi-turno con capturas, fotos de producto o documentos pueden gestionarse en una ventana de 32K tokens, donde el cliente envia una imagen y el modelo responde con analisis y texto seguido.
- Migracion de un despliegue BF16 existente: al ser una cuantizacion W4A16 del mismo Qwen3.6-27B, el codigo de aplicacion no necesita cambios y se obtiene un ahorro de memoria estimado de ~3-4 veces frente al BF16, con una perdida de calidad medida en 0,0232 de KL media.
- Evaluacion comparativa de cuantizaciones: el repo proporciona graficas de KL media y acuerdo top-1 frente a BF16 en WikiText-2, chat y texto reservado, lo que lo convierte en un banco de pruebas reproducible para comparar metodos de cuantizacion en FP4.
- Procesado de imagenes en pipelines de documentacion: extraer texto y describir imagenes de un flujo de ingesta, generando resumenes y metadatos con salida conversacional.
- Prototipado rapido en agentes de codigo: la model card incluye un prompt listo para que un agente de programacion arranque el modelo en vLLM, util en entornos donde el agente debe desplegar y verificar el modelo por si mismo.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 respecto a BF16). No se han publicado resultados de benchmarks tipicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo / cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---|---|---|---|---|---|
| Xylolabs NVFP4 (W4A16) | 21,86 GB | 0,0204 | 0,0240 | 0,0254 | 0,0232 | 94,4% |
| NVFP4 de NVIDIA (misma referencia) | 21,92 GB | no disponible | no disponible | no disponible | 0,0273 | no disponible |
| Qwen/Qwen3.6-27B BF16 (referencia) | no disponible | 0 | 0 | 0 | 0 | 100% (por definicion) |

Menor KL indica mayor cercania al BF16 en WikiText-2, chat y texto reservado; top-1 mide la frecuencia con que ambos modelos eligen el mismo token. Los datos de otros publicadores se describen en BENCHMARKS.md, que no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 21,9 GB de pesos + 2,1 GB de cache KV para 32K tokens; con buffers de vLLM, el autor recomienda planificar una GPU de 32 GB.
- GPU recomendadas: una NVIDIA H200 es suficiente segun el autor; cualquier GPU con soporte para NVFP4 (Blackwell) y >=32 GB es adecuada. El modelo se sirve con vLLM sobre CUDA.
- GPU consumer: no cabe en una RTX 4090 de 24 GB con el margen recomendado de 32 GB; el repo ofrece alternativas GGUF y MLX (8/6/4/3 bits) para equipos con menos memoria y para Apple Silicon.
- Opciones de despliegue: vLLM 0.35.0 (`vllm serve Xylolabs/Qwen3.6-27B-NVFP4 --dtype bfloat16 --max-model-len 32768`); llama.cpp y Ollama a traves de la variante GGUF publicada; MLX para Apple Silicon; Tenstorrent Tensix para aceleradores de esa plataforma.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-NVFP4 | 18.519.880.432 (metadatos) | 32.768 tokens configurados | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.6-27B (base BF16) | ~27B nominales (no disponible en detalle) | no disponible | Apache 2.0 (heredada) | Hugging Face |
| NVFP4 de NVIDIA sobre Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible (referenciado en la model card) |
| Xylolabs/Qwen3.6-27B-GGUF | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.6-27B-MLX-8/6/4/3bit | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce una divergencia medible: KL media de 0,0232 y top-1 del 94,4% frente al BF16, lo que implica algo mas del 5% de tokens en los que la prediccion cambia. Es esperable degradacion en tareas de precision como matematicas o generacion de codigo.
- La model card no documenta sesgos del modelo base, riesgos de alucinacion ni idiomas soportados; no hay informacion disponible sobre evaluaciones de seguridad.
- Los metadatos del Hub indican 18.519.880.432 parametros frente a los 27B del nombre del repo; conviene verificar la configuracion antes de dimensionar despliegues.
- El modelo requiere hardware compatible con NVFP4 (Blackwell) y vLLM 0.35.0; en GPUs anteriores hay que usar las variantes GGUF o MLX.
- Los shards 1 a 4 de 5 fueron reemplazados el 23 de diciembre de 2026: las copias descargadas antes de esa fecha pueden producir resultados inconsistentes.
- La licencia Apache 2.0 permite uso comercial, pero es un proyecto de comunidad independiente sin afiliacion con Tenstorrent y sin garantias de soporte.
- La ventana de contexto usada en el ejemplo es de 32K tokens; no esta confirmado si el modelo soporta contextos mayores en este formato cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
