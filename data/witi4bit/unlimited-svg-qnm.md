# WiTi4Bit/Unlimited-SVG-qnm

## Resumen

Unlimited SVG Works es un modelo multimodal desarrollado por Baidu que convierte cualquier imagen en un grafico vectorial SVG estructurado y editable. El modelo se presenta como una solucion al cuello de botella de la generacion de SVG complejos, que a menudo supera los 10.000 tokens y penaliza a los modelos de gran tamano. Para ello combina un encoder visual (DeepEncoder) que comprime imagenes de 2048 x 2048 en solo 1024 tokens visuales, con una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0.5B parametros por token.

El modelo esta construido sobre DeepSeek-OCR y se distribuye como un checkpoint de 2.077.261.840 parametros totales en formato safetensors de 8 bits, con un tamano de repositorio de 2.1 GB. Su propuesta de valor es permitir la conversion de imagenes complejas a SVG en tiempo real incluso superando los 10.000 tokens de generacion, en un modelo compacto y desplegable localmente, en lugar de depender de APIs de modelos frontera.

La relevancia actual del modelo radica en su enfoque de eficiencia: prefijo visual minimo combinado con computo activo disperso, lo que hace practica la generacion de SVG de horizonte largo en hardware asequible. El modelo se publica bajo licencia MIT y esta disponible en Hugging Face y ModelScope, con una demo en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en DeepSeek-OCR, con encoder visual DeepEncoder |
| Parametros totales | 2.077.261.840 |
| Parametros activos | Aproximadamente 0.5B por token |
| Longitud de contexto | no disponible (soporta generacion de mas de 10.000 tokens) |
| Tipos de cuantizacion | 8 bits (checkpoint publicado); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Unlimited SVG se construye sobre DeepSeek-OCR y emplea una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0.5B parametros por token, lo que reduce el coste computacional por token generado. En la entrada, el componente DeepEncoder comprime una imagen completa de 2048 x 2048 en solo 1024 tokens visuales, preservando detalles finos como texto pequeno, trazos finos y coordenadas espaciales exactas. Esta compresion reduce drasticamente el prefijo visual antes de que comience la decodificacion.

En la decodificacion, la combinacion de un prefijo visual minimo y un computo activo disperso permite sostener la generacion en tiempo real mas alla de los 10.000 tokens, lo que hace viable la conversion de SVG complejos de horizonte largo en un modelo compacto desplegable localmente. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que estos datos se consideran no disponibles.

## Capacidades

- Generacion de graficos vectoriales SVG estructurados y editables a partir de imagenes.
- Conversion de imagenes complejas, incluyendo diagramas CAD, graficos, tablas y escenas naturales.
- Compresion de imagenes de alta resolucion (2048 x 2048) en 1024 tokens visuales preservando texto pequeno y trazos finos.
- Generacion de secuencias largas (mas de 10.000 tokens) en tiempo real gracias a la arquitectura MoE.
- Control de temperatura para ajustar el comportamiento: valores bajos (0-0.3) para geometria y texto exactos, valores altos (0.5-0.8) para escenas naturales y evitar bucles repetitivos.
- Inferencia determinista con decodificacion greedy por defecto.
- Soporte de inferencia con Transformers y vLLM.
- Capacidades multilingues: no disponible.

## Casos de uso

- Vectorizacion de diagramas tecnicos y CAD: el modelo puede convertir planos, esquemas y diagramas tecnicos en SVG editables manteniendo la geometria exacta, gracias a su capacidad de preservar coordenadas espaciales y trazos finos con temperatura baja.
- Digitalizacion de graficos y tablas: permite transformar graficos de barras, tartas y tablas de imagenes en SVG estructurados, util para reconstruir documentos escaneados o capturas en formatos vectoriales editables.
- Conversion de logotipos e iconos a vectores: a partir de imagenes raster de logotipos, el modelo genera SVG editables que pueden integrarse en flujos de diseno grafico, aprovechando la compresion de detalles finos del DeepEncoder.
- Generacion de ilustraciones vectoriales a partir de fotos: para escenas naturales y fotografias, con temperatura elevada (0.5-0.8) se obtienen trazos mas variados y creativos, adecuado para ilustracion y arte vectorial.
- Procesamiento por lotes en pipelines de diseno: al ser un modelo compacto con 0.5B parametros activos, puede desplegarse localmente y procesar lotes de imagenes en pipelines de conversion masiva a SVG sin depender de APIs externas.
- Edicion y reconstruccion de documentos: la conversion de capturas de documentos, graficos y esquemas a SVG editable facilita la reutilizacion y el retoque de contenido visual en flujos editoriales.
- Despliegue en entornos con recursos limitados: su naturaleza compacta y su licencia MIT permiten integraciones en herramientas de escritorio o servidores modestos para conversion de imagenes a SVG en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint publicado es de 8 bits y 2.1 GB en disco; en BF16 durante la inferencia se requiere espacio adicional. No se especifica una cifra exacta de VRAM en la informacion disponible.
- GPU recomendadas: se requiere una GPU compatible con BF16; la model card menciona "una GPU libre compatible con BF16" sin especificar modelos concretos.
- Cabe en GPU de consumo: no se confirma explicitamente, pero el tamano compacto del modelo (2.077 millones de parametros totales, 0.5B activos) sugiere que podria caber en GPU de consumo con suficiente memoria; no disponible como dato confirmado.
- Opciones de despliegue: Transformers (version 4.46.3 con trust_remote_code) y vLLM.
- Latencia y throughput estimados: la model card afirma generacion en tiempo real mas alla de 10.000 tokens, pero no se proporcionan cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited SVG (Baidu) | 2.077M totales, ~0.5B activos | no disponible (generacion >10.000 tokens) | Imagen a SVG con MoE y DeepEncoder | MIT | Hugging Face, ModelScope |
| DeepSeek-OCR | no disponible | no disponible | Base sobre la que se construye Unlimited SVG | no disponible | no disponible |
| GPT-6.2 Astra / Claude Fable 5.2 (mencionados) | no disponible | no disponible | APIs frontera para generacion de SVG | no disponible | APIs comerciales |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: en la generacion de SVG puede producir geometrias o elementos inexistentes en la imagen original; la model card recomienda temperatura baja para preservar la consistencia exacta en diagramas y texto.
- Limitacion de contexto: no se especifica la longitud maxima de contexto; aunque soporta generacion de mas de 10.000 tokens, no se detalla el limite exacto.
- Limitacion de idioma: no se especifican los idiomas soportados.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no obstante, conviene revisar los terminos de los componentes base (DeepSeek-OCR) si los hubiera.
- Caveat para produccion: la inferencia requiere `trust_remote_code=True` y codigo personalizado, lo que implica revisar el codigo remoto antes de desplegarlo. Ademas, la model card recomienda manejar imagenes con canal alfa componiendolas sobre blanco para evitar fondos negros.
- El modelo esta orientado especificamente a la conversion imagen a SVG; no se documentan capacidades generales de texto, razonamiento o tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WiTi4Bit/Unlimited-SVG-qnm
- Modelo original en Hugging Face: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub: https://github.com/baidu/Unlimited-SVG
- Modelo en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Twitter de Baidu: https://x.com/Baidu_Inc
