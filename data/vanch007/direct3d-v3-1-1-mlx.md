# vanch007/Direct3D-V3-1.1-MLX

## Resumen
Direct3D-V3-1.1-MLX es una conversión a precisión BF16 de los cuatro checkpoints SparseDiT de Direct3D-V3-1.1 en el formato MLX, empaquetada por vanch007 para su uso en Apple Silicon mediante el runtime `direct3d-v3-mlx` (MLX + Metal + C++20 nativo, sin CUDA, sin PyTorch y sin `flash-attn`). El modelo resuelve la tarea de image-to-3D: dado una imagen, genera mallas 3D y texturas mediante difusión en el dominio nativo de vóxeles, sin representación latente intermedia.

El modelo base, `wushuang98/Direct3D-V3-1.1`, fue desarrollado por el grupo de Shuang Wu y colaboradores (DreamTechAI, con participación de investigadores de la Universidad de Oxford y otros centros) y publicado en ACM Transactions on Graphics en 2026. La conversión a BF16 reduce el tamaño total de los pesos de 24,54 GB a 12,27 GB y rebaja el pico de RAM por modelo en Apple Silicon de aproximadamente 6,80–7,14 GB a 3,04–3,15 GB, lo que hace viables las resoluciones de 1024³ y las texturas de 1024 en Macs de 16 a 24 GB.

Es relevante ahora porque permite ejecutar un modelo de difusión 3D de alta calidad en hardware de consumo Apple sin depender de CUDA ni de GPUs dedicadas. No obstante, en el momento de redactar esta ficha los cuatro archivos de pesos BF16 están pendientes de subida (aproximadamente 12,27 GB a 2,3 MB/s) y el repositorio solo publica metadatos, configuraciones y model card.

## Especificaciones tecnicas

 | Parametro | Valor |
|---|---|
| Arquitectura | SparseDiT (Diffusion Transformer en dominio de vóxeles nativo, sin latente) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no aplica a un modelo de difusion de imagen a 3D) |
| Tipos de cuantizacion | BF16 (conversion exacta a partir de los pesos FP32 originales) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Componentes incluidos | `shape_transformers_512` (3,042 GB), `shape_transformers_1024` (3,042 GB), `shape_transformers_1536` (3,042 GB), `texture_transformers_1024` (3,146 GB) |
| Tamano total de pesos | 12,27 GB (BF16) frente a 24,54 GB (FP32 original) |
| Tensores por modulo | 664 (paridad de claves y formas verificada en los cuatro modulos) |
| Pipeline | image-to-3d |
| Libreria | mlx |
| Modelo base | wushuang98/Direct3D-V3-1.1 |

## Arquitectura y entrenamiento
Direct3D-V3 emplea una arquitectura SparseDiT basada en Diffusion Transformer que opera directamente en el dominio nativo de vóxeles, sin representación latente intermedia, segun el titulo del articulo asociado ("Latent-Free Diffusion Transformers in the Native Voxel Domain"). El modelo se compone de cuatro modulos independientes: tres transformadores de forma (`shape_transformers_512`, `shape_transformers_1024` y `shape_transformers_1536`) que generan la geometria a distintas resoluciones de vóxel, y un transformador de textura (`texture_transformers_1024`) que produce las texturas.

La conversion realizada por vanch007 transforma todos los tensores de FP32 a BF16 manteniendo la correspondencia exacta de claves y formas en los 664 tensores de cada modulo. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se detallan en la informacion proporcionada. La inferencia se ejecuta en BF16 por defecto segun la model card, cuidado que motivo la conversion de los checkpoints originales.

No se especifican en la informacion disponible detalles sobre tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones concretas mas alla del paradigma de difusion sin latente en dominio de vóxeles.

## Capacidades
- Generacion de mallas 3D a partir de imagenes (image-to-3D) en resoluciones de vóxel de 512, 1024 y 1536.
- Generacion de texturas 3D a resolucion 1024 mediante un transformador dedicado.
- Ejecucion en Apple Silicon mediante MLX y Metal, sin CUDA, sin `flash-attn`, sin `nvdiffrast` y sin PyTorch.
- Integracion con el runtime nativo en C++20 `direct3d-v3-mlx`.
- Conversión exacta de pesos FP32 a BF16 con paridad de claves y formas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, ya que no es un modelo de lenguaje.

