# SceneWorks/qwen-image-2-1-turbo-candle

## Resumen

qwen-image-2-1-turbo-candle es una conversión al ecosistema Candle (framework de tensores en Rust desarrollado por Hugging Face) del modelo de generación de imágenes Qwen-Image-2.1-Turbo, originalmente publicado por el equipo Qwen de Alibaba. La conversión la mantiene SceneWorks, que distribuye los pesos en formato GGML/GGUF por bloques para su uso nativo en Candle sobre Windows y Linux, reservando las variantes MLX para macOS. El repositorio ocupa 31,7 GB y se publicó el 28 de noviembre de 2026.

El modelo resuelve el problema de ejecutar un modelo de difusión de gran tamaño (transformer más text encoder más VAE) fuera del stack habitual de PyTorch/diffusers, ofreciendo pesos cuantizados que Candle puede cargar directamente. Se distribuyen dos niveles de cuantización: q4 (Q4_1, convertido sin pérdida desde el tier q4 de MLX) y q8 (Q8_0, cuantizado desde los pesos bf16 originales). El VAE se mantiene denso.

Es relevante para desarrolladores que quieran integrar generación de imágenes en aplicaciones Rust con dependencias mínimas, o desplegar el modelo en entornos Windows/Linux sin cadena de herramientas Python. La licencia es la Qwen Research License Agreement, lo que restringe el uso comercial sin autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer + text encoder + VAE); variante Candle con pesos GGML por bloques |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | q4 (Q4_1, conversion sin perdida desde MLX q4) y q8 (Q8_0 desde bf16); VAE denso |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement) |
| Formato de pesos | safetensors, GGUF por bloques (gguf-blocks), un tensor U8 `{base}.weight` de forma [out, in/32, block_bytes] por capa lineal cuantizada |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1-Turbo es un generador de imágenes de tipo difusión que combina un transformer (probablemente de tipo DiT, aunque la model card no lo especifica), un text encoder y un VAE. La conversión de SceneWorks no reentrena el modelo: transforma los pesos bf16 del transformer y del text_encoder del checkpoint Qwen/Qwen-Image-2.1-Turbo (commit fc13ba1) a formatos cuantizados compatibles con Candle. El tier q8 se obtiene por cuantización Q8_0 de los pesos bf16; el tier q4 se convierte sin pérdida desde el tier q4 ya existente en la versión MLX del mismo autor.

La innovación técnica de esta ficha no está en el entrenamiento sino en el empaquetado: cada capa lineal cuantizada se almacena como un único tensor U8 con forma [out, in/32, block_bytes], y el archivo config.json declara `quantization: {bits, storage: ggml}`. La herramienta de construcción es candle_gen::ggml_tier del repositorio SceneWorks/inference. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural, heredada del modelo base Qwen-Image-2.1-Turbo.
- Ejecución nativa en Candle (Rust) sobre Windows y Linux, sin dependencia de PyTorch.
- Carga de pesos cuantizados q4 y q8 con un solo tensor por capa lineal, lo que simplifica el cargador.
- VAE denso para decodificación de latentes a píxeles.
- No se documentan capacidades de tool calling, agentes, visión inversa, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Integración en aplicaciones Rust de escritorio: al distribuirse como crate de Candle, el modelo puede enlazarse estáticamente en una app nativa de Windows o Linux para generar imágenes sin instalar Python ni CUDA toolkit completo, usando el tier q4 para reducir el peso del binario.
- Servicio de generación de imágenes autoalojado: desplegar el tier q8 en un servidor Linux con Candle para atender peticiones de renderizado de ilustraciones o mockups, manteniendo la calidad cercana a bf16.
- Prototipado en máquinas sin GPU dedicada: el tier q4 reduce el espacio de pesos y permite probar el pipeline en CPU o en GPU de gama media, útil para validar prompts antes de escalar a producción.
- Pipeline de generación de assets para videojuegos: generar variaciones de texturas o concept art por lotes dentro de una herramienta interna escrita en Rust, aprovechando que el modelo corre en el mismo proceso que el motor.
- Investigación en cuantización: comparar la fidelidad de q4 (conversión sin pérdida desde MLX) frente a q8 (cuantización desde bf16) sobre el mismo modelo base, usando los SHA256SUMS y CHANGES.md para auditar qué archivos cambian.
- Distribución en entornos macOS vía MLX: aunque este repositorio es para Candle, el autor mantiene tiers MLX equivalentes, de modo que un equipo puede usar la misma familia de pesos en macOS y Windows/Linux según la plataforma.
- Automatización de contenido editorial: generar imágenes de cabecera para artículos desde un servicio backend en Rust, con control de versiones de pesos mediante los checksums publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio pesa 31,7 GB e incluye los tiers q4 y q8 más el VAE denso; el tier q8 por sí solo se aproxima al tamaño de los pesos bf16 del transformer y text encoder, mientras que q4 reduce aproximadamente a la mitad el espacio de esos tensores.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, un tier q8 completo probablemente requiere una GPU con 24 GB o más de VRAM; el tier q4 podría caber en GPUs de 12-16 GB, pero esto no está confirmado por el autor.
- ¿Cabe en GPU consumer? No confirmado. El tier q4 es el candidato razonable para RTX 4090 (24 GB) o RTX 4080 (16 GB), sujeto a verificación empírica.
- Opciones de despliegue: Candle (librería `candle`), con soporte de pesos GGUF por bloques. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-image-2-1-turbo-candle (este) | no disponible | no aplica | safetensors, GGUF por bloques (Candle) | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen-Image-2.1-Turbo (base) | no disponible | no aplica | safetensors (diffusers) | qwen-research | Hugging Face |
| SceneWorks/qwen-image-2-1-turbo-mlx | no disponible | no aplica | MLX | qwen-research | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar la Qwen Research License Agreement antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento de los tiers.
- Es una conversión de terceros (SceneWorks), no una publicación oficial de Qwen; los pesos pueden diferir del original en comportamiento por la cuantización.
- El tier q4 se convierte desde MLX q4, no desde bf16, por lo que acumula la cuantización previa; el tier q8 se cuantiza desde bf16 y es la opción de mayor fidelidad.
- El VAE se mantiene denso, lo que añade peso y cómputo no cuantizado.
- No se documentan sesgos, riesgo de alucinación visual ni limitaciones idiomáticas del modelo base en esta ficha.
- La información sobre requisitos de hardware y rendimiento no está publicada; cualquier estimación debe validarse empíricamente.
- El campo `pipeline` no está disponible, lo que puede complicar la integración con herramientas que esperan ese metadato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/qwen-image-2-1-turbo-candle
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Variante MLX del mismo autor: https://huggingface.co/SceneWorks/qwen-image-2-1-turbo-mlx
- Licencia (Qwen Research License Agreement): https://huggingface.co/SceneWorks/qwen-image-2-1-turbo-mlx/blob/main/q8/LICENSE
- Repositorio de inferencia del autor: https://github.com/SceneWorks/inference (referenciado como SceneWorks/inference)
