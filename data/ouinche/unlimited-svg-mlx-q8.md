# Ouinche/Unlimited-SVG-MLX-q8

## Resumen

Unlimited SVG es un modelo multimodal desarrollado por Baidu que convierte cualquier imagen en un fichero SVG estructurado y editable. Se construye sobre DeepSeek-OCR y ataca el cuello de botella de la generacion de SVG complejos, que suele superar los 10.000 tokens: por el lado de la entrada, DeepEncoder comprime una imagen de 2048 x 2048 en solo 1024 tokens visuales conservando detalles finos; por el lado de la salida, una arquitectura de mezcla de expertos (MoE) activa aproximadamente 0,5B parametros por token, lo que permite generacion sostenida en tiempo real mas alla de los 10.000 tokens.

La version aqui descrita, `Ouinche/Unlimited-SVG-MLX-q8`, es una cuantizacion experimental en 8 bits orientada a MLX (Apple Silicon) publicada por el usuario Ouinche, no por Baidu. El repositorio pesa 3,9 GB y contiene 3.336.106.240 parametros totales en safetensors, con licencia MIT. Es relevante porque demuestra que un modelo de conversion imagen-a-SVG de contexto largo puede ejecutarse en hardware de consumo local en lugar de depender de APIs fronterizas.

La ficha se basa en la model card del autor y en los metadatos de Hugging Face; los datos no confirmados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE, construido sobre DeepSeek-OCR (DeepEncoder + decodificador MoE) |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B por token (segun model card) |
| Longitud de contexto | no disponible (soporta generacion mas alla de 10.000 tokens) |
| Tipos de cuantizacion | q8 (8 bits, variante MLX); el modelo base admite BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

El modelo sigue el diseno de DeepSeek-OCR: un codificador visual, DeepEncoder, que comprime una imagen completa de 2048 x 2048 en 1024 tokens visuales preservando texto pequeno, trazos finos y coordenadas espaciales exactas, y un decodificador de mezcla de expertos que activa aproximadamente 0,5B parametros por token. Esta combinacion de prefijo visual minimo y computo activo disperso es lo que permite mantener generacion de mas de 10.000 tokens de forma practica.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla el proceso de entrenamiento. La variante `MLX-q8` es una conversion a 8 bits para el framework MLX de Apple, realizada por un tercero (Ouinche), no por Baidu.

## Capacidades

- Conversion de imagen a SVG: redibuja cualquier imagen como SVG estructurado y editable.
- Vision de alta resolucion: procesa imagenes de 2048 x 2048 en una sola pasada global, sin tiling.
- Generacion de contexto largo: sostiene salidas de mas de 10.000 tokens, necesarias para SVG complejos.
- Preservacion de detalle: mantiene texto pequeno, trazos finos y coordenadas espaciales exactas.
- Control de muestreo por tipo de imagen: temperatura baja (0-0,3) para CAD, diagramas y graficos; temperatura mas alta (0,5-0,8) para escenas naturales y fotos.
- Entrada multimodal image-text-to-text (pipeline `image-text-to-text`).
- Soporte de tool calling, agentes, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Vectorizacion de logotipos y marcas: convertir un PNG o JPG de un logotipo en SVG editable para retocar en Illustrator o Inkscape, aprovechando la preservacion de trazos finos y geometria.
- Digitalizacion de planos y esquemas CAD: transformar capturas de diagramas tecnicos en SVG con coordenadas exactas, usando temperatura baja para mantener la consistencia geometrica.
- Conversion de graficos y charts a SVG: extraer graficos de barras, lineas o tartas de informes como SVG vectorial para reutilizarlos en publicaciones o dashboards.
- Reconstruccion de ilustraciones para impresion: vectorizar ilustraciones de escenas naturales con temperatura mas alta (0,5-0,8) para evitar bucles repetitivos y obtener trazos variados.
- Automatizacion de pipelines de diseno: integrar la conversion imagen-a-SVG en flujos de produccion que necesiten activos vectoriales a partir de material raster existente.
- Procesamiento local en Apple Silicon: ejecutar la variante MLX-q8 en un Mac con chip Apple para tareas de vectorizacion sin enviar imagenes a APIs externas, gracias a su tamano de 3,9 GB y licencia MIT.
- Extraccion de diagramas de documentacion tecnica: convertir figuras de manuales o papers en SVG editables para su reutilizacion en wikis y documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 3,9 GB en q8; en BF16 el modelo base de 3,34B parametros requeriria aproximadamente 6,7 GB solo de pesos, mas overhead de activaciones y KV cache.
- La variante `MLX-q8` esta pensada para Apple Silicon (MLX), no para GPU NVIDIA.
- El modelo base Baidu/Unlimited-SVG se ejecuta en x86-64 Linux con GPU compatible con BF16 (la model card menciona `uv`, drivers NVIDIA y una GPU libre con BF16).
- Cabe en GPU de consumo: con cuantizacion de 8 bits, un equipo con 8-12 GB de memoria unificada o VRAM podria alojarlo; en BF16 requiere al menos ~8 GB de VRAM para pesos mas margen.
- Opciones de despliegue: Transformers (torch 2.6.0, transformers 4.46.3) y vLLM segun la model card; MLX para la variante q8.
- Latencia y throughput: no disponibles; la model card afirma generacion en tiempo real mas alla de 10.000 tokens en el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG (Baidu) | 3,34B totales, ~0,5B activos | no disponible (>10k tokens de salida) | Imagen a SVG, MoE sobre DeepSeek-OCR | MIT | Hugging Face, ModelScope, demo en Spaces |
| `Ouinche/Unlimited-SVG-MLX-q8` | 3,34B totales, ~0,5B activos | no disponible | Igual, cuantizado q8 para MLX | MIT | Hugging Face |
| DeepSeek-OCR | no disponible | no disponible | OCR multimodal | no disponible | Hugging Face |
| GPT-6.2 Astra / Claude Fable 5.2 (citados en la model card) | no disponible | no disponible | APIs fronterizas de proposito general | propietaria | API |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Variante experimental: la model card etiqueta explicitamente la version MLX q8 como EXPERIMENTAL; no es una publicacion oficial de Baidu.
- La cuantizacion a 8 bits puede degradar la precision geometrica y la fidelidad de texto fino respecto al modelo BF16.
- Riesgo de bucles repetitivos en escenas naturales si se usa temperatura demasiado baja; la model card recomienda 0,5-0,8 para fotos.
- Riesgo de alucinacion: como modelo generativo, puede producir elementos SVG que no correspondan a la imagen de entrada.
- Idiomas soportados no documentados; el comportamiento multilingue del texto reconocido no esta confirmado.
- Longitud de contexto no publicada; solo se indica que soporta salidas de mas de 10.000 tokens.
- La licencia MIT permite uso comercial, pero al derivar de DeepSeek-OCR conviene verificar las condiciones de ese modelo base.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar antes de usar en produccion.
- No hay datos de benchmarks ni de latencia/throughput publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ouinche/Unlimited-SVG-MLX-q8
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
