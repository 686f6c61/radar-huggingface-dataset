# neonmedia/birefnet-portrait-webgpu

## Resumen

BiRefNet-portrait-webgpu es una reescritura del grafo ONNX en precisión FP16 del modelo BiRefNet-portrait, optimizada para ejecutarse en navegadores mediante WebGPU. Lo publica el usuario neonmedia partiendo de la conversión ONNX de onnx-community y de los pesos originales de ZhengPeng7/BiRefNet-portrait, un modelo de segmentación de retratos desarrollado por Peng Zheng y colaboradores dentro del proyecto BiRefNet. No se reentrena ni se modifican los pesos: el trabajo consiste íntegramente en una transformación del grafo computacional para sortear las restricciones del backend WebGPU.

El problema que resuelve es la incompatibilidad entre los grafos ONNX exportados habitualmente y las limitaciones de WebGPU en el navegador, en particular el límite de ocho storage buffers por operación y la ausencia de soporte eficiente para operaciones con índices int64. La reescritura reduce el número de nodos de 21.968 a 6.409 mediante constant folding, descompone las operaciones Concat y Split en árboles que respetan el límite de buffers, sustituye cadenas Sum por Add y convierte la aritmética de índices GatherND con int64 a Gather con int32.

Es relevante para desarrolladores que necesitan eliminar fondos de retratos directamente en el cliente, sin enviar imágenes a un servidor, con la consiguiente mejora en privacidad y latencia. El modelo opera a resolución fija de 1024x1024 píxeles, con pesos en FP16 y entradas y salidas en float32, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (segmentación de imagen con atención bilateral, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1024x1024) |
| Tipos de cuantizacion | FP16 (pesos), I/O en float32 con keep_io_types=True |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnx/model_fp16.onnx, 520.175.713 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente, BiRefNet-portrait, es una red de segmentación de imagen basada en la arquitectura BiRefNet, que emplea atención bilateral para combinar representaciones de alto nivel semántico con detalles de baja frecuencia espacial, orientada a la extracción de máscaras de alta calidad en retratos. Esta versión concreta no introduce cambios en los pesos ni en el entrenamiento: hereda íntegramente los pesos de ZhengPeng7/BiRefNet-portrait y solo modifica la representación del grafo.

La innovación técnica reside en la reescritura del grafo ONNX siguiendo el parche WebGPU de wonfy (MIT). Se aplican cuatro transformaciones principales: constant folding, que reduce el grafo de 21.968 a 6.409 nodos; descomposición de Concat y Split en árboles que garantizan como máximo siete storage buffers por operación, por debajo del límite de ocho de WebGPU; sustitución de cadenas de Sum por cadenas de Add; y conversión de la aritmética de índices basada en GatherND con int64 a Gather con int32, eliminando por completo las operaciones int64. Los pesos se almacenan en FP16 mientras la interfaz de entrada y salida permanece en float32.

La interfaz de E/S es fija: entrada input_image de tipo float32 con forma [1, 3, 1024, 1024] en RGB normalizado con media ImageNet [0.485, 0.456, 0.406] y desviación [0.229, 0.224, 0.225]; salida output_image de tipo float32 con forma [1, 1, 1024, 1024] que representa logits, de modo que la máscara alfa se obtiene aplicando sigmoid sobre la salida.

## Capacidades

- Segmentación de retratos y eliminación de fondo sobre imágenes RGB de 1024x1024 píxeles.
- Generación de máscaras alfa de alta resolución como logits, con conversión a probabilidad mediante sigmoid.
- Ejecución en navegador mediante WebGPU, sin necesidad de backend remoto.
- Compatibilidad con el ecosistema ONNX Runtime Web y otros runtimes que soporten WebGPU.
- Procesamiento de un único fotograma por inferencia (batch fijo de 1).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo nativo.

## Casos de uso

