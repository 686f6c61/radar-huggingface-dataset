# Xylolabs/Unlimited-SVG-MLX-6bit

## Resumen

Unlimited-SVG es un modelo multimodal de Baidu que convierte una imagen en un SVG estructurado y editable (vectorización automática de imagenes). Se construye sobre la arquitectura de DeepSeek-OCR, emplea un esquema de mezcla de expertos (MoE) y, segun la documentacion del autor original, opera con unos 0,5B de parametros activados, lo que permite generar SVG de mas de 10.000 tokens sin el coste prohibitivo de modelos densos de mayor tamano. El DeepEncoder comprime una imagen completa de 2048 x 2048 en 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas.

La ficha corresponde a la version cuantizada a 6 bits en formato MLX realizada por Xylolabs (`Unlimited-SVG-MLX-6bit`), pensada para ejecutarse en Apple Silicon mediante `mlx-vlm`. La conversion aplica cuantizacion afin de 6 bits con grupo 64 a los expertos enrutados y de 8 bits (grupo 64) a la atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; mantiene en BF16 el encoder de vision, el proyector, el router de expertos y las normalizaciones.

Es relevante ahora porque permite ejecutar en local, en hardware Apple, una tarea de vectorizacion imagen-a-SVG de contexto largo: el repositorio ocupa 3,3 GB y la cuantizacion a 6 bits conserva una divergencia KL media de 0,006358 frente a BF16 con un 95,94% de acuerdo top-1 sobre un conjunto de ocho imagenes de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basado en DeepSeek-OCR con mezcla de expertos (MoE) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | aproximadamente 0,5B segun la documentacion de Baidu/Unlimited-SVG |
| Longitud de contexto | no disponible de forma explicita; la documentacion de Baidu indica que la generacion de SVG complejos supera los 10.000 tokens, y el benchmark propio trunca el caso fotografico a 4.000 tokens |
| Tipos de cuantizacion | 6 bits afin (grupo 64) en expertos enrutados; 8 bits afin (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en encoder de vision, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 3,3 GB) |

## Arquitectura y entrenamiento

El modelo original sigue el diseno de DeepSeek-OCR: un encoder de vision (DeepEncoder) que reduce una imagen de 2048 x 2048 a 1024 tokens visuales y un decodificador de lenguaje con capas MoE, donde solo se activan aproximadamente 0,5B de parametros por token. Esta combinacion reduce el coste atencional en la generacion de secuencias SVG extensas, que en imagenes complejas superan los 10.000 tokens.

