# Ouinche/Unlimited-SVG-MLX-q8

## Resumen

Unlimited-SVG es un modelo multimodal desarrollado por Baidu que convierte cualquier imagen en un fichero SVG estructurado y editable. El problema que resuelve es concreto: generar un SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo en el que los modelos grandes se vuelven lentos y prohibitivos. Unlimited-SVG ataca ese cuello de botella por ambos extremos: en la entrada, DeepEncoder comprime una imagen de 2048 x 2048 en solo 1024 tokens de vision conservando detalles finos; en la decodificacion, su arquitectura MoE activa solo unos 0,5B de parametros por token.

El modelo se construye sobre DeepSeek-OCR y esta disenado para generacion en tiempo real mas alla de los 10.000 tokens, lo que hace practica la conversion de SVG complejos en un modelo compacto y desplegable localmente, en lugar de depender de APIs fronterizas. La variante aqui descrita, `Ouinche/Unlimited-SVG-MLX-q8`, es una cuantizacion a 8 bits en formato MLX publicada por un tercero (Ouinche), con 3.336.106.240 parametros totales y un repositorio de 3,9 GB.

Es relevante ahora porque demuestra que la conversion imagen-a-SVG de alta fidelidad puede ejecutarse en hardware modesto con una huella de computo activa muy reducida, abriendo el uso practico en pipelines de diseno, documentacion tecnica y edicion vectorial automatizada. El modelo original se publico el 1 de diciembre de 2026 junto con demo en Hugging Face Spaces y disponibilidad en ModelScope.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE sobre DeepSeek-OCR (DeepEncoder + decodificador MoE) |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | no disponible (soporta generacion mas alla de 10.000 tokens) |
| Tipos de cuantizacion | q8 (8 bits) en formato MLX; el modelo original en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (variante MLX q8); modelo base en BF16 |
| Entrada visual | imagenes de hasta 2048 x 2048 comprimidas a 1024 tokens de vision |
| Pipeline | image-text-to-text |
| Libreria | transformers |

## Arquitectura y entrenamiento

Unlimited-SVG es un modelo vision-language construido sobre DeepSeek-OCR. En la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 en 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas; esto reduce drasticamente el prefijo visual antes de que empiece la decodificacion. En la salida, el decodificador emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B de parametros por token, lo que permite sostener generacion en tiempo real mas alla de los 10.000 tokens con un coste de computo activo muy bajo.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es la combinacion de un prefijo visual minimo (1024 tokens para una imagen de 2048 x 2048) con computo activo disperso, disenada especificamente para el regimen de contexto largo que exige la generacion de SVG completos. La variante MLX q8 es una conversion de terceros orientada a ejecucion en hardware Apple Silicon.

## Capacidades

- Conversion de imagen a SVG: redibuja cualquier imagen como SVG estructurado y editable.
- Comprension de detalle fino: preserva texto pequeno, trazos finos y coordenadas espaciales exactas.
- Generacion de contexto largo: mantiene generacion en tiempo real mas alla de 10.000 tokens.
- Entrada de alta resolucion: inferencia global a 2048 x 2048 sin tiling.
- Manejo de transparencia: compone pixeles alfa sobre blanco para evitar fondos negros.
- Control de muestreo por tipo de imagen: temperatura baja (0-0,3) para CAD, diagramas y graficos; temperatura alta (0,5-0,8) para escenas naturales y fotos.
- Salida determinista en modo greedy (`do_sample=False` en Transformers, `temperature=0` en vLLM).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Vectorizacion de planos y diagramas CAD: con temperatura baja (0-0,3) el modelo preserva geometria y texto exactos, lo que permite convertir planos tecnicos en SVG editables para su posterior retoque en herramientas vectoriales.
- Digitalizacion de graficos y charts: a partir de una captura de un grafico estadistico, el modelo genera un SVG con ejes, etiquetas y series reconstruidos, util para reutilizar visualizaciones en documentacion o presentaciones.
- Conversion de logotipos e iconos: la entrada de 2048 x 2048 y la preservacion de trazos finos permiten redibujar logotipos como vectores editables, reduciendo el trabajo manual de trazado.
- Reproduccion de ilustraciones y escenas naturales: con temperatura mas alta (0,5-0,8) se generan trazos variados que evitan bucles repetitivos, adecuado para convertir fotos o ilustraciones en arte vectorial estilizado.
- Automatizacion de pipelines de diseno: al ser un modelo compacto con ~0,5B de parametros activos y licencia MIT, puede integrarse en flujos de produccion que conviertan lotes de imagenes a SVG sin depender de APIs externas.
- Extraccion de diagramas de documentacion tecnica: convertir figuras de papers o manuales en SVG editables para su inclusion en wikis o repositorios, manteniendo el texto legible dentro del vector.
- Procesamiento local en hardware Apple: la variante MLX q8 permite ejecutar la conversion en equipos con Apple Silicon sin GPU NVIDIA, util para equipos de diseno con estaciones macOS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base requiere una GPU con capacidad BF16; la variante q8 en MLX esta pensada para memoria unificada de Apple Silicon. No se especifica una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: el modelo original esta pensado para GPU NVIDIA compatibles con BF16; la variante MLX q8 para chips Apple Silicon.
- Cabe en consumer GPU: no confirmado en la informacion disponible; el tamano del repositorio (3,9 GB) sugiere que la variante q8 podria caber en GPUs consumer con memoria suficiente, pero no se detalla.
- Opciones de despliegue: Transformers (con `trust_remote_code=True`), vLLM (soporta `temperature` en la peticion), MLX para la variante q8.
- Latencia y throughput: la model card afirma generacion en tiempo real masalla de 10.000 tokens gracias a los ~0,5B de parametros activos, pero no se aportan cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG (Baidu) | 3,34B totales, ~0,5B activos | no disponible (>10.000 tokens de generacion) | Imagen a SVG, MoE sobre DeepSeek-OCR | MIT | Hugging Face, ModelScope, demo en Spaces |
| DeepSeek-OCR | no disponible | no disponible | OCR y comprension de documentos | no disponible | Hugging Face |
| Modelos fronterizos tipo API (GPT-6.2 Astra, Claude Fable 5.2, citados en la model card) | no disponible | no disponible | Generacion multimodal general | propietaria | API |

La comparativa con alternativas especificas de conversion imagen-a-SVG no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante `Ouinche/Unlimited-SVG-MLX-q8` es una cuantizacion de terceros (q8) no oficial de Baidu; puede introducir perdida de calidad respecto al modelo original en BF16.
- La model card la etiqueta como EXPERIMENTAL, lo que desaconseja su uso en produccion sin validacion previa.
- Riesgo de alucinacion: como modelo generativo, puede producir geometria o texto inexistente en la imagen de entrada; no se han publicado evaluaciones cuantitativas de fidelidad.
- Bucles repetitivos en escenas naturales si se usa temperatura demasiado baja; requiere ajuste de temperatura segun el tipo de imagen.
- Idiomas soportados no disponibles; el comportamiento multilingue del texto dentro del SVG no esta documentado.
- Longitud de contexto no disponible como cifra oficial; solo se indica que sostiene generacion mas alla de 10.000 tokens.
- Requisitos de hardware no detallados: no hay cifras de VRAM, latencia ni throughput publicadas.
- Licencia MIT: permite uso comercial, pero al tratarse de una conversion de terceros conviene verificar la procedencia y los terminos del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face (variante MLX q8): https://huggingface.co/Ouinche/Unlimited-SVG-MLX-q8
- Modelo original en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio en GitHub: https://github.com/baidu/Unlimited-SVG
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
