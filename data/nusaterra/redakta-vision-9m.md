# nusaterra/redakta-vision-9m

## Resumen

Redakta Vision 9M (NT-005) es un detector de objetos basado en YOLO11s desarrollado por NusaTerra para la detección y redacción de información personal identificable (PII) de carácter visual en documentos indonesios. A diferencia de los pipelines tradicionales basados en OCR, este modelo opera directamente sobre los píxeles de la imagen, sin necesidad de reconocimiento óptico de caracteres, lo que le permite detectar tanto PII textual (NIK, nombres, direcciones) como PII biométrica visual (fotos de carné, firmas manuscritas, códigos QR) que los sistemas OCR no pueden capturar.

El modelo tiene 9,4 millones de parámetros y se distribuye como un archivo ONNX FP32 de 36,4 MB, lo que le permite ejecutarse íntegramente en la CPU de un portátil convencional, sin GPU, sin PyTorch y sin conexión a internet. Está diseñado específicamente para el cumplimiento de la ley indonesia de protección de datos personales (UU PDP, UU n.º 27 de 2022) y cubre diez clases de PII definidas en dicha normativa.

Su relevancia radica en que demuestra que un modelo de 9,4M de parámetros puede superar en precisión y velocidad a modelos de visión-lenguaje de 8.000M de parámetros en esta tarea concreta, con una latencia de 355 ms por documento en CPU y una tasa de fuga de PII del 5,0 % en el conjunto de test estratificado de 160 documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, CNN) |
| Parametros totales | 9,4 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución principal en FP32 ONNX de 36,4 MB) |
| Idiomas soportados | indonesio (id), inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (FP32) |

## Arquitectura y entrenamiento

Redakta Vision 9M emplea la arquitectura YOLO11s de Ultralytics, un detector de objetos de una etapa basado en redes convolucionales con extracción de características multi-escala. El modelo está entrenado para detectar directamente regiones de PII sobre la imagen, sin pasar por un motor OCR intermedio. Esta decisión de diseño responde a un análisis del pipeline anterior de NusaTerra (Redakta v1, basado en Tesseract + XLM-R 278M), en el que el 92,7 % del tiempo de CPU se consumía en Tesseract y el sistema no detectaba ninguna PII biométrica visual, colapsando a un 8,0 % de F1 estricto bajo compresión de WhatsApp.

El entrenamiento se realizó sobre el conjunto sintético abierto IndoVisualPII-Bench, complementado con datos reales y auditorías adversariales. La model card menciona explícitamente auditorías sobre recibos reales de smartphones (CORD-v2), avisos públicos indonesios y firmas manuscritas reales, lo que sugiere un proceso de entrenamiento y validación orientado a reducir falsos positivos en documentos sin PII ciudadana. No se especifica en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un detector de objetos). El modelo forma parte de la familia NT-005 y es la secuela visual directa de NT-004 (redakta-pdp-278m).

## Capacidades

