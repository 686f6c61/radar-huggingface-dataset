# semprerudi/maschera-ch-v71f

## Resumen

maschera-ch-v71f es un modelo de clasificación de tokens (token classification, esquema BIO) especializado en la detección de datos personales en documentos administrativos y jurídicos suizos. Lo desarrolla semprerudi como componente de reconocimiento de MASCHERA, una aplicación de escritorio gratuita (Windows, macOS, Linux y Docker) que enmascara información personal en local antes de enviar un texto a un servicio de IA. El modelo no genera texto: etiqueta fragmentos (nombres, direcciones, números AHV, IBAN, referencias QR, roles familiares, cargos) para que puedan sustituirse por marcadores de posición.

Técnicamente se apoya en jhu-clsp/mmBERT-base (ModernBERT, 22 capas, 307,6 millones de parámetros) y cubre las tres lenguas nacionales suizas (alemán, francés e italiano) además del inglés; el romanche no está soportado. La ventana de contexto es de 512 tokens, por lo que los documentos largos deben trocearse en ventanas solapadas, tarea que la propia aplicación MASCHERA resuelve junto con etapas adicionales de validación de dígitos de control y patrones.

Su relevancia actual es doble: por un lado, aborda el cumplimiento de la revDSG/FADP suiza mediante anonimización y pseudonimización previas al tratamiento; por otro, destaca por una transparencia poco habitual en la documentación, ya que publica tanto las métricas sobre datos sintéticos (reproducibles) como las obtenidas sobre documentos reales anotados a mano (no reproducibles), incluidas las tasas de fuga y de sobrenmascaramiento. Se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), 22 capas |
| Parametros totales | 307.603.295 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (documentos largos se trocean en ventanas) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | aleman, frances, italiano, ingles (romanches no soportado) |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors, 1,2 GB) |
| Tarea | token-classification, esquema BIO |
| Etiquetas | 95 etiquetas BIO sobre 47 tags (contrato `6abcddcc`) |
| Modelo base | jhu-clsp/mmBERT-base |
| Tamano del repositorio | 1,3 GB |
| Descargas / likes | 98 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de jhu-clsp/mmBERT-base, un encoder ModernBERT de 22 capas y 308 millones de parámetros, sobre la tarea de clasificación de tokens con esquema BIO. La cabeza de clasificación emite 95 etiquetas BIO que cubren 47 tags, un contrato que amplía el del predecesor maschera-ch-v63b (45 tags) con dos nuevas categorías: `JOBTITLE` (cargo profesional) y `FAMILYROLE` (rol familiar). El conjunto de etiquetas incluye identificadores suizos con dígito de control (AHV, UID, IBAN, referencia QR, GLN), direcciones, nombres, cargos, roles familiares, fechas y referencias administrativas.

El dato más relevante del entrenamiento es que los datos son exclusivamente sintéticos: el modelo nunca ha visto un documento real. Los textos se generan a partir de plantillas y nomenclaturas del repositorio, con valores extraídos de una zona de retención (holdout) para que la medición distinga entre "reconocer nombres" y "haber memorizado una lista". No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo de clasificación). Tampoco se detallan innovaciones de decodificación o atención más allá de las propias de ModernBERT.

## Capacidades

- Detección de entidades con datos personales en documentos suizos: nombres completos, apellidos, direcciones (calle, número de edificio, código postal, ciudad).
- Reconocimiento de identificadores suizos con validación de formato: número AHV (756.xxxx.xxxx.xx), UID, IBAN, referencia QR y GLN.
- Etiquetado de cargos profesionales (`JOBTITLE`) y roles familiares (`FAMILYROLE`), novedad respecto a la versión anterior.
- Reconocimiento de nombres en cabeceras de actas («Protokoll») como personas en lugar de organizaciones.
- Detección de fechas y referencias administrativas.
- Capacidad multilingüe limitada a alemán, francés, italiano e inglés; sin soporte de romanche.
- Salida en formato BIO con offsets de caracteres, apta para sustitución por marcadores de posición (anonimización y pseudonimización).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente extractivo de clasificación.

## Casos de uso

- Enmascaramiento previo al envío a servicios de IA: el modelo etiqueta los datos personales de un documento para que MASCHERA los sustituya por marcadores antes de que el texto salga del dispositivo, cumpliendo con el principio de minimización de datos de la revDSG/FADP.
- Cumplimiento normativo en despachos y administraciones: anonimización de expedientes, actas y correspondencia en alemán, francés e italiano antes de archivarlos o compartirlos con terceros.
- Pseudonimización de datos para analítica interna: sustitución de nombres, AHV e IBAN por identificadores consistentes que permiten cruzar registros sin exponer información personal.
- Preprocesado de pipelines de NLP: etapa de redacción previa a tareas de resumen, clasificación o extracción sobre documentación administrativa suiza.
- Integración en aplicaciones de escritorio locales: al ser un encoder de 308 M de parámetros con pesos safetensors de 1,2 GB, puede ejecutarse en el propio equipo del usuario sin conexión, lo que encaja con el modelo de despliegue de MASCHERA.
- Auditoría de fugas de datos: uso de la tasa de fuga como métrica de control de calidad en la revisión de documentos antes de su publicación o cesión.
- Detección de identificadores con dígito de control en formularios: validación de números AHV, IBAN y referencias QR en procesos de alta o verificación documental.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la medición del modelo dentro de MASCHERA 2.5.0, sobre dos conjuntos: 2000 documentos sintéticos (31.168 spans anotados) y 9 documentos reales anotados a mano (280 spans).

