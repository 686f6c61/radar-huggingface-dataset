# OkayAli/Nuosu-Yi-handwriting-recognizer

## Resumen

Nuosu-Yi-handwriting-recognizer es un modelo de reconocimiento de escritura manual desarrollado por OkayAli (autores Aleezizhe y Aliwonfun) y especializado en la lengua nuosu yi (yi de Liangshan), una variante del yi hablada en la región de Liangshan, en Sichuan (China). El modelo resuelve el problema de la transcripción automática de caracteres yi escritos a mano, un caso de uso poco cubierto por los sistemas OCR convencionales, orientados casi exclusivamente a alfabetos latinos y CJK.

La relevancia del proyecto es práctica: está pensado para integrarse en aplicaciones móviles de método de entrada (IME). De hecho, el autor publica una aplicación Android oficial, el 819彝文输入法, que consume el modelo `yi_resnet18_best_shrunk.onnx`. El repositorio distribuye tres modelos, cada uno con su script de prueba en Python, y el conjunto de pesos ocupa aproximadamente 0,1 GB.

A diferencia de los modelos de lenguaje generativos, se trata de un clasificador de imágenes basado en una CNN de tipo ResNet-18, exportado a ONNX para inferencia ligera. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales, lo que facilita su incorporación en productos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (clasificador de imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye un modelo "shrunk" (`yi_resnet18_best_shrunk.onnx`) |
| Idiomas soportados | ii (nuosu yi), en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ResNet-18, una red neuronal convolucional residual de 18 capas, adaptada a la clasificación de caracteres manuscritos del silabario yi. La variante distribuida como `yi_resnet18_best_shrunk.onnx` sugiere un proceso de reducción del grafo o de los pesos para disminuir el tamaño y el coste de inferencia, algo coherente con su uso previsto en dispositivos móviles.

El entrenamiento se realizó en Python 3.12.10 sobre una GPU RTX 4060. La model card detalla las versiones de las dependencias empleadas (torch 2.13.0, transformers 4.30.2, onnxruntime 1.27.0, torchvision 0.20.1+cu121, tokenizers 0.13.3, numpy 2.4.6, pillow 12.2.0), pero no especifica el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aumento de datos, destilación o ajuste fino. Tampoco se documenta ningún proceso de RLHF ni de alineación, lo que es esperable en un clasificador de visión.

## Capacidades

- Reconocimiento de escritura manual de caracteres nuosu yi, orientado a la región de Liangshan.
- Clasificación de imágenes de glifos manuscritos mediante inferencia ONNX.
- Ejecución ligera apta para integración en aplicaciones móviles Android (IME).
- Soporte declarado de los idiomas ii y en.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No implementa agentes ni razonamiento multi-paso.
- No incluye modo thinking, visión general, audio ni otras capacidades multimodales más allá del reconocimiento de glifos.

## Casos de uso

- Teclado móvil para yi: integración del ONNX en una IME Android para que el usuario escriba caracteres yi a mano y el modelo los transcriba en tiempo real; es el caso de uso principal y ya está implementado en la aplicación 819彝文输入法.
- Digitalización de documentos manuscritos en yi: procesamiento por lotes de imágenes escaneadas para convertirlas en texto editable, útil en archivos y administraciones de la región de Liangshan.
- Preservación lingüística: construcción de corpus digitales de nuosu yi a partir de material manuscrito para investigación lingüística y docencia.
- Aplicaciones educativas: ejercicios de escritura con corrección automática, donde el modelo valida si el trazo del alumno corresponde al carácter objetivo.
- Formularios y registros rurales: transcripción de campos manuscritos en yi en digitalización de censos o registros administrativos, con revisión humana posterior.
- Accesibilidad: entrada de texto para usuarios que no dominan la disposición del teclado yi, permitiéndoles escribir a mano en lugar de seleccionar glifos en pantalla.
- Integración en pipelines de OCR multilingües: uso como módulo especializado cuando el sistema detecta un bloque de texto en yi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un ResNet-18 en ONNX requiere del orden de cientos de MB o menos, aunque no se especifica una cifra exacta.
- GPU recomendadas: el autor entrenó e infirió en una RTX 4060; para producción en servidor basta con GPUs de gama baja o incluso CPU.
- Cabe en cualquier GPU consumer actual e incluso en dispositivos móviles mediante onnxruntime.
- Opciones de despliegue: onnxruntime (versión 1.27.0 usada por el autor), integración nativa en Android, o cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; por el tamaño del modelo y su uso en IME, se espera una latencia de milisegundos en dispositivos modernos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nuosu-Yi-handwriting-recognizer | ResNet-18 ONNX para escritura yi | ii, en | Apache-2.0 | Hugging Face, 0 descargas |
| Tesseract OCR | OCR clásico LSTM | multilingüe (sin yi) | Apache-2.0 | Muy extendido |
| PaddleOCR | OCR profundo (detección + reconocimiento) | multilingüe (sin yi) | Apache-2.0 | Muy extendido |
| TrOCR | Transformer encoder-decoder para texto manuscrito | principalmente latino | MIT | Hugging Face |

Los sistemas OCR generalistas no cubren el silabario yi de Liangshan, por lo que la comparación directa en esa tarea no está disponible. No se conocen otros modelos públicos especializados en escritura manual nuosu yi en la información consultada.

## Limitaciones y advertencias

- Ámbito restringido: solo reconoce escritura nuosu yi de Liangshan; no es un OCR general ni un modelo de lenguaje.
- Sin métricas publicadas: no hay datos de precisión, tasa de error por carácter ni evaluación sobre conjuntos de test independientes.
- Datos de entrenamiento no documentados: se desconoce el tamaño y la diversidad del corpus, lo que impide estimar su robustez ante estilos de escritura, calidades de imagen o condiciones de iluminación distintas de las de entrenamiento.
- Riesgo de error en glifos visualmente similares: en un silabario con caracteres próximos entre sí, la confusión entre clases es un riesgo inherente que debería mitigarse con revisión humana en aplicaciones críticas.
- Idiomas declarados limitados a ii y en; no se garantiza soporte de otras lenguas.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de copyright y la atribución correspondientes.
- Proyecto con muy poca tracción (0 descargas, 1 like en el momento de la consulta): no hay evidencia de validación por parte de la comunidad ni de mantenimiento a largo plazo.
- Fechas del repositorio inusuales (creado en 2026-09-23 y actualizado en 2026-10-26): conviene verificar la vigencia de los artefactos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OkayAli/Nuosu-Yi-handwriting-recognizer
- Aplicación IME oficial (819彝文输入法): https://aleeyoung.github.io/aliyiime/
- Contacto del autor: aleezizhe551@163.com
