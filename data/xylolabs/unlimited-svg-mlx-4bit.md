# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG MLX 4-bit es una cuantizacion del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs, que convierte imagenes en graficos vectoriales SVG. El modelo original de Baidu emplea una arquitectura Mixture-of-Experts (MoE) con un codificador de vision y un decodificador de lenguaje, y esta especializado en la tarea image-text-to-text aplicada a la generacion de SVG. Esta version concreta ha sido optimizada para ejecutarse en hardware Apple Silicon mediante el framework MLX, reduciendo el peso de 6,68 GB (BF16) a 2,72 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3.336 millones de parametros especializado en vectorizacion de imagenes en equipos de consumo con chip Apple, algo impensable con los pesos originales en BF16. La cuantizacion es selectiva: los expertos enrutados usan 4 bits, mientras que atencion, expertos compartidos, embeddings y cabecera de salida mantienen 8 bits, y el codificador de vision, el proyector, el router y las normas se conservan en bfloat16.

El modelo acepta una imagen como entrada y produce un SVG como salida, con un maximo de 30.000 tokens decodificados de forma codiciosa. Segun la model card, mantiene una tasa de SVG validos de 8/8 en el conjunto de evaluacion, con una divergencia KL media de 0,0302 respecto a BF16 y un 92,8% de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con codificador de vision y decodificador de lenguaje (deepseekocr) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (grupo 64) en expertos enrutados; 8-bit affine (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabecera de salida; bfloat16 en codificador de vision, proyector, router de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG es un transformer de tipo Mixture-of-Experts con un codificador de vision acoplado a un decodificador de lenguaje, disenado especificamente para la conversion de imagenes a SVG. La arquitectura incluye expertos enrutados (routed experts), expertos compartidos (shared experts) y una primera capa densa, ademas de un proyector que conecta el espacio visual con el textual. El pipeline declarado es image-text-to-text, con la etiqueta deepseekocr en los metadatos de Hugging Face, lo que sugiere una base inspirada en la familia DeepSeek-OCR.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion de Xylolabs aplica precision diferenciada por modulo: 4 bits en los expertos enrutados (el grueso de los parametros), 8 bits en los componentes sensibles a la precision y bfloat16 en el codificador de vision, el proyector, el router y las normas, lo que preserva la calidad de la representacion visual y del enrutamiento. El script de inferencia procesa la imagen aplanando la transparencia sobre blanco, aplicando la orientacion EXIF, rellenando a una vista unica de 2048x2048 sobre gris (127, 127, 127) con remuestreo bicubico y sin tiles, y ejecuta el codificador de vision y el proyector en float32.

## Capacidades

- Conversion de imagenes a SVG: la entrada es una imagen y la salida es un grafico vectorial SVG completo.
- Generacion de diagramas, graficos y planos CAD a partir de imagenes raster.
- Vectorizacion de fotografias con control de temperatura (0,5 a 0,8 recomendado para fotos; 0 a 0,3 para diagramas).
- Procesamiento de imagenes con transparencia (se aplana sobre blanco) y orientacion EXIF.
- Decodificacion de hasta 30.000 tokens por salida.
- Capacidad multimodal image-text-to-text segun el pipeline declarado.
- No se ha documentado soporte de tool calling, function calling, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Vectorizacion de logotipos y marcas: se introduce un logotipo raster y el modelo genera un SVG editable y escalable, adecuado para equipos de diseno que necesitan recuperar vectores de material heredado.
- Digitalizacion de planos y esquemas tecnicos: con temperatura baja (0 a 0,3), el modelo convierte diagramas de arquitectura, circuitos o planos CAD en SVG, facilitando su edicion en herramientas vectoriales.
- Conversion de graficos estadisticos a formato vectorial: graficos de barras, lineas o sectores en imagenes pueden transformarse en SVG para publicaciones que requieren calidad vectorial.
- Preparacion de ilustraciones para impresion: la salida SVG permite escalado sin perdida, util para material editorial y senaletica.
- Automatizacion de pipelines de diseno: el modelo puede integrarse en flujos que reciben imagenes y devuelven SVG para su posterior postprocesado o validacion XML.
- Prototipado rapido en aplicaciones de diseno asistido: desarrolladores pueden ofrecer una funcion de "imagen a vector" en herramientas de edicion, ejecutandola localmente en Mac con MLX.
- Vectorizacion de fotografias con fines artisticos: con temperaturas de 0,5 a 0,8, se obtienen interpretaciones vectoriales de fotografias para carteles o ilustracion.

## Benchmarks y rendimiento

La model card proporciona una evaluacion de precision de la cuantizacion sobre ocho imagenes reservadas (9.066 tokens, imagen en contexto; el SVG de la foto se corta en sus primeros 4.000 tokens). La tabla compara las distintas precisiones de MLX:

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| MLX BF16 | 6,68 GB | no disponible | no disponible | 7/8 |
| MLX 8-bit | 3,93 GB | 0,0053 | 96,3% | 8/8 |
| MLX 5-bit | 3,02 GB | 0,0106 | 95,2% | 8/8 |
| MLX 4-bit | 2,72 GB | 0,0302 | 92,8% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 2,7 GB, por lo que se necesita al menos unos 3-4 GB de memoria unificada para cargar los pesos, mas el overhead de activaciones y del codificador de vision en float32.
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo Apple con 8 GB o mas de memoria unificada; con 16 GB se opera con holgura.
- Despliegue: requiere mlx-vlm 0.8.1 y el script unlimited_svg_mlx.py incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El codificador de vision y el proyector se ejecutan en float32, lo que incrementa el uso de memoria respecto a una carga puramente cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-4bit | 3.336 M | no disponible | 4-bit/8-bit/bfloat16 mixta | MIT | MLX (Apple Silicon) |
| Xylolabs/Unlimited-SVG-MLX-8bit | 3.336 M | no disponible | 8-bit mixta | MIT | MLX (Apple Silicon) |
| Xylolabs/Unlimited-SVG-MLX-bf16 | 3.336 M | no disponible | bfloat16 | MIT | MLX (Apple Silicon) |
| baidu/Unlimited-SVG | 3.336 M | no disponible | bfloat16 original | MIT | Pesos originales |

La comparativa se limita a las variantes de cuantizacion del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de vectorizacion imagen-a-SVG en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una divergencia KL media de 0,0302 respecto a BF16 y un acuerdo top-1 del 92,8%, inferior al 8-bit (0,0053 y 96,3%) y al 5-bit (0,0106 y 95,2%); para maximizar fidelidad conviene usar 8-bit o bfloat16.
- El conjunto de evaluacion es muy reducido (8 imagenes, 9.066 tokens), por lo que las metricas de validez y KL tienen alta incertidumbre estadistica.
- La decodificacion es codiciosa y limitada a 30.000 tokens; SVGs muy complejos pueden truncarse.
- El preprocesado impone una vista unica de 2048x2048 sobre gris y sin tiles, lo que puede degradar imagenes de muy alta resolucion o con relaciones de aspecto extremas.
- Solo se ejecuta en MLX (Apple Silicon); no hay soporte para CUDA, vLLM ni llama.cpp con estos pesos.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la tarea es de generacion estructurada, pero el modelo podria producir SVG sintacticamente invalidos en casos limite (aunque en la evaluacion se obtuvieron 8/8 validos en 4-bit).
- Licencia MIT, sin restricciones conocidas para uso comercial; el archivo LICENSE es el del modelo base y los cambios se listan en NOTICE.
- No se dispone de informacion sobre el contexto maximo del modelo ni sobre su comportamiento en imagenes fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Variante 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Licencia: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit/blob/main/LICENSE
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