| Metrica | Sintetico (2000 docs) | Documentos gold (9 docs) |
|---|---|---|
| Spans anotados | 31.168 | 280 |
| Tasa de fuga (leak rate) | 0,16 % (426 fugas) | 1,27 % (6 fugas) |
| Micro-F1 | 0,900 | 0,757 |
| Sobrenmascaramiento | 2757 | 119 |
| Reproducible | si | no |

Desglose de fugas en el conjunto sintético: 379 de las 426 fugas se concentran en las dos etiquetas nuevas; el modelo encuentra aproximadamente el 41 % de los cargos (325 fugas) y el 55 % de los roles familiares (54 fugas). Las otras 45 etiquetas suman 47 fugas sobre 27.322 spans. Con MASCHERA 2.9.2 (mismos pesos, reglas adicionales alrededor del modelo) el conjunto completo deja 36 fugas ponderadas (0,04 %) en los 2000 documentos sintéticos y mantiene 6 fugas en los documentos gold, con sobrenmascaramiento reducido de 121 a 100. El autor advierte que las cifras sintéticas no son comparables con las de ch-v63b (0,02 %, 13 fugas) porque el generador y el contrato de etiquetas cambiaron.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 307,6 M de parámetros ocupan aproximadamente 1,2 GB de pesos; en fp16, unos 0,6 GB. Con activaciones y overhead de runtime, el consumo se sitúa en torno a 1,5-2,5 GB en fp32 y 1-1,5 GB en fp16 para lotes pequeños.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior ofrece margen holgado.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline `token-classification` con `aggregation_strategy="simple"`), integración en la aplicación MASCHERA (Windows, macOS, Linux, Docker); no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia |
|---|---|---|---|---|---|
| maschera-ch-v71f | 307,6 M | 512 | Token classification PII (Suiza) | de, fr, it, en | MIT |
| maschera-ch-v63b | no disponible | 512 | Token classification PII (Suiza) | de, fr, it, en | no disponible |
| jhu-clsp/mmBERT-base | 308 M | no disponible | Encoder base (multilingue) | multilingue | no disponible |

La comparación más directa es con maschera-ch-v63b, su predecesor, que sigue publicado sin cambios: comparte base y tarea, pero v71f añade las etiquetas `JOBTITLE` y `FAMILYROLE` y corrige el reconocimiento de nombres en cabeceras de actas. Las métricas de ambos no son comparables por los cambios en el generador sintético y en el contrato de etiquetas. Frente a mmBERT-base, v71f es un ajuste fino especializado que sacrifica generalidad por precisión en el dominio suizo. No se dispone de datos de benchmarks de modelos alternativos de detección de PII en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintético: el modelo nunca ha visto un documento real, por lo que el rendimiento en documentos reales puede diferir del medido en datos sintéticos.
- Tasa de fuga en documentos reales del 1,27 % (6 fugas sobre 280 spans): en producción implica que algunos datos personales pueden escapar del enmascaramiento.
- Rendimiento débil en las etiquetas nuevas: solo detecta aproximadamente el 41 % de los cargos y el 55 % de los roles familiares, que concentran 379 de las 426 fugas sintéticas.
- Sobrenmascaramiento elevado: 2757 casos en el conjunto sintético y 119 en los documentos gold, lo que puede degradar la utilidad del texto enmascarado.
- Contexto limitado a 512 tokens: los documentos largos requieren troceado en ventanas solapadas, con riesgo de perder entidades en los bordes si no se gestiona correctamente.
- Cobertura lingüística restringida: no soporta romanche ni otras lenguas; fuera de de/fr/it/en no hay garantías.
- Las métricas sobre documentos gold no son reproducibles por terceros, ya que los documentos contienen datos personales reales y no se publican.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la idoneidad para cumplimiento normativo; la responsabilidad del tratamiento recae en el desplegador.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semprerudi/maschera-ch-v71f
- Modelo predecesor: https://huggingface.co/semprerudi/maschera-ch-v63b
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Sitio web de MASCHERA: https://www.maschera.ch/
- Repositorio y descargas de MASCHERA: https://github.com/semprerudi/maschera
- README con métricas del proyecto: https://github.com/semprerudi/maschera#how-good-is-it
