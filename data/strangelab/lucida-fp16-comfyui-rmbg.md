# strangelab/Lucida-FP16-ComfyUI-RMBG

## Resumen

Lucida-FP16-ComfyUI-RMBG es una redistribución cuantizada a FP16 del modelo de segmentación de imagen Lucida (egeorcun/lucida), publicada por el usuario strangelab. No es un modelo nuevo entrenado desde cero, sino un empaquetado optimizado de los pesos de Lucida en precisión float16 con los buffers enteros preservados, pensado para su uso directo en el nodo BiRefNet (RMBG) de la extensión ComfyUI-RMBG. El objetivo es reducir el tamaño de descarga manteniendo paridad de salida píxel a píxel con el modelo original.

El paquete ocupa 444,5 MB frente a los 884,9 MB del fichero original instalado, lo que supone una reducción del 49,8 %. Según la model card, en las 18 imágenes de prueba del conjunto de ComfyUI-RMBG la salida RGBA fue idéntica a la del Lucida original, incluyendo objetos transparentes y controles opacos. La arquitectura subyacente es BiRefNet, una red de segmentación de imagen de alta resolución orientada a la eliminación de fondos y a la generación de máscaras alfa (alpha matting).

Es relevante para flujos de trabajo de edición de imagen y generación de máscaras en ComfyUI, especialmente en entornos con recursos limitados como Apple silicon con Metal, donde el ahorro de espacio y la precisión FP16 son ventajosos. La licencia es MIT, lo que facilita su integración en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (red de segmentación de imagen de alta resolución) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP16 (float16) con buffers enteros preservados |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + Lucida.safetensors) |

## Arquitectura y entrenamiento

El modelo base es Lucida, construido sobre la arquitectura BiRefNet, una red neuronal convolucional/transformer diseñada para segmentación de imagen de alta resolución y generación de máscaras alfa con bordes finos. BiRefNet se caracteriza por su capacidad de procesar imágenes a resolución completa mediante módulos de atención bidireccional y refinamiento progresivo, lo que permite separar objetos del fondo con precisión subpíxel, incluyendo detalles como cabello, transparencias y bordes difusos.

Esta versión concreta no introduce cambios arquitectónicos ni reentrenamiento: es una conversión de precisión de los pesos de Lucida a FP16, conservando los buffers enteros en su tipo original. La model card indica que el nodo ComfyUI-RMBG ya ejecuta Lucida en FP16, por lo que este paquete simplemente almacena los pesos en esa misma precisión, sin pérdida de calidad en la inferencia. No se dispone de información sobre el dataset de entrenamiento original de Lucida ni sobre el número de tokens o imágenes utilizadas, ya que esa información corresponde al modelo base y no se detalla en la model card proporcionada.

## Capacidades

- Eliminación de fondos de imágenes con generación de máscara alfa (canal de transparencia).
- Segmentación de imagen de alta resolución con bordes finos (alpha matting).
- Generación de máscaras alfa para objetos con transparencias (cristal, humo, etc.).
- Producción de salida RGBA con canal alfa correcto, verificada píxel a píxel contra el modelo original.
- Integración directa en el nodo BiRefNet (RMBG) de ComfyUI-RMBG.
- Compatibilidad con flujos de trabajo de ComfyUI para edición y composición de imagen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión/segmentación).

## Casos de uso

- Eliminación de fondos en lote para catálogos de producto: el modelo genera máscaras alfa precisas que permiten recortar productos y colocarlos sobre fondos neutros o transparentes, con salida RGBA lista para composición.
- Generación de máscaras para edición fotográfica en ComfyUI: se integra en el nodo BiRefNet (RMBG) para producir máscaras de selección que alimentan pipelines de retoque, sustitución de fondo o composición multicapa.
- Preparación de assets para diseño gráfico: la salida con canal alfa transparente permite exportar recortes directamente a herramientas de diseño sin postprocesado manual.
- Segmentación de objetos transparentes (cristal, botellas, humo): la model card verifica paridad de salida en imágenes con transparencias, lo que lo hace adecuado para casos donde otros modelos fallan en el canal alfa.
- Automatización de flujos de postproducción en vídeo o imagen fija: al ejecutarse dentro de ComfyUI, puede encadenarse con otros nodos para procesar secuencias de imágenes de forma programática.
- Despliegue en entornos con recursos limitados (Apple silicon con Metal): el tamaño reducido (444,5 MB) y la precisión FP16 facilitan su uso en equipos consumer sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