- Eliminación de fondo en aplicaciones web de edición fotográfica: el modelo se ejecuta en el navegador del usuario mediante WebGPU, de modo que la imagen no abandona el dispositivo y se preserva la privacidad del retrato.
- Herramientas de videollamada y webcams virtuales: permite sustituir el fondo en tiempo real en el cliente, aprovechando la aceleración por GPU del navegador sin depender de un servicio en la nube.
- Generación de avatares y fotos de perfil: la máscara alfa de 1024x1024 facilita el recorte preciso de retratos para su composición sobre fondos corporativos o creativos.
- Preprocesamiento en pipelines de visión por computador: la máscara generada puede alimentar etapas posteriores de segmentación, reconocimiento facial o análisis de imagen en aplicaciones de investigación.
- Aplicaciones de realidad aumentada y filtros: integración en experiencias web que requieren separar la figura humana del fondo en tiempo real dentro del navegador.
- Edición por lotes en herramientas de diseño: procesamiento local de colecciones de retratos sin coste de servidor ni transferencia de datos, gracias a la licencia MIT y al formato ONNX portable.
- Prototipado rápido de demos de segmentación: al cargarse como grafo ONNX en el navegador, permite validar flujos de segmentación sin infraestructura de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo ONNX pesa aproximadamente 520 MB en FP16; en ejecución con WebGPU la memoria la gestiona la GPU del navegador, y se recomienda disponer de al menos 1-2 GB de memoria gráfica libre para el modelo y los buffers intermedios.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada); para un rendimiento fluido se aconsejan GPU dedicadas recientes de NVIDIA, AMD o Apple Silicon.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de aproximadamente 0,5 GB en FP16, es apto para GPU de consumo con soporte WebGPU.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en el navegador; también puede ejecutarse con otros runtimes ONNX compatibles fuera del navegador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| neonmedia/birefnet-portrait-webgpu | no disponible | 1024x1024 fijo | ONNX FP16 | MIT | Segmentación de retratos en navegador vía WebGPU |
| ZhengPeng7/BiRefNet-portrait | no disponible | 1024x1024 fijo | PyTorch | MIT | Modelo original de segmentación de retratos |
| onnx-community/BiRefNet-portrait-ONNX | no disponible | 1024x1024 fijo | ONNX | MIT | Conversión ONNX estándar, sin optimización WebGPU |
| wonfy/BiRefNet-ONNX-webgpu | no disponible | 1024x1024 fijo | ONNX | MIT | Parche WebGPU que sirve de base metodológica |

## Limitaciones y advertencias

- El modelo está especializado en retratos; su rendimiento en otros tipos de imagen (paisajes, objetos, escenas) no está garantizado.
- La entrada es de resolución y forma fijas (1x3x1024x1024), por lo que requiere redimensionar y normalizar previamente cualquier imagen.
- La salida son logits, no una máscara binaria; es necesario aplicar sigmoid y un umbral para obtener la máscara final.
- Al no reentrenarse, hereda los sesgos y limitaciones del modelo original BiRefNet-portrait, incluidos posibles fallos en bordes finos, cabello o fondos complejos.
- No se han publicado métricas de calidad ni benchmarks específicos de esta reescritura; el rendimiento numérico debería validarse contra el modelo original antes de usarlo en producción.
- El soporte de WebGPU varía según navegador y sistema operativo, lo que puede limitar su disponibilidad en entornos antiguos o dispositivos sin aceleración gráfica compatible.
- La licencia MIT permite uso comercial, pero conviene conservar la atribución a los autores originales (Peng Zheng et al.) y a la metodología de reescritura (wonfy).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de máscaras incorrectas en imágenes no retratísticas o de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neonmedia/birefnet-portrait-webgpu
- Modelo base original: https://huggingface.co/ZhengPeng7/BiRefNet-portrait
- Repositorio BiRefNet en GitHub: https://github.com/ZhengPeng7/BiRefNet
- Conversión ONNX de partida: https://huggingface.co/onnx-community/BiRefNet-portrait-ONNX
- Parche WebGPU de referencia: https://huggingface.co/wonfy/BiRefNet-ONNX-webgpu