- Detección de PII visual biométrica: fotos de carné (FOTO_WAJAH), firmas manuscritas con tinta (TANDA_TANGAN) y códigos QR de verificación de identidad (QR_CODE).
- Detección de PII textual sin OCR: NIK de 16 dígitos, números de identificación oficial (KK, NIP, NPWP, SIM, BPJS, pasaporte), nombres completos con títulos, lugar y fecha de nacimiento, direcciones residenciales, teléfonos/WhatsApp/correo personal y datos financieros (cuentas bancarias, cifras de nómina).
- Funcionamiento 100 % offline y air-gapped: no requiere conexión a internet ni servicios externos.
- Ejecución en CPU sin GPU: 355 ms por documento en un portátil convencional.
- Inferencia sin PyTorch: el modelo se distribuye en formato ONNX y se ejecuta con runtime ONNX.
- Robusto frente a compresión de WhatsApp: mantiene precisión bajo condiciones de compresión de imagen que degradan los pipelines OCR.
- Detección de 10 clases de PII alineadas con la UU PDP indonesia.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Redacción automática de documentos de identidad indonesios: el modelo detecta y permite enmascarar NIK, nombres, direcciones y fotos de carné en imágenes de e-KTP y Kartu Keluarga antes de que el ciudadano las comparta por WhatsApp u otros canales, cumpliendo con la UU PDP.
- Cumplimiento normativo en oficinas administrativas: integración en flujos de digitalización de formularios y nóminas para identificar y redactar automáticamente PII antes de archivar o enviar documentos, con auditoría de fuga de PII inferior al 5 %.
- Procesamiento de nóminas y documentos financieros: detección de cuentas bancarias, cifras de nómina y números de identificación en recibos y payslips fotografiados con móvil, sin necesidad de OCR ni de conexión a internet.
- Despliegue en entornos air-gapped: instituciones públicas o sanitarias que no pueden enviar documentos a servicios en la nube pueden ejecutar el modelo localmente en CPU gracias a su tamaño de 36,4 MB y su formato ONNX.
- Aplicación de escritorio para ciudadanos: integración en la app de escritorio Redakta (motor en Rust) para que usuarios particulares redacten PII de documentos antes de compartirlos, con latencia de 355 ms por documento en un portátil estándar.
- Verificación de firmas y documentos escaneados: detección de firmas manuscritas reales con F1 del 100 % en el conjunto de validación de 50 escaneos, útil para sistemas de gestión documental que necesitan localizar y proteger firmas.
- Filtrado de falsos positivos en documentos públicos: con una tasa de falsos positivos por documento del 0 % en 100 recibos reales y 0/40 en avisos públicos, el modelo puede usarse como primera etapa de un pipeline de redacción sin generar ruido excesivo en documentos sin PII.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Parametros | Hardware | Strict F1 | Privacy F1 | Fuga PII (<70 %) | FPR distractores | Latencia |
|---|---:|---|---:|---:|---:|---:|---:|
| Tesseract + Regex | 0M | CPU offline | 32,5 % | 34,0 % | 74,9 % | 35,0 % | 1.726 ms |
| Redakta v1 (NT-004): Tesseract + XLM-R | 278M | CPU offline | 46,8 % | 49,2 % | 58,9 % | 7,4 % | 1.861 ms |
| Qwen2.5-VL-7B (0-shot) | 8.290M | GPU L4 | 4,5 % | 5,0 % | 90,5 % | 6,0 % | 5.895 ms |
| Qwen2.5-VL-7B (1-shot) | 8.290M | GPU A100 | 7,1 % | 8,6 % | 92,0 % | 6,1 % | 7.360 ms |
| Qwen2.5-VL-3B + LoRA FT | 3.750M | GPU L4 | 57,1 % | 59,1 % | 37,9 % | 1,6 % | 8.184 ms |
| Qwen2.5-VL-7B + QLoRA FT | 8.290M | GPU L4 | 83,0 % | 86,8 % | 18,9 % | 1,1 % | 9.013 ms |
| Florence-2-base v2.1 (MIT) | 231M | GPU A100 | 80,4 % | 88,1 % | 15,3 % | 2,0 % | 157 ms |
| RT-DETR-l v1 (ONNX) | 32M | CPU offline | 91,1 % | 94,3 % | 9,1 % | 0,0 % | 1.236 ms |
| Redakta-Vision YOLO11s v2.1 | 9,4M | CPU offline | 88,7 % (89,5 % en 480) | 93,0 % (93,5 % en 480) | 5,0 % (4,3 % en 480) | 0,5 % (0,4 % en 480) | 355 ms |
| Zero-OCR Fusion v2.1 (YOLO11s + Florence-2) | 241M | Sin OCR | 88,2 % (89,0 % en 480) | 92,9 % (93,2 % en 480) | 1,0 % (0,8 % en 480) | 2,5 % (1,6 % en 480) | 175 ms (GPU) |

