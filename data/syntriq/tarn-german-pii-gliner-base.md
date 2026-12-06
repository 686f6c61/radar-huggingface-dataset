# syntriq/tarn-german-pii-gliner-base

## Resumen

Tarn German PII GLiNER es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de datos personales identificables (PII) en textos en alemán. Lo desarrolla Syntriq Labs y se distribuye como un fine-tune de `urchade/gliner_multi_pii-v1`, el modelo que Presidio utiliza por defecto en su reconocedor GLiNER. Su propósito es sustituir ese modelo base en pipelines de anonimización en alemán con una mejora sustancial de precisión, incluyendo identificadores administrativos alemanes que el modelo original no cubre bien.

El modelo emplea la arquitectura GLiNER (Generalist and Lightweight Named Entity Recognition), un enfoque de NER de tipo zero-shot que permite definir las etiquetas de entidad mediante prompts en lenguaje natural en tiempo de inferencia, sin necesidad de reentrenar. Cuenta con 288.949.504 parámetros y una ventana de lectura de 384 palabras por pasada, por lo que los textos largos deben dividirse en fragmentos solapados.

Su relevancia actual radica en el cumplimiento del RGPD en entornos germanoparlantes: detecta no solo entidades genéricas (persona, correo, teléfono, dirección), sino también identificadores fiscales, de seguridad social, sanitarios y de vehículos propios del sistema administrativo alemán. La licencia Apache-2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (NER zero-shot basado en encoder transformer con capas de span) |
| Parametros totales | 288.949.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 palabras por ventana de lectura |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | aleman (de) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | urchade/gliner_multi_pii-v1 (revision 1fcf13e8) |
| Libreria | gliner |
| Tamano del repo | 1.2 GB |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo parte de `urchade/gliner_multi_pii-v1` y conserva su arquitectura GLiNER: un encoder transformer que codifica conjuntamente el texto y las etiquetas de entidad proporcionadas como prompts, seguido de capas de predicción de spans que determinan los límites de cada entidad. Esta formulación permite definir entidades en tiempo de inferencia mediante listas de etiquetas, sin reentrenamiento, y es la que emplea la integración GLiNER de Microsoft Presidio.

El fine-tune se realizó sobre 49.350 documentos sintéticos en alemán, procesados en ventanas de 200 palabras con las 19 etiquetas de prompt en cada ventana. Se entrenó durante 1 época con learning rate de 1e-5 para el encoder y 5e-5 para las capas de span, con un ancho máximo de span de 16 palabras. El checkpoint y el umbral de decisión (0,5) se seleccionaron sobre el split de validación. Las 19 etiquetas cubiertas son: person, email address, phone number, address, date of birth, iban, credit card number, ip address, customer number, tax identification number, tax number, social security number, health insurance number, identity card number, passport number, driver's license number, license plate number, doctor number y medical practice number.

## Capacidades

- Detección de PII en alemán mediante 19 etiquetas de prompt predefinidas (persona, correo, teléfono, dirección, fecha de nacimiento, IBAN, tarjeta de crédito, IP, número de cliente).
- Detección de identificadores administrativos alemanes: Steuer-ID (tax identification number), Steuernummer (tax number), número de seguridad social, número de seguro sanitario, número de DNI, pasaporte, permiso de conducir, matrícula, número de colegiado médico (LANR) y número de consulta médica (BSNR).
- NER zero-shot con etiquetas definidas en tiempo de inferencia, heredado del modelo base.
- Integración directa con Microsoft Presidio mediante `GLiNERRecognizer`, con mapeo de etiquetas a tipos de entidad de Presidio.
- Salida de spans con puntuación de confianza, ajustable mediante umbral (0,5 por defecto).
- Procesamiento por ventanas solapadas para textos largos (ventana de 384 palabras).
- No soporta tool calling, agentes ni capacidades multimodales: es un modelo de clasificación de tokens.

## Casos de uso

