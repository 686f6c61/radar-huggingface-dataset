# suryatmodulus/Unlimited-SVG

## Resumen

Unlimited SVG Works es un modelo multimodal de tipo vision-language desarrollado por Baidu que convierte imagenes en graficos vectoriales SVG estructurados y editables. El modelo parte de la arquitectura DeepSeek-OCR y esta disenado para resolver el cuello de botella de la generacion de SVG complejos: un SVG detallado de una imagen puede superar los 10.000 tokens, un regimen de contexto largo donde los modelos grandes se vuelven lentos y prohibitivos. Unlimited SVG aborda el problema desde ambos extremos: comprime la imagen de entrada y reduce el coste de decodificacion.

Con 3.336.106.240 parametros totales y una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0.5B parametros por token, el modelo mantiene generacion en tiempo real mas alla de los 10.000 tokens. En la entrada, DeepEncoder comprime una imagen completa de 2048 x 2048 en solo 1024 tokens de vision, preservando texto pequeno, trazos finos y coordenadas espaciales exactas. Esto permite un despliegue local compacto en lugar de depender de APIs de modelos frontera.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors y soporte para Transformers y vLLM. Su relevancia actual radica en hacer practica la vectorizacion de imagenes complejas (diagramas, CAD, graficos, fotos) sobre hardware asequible, con un prefijo visual minimo y computo activo disperso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek-VL2 / DeepSeek-OCR con mezcla de expertos (MoE) |
| Parametros totales | 3.336.106.240 (aproximadamente 3.34B) |
| Parametros activos | aproximadamente 0.5B por token |
| Longitud de contexto | no disponible (soporta generaciones de mas de 10.000 tokens) |
| Tipos de cuantizacion | no disponible (inferencia documentada en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Entrada visual | imagenes de hasta 2048 x 2048, comprimidas a 1024 tokens de vision |
| Libreria | transformers (con trust_remote_code) |
| Tamano del repositorio | 6.7 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) en la que solo se activan aproximadamente 0.5B parametros por token, sobre un total de 3.34B. La innovacion principal reside en la combinacion de un prefijo visual muy reducido con un computo activo disperso: DeepEncoder comprime una imagen de 2048 x 2048 en 1024 tokens de vision, preservando detalles finos como texto pequeno, trazos finos y coordenadas espaciales exactas. Esta compresion reduce drasticamente el coste de atencion antes de que empiece la decodificacion.

La generacion de SVG se plantea como un regimen de contexto largo, con salidas que pueden superar los 10.000 tokens. El modelo sostiene generacion en tiempo real en ese horizonte, lo que hace practica la conversion de SVG complejos en un modelo local. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion figura como no disponible. La inferencia documentada usa atencion eager, BF16 y generacion greedy por defecto (do_sample=False en Transformers, temperature=0 en vLLM).

## Capacidades