## Casos de uso
- Prototipado de activos 3D en Mac: desarrolladores e investigadores pueden generar mallas y texturas a partir de imagenes en un MacBook con 16 GB de RAM, aprovechando que cada modulo ocupa apenas 3,04–3,15 GB en BF16 para iterar rapidamente sobre ideas de diseno.
- Generacion de modelos 3D para videojuegos y realidad aumentada: el transformador de forma a 512 ofrece geometria ligera para assets de baja poligonizacion, mientras que los modulos de 1024 y 1536 producen mallas detalladas para primero planos.
- Flujo de fotogrametria asistida: dado un conjunto de fotografias de producto, la combinacion de `shape_transformers_1024` y `texture_transformers_1024` permite reconstruir y texturizar el objeto para catalogos de comercio electronico.
- Investigacion en generacion 3D sin latente: el modelo sirve como referencia reproducible para estudiar difusion en el dominio de vóxeles, con un runtime sin PyTorch que simplifica el despliegue en entornos de investigacion con Apple Silicon.
- Automatizacion de renderizado en produccion: al no depender de CUDA, el modelo puede integrarse en granjas de Macs para generar variaciones 3D de assets existentes de forma desatendida mediante scripts.
- Educacion y demostraciones: el formato safetensors y la licencia MIT facilitan la ensenanza de difusion 3D en cursos, con ejecucion local en el portatil del alumno.
- Evaluacion comparativa de precision: la conversion BF16 permite medir el impacto de la reduccion de precision frente a los pesos FP32 originales en tareas de reconstruchao 3D.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos publicados son de tamano y memoria: reduccion del 50 % en descarga (24,54 GB a 12,27 GB) y del pico de RAM por modelo en Apple Silicon (aproximadamente 6,80–7,14 GB a 3,04–3,15 GB). No se indican metricas de calidad como Chamfer Distance, F-score, IS o CLIP-similarity.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 3,04–3,15 GB de pico por modulo en BF16 en Apple Silicon; al cargar varios modulos simultaneamente debe sumarse la memoria correspondiente.
- GPU recomendadas: Apple Silicon (M-series) con 16 GB o mas de memoria unificada; no se soporta CUDA (el runtime es MLX + Metal).
- Cabe en GPU de consumo: si, en Macs con 16 GB de RAM unificada para los modulos de 1024³ y `tex_1024`; los modulos de 1536 requieren mas margen.
- Opciones de despliegue: `direct3d-v3-mlx` (runtime MLX + Metal + C++20 nativo); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion 3D).
- Dependencias externas: `facebook/dinov3-vith16plus-pretrain-lvd1689m` (con acceso restringido en Meta), `dinov2-large`, `BiRefNet` y `VecShape` deben descargarse por separado mediante `scripts/download_models.py`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

 | Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Direct3D-V3-1.1-MLX (este) | No disponible (4 modulos de 664 tensores) | No aplica | MIT | safetensors BF16 (MLX) | Pesos BF16 pendientes de subida |
| wushuang98/Direct3D-V3-1.1 (upstream) | No disponible | No aplica | MIT | safetensors FP32 | Disponible |
| Otros modelos image-to-3D de la misma categoria | No disponible en la informacion proporcionada | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos para comparar el modelo con alternativas concretas de la misma tarea, como Trellis, Hunyuan3D o TripoSR, porque no aparecen en la informacion proporcionada.

## Limitaciones y advertencias
- Los cuatro archivos de pesos BF16 (12,27 GB) estan pendientes de subida; hasta completarla, el repositorio solo contiene metadatos, configuraciones y la model card, y debe usarse el modelo base FP32.
- No se redistribuyen los pesos de DINOv3 (restringido por Meta), DINOv2-large, BiRefNet ni VecShape; el usuario debe descargarlos por separado.
- La licencia MIT de este repositorio preserva la atribucion de copyright del modelo original; conviene verificar que las dependencias externas (DINOv3 en particular) tienen licencias compatibles con el uso previsto.
- Las capacidades y sesgos del modelo base no estan documentadas en la informacion disponible; no hay datos sobre sesgos del modelo.
- Riesgo de alucinacion geometrica inherente a los modelos de difusion 3D: no hay metricas publicadas que lo cuantifiquen.
- El runtime solo funciona en Apple Silicon con MLX; no hay soporte CUDA ni x86.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/vanch007/Direct3D-V3-1.1-MLX
- Modelo base: https://huggingface.co/wushuang98/Direct3D-V3-1.1
- Runtime: https://github.com/vanch007/direct3d-v3-mlx
- Articulo asociado: Wu, Shuang et al. "Direct3D-V3: Latent-Free Diffusion Transformers in the Native Voxel Domain", ACM Transactions on Graphics, vol. 45, no. 6, art. 244, 2026, DOI 10.1145/3842524.