Métricas adicionales en el conjunto de 480 documentos completos: Privacy Box F1 93,5 %, Strict Box F1 89,5 %, tasa de fuga de PII 4,3 %, FPR de distractores públicos 0,4 %. Auditorías en datos reales: 0/100 documentos con falsos positivos en recibos reales de smartphones (CORD-v2), 0/40 en avisos públicos indonesios, F1 del 100 % en firmas manuscritas reales (50 escaneos) y 89,3 % de F1 en plantillas estrictamente no vistas (3 géneros retenidos del entrenamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. En GPU, el archivo ONNX FP32 de 36,4 MB ocupa una fracción mínima de VRAM.
- GPU recomendadas: no requiere GPU. Puede ejecutarse opcionalmente en cualquier GPU compatible con ONNX Runtime (A100, L4, RTX 4090, etc.), aunque el diseño está optimizado para CPU.
- Cabe en cualquier consumer GPU y en CPU de portátiles convencionales: 36,4 MB de pesos FP32 y 9,4M de parámetros.
- Opciones de despliegue: ONNX Runtime (principal), integración en la aplicación de escritorio Redakta con motor en Rust; compatible con cualquier runtime que soporte ONNX.
- Latencia y throughput: 355 ms por documento en CPU offline (frente a 1.861 ms de Redakta v1 y 9.013 ms de Qwen2.5-VL-7B + QLoRA en GPU L4). La variante Zero-OCR Fusion v2.1 alcanza 175 ms por documento en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Strict F1 | Fuga PII | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Redakta-Vision YOLO11s v2.1 | 9,4M | Imagen de documento | 88,7 % | 5,0 % | AGPL-3.0 | Hugging Face (ONNX) |
| Redakta v1 (NT-004): Tesseract + XLM-R | 278M | Imagen + OCR | 46,8 % | 58,9 % | no disponible en la información | Hugging Face |
| Qwen2.5-VL-7B + QLoRA FT | 8.290M | Visión-lenguaje | 83,0 % | 18,9 % | no disponible en la información | Hugging Face |
| Florence-2-base v2.1 | 231M | Visión-lenguaje | 80,4 % | 15,3 % | MIT | Hugging Face |
| RT-DETR-l v1 (ONNX) | 32M | Imagen de documento | 91,1 % | 9,1 % | no disponible en la información | ONNX |

Redakta Vision 9M ofrece la mejor relación entre tamaño, latencia en CPU y fuga de PII de la comparativa, aunque RT-DETR-l obtiene un Strict F1 ligeramente superior (91,1 % frente a 88,7 %) a costa de 3,4 veces más parámetros y 3,5 veces más latencia en CPU. Florence-2-base, con licencia MIT, es la alternativa de código abierto más permisiva, pero requiere GPU para su latencia de 157 ms.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado específicamente para documentos administrativos indonesios (e-KTP, Kartu Keluarga, nóminas, formularios manuscritos); su rendimiento en documentos de otras jurisdicciones o formatos no está documentado.
- Riesgo de alucinación: al ser un detector de objetos, no genera texto, pero puede producir falsos positivos (0,5 % de FPR en distractores públicos) y falsos negativos (5,0 % de fuga de PII en el conjunto de test).
- Limitaciones de idioma: solo soporta indonesio e inglés; las diez clases de PII están definidas según la normativa indonesia y no cubren identificadores de otros países.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que exige liberar el código fuente de las obras derivadas que se distribuyan o se usen en red; para uso comercial propietario es necesario evaluar el cumplimiento o contactar con el autor.
- Los resultados de benchmarks están declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- El modelo detecta regiones de PII, pero no realiza la redacción en sí; requiere un paso posterior de enmascaramiento o eliminación de las regiones detectadas.
- La variante Zero-OCR Fusion v2.1 reduce la fuga de PII al 1,0 % pero incrementa el FPR de distractores al 2,5 % y requiere GPU para su latencia de 175 ms.
- No dispone de mecanismos de razonamiento multi-paso ni de tool calling; su uso está acotado a la detección visual de PII.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nusaterra/redakta-vision-9m
- Dossier y preprint (NT-005): https://nusaterra.site/redakta-vision/
- PDF archival del preprint: paper/redakta-vision-9m.pdf
- Dataset de benchmark: https://huggingface.co/datasets/nusaterra/indo-visual-pii-bench
- Aplicación de escritorio y motor en Rust: https://github.com/galohot/redakta
- Modelo predecesor (NT-004): https://huggingface.co/nusaterra/redakta-pdp-278m
