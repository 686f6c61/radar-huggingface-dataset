# netprojects/Cosmos3-Edge-Omni-mlx-8bit

## Resumen

Cosmos3-Edge-Omni-MLX-8bit es un port a MLX del generador de vídeo Cosmos3-Edge de NVIDIA, cuantizado a 8 bits para su ejecución en Apple Silicon. Lo publica NetProjects (Internet Projects Ltd), sin afiliación con NVIDIA, y convierte un prompt de texto, opcionalmente acompañado de un primer fotograma, en un vídeo o en una imagen única. El modelo base es nvidia/Cosmos3-Edge (revisión 344d602), un transformer generativo de 28 capas con arquitectura Omni que combina un flujo de texto (los pesos del reasoner) y un flujo de generación con atención y MLP propios.

La relevancia de esta conversión es práctica: permite ejecutar un generador de vídeo de calidad en hardware de consumo de Apple, algo que con los pesos originales en fp32 requeriría mucha más memoria. El build ocupa 5,0 GB, cuantiza las capas lineales del transformer a 8 bits (afín, grupo 64) y mantiene el VAE en bf16. Según el autor, NVIDIA's ejemplo completo de image-to-video (832×480, 121 fotogramas, 24 fps, 20 pasos) tarda 113 s de extremo a extremo con un pico de 18,8 GB en un MacBook Pro M5 Max de 128 GB.

El modelo conserva la licencia OpenMDW-1.1 del original. No es un modelo de lenguaje: es un generador de vídeo e imagen, y su uso principal es la síntesis visual condicionada por texto e imagen inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Omni de 28 capas (flujo de texto + flujo de generación), atención 16 query / 8 key-value heads, M-RoPE 3D intercalado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (afín, grupo 64) en capas lineales; VAE en bf16; timestep embedder, proyecciones de entrada/salida de latentes y action heads en precisión completa |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX), librería mlx; pipeline diffusers |
| Tamano del repo | 5,0 GB |
| Modelo base | nvidia/Cosmos3-Edge (revisión 344d602) |
| Resolución y fotogramas | 832×480, 121 fotogramas, 24 fps (configuración de ejemplo); altura y anchura múltiplos de 16, fotogramas 4n+1 |
| Sampler | UniPC (predicción de flujo, orden 2) con schedule nativo de NVIDIA y classifier-free guidance |

## Arquitectura y entrenamiento

El transformer es el Cosmos3 Omni de NVIDIA: 28 capas con hidden 2048, 16 query heads y 8 key-value heads, y M-RoPE 3D intercalado. Cada capa contiene un flujo de texto (con los pesos del reasoner) y un flujo de generación con su propia atención y MLP; los tokens de vídeo atienden a todos los tokens de texto y entre sí. Las claves y valores de texto se calculan una vez por prompt y se reutilizan en cada paso de muestreo, lo que reduce el coste computacional. El VAE es el Wan 2.2 incluido en el repo de NVIDIA (16× espacial, 4× temporal, 48 canales latentes), en bf16, y decodifica un fotograma latente a la vez. El muestreo usa UniPC con predicción de flujo, orden 2, y classifier-free guidance. Para image-to-video, el primer fotograma se codifica con el VAE y se mantiene fijo como primer fotograma latente.

La conversión cuantiza las capas lineales del transformer a 8 bits con cuantización afín de grupo 64, mientras que el timestep embedder (fp32), las proyecciones de entrada y salida de latentes y las action heads permanecen en precisión completa. El autor reporta que, en modelos pequeños de pesos aleatorios, el port coincide con diffusers en torno a 1e-5 para text-to-video, image-to-video y text-to-image. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que no se pueden aportar cifras.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de una imagen inicial más texto (image-to-video), manteniendo fijo el primer fotograma.
- Generación de imagen única a partir de texto (text-to-image), solicitando un solo fotograma y guardando como PNG.
- Control de parámetros de muestreo: pasos, guidance, flow shift, semilla y fps.
- Soporte de prompts en JSON de NVIDIA (por ejemplo, example_i2v_prompt.json y negative_prompt.json) o en texto plano.
- Prompts negativos mediante --negative-file.
- Ejecución en Apple Silicon mediante MLX, con límites de memoria configurables (COSMOS_MEMORY_LIMIT_GB, COSMOS_CACHE_LIMIT_GB).
- No se documentan capacidades de tool calling, agentes, audio ni razonamiento multi-paso; el modelo es generativo visual.

## Casos de uso

