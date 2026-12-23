# Thuul/birefnet-lite-coreml

## Resumen

Thuul/birefnet-lite-coreml es una conversión a CoreML del modelo BiRefNet_lite de ZhengPeng7, orientada a ejecutarse íntegramente en la Apple Neural Engine. Resuelve el problema de segmentación dicotómica de imágenes de alta resolución: localiza el sujeto principal de una fotografía y devuelve una máscara utilizable para eliminar el fondo. La conversión mantiene los pesos originales sin reentrenamiento y los almacena en float16, con una entrada fija de 1024 x 1024 píxeles.

El interés actual de esta ficha radica en que permite ejecutar un modelo de segmentación de calidad en hardware Apple consumer (Mac con chip M-series) con una latencia de aproximadamente 0,31 s por imagen en un M4 Max, sin necesidad de GPU dedicada ni de infraestructura en la nube. Es una pieza práctica para pipelines locales de edición fotográfica, generación de recortes y preprocesado de imágenes en aplicaciones de escritorio macOS.

La arquitectura subyacente es BiRefNet (Bilateral Reference Network), con backbone Swin Transformer, y la conversión reescribe la convolución deformable como muestreo bilineal seguido de convolución para que CoreML pueda compilarla. La licencia es MIT, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (Bilateral Reference Network) con backbone Swin Transformer; convolución deformable reescrita como muestreo bilineal + convolución para CoreML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 1024 x 1024 píxeles) |
| Tipos de cuantizacion | pesos en float16; cómputo mayoritariamente en float16 |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | CoreML compilado (`birefnet-lite.mlmodelc`); repo de 0,1 GB |
| Entrada | float32 `[1, 3, 1024, 1024]`, RGB, redimensionado bilineal, normalización ImageNet |
| Salida | float32 `[1, 1, 1024, 1024]` de logits; aplicar sigmoide para obtener la máscara |
| Requisitos de sistema | macOS 15 o superior; probado solo en macOS 26.7.1 |
| Modelo base | ZhengPeng7/BiRefNet_lite (revisión `2ae66b9b`) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación dicotómica de alta resolución que combina un backbone Swin Transformer con módulos de referencia bilateral para refinar los bordes de la máscara. La conversión de Thuul no modifica los pesos ni realiza entrenamiento adicional: parte de `model.safetensors` de la revisión `2ae66b9b` (SHA-256 `4417d89795250e698c3cb0ae8df15743810065f646f48a694fdfa7ca052d0815`) y reescribe la red para que CoreML pueda ejecutarla.

Los cambios técnicos de la conversión son tres: sustituir la convolución deformable (no soportada por CoreML) por muestreo bilineal seguido de convolución; almacenar los pesos en float16 y computar mayoritariamente en float16; y fijar la entrada a una imagen de 1024 x 1024 por inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que el modelo original es de visión y la model card de esta conversión no lo detalla.

## Capacidades

- Segmentación dicotómica de imágenes: identifica el sujeto principal y genera una máscara de primer plano.
- Eliminación de fondo: la máscara resultante se aplica como canal alfa para producir recortes con transparencia.
- Generación de máscaras a resolución 1024 x 1024, reescalables a la resolución original de la imagen.
- Ejecución completa en la Apple Neural Engine (todas las operaciones).
- Inferencia local en macOS sin dependencia de servicios en la nube.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Eliminación de fondo en aplicaciones de escritorio macOS: el modelo se integra como paso de preprocesado que devuelve una máscara alfa en aproximadamente 0,31 s por imagen en un M4 Max, adecuado para flujos interactivos de edición fotográfica.
- Generación de recortes para catálogos de producto: procesar lotes de fotografías de producto en local para obtener imágenes con fondo transparente sin subir datos a la nube, aprovechando la licencia MIT y la ejecución en Neural Engine.
- Preprocesado para pipelines de visión por computador: usar la máscara como entrada para modelos posteriores de clasificación, generación o composición, reduciendo el ruido de fondo antes de la inferencia.
- Edición de vídeo cuadro a cuadro en macOS: con 0,31 s por imagen, es viable procesar secuencias cortas o fotogramas clave en local para sustituir fondos.
- Herramientas de diseño y composición: generar máscaras de sujeto para operaciones de recorte, reencuadre o collage en aplicaciones nativas de macOS.
- Prototipado e investigación en segmentación: servir como referencia local de BiRefNet_lite para comparar resultados frente a la versión PyTorch sin necesidad de GPU dedicada.
- Automatización de flujos documentales con imágenes: extraer el sujeto de fotografías escaneadas o capturadas para tareas de archivado y organización.

## Benchmarks y rendimiento

