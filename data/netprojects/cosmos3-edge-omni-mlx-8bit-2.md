# netprojects/Cosmos3-Edge-Omni-MLX-8bit

## Resumen

Cosmos3-Edge-Omni-MLX-8bit es un port a MLX del generador de vídeo Cosmos3-Edge de NVIDIA, adaptado para ejecutarse en Apple Silicon. Lo publica NetProjects (Internet Projects Ltd), que no tiene relación con NVIDIA. El modelo convierte un prompt de texto, opcionalmente con un primer fotograma, en un vídeo o en una imagen fija, cubriendo así las tareas de text-to-video, image-to-video y text-to-image. Es relevante porque permite ejecutar localmente en un Mac un generador de vídeo de la familia Cosmos sin depender de CUDA ni de GPUs de NVIDIA.

La arquitectura subyacente es el transformer Cosmos3 Omni de 28 capas de NVIDIA, con un VAE de vídeo Wan 2.2 y un sampler UniPC. Esta conversión cuantiza las capas lineales del transformer a 8 bits (afín, grupo 64) y mantiene el VAE en bf16, lo que reduce el peso del repositorio a 5,0 GB frente a los 7,6 GB de la variante bf16. El resultado es un paquete autocontenido que se ejecuta con la librería MLX y el repositorio de código del autor.

El modelo está pensado para desarrolladores que quieran generar clips cortos o imágenes en hardware Apple, con un equilibrio razonable entre fidelidad y consumo de memoria. La model card reporta una similitud coseno de latentes de 0,9960 en image-to-video y 0,9959 en text-to-video frente al pipeline de referencia de NVIDIA, y un PSNR de vídeo de 29,8 dB y 26,0 dB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Cosmos3 Omni de 28 capas (hidden 2048, 16 cabezas query / 8 key-value, M-RoPE 3D intercalado) con VAE de vídeo Wan 2.2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits afín grupo 64 en las capas lineales del transformer; VAE en bf16; timestep embedder en fp32 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El transformer sigue el diseño Cosmos3 Omni de NVIDIA: 28 capas con dimensión oculta 2048, 16 cabezas de consulta y 8 de clave-valor, y M-RoPE 3D intercalado para codificar posición espacial y temporal. Cada capa contiene un flujo de texto (con los pesos del reasoner) y un flujo de generación con atención y MLP propios; los tokens de vídeo atienden a todos los tokens de texto y entre sí. Las claves y valores del texto se calculan una sola vez por prompt y se reutilizan en cada paso de muestreo, lo que reduce el coste computacional.

El VAE es el Wan 2.2 incluido en el repositorio de NVIDIA, con factor espacial 16×, temporal 4× y 48 canales latentes, en bf16 y decodificando un fotograma latente cada vez. El muestreo usa UniPC con predicción de flujo de orden 2, el schedule de flujo nativo de NVIDIA y classifier-free guidance. En image-to-video, el primer fotograma se codifica con el VAE y se mantiene fijo como primer fotograma latente. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de alineación (RLHF/DPO); esos datos corresponden al modelo base de NVIDIA y no se detallan en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución configurable en múltiplos de 16 y número de fotogramas de la forma 4n+1.
- Generación de vídeo a partir de una imagen inicial (image-to-video), manteniendo el primer fotograma fijo.
- Generación de imagen fija a partir de texto (text-to-image) solicitando un solo fotograma.
- Control de parámetros de muestreo: pasos, guidance, shift, semilla y fps.
- Aceptación de prompts en JSON (formato de NVIDIA) o en texto plano, incluyendo prompts negativos.
- Ejecución en Apple Silicon mediante MLX, sin necesidad de GPU NVIDIA.
- Control de memoria mediante variables de entorno (`COSMOS_CACHE_LIMIT_GB`, `COSMOS_MEMORY_LIMIT_GB`).
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito en esta variante generativa.

## Casos de uso

- Prototipado de vídeo generativo en local: un desarrollador con un MacBook puede generar clips de 832×480 y 121 fotogramas en unos 113 s usando el build de 8 bits, sin infraestructura en la nube.
- Previsualización de storyboards: a partir de un primer fotograma dibujado o capturado, el modelo produce una animación breve que sirve para validar una secuencia antes de producirla con herramientas de mayor calidad.
- Generación de material para redes sociales: clips cortos a 24 fps con prompts descriptivos, ajustando semilla y guidance para obtener variaciones.
- Creación de imágenes de portada o thumbnails: usando el modo text-to-image con un solo fotograma se obtienen imágenes fijas sin cambiar de pipeline.
- Investigación y evaluación de modelos generativos: el repositorio incluye scripts de paridad (`scripts/gen_parity.py`) que permiten comparar la salida MLX con la de diffusers en fp32, útil para estudiar el efecto de la cuantización.
- Integración en aplicaciones macOS nativas: al usar MLX y safetensors, el modelo se puede empaquetar en apps de escritorio para Apple Silicon con control explícito del uso de memoria.
- Docencia y demos: el bajo peso (5,0 GB) y la instalación vía `uv` facilitan montar talleres prácticos de generación de vídeo sin GPUs dedicadas.

