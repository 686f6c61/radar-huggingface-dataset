# tigre-solitario/SeedVR2-7B-sharp-mlx-6bit

## Resumen

SeedVR2-7B-sharp-mlx-6bit es una cuantización a 6 bits del modelo de superresolución y restauración de imagen SeedVR2-7B-sharp, desarrollado originalmente por ByteDance Seed. La conversión la firma el usuario tigre-solitario y está pensada para el ecosistema MLX de Apple, con el objetivo explícito de que el modelo quepa y funcione en un iPad Pro de 16 GB de memoria. El resultado es un artefacto de 6,7 GB que permite ampliar imágenes (por ejemplo, de 1024 a 2048 píxeles) directamente en el dispositivo, sin depender de la nube.

El modelo base es un restaurador de imagen de 7B parámetros orientado a superresolución y recuperación de detalle. Esta variante no introduce cambios arquitectónicos: parte de la versión int8 de benc0, desquantiza cada peso lineal a float16 y lo recuantiza a 6 bits con cuantización afín de MLX (group size 64). La VAE y el positional embedding se reutilizan del modelo de 3B en formato int8 publicado por mlx-community.

Su relevancia es práctica: demuestra que un restaurador de 7B puede ejecutarse en hardware consumer de Apple con memoria limitada, a costa de un tiempo de inferencia alto (4 min 23 s para una ampliación 1024→2048 en un iPad Pro M4). Es una ficha de interés para desarrolladores que quieran integrar superresolución local en apps iOS/iPadOS mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SeedVR2 de difusión para restauración; detalles no presentes en la información) |
| Parametros totales | 7B (según nombre del modelo base) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, cuantización afín MLX, group size 64 |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base SeedVR2-7B-sharp más allá de que se trata de un restaurador de imagen de 7B parámetros. Esta variante concreta es una recuantización: se parte de benc0/SeedVR2-7B-sharp-mlx-int8, se desquantiza cada peso lineal de 8 a float16 y se vuelve a cuantizar a 6 bits con la cuantización afín de MLX (bits=6, group_size=64, según config.json). No se modificó nada más del modelo.

El proceso de conversión no incluye reentrenamiento ni fine-tuning. La VAE y el positional embedding no se incluyen en este repositorio: se reutilizan los ficheros vae.safetensors y pos_emb.safetensors del modelo mlx-community/SeedVR2-3B-mlx-int8. El autor indica que la fuente de 8 bits medía 54.9 dB frente a float16 de extremo a extremo, dato que sirve como referencia de fidelidad del pipeline de cuantización previo, no de esta variante de 6 bits.

## Capacidades

- Superresolución de imagen: ampliación de resolución (el autor documenta el caso 1024→2048 píxeles).
- Restauración de imagen: recuperación de detalle y calidad en imágenes degradadas, según los tags del repositorio.
- Ejecución local en Apple Silicon mediante MLX.
- Inferencia en dispositivos de memoria limitada (iPad Pro de 16 GB validado por el autor).
- No se documentan capacidades de texto, código, tool calling, agentes ni multimodalidad de entrada/salida más allá del procesamiento de imagen.
- Capacidades multilingües: no aplica / no disponible.

## Casos de uso

- Ampliación de fotos en iPad: el modelo está dimensionado para ejecutarse en un iPad Pro de 16 GB, de modo que una app de edición fotográfica puede ofrecer superresolución 1024→2048 sin enviar la imagen a un servidor. El autor valida este escenario con 4 min 23 s y 7,6 GB de pico.
- Restauración de archivo fotográfico: digitalización de imágenes antiguas o de baja resolución con recuperación de detalle, ejecutando el modelo en un Mac con MLX.
- Preprocesado para pipelines de visión: ampliar imágenes antes de pasarlas a modelos de detección o segmentación que rinden mejor con mayor resolución, manteniendo todo el proceso en local.
- Apps iOS/iPadOS con privacidad estricta: al no requerir nube, encaja en aplicaciones donde las imágenes no pueden salir del dispositivo (salud, documentos personales).
- Prototipado e investigación en MLX: servir de base para experimentar con cuantizaciones de 6 bits y medir el compromiso calidad/memoria en modelos de restauración.
- Edición por lotes en Mac: procesar colecciones de imágenes en un Mac con Apple Silicon usando MLX, aceptando el coste de tiempo por imagen a cambio de prescindir de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es operativo: en un iPad Pro M4 de 16 GB, la ampliación de 1024 a 2048 píxeles tarda 4 min 23 s con un pico de memoria de 7,6 GB. El autor indica además que el modelo de 8 bits del que deriva medía 54.9 dB frente a float16, pero no se aporta la métrica equivalente para esta variante de 6 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 7,6 GB de pico en el caso validado (iPad Pro M4, 16 GB); el autor señala que un dispositivo con 12 GB o menos no tiene espacio para el modelo.
- GPU recomendadas: Apple Silicon (M-series). El caso documentado es un iPad Pro M4; no se documentan GPU NVIDIA ni AMD.
- ¿Cabe en GPU consumer? No hay datos para GPU dedicadas; el objetivo del artefacto es Apple Silicon con MLX.
- Opciones de despliegue: MLX (librería declarada en el repositorio). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4 min 23 s por imagen 1024→2048 en iPad Pro M4; no se aportan más mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tigre-solitario/SeedVR2-7B-sharp-mlx-6bit | 7B | 6 bits (group 64) | safetensors MLX | Apache 2.0 | Objeto de esta ficha; 6,7 GB |
| benc0/SeedVR2-7B-sharp-mlx-int8 | 7B | 8 bits | safetensors MLX | Apache 2.0 (según base) | Fuente directa de esta conversión |
| mlx-community/SeedVR2-3B-mlx-int8 | 3B | 8 bits | safetensors MLX | Apache 2.0 (según base) | Aporta VAE y pos_emb a esta variante; menor tamaño |
| ByteDance-Seed/SeedVR2-7B | 7B | float16 (original) | no disponible | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- Solo se ha validado en un iPad Pro M4 de 16 GB; en dispositivos con 12 GB o menos no cabe.
- Tiempo de inferencia alto: 4 min 23 s por imagen 1024→2048 en el caso documentado, poco adecuado para uso interactivo.
- La cuantización a 6 bits puede degradar la calidad respecto al modelo de 8 bits y al float16 original; no se aportan métricas de fidelidad para esta variante.
- El repositorio no incluye VAE ni positional embedding: es obligatorio descargarlos del modelo de 3B de mlx-community, lo que añade una dependencia externa.
- Dependencia del ecosistema MLX: no hay pesos en GGUF ni soporte documentado para otras runtimes.
- No se documentan sesgos, idiomas ni comportamiento en dominios distintos a la restauración de imagen.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tigre-solitario/SeedVR2-7B-sharp-mlx-6bit
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Fuente de la cuantización de 8 bits: https://huggingface.co/benc0/SeedVR2-7B-sharp-mlx-int8
- VAE y positional embedding: https://huggingface.co/mlx-community/SeedVR2-3B-mlx-int8
