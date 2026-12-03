# subhashhhhhh/lumen-sky

## Resumen

Lumen Sky es un modelo de segmentación de cielo (sky segmentation) empaquetado en formato LiteRT/TFLite para su ejecución en dispositivos móviles. Lo publica el desarrollador subhashhhhhh como componente del editor de fotos de su aplicación Lumen, y su función es generar una máscara de probabilidad por píxel que indica qué zonas de una imagen corresponden al cielo. Es, por tanto, una herramienta de visión por computador especializada y de un solo propósito, no un modelo generativo de propósito general.

El modelo es una conversión de los pesos de U²-Net entrenados por xiongzhu666 para segmentación de cielo, partiendo del ONNX publicado en el repositorio JianyuanWang/skyseg. La arquitectura subyacente es U²-Net (Qin et al., 2020), una red con estructura U anidada diseñada para detección de objetos salientes, aquí reutilizada para la tarea específica de separar el cielo del resto de la escena. Solo se conserva la salida fusionada de la red.

Su relevancia práctica radica en el despliegue: un fichero de 88 MB con pesos en coma flotante de 16 bits que infiere en unos 99 ms sobre la GPU de un Snapdragon 7 Gen 1 y en 1,1 s sobre 4 hilos de CPU. Eso lo hace apto para edición fotográfica en tiempo real en teléfonos, sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U²-Net (nested U-structure), salida fusionada únicamente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 320×320×3) |
| Tipos de cuantizacion | pesos en coma flotante de 16 bits (fp16); conversión fp32 verificada |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | MIT (pesos) |
| Formato de pesos | LiteRT / TFLite (`sky.tflite`, 88 MB) |

## Arquitectura y entrenamiento

La red es U²-Net, presentada por Qin et al. en "U²-Net: Going Deeper with Nested U-Structure for Salient Object Detection" (Pattern Recognition, 2020). Se trata de una arquitectura encoder-decoder con bloques residuales U anidados (RSU) que permite capturar contexto multiescala sin un backbone preentrenado pesado. En este caso, los pesos proceden del entrenamiento específico para segmentación de cielo de xiongzhu666 y se han convertido desde el ONNX de JianyuanWang/skyseg.

La conversión se realizó con `litert-torch` siguiendo la cadena ONNX → onnxsim → onnx2torch con redimensionados de tamaño fijo. El autor verifica que la conversión fp32 coincide exactamente con el original, que los pesos de 16 bits alteran la salida como máximo 0,001 en CPU y que ningún píxel cruza el umbral de 0,5. La normalización ImageNet está integrada dentro del modelo, de modo que la entrada se acepta como RGB float32 en rango 0–255. No se documentan en la información disponible el número de tokens de entrenamiento ni detalles del dataset más allá de la tarea de segmentación de cielo.

## Capacidades

- Segmentación semántica de cielo: produce una máscara de probabilidad por píxel (0–1) sobre una entrada RGB de 320×320.
- Salida de un único canal (`1×320×320×1`) en coma flotante de 32 bits.
- Inferencia en dispositivo (on-device) sin conexión a red.
- Aceleración por GPU móvil vía LiteRT 2 con fp16, y ejecución en CPU multihilo como alternativa.
- Normalización ImageNet incorporada, lo que simplifica la integración en pipelines de preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.

## Casos de uso

- Edición fotográfica en aplicaciones móviles: sustituir el cielo de una foto por otro mediante una máscara precisa, aprovechando la inferencia de ~99 ms en GPU móvil para una experiencia casi interactiva.
- Ajuste selectivo de exposición y color del cielo: aplicar curvas o filtros solo a la región del cielo usando la máscara de probabilidad como canal alfa.
- Composición y reemplazo de horizonte: combinar la máscara con técnicas de blending para insertar cielos nuevos en fotos de paisaje.
- Preprocesado en pipelines de visión: generar máscaras de cielo como entrada para modelos posteriores de estimación de iluminación, balance de blancos o detección de escena.
- Procesamiento por lotes en servidor ligero: al ser un TFLite de 88 MB, puede ejecutarse en CPU multihilo (1,1 s por imagen en 4 hilos) para tareas de etiquetado o curado de datasets.
- Aplicaciones de realidad aumentada: segmentar el cielo en tiempo real para superponer efectos meteorológicos o gráficos solo en esa región.
- Herramientas de recorte automático: usar la máscara para generar recortes centrados en el cielo o para validar la composición de una imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas de latencia: 99 ms en GPU de clase Snapdragon 7 Gen 1 (LiteRT 2, fp16) y 1,1 s en 4 hilos de CPU. También indica que la conversión fp16 desvía la salida como máximo 0,001 respecto al original en CPU y que ningún píxel cambia de lado del umbral 0,5.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero pesa 88 MB; la huella en memoria es reducida y cabe holgadamente en dispositivos móviles.
- GPU recomendadas: GPU integrada de clase Snapdragon 7 Gen 1 o superior para el modo acelerado (99 ms); no se documentan requisitos para GPU de escritorio.
- CPU: funciona en 4 hilos con latencia de 1,1 s por imagen.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) y en la mayoría de teléfonos, aunque el modelo está pensado para LiteRT en dispositivo.
- Opciones de despliegue: LiteRT/TFLite (runtime nativo para Android y otros), con soporte de delegados GPU y CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~99 ms/imagen en GPU móvil y ~1,1 s/imagen en 4 hilos de CPU según el autor.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lumen Sky (este) | Segmentación de cielo | 320×320×3 | TFLite fp16 | MIT | 88 MB, 99 ms en GPU móvil |
| U²-Net original (Qin et al.) | Detección de objetos salientes | variable | PyTorch | MIT (código) | Modelo base genérico, no especializado en cielo |
| JianyuanWang/skyseg | Segmentación de cielo | no disponible | ONNX | no disponible en la información | Origen del ONNX del que deriva este modelo |
| xiongzhu666 Sky-Segmentation | Segmentación de cielo | no disponible | no disponible | MIT | Entrenamiento original de los pesos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo propósito: solo segmenta cielo; no realiza otras tareas de visión ni generación.
- Entrada de tamaño fijo 320×320: imágenes de otra resolución deben redimensionarse, lo que puede degradar la precisión en detalles finos.
- Rendimiento dependiente de la escena: cielos con nubes complejas, atardeceres, vegetación que invade el encuadre o reflexiones pueden generar máscaras imprecisas.
- No hay datos publicados de sesgos, robustez ni evaluación cuantitativa (IoU, F1) en la información disponible.
- Licencia MIT para los pesos, lo que permite uso comercial, pero conviene revisar las atribuciones de U²-Net y de los pesos originales de xiongzhu666.
- La cuantización fp16 introduce una desviación máxima de 0,001 en la salida; para aplicaciones que requieran precisión estricta, considerar la versión fp32.
- No aplica a texto, código ni razonamiento; cualquier caso de uso que requiera esas capacidades queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/subhashhhhhh/lumen-sky
- Repositorio Lumen (app del autor): https://github.com/subhashhhhhh/Lumen
- Entrenamiento original de pesos de cielo (xiongzhu666): https://github.com/xiongzhu666/Sky-Segmentation-and-Post-processing
- ONNX de origen (JianyuanWang/skyseg): https://huggingface.co/JianyuanWang/skyseg
- Paper U²-Net (Qin et al., 2020): no disponible como enlace directo en la información proporcionada