Los datos medidos por el autor de la conversión en un Apple M4 Max con macOS 26.7.1 (máquina ocupada con otras tareas) son los siguientes:

| Metrica | Valor |
|---|---|
| Operaciones en Neural Engine | todas |
| Tiempo por imagen (Neural Engine) | aproximadamente 0,31 s |
| Diferencia media frente al original en PyTorch (float32) | 0,18 de 255 niveles de máscara sobre 16 imágenes |
| Peor imagen en la comparación anterior | 0,81 de 255 niveles |
| Solapamiento de máscara (15 imágenes con sujeto) | 13 imágenes con IoU > 0,988 |
| Dos casos más difíciles | violín que llena el encuadre: 0,974; cabello finamente dibujado: 0,983 |

No se han publicado resultados de benchmarks estándar (por ejemplo, DIS5K, MMLU o similares) en la información disponible. Los únicos datos de rendimiento son los medidos por el autor de la conversión frente a la versión PyTorch del modelo original.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa 0,1 GB; el modelo compilado se ejecuta en la Neural Engine de chips Apple M-series, por lo que la memoria necesaria es reducida y no se dispone de una cifra exacta de consumo.
- GPU recomendadas: Apple M-series con Neural Engine (probado en M4 Max). No se ha probado en otros Mac según la model card.
- Compatibilidad con GPU consumer: no aplica a GPU NVIDIA/AMD; el formato CoreML está orientado a hardware Apple.
- Sistema operativo: macOS 15 o superior; probado únicamente en macOS 26.7.1.
- Opciones de despliegue: CoreML (`coremltools`, `CompiledMLModel` con `ct.ComputeUnit.CPU_AND_NE`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de visión en formato CoreML.
- Latencia: aproximadamente 0,31 s por imagen en M4 Max con la Neural Engine.
- Primera carga: la compilación inicial para la Neural Engine puede tardar un minuto o más; macOS cachea el resultado y las cargas posteriores tardan segundos.
- Throughput: no disponible de forma explícita; derivado de la latencia, del orden de 3 imágenes por segundo en M4 Max.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Thuul/birefnet-lite-coreml | Segmentación (CoreML) | no disponible | 1024 x 1024 fijo | ~0,31 s/imagen en M4 Max; diferencia media 0,18/255 frente a PyTorch | MIT | Hugging Face, formato CoreML |
| ZhengPeng7/BiRefNet_lite | Segmentación (PyTorch) | no disponible | alta resolución (variable) | Referencia original en float32 | MIT | Hugging Face, PyTorch |
| BiRefNet (versión completa) | Segmentación (PyTorch) | no disponible | alta resolución | No disponible en esta información | MIT | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparativos con otros modelos de segmentación (por ejemplo, U2-Net o SAM) en la información proporcionada, por lo que la comparativa se limita al modelo base y a la versión completa de BiRefNet.

## Limitaciones y advertencias

- No se ha probado con fotografías de personas ni en Mac distintos del M4 Max utilizado por el autor.
- El modelo puede fallar al detectar el sujeto o conservar partes del fondo, igual que el modelo original.
- Los casos más difíciles documentados (un violín que llena el encuadre y cabello finamente dibujado) reducen el solapamiento a 0,974 y 0,983 respectivamente.
- La entrada está fijada a 1024 x 1024; las imágenes de otras resoluciones deben redimensionarse y la máscara reescalarse después, lo que puede introducir pérdida de detalle en bordes finos.
- Requiere macOS 15 o superior y solo se ha validado en macOS 26.7.1; el comportamiento en versiones anteriores o en hardware Apple distinto no está verificado.
- La primera carga implica compilación para la Neural Engine y puede tardar más de un minuto.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero el autor original advierte de que algunos datasets de entrenamiento son solo para uso no comercial o de investigación. Esa evaluación es del autor y no constituye asesoramiento legal; conviene revisar el README de BiRefNet antes de un uso comercial.
- Los avisos de copyright de BiRefNet (ZhengPeng, 2024) y de Swin Transformer (Microsoft Corporation) deben conservarse en toda copia.
- Al ser un modelo de visión, no tiene capacidades de texto, tool calling ni multilingües; no debe evaluarse con métricas de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thuul/birefnet-lite-coreml
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Revisión del modelo base usada en la conversión: https://huggingface.co/ZhengPeng7/BiRefNet_lite/tree/2ae66b9b0d60c56f52edeb37328a1fa5e425bfcc
- Código original: https://github.com/ZhengPeng7/BiRefNet
- README de BiRefNet (licencia y datasets): https://github.com/ZhengPeng7/BiRefNet#readme
- Paper: https://arxiv.org/abs/2401.03407
- Swin Transformer: https://github.com/microsoft/Swin-Transformer
