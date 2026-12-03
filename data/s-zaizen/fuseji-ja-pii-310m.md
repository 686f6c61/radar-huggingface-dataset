# s-zaizen/fuseji-ja-pii-310m

## Resumen

Fuseji es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) en texto japonés. Lo desarrolla el usuario independiente s-zaizen y se construye mediante fine-tuning del modelo base sbintuitions/modernbert-ja-310m, un encoder ModernBERT de 315 millones de parámetros adaptado al japonés. El modelo resuelve el problema de localizar y etiquetar datos personales en documentos japoneses para su redacción o anonimización previa a su publicación o tratamiento.

La relevancia del modelo reside en su granularidad: emplea un esquema de 79 etiquetas en formato BIO alineadas con las categorías de la Ley japonesa de Protección de Información Personal (個人情報保護法), incluyendo categorías experimentales de información sensible (要配慮個人情報) como historial médico, discapacidad, antecedentes penales, creencias o raza. Frente a alternativas como openai/privacy-filter o modelos NER genéricos, Fuseji reporta un F1 medio de 0,949 en un conjunto de ocho benchmarks japoneses.

El modelo se distribuye con licencia Apache-2.0, con un paquete de inferencia propio (`pii_ja`) que incluye decodificación Viterbi y políticas de redacción configurables (`standard`, `strict`, `minimal`). Su ventana de contexto máxima es de 8.192 tokens, aunque el entrenamiento se realizó con 2.048.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 315.324.831 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenamiento a 2.048) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Fuseji se basa en ModernBERT, un encoder transformer con atención de soporte para secuencias largas, en su variante japonesa de 310M parámetros de sbintuitions (licencia MIT). La cabeza de clasificación de tokens emite 79 etiquetas en esquema BIO, correspondientes a categorías de PII: identificadores directos (nombre, apellidos, fecha de nacimiento, dirección, teléfono, correo), números asignados a personas (cuenta bancaria, tarjeta, socio, empleado, paciente), identificadores oficiales (pasaporte, pensión básica, carné de conducir, código de residente, tarjeta de seguro), número personal (My Number), atributos personales (edad, sexo, profesión, empleador, fechas), identificadores de dispositivo y localización (IP, MAC, cookie, coordenadas), credenciales (contraseñas, claves API, PIN), información de personas jurídicas y siete etiquetas experimentales de información sensible.

El entrenamiento se realizó durante 2 épocas con tasa de aprendizaje 3e-5, tamaño de lote 32, longitud máxima 2.048 tokens, precisión bf16 y semilla 20261120, durante aproximadamente 1 hora y 40 minutos en una sola GPU. Los datos proceden íntegramente de fuentes sintéticas: el dataset propio s-zaizen/fuseji-ja-pii-synth (223.774 documentos) y nvidia/Nemotron-PII-Japan. No se documenta RLHF ni DPO, al tratarse de una tarea de etiquetado supervisado. El paquete `pii_ja` incorpora decodificación Viterbi para convertir las predicciones por token en spans coherentes, además de una capa de políticas de redacción.

## Capacidades

- Detección y clasificación de PII en texto japonés con 79 etiquetas en formato BIO.
- Redacción automática de spans detectados, sustituyéndolos por marcadores como `[姓]` o `[電話番号]`.
- Tres políticas de redacción configurables: `standard` (toda la información personal, conserva fechas de trámites), `strict` (incluye fechas de trámites) y `minimal` (solo nombre, contacto, números y credenciales).
- Conservación explícita de información de personas jurídicas (teléfono corporativo, sede, URL pública) en todas las políticas.
- Detección experimental de información sensible mediante `include_sensitive=True` (historial médico, discapacidad, resultados de chequeos, antecedentes penales, victimización, creencias, raza o estatus social).
- Salida estructurada con spans que incluyen inicio, fin, etiqueta, texto, puntuación de confianza, categoría en japonés y decisión de redacción.
- Inferencia en CPU o GPU (`device="cuda"`).
- Compatibilidad con `AutoModelForTokenClassification` de transformers (sin decodificación Viterbi ni políticas integradas).
- No soporta tool calling, agentes, visión, audio ni modos de razonamiento: es un modelo discriminativo de etiquetado.

## Casos de uso