La model card proporciona datos de comparación entre el fichero original y esta versión FP16, medidos en Apple silicon Metal con el nodo BiRefNet de ComfyUI-RMBG:

| Metrica | Lucida original (stock) | Lucida FP16 (este paquete) |
|---|---|---|
| Tamano del fichero instalado | 884,9 MB | 444,5 MB |
| Reduccion de tamano | — | 49,8 % |
| Imagenes con salida RGBA identica | — | 18/18 |

No se han publicado resultados de benchmarks estándar (mIoU, F1, etc.) en la información disponible. Los datos anteriores solo reflejan tamaño y paridad de salida, no calidad absoluta de segmentación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del fichero de pesos es de 444,5 MB, por lo que la huella en memoria es moderada y cabe en GPUs consumer con 4-6 GB de VRAM.
- GPU recomendadas: no especificadas en la model card; el test de referencia se realizó en Apple silicon con Metal (no en GPU NVIDIA).
- Cabe en GPU consumer: sí, por el tamaño reducido de los pesos (444,5 MB en FP16).
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-RMBG (nodo BiRefNet/RMBG). La model card indica que para flujos nativos de RemoveBackground o Transformers se deben usar los pesos documentados por el autor original, no este paquete.
- Latencia y throughput: no disponibles. El test reportado mide tamaño de descarga y paridad de píxeles, no velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lucida-FP16-ComfyUI-RMBG (este) | no disponible | no aplica | MIT | Hugging Face (38 descargas) | Empaquetado FP16 de Lucida para ComfyUI-RMBG |
| egeorcun/lucida (original) | no disponible | no aplica | no disponible en la informacion | Hugging Face | Modelo base sin cuantizar; mayor tamano (884,9 MB instalado) |
| BiRefNet_HR (ZhengPeng7) | no disponible | no aplica | no disponible en la informacion | Hugging Face | Arquitectura BiRefNet de alta resolucion referenciada por la model card |

No se dispone de datos de rendimiento comparativo (mIoU, F1) entre estos modelos en la información proporcionada, por lo que la comparativa se limita a tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un empaquetado cuantizado, no un modelo nuevo: su calidad depende enteramente del modelo base Lucida; no mejora ni altera las capacidades de segmentación.
- La paridad de salida se verificó en 18 imágenes concretas del conjunto de prueba de ComfyUI-RMBG; no hay garantía de paridad píxel a píxel en todos los casos posibles.
- Dirigido específicamente al nodo BiRefNet (RMBG) de ComfyUI-RMBG; para flujos nativos de RemoveBackground o Transformers se deben usar los pesos del autor original.
- No se han publicado métricas estándar de segmentación (mIoU, F1, etc.) en la información disponible.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada; al ser un modelo de segmentación, el riesgo se traduce en máscaras incorrectas en imágenes fuera de distribución.
- Limitaciones de idioma: no aplica (modelo de imagen sin procesamiento de lenguaje).
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia del modelo base Lucida (no confirmada en la información disponible) antes de redistribuir.
- El repositorio tiene pocas descargas (38) y ningún "like", lo que sugiere validación comunitaria limitada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/strangelab/Lucida-FP16-ComfyUI-RMBG
- Modelo base Lucida: https://huggingface.co/egeorcun/lucida
- Arquitectura BiRefNet: https://huggingface.co/ZhengPeng7/BiRefNet_HR
- Repositorio ComfyUI-RMBG: https://github.com/1038lab/ComfyUI-RMBG
- Nodo nativo ComfyUI-RMBG (sección Lucida): https://github.com/1038lab/ComfyUI-RMBG#lucida
- Pesos BiRefNet para ComfyUI-RMBG: https://huggingface.co/1038lab/BiRefNet
- Datos de benchmark y setup de prueba: benchmark.json (referenciado en la model card, dentro del repositorio)