- Anonimización de documentos antes de enviarlos a servicios LLM externos: el modelo detecta y enmascara identificadores fiscales, sanitarios y de seguridad social en contratos, facturas y expedientes, reduciendo el riesgo de transferencia de datos personales fuera del perímetro RGPD.
- Integración en pipelines de Presidio para cumplimiento del RGPD: se sustituye el reconocedor GLiNER por defecto por este fine-tune mediante una línea de configuración, manteniendo el resto del `AnalyzerEngine` y añadiendo un pipeline de spaCy en alemán.
- Redacción de historiales clínicos: detección de nombres de pacientes, números de seguro sanitario, LANR y BSNR en informes médicos antes de su archivo o compartición con terceros.
- Preparación de datasets para entrenamiento: anonimización previa de corpus en alemán (correos, tickets, transcripciones) para evitar memorización de PII en modelos posteriores.
- Cumplimiento en banca y seguros: detección de IBAN, números de tarjeta y números de cliente en comunicaciones y formularios antes de su almacenamiento o análisis.
- Gestión documental en administración pública: localización de números de identificación fiscal y de documento de identidad en expedientes digitalizados, con ventanas solapadas para documentos de varias páginas.
- Enmascaramiento en logs y sistemas de soporte: filtrado de correos, teléfonos e IPs en registros de aplicaciones germanoparlantes antes de su agregación o envío a herramientas de observabilidad.

## Benchmarks y rendimiento

Resultados sobre el benchmark sintético `syntriq/german-pii-benchmark`, con umbral 0,5 calibrado en validación, ventanas de 1.000 caracteres con solapamiento de 300 y las mismas 19 etiquetas para ambos modelos:

| Modelo | Masked recall | Masked precision | Strict F1 |
|---|---|---|---|
| syntriq/tarn-german-pii-gliner-base | 0,997 | 0,997 | 0,991 |
| urchade/gliner_multi_pii-v1 | 0,892 | 0,875 | 0,687 |

El propio autor advierte que el benchmark es sintético y que los valores de los identificadores provienen de los mismos generadores que los datos de entrenamiento, por lo que el rendimiento en documentos reales será inferior a estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB de pesos más overhead de activaciones; en fp16 en torno a 0,6 GB.
- Cabe holgadamente en cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, RTX 4090) e incluso en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes de grandes volúmenes documentales.
- Despliegue mediante la librería `gliner` (carga directa con `GLiNER.from_pretrained`) o a través de Microsoft Presidio con `GLiNERRecognizer`.
- No se documentan opciones GGUF, llama.cpp, Ollama, vLLM ni TGI para este modelo; el formato disponible es safetensors con la librería gliner.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict F1 (benchmark alemán) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syntriq/tarn-german-pii-gliner-base | 288,9 M | 384 palabras | 0,991 | Apache-2.0 | Hugging Face |
| urchade/gliner_multi_pii-v1 | no disponible en la información | 384 palabras | 0,687 | no disponible en la información | Hugging Face |
| Otros modelos NER alemanes (spaCy, XLM-R) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el modelo base, ya que el autor no publica comparaciones con otros detectores de PII en alemán. La ventaja principal frente al base es la cobertura de identificadores administrativos alemanes y una mejora de 0,304 puntos de F1 estricto en el benchmark sintético.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el rendimiento en documentos reales será inferior al del benchmark, y el propio autor lo advierte explícitamente.
- Solo soporta alemán; no se ha entrenado para otros idiomas.
- Solo cubre las 19 etiquetas documentadas; cualquier otro prompt recae en el comportamiento del modelo base, con calidad no garantizada.
- La detección no equivale a anonimización legal: el modelo identifica entidades, pero el cumplimiento del RGPD requiere revisión humana y un proceso de enmascaramiento verificable.
- Ventana de lectura de 384 palabras: los textos largos deben fragmentarse con solapamiento, lo que puede generar duplicados o entidades cortadas en los límites si no se gestiona correctamente.
- Riesgo de falsos positivos y negativos en identificadores con formatos ambiguos o mal formados (por ejemplo, IBAN con errores tipográficos).
- No se documentan sesgos específicos ni evaluaciones de robustez frente a variaciones dialectales o texto informal.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar la atribución y revisar la licencia del modelo base.
- No dispone de cuantizaciones publicadas ni soporte documentado para motores de inferencia de alto rendimiento como vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syntriq/tarn-german-pii-gliner-base
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
- Dataset de benchmark: https://huggingface.co/datasets/syntriq/german-pii-benchmark
- Repositorio de código, script de evaluación y demo: https://github.com/Syntriq-GmbH/tarn
- Imagen de comparación de benchmarks: https://huggingface.co/syntriq/tarn-german-pii-gliner-base/resolve/main/assets/benchmark.png
