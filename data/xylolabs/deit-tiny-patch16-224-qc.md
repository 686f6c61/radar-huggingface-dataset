# Xylolabs/deit-tiny-patch16-224-QC

## Resumen

`Xylolabs/deit-tiny-patch16-224-QC` es una compilación cuantizada en formato QNN context binary del modelo `facebook/deit-tiny-patch16-224`, un Vision Transformer (DeiT-Tiny) de 5,7 millones de parámetros para clasificación de imágenes en ImageNet-1K con entrada fija de `1x3x224x224`. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su propósito es ejecutar la inferencia directamente sobre la NPU Hexagon de SoCs Qualcomm (HTP v68 en el caso medido) mediante el backend `onnxruntime-qnn`.

El paquete no contiene un modelo nuevo entrenado desde cero, sino un artefacto de despliegue: un build estático `W8A16` (pesos en 8 bits, activaciones en 16 bits) compilado para el Hexagon Tensor Processor. En la placa QCS6490 DragonWing, en modo `burst`, alcanza 78,82 FPS con una latencia mediana de 12,686 ms y una similitud coseno de 0,995201 frente al modelo FP32 de referencia, con un binario de 13,66 MB.

Su relevancia es práctica: permite llevar un clasificador de imágenes estándar a dispositivos embebidos con NPU Qualcomm sin necesidad de recompilar ni de recurrir a la CPU, con un footprint muy reducido y una fidelidad numérica alta respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-Tiny, patch 16, 224x224) destilado de `facebook/deit-tiny-patch16-224` |
| Parametros totales | 5,7 M (modelo base DeiT-Tiny; no se indica recuento propio del binario) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija `1x3x224x224`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), build estático |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente textual) |
| Licencia | Apache-2.0 (heredada de `facebook/deit-tiny-patch16-224`) |
| Formato de pesos | QNN context binary (`.onnx` compilado para Hexagon HTP v68), gestionado con `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El modelo subyacente es DeiT-Tiny (`facebook/deit-tiny-patch16-224`), un transformer de visión con parches de 16x16 sobre imágenes de 224x224 píxeles, entrenado mediante destilación de conocimiento a partir de un modelo profesor (RegNet) sobre ImageNet-1K. Xylolabs no ha reentrenado el modelo: ha tomado los pesos publicados por Facebook AI y los ha convertido a un grafo ONNX y posteriormente a un contexto QNN compilado para el Hexagon Tensor Processor, con cuantización estática W8A16.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de ajuste adicionales. La innovación técnica del artefacto es el propio pipeline de compilación para NPU: un binario de 13,66 MB que se ejecuta en el HTP v68 en modo `burst` con 78,82 FPS y una mediana de 12,686 ms, manteniendo una similitud coseno de 0,995201 frente a la salida FP32.

## Capacidades

- Clasificación de imágenes en ImageNet-1K (1.000 clases) con entrada fija `1x3x224x224`.
- Inferencia acelerada en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución de un único forward pass estático por imagen; no hay procesamiento de secuencias ni contexto variable.
- No soporta tool calling, function calling ni agentes: es un clasificador de visión puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades más allá de la clasificación.
- Incluye un script de ejemplo (`run_edge_vision_qc.py`) y un fichero de evaluación (`deit-tiny-patch16-224_eval.npz`) para validar el binario en el dispositivo.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos con NPU Qualcomm: el binario W8A16 se ejecuta sobre el HTP v68 a 78,82 FPS, adecuado para cámaras industriales o IoT que necesitan etiquetar frames en tiempo real sin CPU.
- Control de calidad en línea de producción: con 12,686 ms de latencia mediana, el modelo puede inspeccionar piezas en una cinta transportadora a velocidad de vídeo (hasta ~78 imágenes por segundo) y descartar defectos por clase.
- Clasificación de residuos o materiales en robótica móvil: el bajo consumo y el footprint de 13,66 MB permiten integrarlo en drones o robots con SoC Qualcomm y alimentar políticas de manipulación.
- Filtrado previo en pipelines de visión: usar DeiT-Tiny como primera etapa para descartar frames irrelevantes antes de invocar modelos más pesados en el mismo dispositivo.
- Prototipado de visión en placas QCS6490 DragonWing: el paquete incluye script de ejecución y datos de evaluación, lo que facilita validar el rendimiento real antes de integrar el clasificador en un producto.
- Clasificación de imágenes en el borde para aplicaciones de privacidad: al ejecutarse localmente en la NPU, las imágenes no salen del dispositivo, útil en entornos sanitarios o de videovigilancia con requisitos de confidencialidad.
- Benchmarking de cuantización: el artefacto sirve como referencia para medir la pérdida de fidelidad (coseno 0,995201 frente a FP32) al compilar modelos de visión para Hexagon.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x224x224`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 13,66 MB | 78,82 FPS | 12,686 ms | 0,995201 |

No se han publicado en la información disponible resultados de precisión top-1/top-5 en ImageNet ni comparativas con otros modelos.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (el binario está compilado específicamente para esa arquitectura; no es portable a otras NPU sin recompilación).
- Placa de referencia medida: QCS6490 DragonWing.
- VRAM/RAM: no disponible; el binario ocupa 13,66 MB y se ejecuta en la NPU, por lo que la memoria del host es marginal.
- No cabe en GPU consumer ni en aceleradores no Qualcomm: el formato QNN context binary no es ejecutable en CUDA, ROCm ni CPU genérica.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn` con Python y `numpy`; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput medidos: 12,686 ms medianos y 78,82 FPS en el hardware indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Xylolabs/deit-tiny-patch16-224-QC` | 5,7 M (base DeiT-Tiny) | 1x3x224x224 | QNN context binary (W8A16) | Apache-2.0 | Compilado para Hexagon HTP v68; 78,82 FPS en QCS6490 |
| `facebook/deit-tiny-patch16-224` | 5,7 M | 1x3x224x224 | PyTorch / safetensors | Apache-2.0 | Modelo original en FP32; referencia de fidelidad |
| DeiT-Small (`facebook/deit-small-patch16-224`) | 22 M | 1x3x224x224 | PyTorch | Apache-2.0 | Mayor precisión a costa de más cómputo; no hay build QNN publicado en la información disponible |
| MobileNetV3 / EfficientNet-B0 | ~4-5 M | variable | ONNX / TFLite | Apache-2.0 / BSD | Alternativas CNN para el borde; no disponibles en formato QNN en la información proporcionada |

No se dispone de comparativas de precisión top-1 entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El binario está compilado para Hexagon HTP v68; no funcionará en otras versiones de HTP ni en GPUs o CPUs sin recompilación.
- La cuantización W8A16 introduce una pérdida de fidelidad frente a FP32 (coseno 0,995201); en clases poco representadas o imágenes fuera de distribución el impacto puede ser mayor.
- No se han publicado métricas de precisión top-1/top-5 en ImageNet para este build, por lo que no se puede cuantificar la degradación real de exactitud.
- Es un clasificador cerrado a 1.000 clases de ImageNet-1K; no admite prompts, texto ni clases personalizadas sin reentrenamiento.
- Entrada fija `1x3x224x224`: no soporta resolución variable ni lotes dinámicos en este build estático.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se debe conservar el fichero NOTICE con las atribuciones correspondientes.
- Riesgo de sesgos heredados del dataset ImageNet-1K y del modelo profesor utilizado en la destilación original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/deit-tiny-patch16-224-QC
- Modelo base: https://huggingface.co/facebook/deit-tiny-patch16-224
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencias (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face