- Conversion de imagenes a SVG estructurado y editable, incluyendo diagramas, graficos, CAD y fotografias.
- Procesamiento de imagenes de hasta 2048 x 2048 con reescalado del lado largo y centrado sobre lienzo gris, sin mosaico.
- Manejo de transparencias: los pixeles alfa se componen sobre blanco antes de la inferencia.
- Generacion de secuencias largas, superando los 10.000 tokens, con calidad mantenida en el tiempo.
- Control de temperatura orientado al tipo de imagen: valores bajos (0-0.3) para CAD, diagramas y graficos que exigen consistencia geometrica exacta; valores altos (0.5-0.8) para escenas naturales y fotos, evitando bucles repetitivos.
- Preservacion de texto pequeno, trazos finos y coordenadas espaciales exactas gracias a la compresion visual de DeepEncoder.
- Inferencia determinista mediante generacion greedy.
- Soporte de tool calling, function calling, agentes, vision adicional, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Vectorizacion de diagramas tecnicos y esquematicos: el modelo convierte planos y diagramas de bloques en SVG editables con temperatura baja (0-0.3), preservando la geometria exacta y las etiquetas de texto gracias a la compresion de 1024 tokens de vision.
- Conversion de graficos y charts a SVG: informes y paneles con ejes, leyendas y cifras pequenas se redibujan como vectores escalables, utiles para publicacion web y edicion posterior en herramientas vectoriales.
- Digitalizacion de planos CAD y dibujos de ingenieria: la capacidad de mantener coordenadas espaciales exactas permite obtener trazos vectoriales fieles a partir de capturas de planos, reduciendo el trabajo manual de retrazado.
- Ilustracion y rediseno de fotografias: con temperatura entre 0.5 y 0.8, el modelo genera trazos variados a partir de escenas naturales, util para crear ilustraciones vectoriales estilizadas o assets para diseno grafico.
- Generacion de iconos y recursos vectoriales: a partir de bocetos o imagenes de referencia, se obtienen SVG ligeros y editables que se integran en sistemas de diseno y pipelines de build web.
- Automatizacion de conversion por lotes en local: al activar solo aproximadamente 0.5B parametros por token y sostener generaciones de mas de 10.000 tokens en tiempo real, el modelo puede ejecutarse en un servidor con GPU BF16 para procesar catalogos de imagenes sin depender de APIs externas.
- Integracion en pipelines de documentacion tecnica: la conversion de capturas y figuras a SVG permite incrustar graficos vectoriales escalables en manuales y sitios estaticos, manteniendo la legibilidad del texto pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3.34B parametros totales en BF16, los pesos ocupan aproximadamente 6.7 GB; se recomienda al menos 12-16 GB de VRAM para margen de activaciones y contexto largo.
- GPU recomendadas: A100, H100 y GPUs con soporte BF16; el modelo se ha documentado para vLLM y Transformers.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090) en BF16, siempre que el contexto de generacion se ajuste.
- Opciones de despliegue: Transformers (con trust_remote_code, atencion eager y BF16) y vLLM (temperature=0 para generacion greedy).
- Latencia y throughput: la model card indica generacion en tiempo real mas alla de 10.000 tokens gracias a la activacion de aproximadamente 0.5B parametros por token; no se proporcionan cifras concretas de latencia ni throughput.
- Entorno: x86-64 Linux, driver NVIDIA compatible, `uv` para la instalacion de dependencias (torch 2.6.0, transformers 4.46.3, accelerate 1.16.0, entre otras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG Works | 3.34B totales, aproximadamente 0.5B activos (MoE) | no disponible (generaciones de mas de 10.000 tokens) | Imagen a SVG mediante DeepSeek-OCR y DeepEncoder | MIT | Hugging Face, ModelScope, GitHub |
| DeepSeek-OCR | no disponible | no disponible | OCR y comprension de documentos | no disponible | Hugging Face |
| DeepSeek-VL2 | no disponible | no disponible | Vision-language generalista | no disponible | Hugging Face |

La informacion disponible no incluye datos de rendimiento comparativo con estos u otros modelos de la misma categoria, por lo que la comparacion se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; en tareas de conversion fiel (CAD, diagramas, texto pequeno) conviene usar temperatura baja y verificar la geometria resultante.
- Bucles repetitivos: en escenas naturales y fotos, la temperatura baja puede provocar bucles; la model card recomienda valores de 0.5-0.8 en esos casos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada y los idiomas soportados no estan disponibles; la documentacion de inferencia esta en ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion y sin garantias; conviene revisar los terminos del codigo y los pesos en el repositorio.
- Requisitos de ejecucion: la inferencia documentada exige `trust_remote_code=True`, atencion eager y BF16, lo que limita el despliegue en entornos sin GPU compatible o con cuantizacion no documentada.
- Entrada visual: el modelo esta pensado para imagenes de hasta 2048 x 2048 con reescalado y centrado sobre lienzo gris; las transparencias deben componerse sobre blanco para evitar fondos negros.
- Madurez: el repositorio registra 27 descargas y 0 likes en el momento de la consulta, por lo que la validacion en produccion por parte de la comunidad es todavia limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/Unlimited-SVG
- Modelo original en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio en GitHub: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Twitter de Baidu: https://x.com/Baidu_Inc
