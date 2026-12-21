# sheoth/apparens-ocr-models

## Resumen

Apparens OCR Models es un repositorio de pesos ONNX publicado por el usuario sheoth para la aplicacion Apparens, orientada a la lectura automatica de contadores de agua. El paquete incluye dos refiner de ventana de tambores basados en ResNet18, un lector de tambores formado por un ensamble de 10 CNN pequenas (5 para tambores negros y 3 para rojos, con dos temperaturas de calibracion) y un espejo de PP-OCRv6 small de PaddlePaddle para deteccion y reconocimiento de texto auxiliar.

No es un modelo de proposito general: son artefactos de inferencia especializados en image-classification y OCR de digitos de contador, empaquetados en ONNX opset 18 sin ficheros de datos externos. El repositorio ocupa aproximadamente 0,1 GB y esta pensado para descarga bajo demanda desde la propia aplicacion, no para uso generico por terceros. Su relevancia es acotada: sirve como referencia de pipeline OCR de dominio especifico y de empaquetado ONNX reproducible con manifiesto de checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN: ResNet18 con cabeza de 8 coordenadas (refiner) y ensamble de 10 CNN pequenas (reader); PP-OCRv6 small para deteccion y reconocimiento de texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen ya en ONNX float32 |
| Idiomas soportados | no disponible (reconocimiento de digitos y texto segun PP-OCRv6) |
| Licencia | apparens-weights-author-reserved (pesos de tambor); Apache-2.0 para el espejo Paddle |
| Formato de pesos | ONNX opset 18, sin ficheros de datos externos |

## Arquitectura y entrenamiento

El pipeline se divide en tres etapas. Primero, dos refinadores de ventana basados en ResNet18 (inicializados con pesos ImageNet `ResNet18_Weights.IMAGENET1K_V1` de torchvision y ajustados con datos propios) predicen 8 coordenadas de las esquinas del marco de los tambores; uno de ellos (`refiner_tight.onnx`) actua sobre una ventana ya ajustada en el ultimo paso. La entrada es `[1,128,384,3]` en formato NHWC, float32 RGB normalizado a 0..1, y la salida `[1,8]`.

El lector `drum/e1/reader.onnx` recibe `[1,64,320,3]` y devuelve `[8,10]` probabilidades de digito. Es un ensamble de 10 CNN entrenadas desde cero: 5 de primera generacion con temperatura 1 y 5 reentrenadas con temperatura 0,86, cuyas probabilidades se promedian. El entrenamiento de los tambores usa el *Water meter dataset* de Roman Kucev (IEEE DataPort, 2019, DOI 10.21227/tdqj-cw20, CC BY) junto con anotaciones manuales de las cuatro esquinas y fotos propias del autor. Los ficheros `paddle/small_det.onnx` y `paddle/small_rec.onnx` son copias sin modificar de PP-OCRv6 small det y rec de PaddlePaddle bajo Apache-2.0.

## Capacidades

- Clasificacion de imagenes orientada a lectura de contadores de agua.
- Deteccion y refinamiento de la region de los tambores mediante regresion de 8 coordenadas.
- Reconocimiento de digitos en tambores negros y rojos con probabilidades por digito (salida `[8,10]`).
- Deteccion y reconocimiento de texto auxiliar mediante PP-OCRv6 small.
- Inferencia en ONNX Runtime sin dependencias de ficheros externos.
- Verificacion de integridad mediante `manifest.json` con tamanos y sha256.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre.
- Capacidades multilingues: no disponibles; el reconocimiento se limita a digitos y al vocabulario de PP-OCRv6.

## Casos de uso

- Lectura automatica de contadores de agua en una aplicacion movil: el pipeline refina la ventana de los tambores y el lector devuelve la probabilidad de cada digito, lo que permite mostrar una lectura con nivel de confianza al usuario.
- Digitalizacion de fotografias de contadores en campo: el detector PP-OCRv6 localiza texto adicional (numero de serie, unidades) y el lector extrae la lectura principal, integrable en flujos de inspeccion.
- Verificacion de lecturas en facturacion: la salida `[8,10]` permite marcar lecturas de baja confianza para revision manual antes de emitir una factura.
- Control de calidad en procesos de telelectura: el ensamble de 10 CNN con dos temperaturas reduce la varianza de la prediccion y sirve como estimador de incertidumbre.
- Integracion en aplicaciones de escritorio o moviles con ONNX Runtime: al no requerir ficheros externos y pesar 0,1 GB, el paquete se descarga bajo demanda desde la propia aplicacion.
- Referencia de empaquetado reproducible: el manifiesto con sha256 y las versiones por carpeta (`drum/e1`, `drum/e2`) sirven como ejemplo de distribucion versionada de pesos ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repositorio completo ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponibles; por el tamano de las entradas (`[1,128,384,3]` y `[1,64,320,3]`) y el uso de ResNet18 y CNN pequenas, es viable en CPU y en GPU de gama baja.
- Cabe en GPU consumer: si, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apparens OCR Models | CNN + ensamble ONNX para contadores | no disponible | no aplica | apparens-weights-author-reserved / Apache-2.0 (Paddle) | Hugging Face, uso restringido a la app Apparens |
| PP-OCRv6 small (PaddlePaddle) | Detector y reconocedor OCR | no disponible | no aplica | Apache-2.0 | Hugging Face, abierto |
| ResNet18 (torchvision) | Clasificador de imagenes | ~11,7 M | no aplica | BSD-3-Clause | torchvision, abierto |

## Limitaciones y advertencias

- Licencia restrictiva: los pesos de `drum/` tienen derechos reservados por el autor y no existe licencia abierta para su redistribucion o uso general; el repositorio declara explicitamente que no esta pensado para uso publico.
- Solo el espejo `paddle/` mantiene licencia Apache-2.0, con avisos en `LICENSE-paddle/LICENSE` y `LICENSE-paddle/NOTICE`.
- Dominio muy acotado: el modelo esta entrenado para contadores de agua con tambores negros y rojos; no se garantiza su comportamiento en otros tipos de contador o condiciones de iluminacion.
- Riesgo de alucinacion de digitos: al ser un clasificador por digito, una lectura incorrecta puede pasar desapercibida si la confianza es alta; se recomienda umbral de confianza y revision humana.
- Datos de entrenamiento limitados: el conjunto principal es *Water meter dataset* (2019) mas fotos propias del autor; no se documenta tamano ni composicion exacta.
- Sin informacion sobre sesgos, idiomas soportados ni metricas de rendimiento publicadas.
- El repositorio se actualiza por carpetas versionadas (`drum/e1`, `drum/e2`), por lo que las integraciones deben fijar version y verificar checksums del manifiesto.
- No apto para tareas de generacion de texto, razonamiento, codigo ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/sheoth/apparens-ocr-models
- Licencia de pesos: https://huggingface.co/sheoth/apparens-ocr-models/blob/main/README.md
- Manifiesto de ficheros: https://huggingface.co/sheoth/apparens-ocr-models/blob/main/manifest.json
- PP-OCRv6 small det (ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- PP-OCRv6 small rec (ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Dataset de contadores de agua (IEEE DataPort): https://dx.doi.org/10.21227/tdqj-cw20
