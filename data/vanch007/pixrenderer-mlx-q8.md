# vanch007/PixRenderer-MLX-Q8

## Resumen
PixRenderer-MLX-Q8 es una conversión cuantizada a 8 bits del modelo de generación de vídeo PixRenderer (Enderfga/PixRenderer), publicada por el usuario vanch007 en formato nativo MLX para Apple Silicon. El pipeline es de vídeo-a-vídeo con capacidad de streaming: tomando un vídeo de estructura y un primer fotograma, genera el vídeo resultante guiado por una descripción textual, todo ello sin PyTorch, CUDA, FlashAttention, Triton ni VAE 3D en tiempo de inferencia.

El modelo deriva de la arquitectura de difusión de Wan2.2-TI2V-5B (Apache-2.0) y aplica una cuantización selectiva: solo las capas Linear de los 30 bloques transformer del DiT (el 97.5% de los parámetros) se cuantizan a 8 bits con group_size=64, mientras que embeddings, normas, codificadores de estructura y apariencia y la cabeza de lectura permanecen en bfloat16.

Es relevante porque demuestra que un modelo de generación de vídeo de calidad puede ejecutarse en Macs de 24-32 GB de RAM unificada con calidad casi sin pérdida (35.76 dB de PSNR frente a BF16), abriendo la generación de vídeo local en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) basada en Wan2.2-TI2V-5B, con codificadores de estructura y apariencia |
| Parametros totales | no disponible (huella de pesos DiT: 5.25 GiB en Q8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | 8-bit con group_size=64 en bloques transformer; resto en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors, layout nativo NTHWC/NHWC) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de difusión de Wan2.2-TI2V-5B adaptada para generación de vídeo condicionada por estructura y apariencia. El núcleo es un DiT con 30 bloques transformer; el pipeline incluye patch_embedding, structure_encoder, appearance_encoder, IntervalHead.basis_proj y un readout, además de un codificador de texto UMT5-XXL compartido con Wan2.2-TI2V-5B para las condiciones textuales.

La conversión a MLX no entrena el modelo: transpone las convoluciones 3D a layout nativo de MLX y cuantiza selectivamente las capas Linear del DiT. No hay información sobre datos de entrenamiento, número de tokens, RLHF/DPO ni innovaciones de entrenamiento adicionales más allá de lo descrito en el paper arXiv:2612.41443.

## Capacidades
- Generación de vídeo a partir de vídeo de estructura y primer fotograma (vídeo-a-vídeo con control estructural).
- Condicionamiento por prompt textual mediante codificador UMT5-XXL.
- Inferencia en streaming: renderizado por bloques/intervalos, con modos "default" (4+4, r=9) y "fast" (4+3, r=4).
- Ejecución nativa en Apple Silicon (MLX) sin CUDA ni PyTorch.
- Resolución de trabajo medida: 1280×704 a 24 fps.
- Carga instantánea gracias al layout preconvertido a NTHWC/NHWC.
- No se ha documentado capacidad de tool calling, agentes ni multilingüe.

## Casos de uso
- Recreación de escenas en local en Mac: usar un vídeo de referencia como estructura y un primer fotograma para generar una versión estilizada o reinterpretada, ideal para prototipos creativos sin GPU NVIDIA.
- Vídeo-a-vídeo con control de movimiento: sustituir apariencia manteniendo la estructura original, por ejemplo para cambios de personaje o entorno en edición.
- Generación de clips cortos para previsualización de escenas: renderizados de 12 fotogramas en 34-45 segundos permiten iterar guiones visuales en equipos de diseño.
- Prototipado de anuncios y contenido para redes: a 1280×704 y 24 fps se pueden generar clips de producto con prompt y estructura controlada.
- Investigación en generación de vídeo en hardware de consumo: reproducir el pipeline MLX para estudiar cuantización selectiva y calidad frente a BF16.
- Integración en pipelines de creación de contenido asistida: combinando el codificador de texto compartido con el render DiT para generar variantes rápidas de una escena.
- Evaluación de cuantización: comparar modos default y fast para medir el compromiso latencia/calidad antes de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Datos medidos por el autor en M3 Max 128 GB (1280×704 @ 24 fps):

| Metrica | Valor |
|---|---|
| PSNR frente a BF16 | 35.76 dB (cos 0.99949) |
| Huella de pesos DiT | 5.25 GiB |
| Pico de memoria MLX (default 4+4, r=9) | 18.61 GiB |
| Pico de memoria MLX (fast 4+3, r=4) | 16.79 GiB |
| Throughput default | 0.267 FPS (44.95 s / 12 fotogramas) |
| Throughput fast | 0.352 FPS (34.06 s / 12 fotogramas) |
| Latencia del codificador de texto | 0.51-0.67 s (se descarga antes del render) |

## Requisitos de hardware
- Memoria unificada recomendada: 24 GB para modo fast con aplicaciones cerradas; 32-36 GB o más para modo default casi sin pérdida.
- Pico de memoria MLX medido: 16.79 GiB (fast) a 18.61 GiB (default), más ~5.25 GiB de pesos DiT.
- Hardware de referencia: Apple M3 Max 128 GB. No hay datos para M1/M2 ni para otros tamaños de memoria.
- No compatible con CUDA/NVIDIA: los pesos están en formato MLX y el pipeline no usa PyTorch ni Triton.
- Despliegue: repositorio mlx-pixrenderer (pip install -e .) y ejecución por CLI; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 34-45 s por cada 12 fotogramas a 1280×704 en M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PixRenderer-MLX-Q8 | no disponible (5.25 GiB DiT Q8) | 1280×704 @ 24 fps | Apache-2.0 | MLX safetensors | Cuantización MLX selectiva, solo Apple Silicon |
| Enderfga/PixRenderer (BF16) | no disponible | vídeo-a-vídeo con streaming | Apache-2.0 | safetensors | Modelo base sin cuantizar |
| Wan2.2-TI2V-5B | 5B | no disponible | Apache-2.0 | safetensors | Backbone original, probablemente requiere CUDA |

No hay comparativas de benchmarks publicadas frente a estos modelos en la información disponible.

## Limitaciones y advertencias
- Restringido a Apple Silicon: los pesos MLX no son directamente utilizables en NVIDIA/CUDA.
- 24 GB de RAM es el mínimo práctico para modo fast; el modo default requiere 32-36 GB.
- Throughput bajo (0.267-0.352 FPS): no apto para generación de vídeo en tiempo real ni volúmenes altos.
- La cuantización introduce una pérdida pequeña pero medible (35.76 dB PSNR frente a BF16).
- Dependencia de un codificador de texto externo (vanch007/WearAct-480p-MLX) para el condicionamiento textual.
- Repositorio recién creado (0 descargas, 0 likes): madurez y soporte comunitario no verificados.
- Riesgo de alucinación visual no evaluado en la información disponible; no se documentan sesgos conocidos.
- Licencia Apache-2.0 permite uso comercial; respetar las condiciones de atribución del backbone Wan2.2-TI2V-5B y del paper arXiv:2612.41443.

## Enlaces
- Hugging Face: https://huggingface.co/vanch007/PixRenderer-MLX-Q8
- Modelo base: https://huggingface.co/Enderfga/PixRenderer
- Repositorio MLX: https://github.com/vanch007/mlx-pixrenderer
- Repositorio upstream: https://github.com/Enderfga/PixRenderer
- Codificador de texto: https://huggingface.co/vanch007/WearAct-480p-MLX
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Paper: arXiv:2612.41443