- Redacción de documentos antes de su publicación: el modelo permite anonimizar contratos, formularios o expedientes internos sustituyendo nombres, direcciones y números por marcadores, con la política `strict` si se requiere eliminar también fechas de trámites.
- Cumplimiento de la Ley japonesa de Protección de Información Personal: la alineación de las 79 etiquetas con las categorías legales facilita mapear cada detección a la categoría normativa correspondiente y generar informes de tratamiento de datos.
- Preprocesamiento de corpus para entrenamiento de modelos: eliminar PII de datasets japoneses antes de publicarlos o reutilizarlos, aprovechando la ventana de 8.192 tokens para procesar documentos completos.
- Atención al cliente y registros de soporte: redactar transcripciones de chats o correos antes de almacenarlos o compartirlos con terceros, conservando datos corporativos (teléfono de empresa, sede) que no requieren anonimización.
- Anonimización de historiales clínicos o expedientes de RR. HH.: las etiquetas experimentales de información sensible permiten marcar condiciones médicas, discapacidades o antecedentes, siempre con revisión humana posterior.
- Detección de credenciales filtradas: la categoría de credenciales (contraseñas, claves API, PIN) permite localizar secretos en logs o documentos antes de su difusión.
- Integración en pipelines de DLP (data loss prevention): el modelo puede actuar como clasificador previo en flujos de salida de documentos, con la política `minimal` para minimizar falsos positivos en textos con muchos números.
- Auditoría de bases de datos documentales: análisis por lotes de repositorios de texto japonés para inventariar qué tipos de PII contienen y en qué proporción.

## Benchmarks y rendimiento

Evaluación externa con F1 a nivel de carácter, medida por el autor con la configuración recomendada de cada modelo y contabilizando solo las categorías que cada benchmark evalúa:

| Modelo | Sumi test | Sumi ood | Monju | Handwriting eval2 | Handwriting challenge2 | ja-pii-synthetic | nym japones | REDACT japones | Media |
|---|---|---|---|---|---|---|---|---|---|
| Fuseji 1.0 | 0,994 | 0,994 | 0,972 | 0,991 | 0,976 | 0,991 | 0,941 | 0,729 | 0,949 |
| toramon/monju-mask-ja-01 | 0,877 | 0,916 | 0,975† | 0,892 | 0,879 | 0,911 | 0,791 | 0,731 | 0,872 |
| japan-opendata/ja-pii-ner-v1 | 0,875 | 0,877 | 0,704 | 0,905 | 0,914 | 1,000† | 0,753 | 0,684 | 0,839 |
| coo-quack/mmBERT-pii-sentinel | 0,936 | 0,839 | 0,825 | 0,742 | 0,746 | 0,839 | 0,796 | 0,709 | 0,804 |
| openai/privacy-filter | 0,750 | 0,900 | 0,692 | 0,787 | 0,838 | 0,902 | 0,864 | 0,634 | 0,796 |
| Horizon-Labs/pii-redactor-base | 0,847 | 0,799 | 0,714 | 0,822 | 0,824 | 0,797 | 0,932 | 0,613 | 0,793 |
| NagaYu/sumi-ja-pii | 0,988† | 0,965† | 0,713 | 0,713 | 0,730 | 0,799 | 0,644 | 0,689 | 0,780 |
| DataSign/gliner-ja-pii-v1 | 0,794 | 0,707 | 0,604 | 0,875 | 0,800 | 0,854 | 0,805 | 0,636 | 0,759 |
| az225/privacy-masker-ja-pii-ner-30m | 0,868 | 0,600 | 0,692 | 0,744 | 0,829 | 0,916 | 0,537 | 0,659 | 0,731 |

† indica benchmark propio del autor del modelo o datos de entrenamiento emparejados. La media de Fuseji sobre 5 semillas distintas es de 0,942 a 0,950.

Conjunto de validación final sellado (`sealed_test`, 842 documentos no usados en entrenamiento ni desarrollo), limitado a las 6 categorías que todos los modelos pueden emitir (nombre, dirección, código postal, teléfono, correo, cuenta bancaria):

| Modelo | Recuperacion | Precision | F1 | Documentos con PII sin redactar | Falsos positivos en documentos sin PII |
|---|---|---|---|---|---|
| Fuseji 1.0 | 0,993 | 0,951 | 0,972 | 1,6 % | 5,9 % |
| Horizon-Labs/pii-redactor-base | 0,960 | 0,876 | 0,916 | 21,6 % | 19,1 % |
| NagaYu/sumi-ja-pii | 0,923 | 0,907 | 0,915 | 33,4 % | 5,9 % |
| coo-quack/mmBERT-pii-sentinel | 0,903 | 0,911 | 0,907 | 23,5 % | 4,8 % |
| toramon/monju-mask-ja-01 | 0,891 | 0,892 | 0,892 | 29,3 % | 2,4 % |
| japan-opendata/ja-pii-ner-v1 | 0,934 | 0,855 | 0,892 | 21,5 % | 13,1 % |
| az225/privacy-masker-ja-pii-ner-30m | 0,966 | 0,829 | 0,892 | 8,7 % | 32,1 % |
| DataSign/gliner-ja-pii-v1 | 0,872 | 0,741 | 0,801 | 39,1 % | 56,0 % |
| openai/privacy-filter | 0,714 | 0,737 | 0,725 | 78,1 % | 7,1 % |

