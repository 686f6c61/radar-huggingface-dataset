# Ouinche/qwen-image-edit-mflux-q4-full

## Resumen

Qwen-Image Edit — MLX 4-bit Full es una distribución cuantizada a 4 bits del modelo de edición de imágenes Qwen/Qwen-Image-Edit, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y empaquetado para Apple Silicon por el usuario Ouinche (proyecto DiffusionBear). El modelo resuelve la edición de imágenes guiada por instrucciones en lenguaje natural: recibe una o varias imágenes de referencia y un prompt textual, y genera una versión editada de la imagen. Su relevancia actual radica en que permite ejecutar un modelo de difusión de edición de imágenes de gran tamaño en equipos Apple Silicon con 16 GB de memoria unificada, algo inviable con la distribución original en BF16.

La innovación principal del repositorio es la cuantización nativa a 4 bits tanto del transformer como del codificador de texto, lo que reduce el paquete de ~27,5 GB a ~17,1 GB y evita los fallos de memoria (out-of-memory) de la GPU Metal durante la codificación de prompts con múltiples imágenes. La arquitectura subyacente es un modelo de difusión con transformer (DiT) y codificador de texto basado en Qwen-VL, con soporte de hasta 3 imágenes de referencia para edición multi-referencia.

El modelo se distribuye en formato MLX (safetensors) y se integra con la librería mflux y con la aplicación DiffusionBear. La licencia declarada en el repositorio es Apache 2.0, aunque la model card incluye una nota de atribución que menciona la Qwen Research License Agreement para los pesos derivados, lo que genera una ambigüedad que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con transformer (DiT) + codificador de texto Qwen-VL + VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantización afín) en transformer y text encoder; VAE nativo en MLX |
| Idiomas soportados | en |
| Licencia | apache-2.0 (con nota de atribución que menciona Qwen Research License Agreement) |
| Formato de pesos | safetensors en formato MLX (transformer en 7 shards, text encoder en 8 shards) |

## Arquitectura y entrenamiento

El modelo es una adaptación del Qwen-Image-Edit original, un modelo de difusión con arquitectura transformer (DiT) para edición de imágenes por instrucciones. Incluye tres componentes principales empaquetados en MLX: un transformer cuantizado a 4 bits de ~12,4 GB distribuido en 7 shards, un codificador de texto Qwen-VL también cuantizado a 4 bits de ~4,25 GB en 8 shards, y un VAE nativo MLX de ~242 MB. El tokenizador incluye el tokenizador Qwen-VL completo y las plantillas de chat.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La innovación técnica destacable de esta distribución es la cuantización afín a 4 bits del codificador de texto (que en la distribución estándar se entrega en BF16 con ~14,4 GB), lo que ahorra más de 10 GB de RAM y permite ejecutar el modelo en Macs de 16 GB. El autor menciona la posibilidad de configurar `tiling_config` y expulsar el codificador de texto mediante callbacks para mantener el pico de memoria por debajo de 12 GB en equipos de 16 GB.

## Capacidades