- Prototipado de vídeo generativo en local: un desarrollador con un MacBook puede generar clips de 121 fotogramas a 832×480 sin GPU dedicada, usando el CLI incluido y el modelo de 5,0 GB.
- Animación de imágenes fijas: dado un primer fotograma (por ejemplo, una fotografía de producto o un concept art), el modelo genera una secuencia coherente con ese punto de partida, útil para previsualizaciones de animación o storyboards.
- Generación de material para previsualización audiovisual: creación de clips cortos a partir de descripciones textuales para maquetas de vídeo, presentaciones o pruebas de concepto antes de producir con herramientas comerciales.
- Iteración rápida de prompts: al ejecutarse en hardware de consumo y con tiempos de decenas de segundos por clip, permite comparar variantes de prompt, guidance y semilla sin coste de API.
- Generación de imágenes estáticas: usando --frames 1 se obtiene una imagen PNG a partir de texto, útil para ilustraciones rápidas o como paso previo a la generación de vídeo.
- Investigación y evaluación de ports MLX: el repo incluye scripts de paridad (gen_parity.py) y tests que comparan el port con diffusers, lo que sirve para estudiar el impacto de la cuantización 8-bit en la calidad de generación.
- Integración en pipelines de Python: la API Cosmos3EdgeGenerator permite invocar el modelo desde código y encadenarlo a otras herramientas de postproceso o almacenamiento.

## Benchmarks y rendimiento

El autor publica métricas de paridad frente al pipeline de NVIDIA en diffusers 0.42.1 (fp32), medidas en un MacBook Pro M5 Max (128 GB) el 7 de noviembre de 2026, con la imagen y los prompts de ejemplo de NVIDIA, 448×256, 17 fotogramas, 20 pasos, guidance 6 y flow shift 12.

| Build | Tamano | Similitud coseno latente (i2v / t2v) | PSNR de vídeo (i2v / t2v) |
|---|---|---|---|
| Omni-MLX-8bit | 5,0 GB | 0,9960 / 0,9959 | 29,8 / 26,0 dB |
| Omni-MLX-bf16 | 7,6 GB | 0,9975 / 0,9975 | 30,7 / 27,1 dB |
| fp32 (mismo código, referencia) | — | 0,9998 / 0,9995 | 41,9 / 35,2 dB |

La fila fp32 muestra que el port sigue el pipeline de NVIDIA; las filas bf16 y 8-bit añaden la deriva típica de baja precisión que se acumula a lo largo de 20 pasos de muestreo. Con el build de 8 bits, el ejemplo completo de image-to-video de NVIDIA (832×480, 121 fotogramas, 24 fps, 20 pasos) tarda 113 s de extremo a extremo con un pico de 18,8 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,8 GB de pico para el ejemplo completo de 832×480 y 121 fotogramas con el build de 8 bits; el repo ocupa 5,0 GB en disco.
- Hardware de referencia: MacBook Pro M5 Max con 128 GB de memoria unificada.
- Cabe en Apple Silicon con memoria unificada suficiente; el autor no especifica el mínimo, pero el pico medido de 18,8 GB sugiere que se necesita al menos esa cantidad disponible, más margen para el sistema.
- No está pensado para GPU NVIDIA/AMD: la librería es MLX, específica de Apple Silicon.
- Opciones de despliegue: CLI (python -m cosmos3_edge_mlx.gen.cli) y API de Python (Cosmos3EdgeGenerator). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Límites de memoria configurables: COSMOS_MEMORY_LIMIT_GB (por defecto 32) y COSMOS_CACHE_LIMIT_GB (por defecto 2); el CLI limpia la caché en cada paso.
- Latencia: 113 s por clip de 121 fotogramas a 832×480 en M5 Max con el build de 8 bits. No se dispone de datos de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cosmos3-Edge-Omni-MLX-8bit | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, MLX | 5,0 GB, 8 bits, Apple Silicon |
| Cosmos3-Edge-Omni-MLX-bf16 | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, MLX | 7,6 GB, bf16, mayor fidelidad (PSNR 30,7/27,1 dB) |
| nvidia/Cosmos3-Edge (original) | no disponible | no disponible | OpenMDW-1.1 | Hugging Face, diffusers | Pesos de referencia en fp32; requiere más memoria |

No se dispone de información sobre otros modelos generadores de vídeo comparables en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no responde preguntas, no hace razonamiento textual ni tool calling; su salida es vídeo o imagen.
- La cuantización a 8 bits introduce deriva de baja precisión acumulada en el muestreo: el PSNR de vídeo baja a 29,8/26,0 dB frente a 41,9/35,2 dB en fp32, con similitud coseno latente de 0,9960/0,9959.
- Solo funciona en Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- Requiere memoria unificada elevada para resoluciones y duraciones altas (18,8 GB de pico en el ejemplo de 832×480 y 121 fotogramas).
- La model card de NVIDIA pide a los usuarios que añadan sus propias salvaguardas de seguridad para su caso de uso; el port no incluye filtros de contenido.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: OpenMDW-1.1; es necesario revisar sus términos para uso comercial. El autor indica que la conversión mantiene la licencia del original y que el archivo NOTICE describe la conversión.
- No afiliado a NVIDIA; es una conversión de terceros, por lo que la calidad y el mantenimiento dependen de NetProjects.
- Idiomas soportados no disponibles; los prompts de ejemplo son en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Variante bf16: https://huggingface.co/netprojects/Cosmos3-Edge-Omni-MLX-bf16
- Reasoner (respuestas de texto sobre imagen y vídeo): https://huggingface.co/netprojects/Cosmos3-Edge-MLX-8bit
- Reasoner 6 bits: https://huggingface.co/netprojects/Cosmos3-Edge-MLX-6bit
- Repositorio del port: https://github.com/internet-projects/cosmos3-edge-mlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