El autor advierte que el conjunto sellado se generó con el mismo método que los datos de entrenamiento (con otro modelo generador), lo que favorece a Fuseji. Si se contabilizan como falsos positivos las fechas y horas predichas que no están en la referencia, la precisión baja a 0,892 y el F1 a 0,940.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 315M parámetros; en bf16 ocupa aproximadamente 0,65 GB y en fp32 unos 1,3 GB. Con overhead de activaciones, cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también A100 o H100 para despliegues de alto rendimiento por lotes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: paquete propio `pii_ja` (recomendado, con Viterbi y políticas), `transformers` con `AutoModelForTokenClassification`, y servidores de inferencia compatibles con transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados, llama.cpp no es una vía directa.
- Latencia y throughput: no disponibles. El entrenamiento completo requirió 1 hora y 40 minutos en una GPU, lo que sugiere una inferencia muy rápida por documento, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 medio (8 benchmarks) | F1 sealed_test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Fuseji 1.0 | 315M | 8.192 | 0,949 | 0,972 | Apache-2.0 | Hugging Face, paquete `pii_ja` |
| toramon/monju-mask-ja-01 | no disponible | no disponible | 0,872 | 0,892 | no disponible | Hugging Face |
| japan-opendata/ja-pii-ner-v1 | no disponible | no disponible | 0,839 | 0,892 | no disponible | Hugging Face |
| coo-quack/mmBERT-pii-sentinel | no disponible | no disponible | 0,804 | 0,907 | no disponible | Hugging Face |
| openai/privacy-filter | no disponible | no disponible | 0,796 | 0,725 | no disponible | Hugging Face |

Fuseji lidera la media de los ocho benchmarks y el conjunto sellado, con la salvedad de que su ventaja en el conjunto sellado puede estar inflada por el método de generación. En el benchmark REDACT japonés queda por detrás de toramon/monju-mask-ja-01 (0,729 frente a 0,731), prácticamente empatado.

## Limitaciones y advertencias

- No realiza juicios legales: las etiquetas y categorías son candidatas y no han sido validadas por expertos jurídicos.
- Presenta tanto falsos negativos como falsos positivos; el autor exige revisión humana antes de publicar cualquier texto redactado.
- Determinadas construcciones se detectan mal: en frases con un término de dispositivo antes de un teléfono entre paréntesis, no detecta el 15,3 % (rango de 0,8 % a 31,3 % según la semilla).
- Genera detecciones en documentos sin PII: un 31,3 % de los documentos sin información personal de Monju producen alguna detección.
- Debilidad ante direcciones con formato extranjero: de 1.269 direcciones de nym, 279 no quedaron cubiertas por completo.
- La recuperación de información sensible es de 0,931 en documentos de desarrollo de otro generador y de 0,874 en el conjunto sellado; estas etiquetas son experimentales.
- Confunde fechas de trámites (`date`) con fechas de sucesos personales (`personal_date`).
- Los números solo se detectan si están asignados a una persona; secuencias numéricas sin contexto producen resultados inestables.
- Los apellidos en hiragana seguidos de partícula pueden producir spans desalineados.
- La puntuación de confianza (`score`) no está calibrada.
- Todo el entrenamiento se hizo con datos sintéticos; no se ha evaluado con documentos reales de producción.
- Solo procesa texto en japonés.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base sbintuitions/modernbert-ja-310m es MIT, sin conflicto conocido.
- El uso directo con `AutoModelForTokenClassification` emite siempre las etiquetas sensibles y no aplica Viterbi ni políticas de redacción, lo que puede degradar la calidad de los spans.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s-zaizen/fuseji-ja-pii-310m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Dataset sintético: https://huggingface.co/datasets/s-zaizen/fuseji-ja-pii-synth
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Demo: https://huggingface.co/spaces/s-zaizen/fuseji-demo
- Etiquetas y base legal: https://huggingface.co/s-zaizen/fuseji-ja-pii-310m/blob/main/docs/labels.md
- Resultados detallados: https://huggingface.co/s-zaizen/fuseji-ja-pii-310m/blob/main/docs/results.md
- Resultados del conjunto sellado: https://huggingface.co/s-zaizen/fuseji-ja-pii-310m/blob/main/docs/sealed_test.md
- Limitaciones detalladas: https://huggingface.co/s-zaizen/fuseji-ja-pii-310m/blob/main/docs/limitations.md