## Benchmarks y rendimiento

| Build | Tamano | Coseno de latentes vs pipeline NVIDIA (i2v / t2v) | PSNR de vídeo (i2v / t2v) |
|---|---|---|---|
| Omni-MLX-8bit | 5,0 GB | 0,9960 / 0,9959 | 29,8 / 26,0 dB |
| Omni-MLX-bf16 | 7,6 GB | 0,9975 / 0,9975 | 30,7 / 27,1 dB |
| fp32 (referencia, mismo código) | — | 0,9998 / 0,9995 | 41,9 / 35,2 dB |

Mediciones realizadas en un MacBook Pro M5 Max (128 GB) el 7 de noviembre de 2026, contra el `Cosmos3OmniPipeline` de NVIDIA en diffusers 0.42.1 (fp32), partiendo del mismo ruido inicial, con la imagen y los prompts de ejemplo de NVIDIA, 448×256, 17 fotogramas, 20 pasos, guidance 6 y flow shift 12. En modelos pequeños con pesos aleatorios, el port coincide con diffusers en torno a 1e-5 para text-to-video, image-to-video y text-to-image.

Con el build de 8 bits, el ejemplo completo de image-to-video de NVIDIA (832×480, 121 fotogramas, 24 fps, 20 pasos) tarda 113 s de extremo a extremo, con un pico de 18,8 GB de memoria.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo generativo de vídeo e imagen.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el ejemplo completo de image-to-video (832×480, 121 fotogramas) alcanza un pico de 18,8 GB en el build de 8 bits; el límite por defecto de `COSMOS_MEMORY_LIMIT_GB` es 32 GB.
- Hardware objetivo: Apple Silicon con MLX. Las mediciones se hicieron en un MacBook Pro M5 Max con 128 GB de memoria unificada.
- No cabe en GPUs consumer de NVIDIA ni en CUDA: el paquete está construido para MLX y Apple Silicon.
- Cabe en equipos Apple con memoria unificada suficiente; el pico medido de 18,8 GB sugiere que configuraciones de 24 GB o más podrían ejecutar el ejemplo completo, aunque no se documentan pruebas en configuraciones menores.
- Despliegue: repositorio `internet-projects/cosmos3-edge-mlx`, instalación con `uv` y Python 3.12, ejecución mediante `python -m cosmos3_edge_mlx.gen.cli` o la API `Cosmos3EdgeGenerator` desde Python.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 113 s para 121 fotogramas a 832×480 y 24 fps en un M5 Max con el build de 8 bits; no se proporcionan cifras de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-Omni-MLX-8bit | no disponible | no disponible | PSNR 29,8 dB (i2v), 26,0 dB (t2v) vs referencia fp32 | OpenMDW-1.1 | Hugging Face, MLX |
| Cosmos3-Edge-Omni-MLX-bf16 | no disponible | no disponible | PSNR 30,7 dB (i2v), 27,1 dB (t2v) | OpenMDW-1.1 | Hugging Face, MLX |
| nvidia/Cosmos3-Edge (original) | no disponible | no disponible | Referencia fp32: PSNR 41,9 dB (i2v), 35,2 dB (t2v) | OpenMDW-1.1 | Hugging Face, diffusers/CUDA |
| netprojects/Cosmos3-Edge-MLX-8bit (reasoner) | no disponible | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, MLX |

Las alternativas más directas son las otras variantes del mismo port (bf16 y 6 bits) y el modelo original de NVIDIA. No se dispone de datos para comparar con generadores de vídeo de otros fabricantes.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce deriva de baja precisión que se acumula a lo largo de los pasos de muestreo: el PSNR baja de 41,9 dB (fp32) a 29,8 dB en image-to-video.
- El modelo base pide a los usuarios que añadan sus propias salvaguardas de seguridad para su caso de uso; esta conversión no incorpora filtros adicionales.
- No se documentan sesgos específicos, pero al ser un modelo generativo de vídeo e imagen puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinación visual: los vídeos generados pueden contener artefactos, incoherencias temporales o elementos no solicitados.
- El número de fotogramas debe ser de la forma 4n+1 y las dimensiones múltiplos de 16; no se aceptan configuraciones arbitrarias.
- Solo se ejecuta en Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales más allá del texto de la licencia.
- El autor (NetProjects) no está afiliado a NVIDIA; la responsabilidad sobre el port recae en el publicador.
- No se dispone de información sobre idiomas soportados ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Variante bf16: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Variante reasoner 8 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Variante reasoner 6 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Repositorio de código: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Publicador: https://netprojects.com