- Edición de imágenes guiada por instrucciones en lenguaje natural (image-to-image).
- Edición multi-referencia con hasta 3 imágenes de referencia en un mismo prompt.
- Codificación de prompts con el tokenizador Qwen-VL y plantillas de chat.
- Generación de imágenes a partir de texto (el pipeline base es text-to-image, aunque el uso principal del repositorio es la edición).
- Control de la generación mediante parámetros de inferencia: número de pasos, guidance scale, scheduler, dimensiones y semilla.
- Soporte de integración con mflux mediante la clase `QwenImageEdit`.
- Soporte nativo en la aplicación DiffusionBear para Apple Silicon.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Edición de fotografías de producto: sustituir fondos, cambiar colores de materiales o reemplazar elementos (por ejemplo, gafas por gafas de aviador) manteniendo la iluminación y el estilo de la imagen original, gracias a la edición guiada por instrucciones y al codificador de texto Qwen-VL.
- Prototipado de diseño gráfico en local: iterar variaciones de una imagen de referencia con prompts cortos en un Mac de 16 GB, sin depender de servicios en la nube, usando el checkpoint cuantizado a 4 bits.
- Composición multi-referencia: combinar hasta 3 imágenes de referencia (por ejemplo, un personaje, un fondo y un objeto) en una sola edición, útil para maquetas de escenas o storyboards.
- Previsualización de ediciones en flujos de trabajo de DiffusionBear: el modelo está soportado de forma nativa en la aplicación, lo que permite usarlo como paso de edición dentro de un estudio de difusión local en Apple Silicon.
- Automatización de retoques por lotes: integrar el pipeline de mflux en scripts Python que apliquen una misma instrucción de edición a un conjunto de imágenes con semilla fija y parámetros reproducibles (20 pasos, guidance 4.0, scheduler linear).
- Docencia e investigación en modelos de difusión: reproducir el experimento documentado del oso con gafas de aviador (semilla 42, 768×768) como caso de referencia para comparar resultados entre cuantizaciones y versiones del modelo.
- Desarrollo de demos locales sin GPU dedicada: ejecutar edición de imágenes en un Mac con 16 GB de memoria unificada, un escenario que la distribución BF16 original no permite por los fallos de memoria en Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente una demostración reproducible cualitativa ("Bear in a Red Suit") con los parámetros de generación, sin métricas cuantitativas como FID, CLIP score o comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete completo ocupa ~17,1 GB en disco; el autor indica que el modelo funciona en Apple Silicon con 16 GB de memoria unificada, y que con `tiling_config` y la expulsión del text encoder se puede mantener el pico por debajo de 12 GB.
- Componentes en memoria: transformer 4-bit ~12,4 GB, text encoder 4-bit ~4,25 GB, VAE ~242 MB.
- GPU recomendadas: Apple Silicon (M-series) con Metal; el modelo está empaquetado en MLX y no está pensado para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? Sí, en Macs con 16 GB o más de memoria unificada; no se documenta soporte para GPUs de consumo NVIDIA o AMD.
- Opciones de despliegue: mflux (librería Python), DiffusionBear (aplicación de escritorio para Apple Silicon); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusión.
- Latencia y throughput: no disponibles. La demostración usa 20 pasos de inferencia con scheduler linear y guidance scale 4.0 a 768×768, pero no se publican tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouinche/qwen-image-edit-mflux-q4-full | no disponible | no disponible | MLX safetensors 4-bit | apache-2.0 (con nota sobre Qwen Research License) | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-Edit (original) | no disponible | no disponible | BF16 (formato original) | Qwen Research License Agreement según la model card | Hugging Face |
| Qwen-Image 2.1 mflux q4 (usado como generador de referencia) | no disponible | no disponible | MLX 4-bit | no disponible | Hugging Face (mlx-community) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Idiomas: el modelo declara únicamente inglés (`en`); los prompts en otros idiomas pueden degradar la calidad de la edición.
- Licencia ambigua: el repositorio declara Apache 2.0, pero la model card incluye una nota que menciona la Qwen Research License Agreement para los pesos derivados de Qwen. Conviene verificar las condiciones reales antes de un uso comercial.
- El repositorio no está afiliado ni respaldado por Alibaba Cloud, según indica el propio autor.
- Riesgo de alucinación visual: como modelo de difusión, puede introducir o eliminar elementos no solicitados y no garantiza fidelidad estructural a la imagen de referencia.
- Cuantización agresiva: la cuantización a 4 bits del transformer y del codificador de texto puede producir pérdida de calidad frente al modelo original en BF16; no se publican métricas que cuantifiquen esa degradación.
- Plataforma limitada: el formato MLX restringe el uso a Apple Silicon; no es portable a CUDA sin reconversión.
- Memoria: en equipos de 16 GB es necesario aplicar tiling y expulsar el text encoder para evitar fallos de memoria; sin estas técnicas el modelo puede agotar la memoria de la GPU Metal.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria.
- No se documentan sesgos específicos del modelo ni evaluaciones de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ouinche/qwen-image-edit-mflux-q4-full
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mflux: https://github.com/filipstrand/mflux
- Aplicación DiffusionBear: https://github.com/OuincheWinch/DiffusionBear
- Licencia Apache 2.0 del repositorio: https://huggingface.co/Ouinche/qwen-image-edit-mflux-q4-full/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Ouinche/qwen-image-edit-mflux-q4-full/blob/main/NOTICE
