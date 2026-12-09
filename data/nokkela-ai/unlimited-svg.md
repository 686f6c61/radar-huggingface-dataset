# nokkela-ai/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal desarrollado por Baidu que convierte imagenes en representaciones SVG estructuradas y editables. El repositorio analizado, `nokkela-ai/Unlimited-SVG`, es una copia independiente (fork) del modelo original `baidu/Unlimited-SVG`, publicada por Nokkela.AI bajo licencia MIT. El modelo resuelve un problema concreto: generar un SVG completo de una imagen compleja suele superar los 10.000 tokens, un regimen de contexto largo donde los modelos grandes se vuelven lentos y costosos.

La propuesta tecnica se apoya en dos decisiones de diseno. En la entrada, DeepEncoder comprime una imagen de 2048 x 2048 en tan solo 1024 tokens visuales, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. En la decodificacion, una arquitectura de mezcla de expertos (MoE) activa aproximadamente 0,5B parametros por token, lo que permite mantener generacion en tiempo real mas alla de los 10.000 tokens.

El modelo cuenta con 3.336.106.240 parametros totales segun los pesos en safetensors, un repositorio de 6,7 GB y se distribuye en formato transformers con codigo personalizado (`trust_remote_code`). Esta construido sobre DeepSeek-OCR y esta pensado para despliegue local en GPU de consumo, como alternativa a APIs frontier para conversion de imagenes a SVG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language MoE basada en DeepSeek-OCR (DeepEncoder + decodificador MoE) |
| Parametros totales | 3.336.106.240 (3,34B) |
| Parametros activos | ~0,5B por token |
| Longitud de contexto | No disponible (soporta generacion mas alla de 10.000 tokens) |
| Tipos de cuantizacion | No disponible (inferencia documentada en BF16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de tipo vision-language con un encoder visual denominado DeepEncoder, heredado de DeepSeek-OCR, que comprime imagenes de hasta 2048 x 2048 en 1024 tokens visuales. El decodificador es una red de mezcla de expertos que activa solo ~0,5B parametros por token, lo que reduce el coste computacional durante la generacion de secuencias largas. La combinacion de prefijo visual minimo y computo activo disperso es lo que permite sostener la generacion en tiempo real por encima de los 10.000 tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del diseno MoE y la compresion visual. El modelo se distribuye como fine-tune del modelo base `baidu/Unlimited-SVG`.

## Capacidades

- Conversion de imagenes a SVG: redibuja cualquier imagen como SVG estructurado y editable.
- Procesamiento de imagenes de alta resolucion: inferencia global a 2048 x 2048 sin tiling.
- Preservacion de detalle fino: texto pequeno, trazos finos y coordenadas espaciales exactas.
- Generacion de secuencias largas: mantiene generacion en tiempo real mas alla de 10.000 tokens.
- Control de temperatura por tipo de imagen: baja temperatura (0-0,3) para CAD, diagramas y graficos; alta (0,5-0,8) para escenas naturales y fotos.
- Manejo de transparencia: composicion de pixeles alfa sobre blanco para evitar fondos negros.
- Salida determinista: modo greedy por defecto (`do_sample=False` en Transformers, `temperature=0` en vLLM).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Digitalizacion de diagramas tecnicos: convertir esquemas CAD, planos y diagramas de ingenieria en SVG editables con temperatura baja (0-0,3) para preservar geometria y texto exactos, lo que permite su posterior edicion en herramientas vectoriales.
- Vectorizacion de logotipos y marcas: transformar imagenes de logotipos en SVG escalables y editables, aprovechando la preservacion de trazos finos y la gestion de transparencia del modelo.
- Conversion de graficos y charts a formato vectorial: redibujar graficos estadisticos como SVG para su inclusion en publicaciones o dashboards, manteniendo etiquetas y ejes legibles.
- Generacion de ilustraciones vectoriales: a partir de fotos o escenas naturales, producir SVG con estilos de trazo variados usando temperaturas de 0,5-0,8 para evitar bucles repetitivos.
- Automatizacion de pipelines de diseno: integrar el modelo en flujos que conviertan lotes de imagenes raster en SVG dentro de herramientas de diseno, gracias a su despliegue local y generacion en tiempo real.
- Prototipado rapido de assets web: generar iconos e ilustraciones SVG para interfaces web directamente desde bocetos o capturas, reduciendo el trabajo manual de vectorizacion.
- Investigacion en vision-language: usar el modelo como base para experimentos de compresion visual y generacion de secuencias largas con computo activo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,34B parametros totales en BF16, los pesos ocupan aproximadamente 6,7 GB, por lo que se necesita una GPU con al menos 8-10 GB de VRAM para margen de activaciones y contexto.
- GPU recomendadas: se requiere una GPU compatible con BF16; el modelo esta pensado para despliegue local en hardware compacto, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, dado el tamano de pesos (~6,7 GB en BF16) y los ~0,5B parametros activos por token.
- Opciones de despliegue: Transformers (torch 2.6.0, transformers 4.46.3) y vLLM.
- Latencia y throughput estimados: no se proporcionan cifras concretas; la model card afirma generacion en tiempo real mas alla de 10.000 tokens.
- Requisitos de entorno: x86-64 Linux, `uv`, driver NVIDIA compatible y GPU con soporte BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG (este fork) | 3,34B totales / ~0,5B activos | No disponible (>10.000 tokens de generacion) | Imagen a SVG, MoE | MIT | Hugging Face, ModelScope |
| baidu/Unlimited-SVG | No disponible | No disponible | Imagen a SVG, MoE | MIT | Hugging Face, ModelScope |
| Modelos frontier propietarios (GPT-6.2 Astra, Claude Fable 5.2) | No disponible | No disponible | Multimodal general | Propietaria | API |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado; en tareas de reconstruccion visual puede generar geometria o texto inexactos, especialmente en escenas complejas.
- Limitaciones de contexto o idioma: no se especifica la ventana de contexto maxima ni los idiomas soportados; la generacion esta optimizada para secuencias superiores a 10.000 tokens.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; el fork mantiene la licencia del modelo original.
- Caveats para produccion: requiere `trust_remote_code=True` para cargar el modelo; la inferencia esta documentada solo para x86-64 Linux con GPU NVIDIA BF16; el ajuste de temperatura es critico (temperaturas altas en diagramas tecnicos degradan la precision geometrica).
- Este repositorio es un fork independiente con 39 descargas y 0 likes; para produccion conviene evaluar el modelo original `baidu/Unlimited-SVG`.

## Enlaces

- Repositorio del fork: https://huggingface.co/nokkela-ai/Unlimited-SVG
- Modelo original: https://huggingface.co/baidu/Unlimited-SVG
- Codigo en GitHub: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