La version de Xylolabs no reentrena el modelo: es una cuantizacion post-entrenamiento en MLX del checkpoint `baidu/Unlimited-SVG` (revision `b75458ab68df`). Los pesos de los expertos enrutados se cuantizan a 6 bits afin con grupo 64, mientras que las capas mas sensibles (atencion, expertos compartidos, capa densa inicial, embeddings y cabeza de salida) se mantienen a 8 bits y el encoder de vision, proyector, router y normas conservan BF16. No se dispone de informacion sobre la composicion del dataset de entrenamiento, el numero de tokens ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de SVG a partir de una imagen: recibe una imagen y produce codigo SVG estructurado y editable.
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`), con prompt textual como `<image> SVG:`.
- Preservacion de detalles finos: texto pequeno, trazos finos y coordenadas espaciales exactas, gracias al encoder de vision de alta resolucion.
- Generacion de contexto largo: SVG de mas de 10.000 tokens, con truncado documentado en el benchmark propio para imagenes fotograficas a 4.000 tokens.
- Conversacional en formato base (`conversational` segun las etiquetas del repositorio).
- Capacidad multilingue: no disponible.
- Tool calling, agentes, vision general, audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: se introduce un PNG o JPG y el modelo devuelve un SVG editable, evitando el trazado manual en herramientas de diseno; es adecuado porque el encoder preserva trazos finos y coordenadas exactas.
- Conversion de diagramas tecnicos y esquemas a SVG limpio: permite reutilizar diagramas de manuales o papers como graficos escalables; el contexto largo soporta la emision de miles de tokens de primitivas SVG.
- Digitalizacion de planos o croquis con texto: al conservar texto pequeno en imagenes de 2048 x 2048, resulta util para pasar bocetos anotados a vectores con rotulos.
- Generacion de recursos web ligeros en local: en Apple Silicon, el modelo de 3,3 GB se ejecuta sin GPU dedicada y puede integrarse en un pipeline de build para sustituir imagenes pesadas por SVG.
- Procesado por lotes de ilustraciones para impresion o rotulacion: el SVG permite escalar sin perdida; la cuantizacion a 6 bits mantiene un 95,94% de acuerdo top-1 con BF16, suficiente para uso grafico general.
- Prototipado de herramientas de edicion vectorial asistida: el SVG generado se puede cargar en Inkscape o Figma para retoque posterior, reduciendo el tiempo de trazado inicial.
- Investigacion sobre modelo-contexto de OCR y vectorizacion: la implementacion `mlx-vlm` permite experimentar en hardware de consumo con un coste de memoria reducido.

## Benchmarks y rendimiento

El autor del repositorio publica un benchmark propio en `mlx-vlm` 0.8.1 sobre ocho imagenes de validacion (9.066 tokens SVG con la imagen en contexto; la imagen fotografica se trunca a los primeros 4.000 tokens). Mide divergencia KL media frente a BF16, acuerdo top-1 y numero de SVG validos (cierre `` y XML parseable en `greedy`).

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: los pesos cuantizados ocupan 3,32 GB; con `mlx-vlm` sobre Apple Silicon se necesita al menos esa cantidad mas los buffers de KV y el encoder de vision en float32, por lo que se recomienda un equipo con 8 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) para MLX; el modelo original de Baidu es ejecutable en CUDA con frameworks compatibles con DeepSeek-OCR.
- Hardware de consumo: si, en cualquier Mac con Apple Silicon con memoria unificada suficiente; no es un formato para GPU NVIDIA sin conversion.
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta conversion MLX.
- Latencia y throughput: no disponibles.
- Nota de preprocesado: el script aplana transparencia sobre blanco, aplica orientacion EXIF, rellena a un lienzo 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicubico y ejecuta encoder y proyector en float32; Baidu sugiere `--temperature 0.6` para fotografias.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-6bit | $\approx$0,5B | no disponible (generacion >10.000 tokens segun el original) | MIT | MLX safetensors 6-bit | Hugging Face (115 descargas) |
| baidu/Unlimited-SVG | $\approx$0,5B | no disponible | MIT | safetensors (checkpoint original) | Hugging Face, ModelScope, demo en HF Spaces |
| Xylolabs/Unlimited-SVG-MLX-8bit | $\approx$0,5B | no disponible | MIT | MLX safetensors 8-bit (3,92 GB) | Hugging Face |
| Xylolabs/Unlimited-SVG-MLX-4bit | $\approx$0,5B | no disponible | MIT | MLX safetensors 4-bit (2,71 GB) | Hugging Face |

No se han identificado otros modelos comparables de vectorizacion imagen-a-SVG de parametros activos reducidos en la informacion proporcionada.

## Limitaciones y advertencias

- Formato MLX: los pesos no son directamente cargables en CUDA o en entornos sin Apple Silicon; requiere conversion a otro formato para usar en Linux con GPU NVIDIA.
- Dependencia de version: la conversion esta probada con `mlx-vlm` 0.8.1; versiones distintas pueden producir discrepancias.
- Rendimiento sobre el benchmark muy reducido: ocho imagenes de validacion, con truncado a 4.000 tokens en el caso fotografico, lo que limita la representatividad del 95,94% de acuerdo top-1.
- Riesgo de SVG mal formado o truncado en imagenes muy complejas: el benchmark cuenta como validos solo los que cierran `` y parsean como XML; en produccion conviene validar la salida.
- Riesgo de alucinacion en detalle fino: aunque el encoder preserva texto pequeno y trazos finos, no hay medicion publica de fidelidad estructural (SSIM/PSNR estan referenciados en `BENCHMARKS.md`, no incluidos aqui).
- Idiomas soportados no documentados; el comportamiento con texto en castellano u otros idiomas dentro de la imagen no esta verificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT, compatible con uso comercial, pero se recomienda revisar el archivo `NOTICE` por los cambios de conversion y la licencia del modelo base.
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub de Baidu: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- `mlx-vlm`: https://github.com/Neywa-Labs/mlx-vlm
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-6bit/
- Repositorio de utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Version 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Version 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Version 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit/blob/main/accuracy-by-size.csv
