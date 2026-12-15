# Younicorn/clip-ViT-B-32-text-ONNX

## Resumen

`Younicorn/clip-ViT-B-32-text-ONNX` es una distribucion en formato ONNX del codificador de texto del modelo CLIP ViT-B/32, tomado como base de `Qdrant/clip-ViT-B-32-text`. El repositorio empaqueta en un unico lugar hasta siete precisiones numericas distintas (fp32, fp16, fp8, int16, mxfp4, q4f16 y yd-q4sf16), cada una con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas sin conversion previa.

El modelo resuelve una necesidad muy concreta en pipelines de busqueda multimodal y recuperacion semantica: disponer del encoder de texto de CLIP en un formato portable y cuantizado, con tamanos que van de 40 MB a 254 MB y fidelidad coseno frente a fp32 entre 0,971 y 1,000. La relevancia practica esta en el despliegue en entornos sin PyTorch, en navegador (WebGPU/WASM) o en aceleradores NPU, donde CLIP en formato nativo no es viable.

El repositorio tiene un uso muy bajo (31 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que se trata de un artefacto reciente y poco validado por la comunidad. No incluye el codificador de vision, solo el componente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32, componente de texto (transformer codificador de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (CLIP ViT-B/32 usa tipicamente 77 tokens) |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (4-bit float en bloques de 32), q4f16 (pesos 4-bit, computo fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 1,4 GB |
| Modelo base | `Qdrant/clip-ViT-B-32-text` |
| Libreria | onnx |

## Arquitectura y entrenamiento

El componente es el codificador de texto de CLIP ViT-B/32, un transformer que proyecta texto en el mismo espacio latente que el codificador de vision de CLIP, permitiendo comparar similitud coseno entre texto e imagen. No se dispone de informacion sobre el entrenamiento original en la informacion proporcionada; se hereda del modelo base `Qdrant/clip-ViT-B-32-text`.

La innovacion de este repositorio no esta en el modelo sino en el empaquetado: exporta el grafo a ONNX en multiples precisiones y publica tambien el grafo fp32 de referencia a partir del cual se construyen las demas. Segun la model card, las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales (1 = identico).

## Capacidades

- Generacion de embeddings de texto en el espacio latente de CLIP, utilizables para busqueda texto-imagen y texto-texto.
- Compatibilidad con cualquier runtime de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN.
- Ejecucion en GPU (CUDA, TensorRT), CPU y NPU segun la precision elegida.
- Cuantizacion agresiva con perdida de fidelidad controlada (hasta 0,971 de similitud coseno en mxfp4).
- No incluye el codificador de vision; solo el componente de texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Busqueda semantica texto-imagen en produccion: usar el embedding de texto junto a un indice vectorial (por ejemplo Qdrant) para recuperar imagenes por consulta en lenguaje natural, aprovechando la fidelidad de fp16 o fp32.
- Despliegue en navegador: la precision fp16 o q4f16 corre en WebGPU/WASM via transformers.js, permitiendo busqueda multimodal en cliente sin backend.
- Inferencia en CPU sin PyTorch: la precision int16 o mxfp4 esta pensada para CPU/NPU, reduciendo dependencias en entornos embebidos.
- Aceleracion con TensorRT: la precision fp8 (W8A8) ofrece 153,1 runs/s frente a 149,2 de fp16 en la RTX 4070 Ti medida, con fidelidad 0,998.
- Sistemas de recuperacion aumentada (RAG) multimodal: indexar imagenes y consultar con texto usando el mismo espacio CLIP.
- Clasificacion zero-shot de imagenes por etiquetas textuales: generar embeddings de las etiquetas con este encoder y compararlos con los de vision.
- Filtrado y moderacion de contenido por similitud semantica en pipelines ligeros.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, segun la model card:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 127 MB | GPU, CPU, WebGPU, WASM | 1,000 | 149,2 runs/s (GPU) | 323 MB |
| fp32 | 254 MB | GPU, CPU, WebGPU, WASM | referencia | 142,7 runs/s (GPU) | 439 MB |
| fp8 | 64 MB | TensorRT, CUDA | 0,998 | 153,1 runs/s | 289 MB |
| int16 | 141 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| mxfp4 | 72 MB | TensorRT, CPU | 0,971 | no disponible | no disponible |
| q4f16 | 73 MB | GPU, CPU, WebGPU, WASM | 0,987 | 142,3 runs/s (GPU) | 273 MB |
| yd-q4sf16 | 40 MB | GPU, CPU, WASM | 0,990 | 140,4 runs/s (GPU) | 243 MB |

Notas de la model card: una ejecucion es una llamada de cada componente sobre entradas grabadas; la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16; la memoria es la del proceso en carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: entre 243 MB (yd-q4sf16) y 439 MB (fp32) de memoria de proceso en carga ligera; el grafo fp32 completo ocupa 254 MB en disco.
- GPU recomendadas: cualquier GPU con CUDA para fp16/fp32/fp8; TensorRT para fp8 y mxfp4. Los datos se midieron en una RTX 4070 Ti (12 GB), muy por encima de lo necesario.
- Cabe en GPU de consumo: si, con margen amplio; incluso en iGPU o CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, WASM, WebNN.
- Latencia y throughput: 140-153 runs/s en GPU segun precision (RTX 4070 Ti); no se publican datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/clip-ViT-B-32-text-ONNX | no disponible | no disponible | ONNX multi-precision | MIT | Hugging Face, 31 descargas |
| Qdrant/clip-ViT-B-32-text (base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| CLIP ViT-B/32 original (OpenAI) | ~150M (par completo) | 77 tokens | PyTorch | MIT | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo contiene el codificador de texto; para busqueda texto-imagen hace falta ademas un codificador de vision compatible con el mismo espacio CLIP.
- La longitud de contexto no esta documentada; CLIP ViT-B/32 suele limitarse a 77 tokens, lo que restringe consultas largas.
- Riesgo de alucinacion no aplica en sentido generativo, pero los embeddings pueden degradarse en dominios fuera de la distribucion de entrenamiento de CLIP.
- La precision mxfp4 pierde fidelidad (0,971) y puede afectar a tareas sensibles a la similitud fina.
- Repositorio con uso muy bajo (31 descargas, 0 likes) y reciente; no hay validacion de la comunidad.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones del modelo original de CLIP para uso comercial.
- No se documentan sesgos conocidos ni idiomas soportados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/clip-ViT-B-32-text-ONNX
- Modelo base: https://huggingface.co/Qdrant/clip-ViT-B-32-text
