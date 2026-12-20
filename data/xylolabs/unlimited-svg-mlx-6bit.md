# Xylolabs/Unlimited-SVG-MLX-6bit

## Resumen

Unlimited-SVG-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo baidu/Unlimited-SVG, un modelo multimodal image-text-to-text desarrollado por Baidu que convierte una imagen de entrada en un SVG estructurado y editable. La cuantizacion la firma Xylolabs y esta pensada para ejecutarse con la libreria mlx-vlm en hardware Apple Silicon.

El modelo base esta construido sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B parametros por token. Su propuesta clave es doble: por un lado, DeepEncoder comprime una imagen de 2048 x 2048 en solo 1024 tokens de vision; por otro, la decodificacion dispersa permite sostener generaciones de mas de 10.000 tokens de SVG en tiempo real sobre un modelo compacto y desplegable localmente.

Esta variante concreta aplica cuantizacion afin de 6 bits (grupo 64) a los expertos enrutados, 8 bits a atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y mantiene en BF16 el codificador de vision, el proyector, el router de expertos y las normalizaciones. El repositorio ocupa 3,3 GB y la licencia es MIT, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en DeepSeek-OCR (DeepEncoder + decoder MoE) |
| Parametros totales | no disponible |
| Parametros activos | ~0,5B (segun model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afin (grupo 64) en expertos enrutados; 8 bits afin (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en vision encoder, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 3,3 GB |
| Libreria | mlx-vlm 0.8.1 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base sigue la estela de DeepSeek-OCR: un codificador de vision (DeepEncoder) que reduce una imagen de 2048 x 2048 a 1024 tokens visuales preservando texto pequeno, trazos finos y coordenadas espaciales, acoplado a un decoder con arquitectura de mezcla de expertos que activa aproximadamente 0,5B parametros por token. Esa combinacion de prefijo visual corto y computo disperso es la que permite generar SVG de forma sostenida mas alla de los 10.000 tokens.

La cuantizacion de Xylolabs aplica precisiones diferenciadas por modulo: 6 bits en los expertos enrutados, 8 bits en el resto de componentes lineales relevantes y BF16 en los modulos sensibles a la precision (encoder de vision, proyector, router y normalizaciones). El script de inferencia incluido aplana la transparencia sobre blanco, aplica la orientacion EXIF, rellena a una vista unica de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicubico, usa el prompt `<image> SVG:` y ejecuta encoder y proyector en float32. Baidu recomienda `--temperature 0.6` para fotografias. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Conversion de imagen a SVG: recibe una imagen y genera codigo SVG estructurado y editable.
- Generacion de secuencias largas: sostiene salidas de mas de 10.000 tokens de SVG en tiempo real gracias a la activacion dispersa (~0,5B parametros activos).
- Compresion visual eficiente: una imagen de 2048 x 2048 se reduce a 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales.
- Conversacional en modalidad image-text-to-text, segun el pipeline declarado.
- Ejecucion local en hardware Apple Silicon mediante mlx-vlm.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: el modelo convierte una imagen raster en un SVG editable que puede abrirse en Illustrator, Inkscape o Figma, evitando el trazado manual y permitiendo ajustar colores y formas despues.
- Digitalizacion de diagramas tecnicos y esquemas: gracias a la preservacion de texto pequeno y coordenadas espaciales por DeepEncoder, se pueden convertir planos o diagramas en SVG con etiquetas legibles y posiciones correctas.
- Conversion de graficos y visualizaciones de datos: una captura de un grafico de barras o lineas se puede transformar en SVG vectorial para reutilizarlo en publicaciones o presentaciones sin perdida de calidad al escalar.
- Generacion de ilustraciones vectoriales para web: integrar el modelo en un pipeline que reciba imagenes de diseno y produzca SVG ligeros y escalables para sitios web, con la ventaja de ejecutarse localmente en un portatil Apple Silicon.
- Automatizacion de flujos de diseno grafico: procesar lotes de imagenes (por ejemplo, banners o capturas de interfaz) y generar SVG base que luego se refinan en herramientas de diseno, reduciendo el trabajo repetitivo.
- Prototipado de interfaces: convertir mockups o capturas de pantalla en SVG editable para iterar rapidamente sobre componentes de UI en un entorno de desarrollo.
- Investigacion en generacion de codigo vectorial: el modelo sirve como referencia para estudiar la conversion imagen-a-SVG con modelos MoE compactos y para comparar cuantizaciones (4, 5, 6 y 8 bits) en terminos de fidelidad estructural.

## Benchmarks y rendimiento

La model card de la cuantizacion 6 bits reporta metricas de fidelidad frente a BF16 en mlx-vlm 0.8.1 sobre ocho imagenes retenidas (9.066 tokens de SVG con la imagen en contexto; el SVG de la fotografia se trunca a sus primeros 4.000 tokens). Se mide divergencia KL media, acuerdo top-1 y numero de SVG validos (salidas greedy que cierran `` y se parsean como XML).

| Cuantizacion | Tamano | KL | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

La model card menciona ademas metricas completas y SSIM/PSNR renderizados en BENCHMARKS.md y accuracy-by-size.csv, no incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 3,3 GB; en Apple Silicon se necesita memoria unificada suficiente para los pesos mas el estado de inferencia (encoder y proyector se ejecutan en float32).
- Hardware objetivo: Apple Silicon (chips M-series) con MLX; no es un formato pensado para GPUs NVIDIA.
- GPU recomendadas: no aplica en el sentido tradicional; requiere Mac con chip Apple Silicon y memoria unificada adecuada al tamano del modelo.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente; no se especifica el minimo exacto.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: la model card del modelo base afirma generacion en tiempo real mas alla de 10.000 tokens; no se proporcionan cifras concretas de latencia o throughput para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Unlimited-SVG-MLX-6bit (esta ficha) | ~0,5B | no disponible | MIT | MLX safetensors | Cuantizacion 6 bits, 3,32 GB, KL 0,006358, top-1 95,94% |
| Xylolabs MLX 8-bit | ~0,5B | no disponible | MIT | MLX safetensors | 3,92 GB, KL 0,005305, top-1 96,29% |
| Xylolabs MLX 5-bit | ~0,5B | no disponible | MIT | MLX safetensors | 3,01 GB, KL 0,010589, top-1 95,21% |
| Xylolabs MLX 4-bit | ~0,5B | no disponible | MIT | MLX safetensors | 2,71 GB, KL 0,030217, top-1 92,76% |
| baidu/Unlimited-SVG (BF16) | ~0,5B | no disponible | MIT | safetensors | Modelo base sin cuantizar |

No se dispone de datos sobre modelos comparables de otras familias (por ejemplo, otros image-to-SVG) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; no se debe inferir el tamano del modelo ni el uso de VRAM a partir de el.
- Solo se ejecuta en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni soporte documentado para GPUs NVIDIA.
- El script de inferencia trunca el SVG de fotografias a sus primeros 4.000 tokens, lo que puede limitar la fidelidad en imagenes complejas.
- Los benchmarks reportados se basan en ocho imagenes retenidas; la muestra es pequena y no garantiza el rendimiento en dominios muy distintos.
- Riesgo de alucinacion en detalles visuales finos o texto pequeno no presente en la imagen; no se documentan sesgos especificos.
- No se documentan idiomas soportados ni longitud de contexto, lo que dificulta planificar despliegues multilingues o de contexto largo.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo NOTICE para conocer los cambios introducidos en la conversion.
- Requiere versiones concretas de dependencias (mlx-vlm 0.8.1) y el script incluido en el repositorio; no es un modelo plug-and-play con las herramientas habituales de inferencia.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Modelo base en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Modelo base en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Repositorio GitHub del modelo base: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantizacion 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
