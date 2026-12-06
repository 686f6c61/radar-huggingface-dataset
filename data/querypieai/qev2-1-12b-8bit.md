# querypieai/QEV2.1-12B-8BIT

## Resumen

QEV2.1-12B-8BIT es un modelo de decisión tipada (typed-decision) orientado a la prevención de fuga de datos (DLP, Data Loss Prevention), desarrollado por QueryPie AI. No es un modelo generativo al uso: parte de `google/gemma-4-12B-it` y se ha especializado mediante LoRA fusionado para responder preguntas booleanas y de elección múltiple sobre documentos, devolviendo probabilidades por opción en lugar de texto libre. La interfaz expone los métodos `choice`, `noul` y `score`, y evalúa tanto la pregunta global `is_dlp` como preguntas directas del tipo `is_*` (por ejemplo, `is_biometric`).

La versión publicada es una release de solo inferencia en formato 8 bits (LLM.int8 de bitsandbytes, con umbral de outlier 6.0), empaquetada de forma autocontenida: incluye el backbone fusionado, el tokenizador, la cabeza de punteros en FP32, los metadatos de calibración y un cargador personalizado de Transformers. El paquete pesa 13,0 GB y no requiere descargar el modelo base ni adaptadores adicionales. Está pensado para clasificación a nivel de documento, no para extracción de fragmentos ni conteo de hallazgos.

El modelo declara soporte para inglés, coreano y japonés, con un foco explícito en la augmentación para japonés. Su relevancia radica en el nicho: ofrece una API de decisión tipada y determinista para pipelines de cumplimiento y seguridad de la información, con métricas reportadas de Macro-F1 cercanas al 98 % sobre el checkpoint fuente en BF16. La licencia es restrictiva: solo permite investigación no comercial sin permiso escrito previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 12B-it) con cabeza de punteros (pointer head) para decisión tipada |
| Parametros totales | 12B (según denominación del modelo base); recuento exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits LLM.int8 (bitsandbytes, umbral de outlier 6.0); cabeza de punteros, embeddings, normalización y rutas de outlier en coma flotante |
| Idiomas soportados | Inglés (en), coreano (ko), japonés (ja) |
| Licencia | QueryPie AI Research License v1.0 (uso comercial solo con permiso escrito); pesos base y tokenizador conservan sus licencias upstream |
| Formato de pesos | Safetensors (repo de 13,0 GB), cargador personalizado de Transformers (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-12B-it` (revisión `707f0a3b8a3c7ad586ed01e27eafbad8a27dd0f7`), un transformer decoder-only de 12B parámetros. Sobre ese backbone se aplica un ajuste LoRA que posteriormente se fusiona con los pesos base antes de la conversión a LLM.int8. La innovación principal es la incorporación de una cabeza de punteros en FP32 que transforma la salida del modelo en probabilidades sobre un conjunto de opciones definido por el usuario en tiempo de inferencia, en lugar de generar tokens de texto. Esto permite formular preguntas tipadas con criterios explícitos y obtener una distribución de probabilidad normalizada.

El corpus de entrenamiento combina datos públicos de propósito general con datos internos corporativos de DLP y augmentación multilingüe. La model card indica explícitamente que no se distribuyen filas de entrenamiento, calibración, validación ni test, ni etiquetas, ejemplos generados, estado del optimizador o adaptadores, y que los nombres de datasets, rutas internas, recuentos de muestras y reglas de generación no se revelan. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO; el proceso es un fine-tuning supervisado con LoRA fusionado. El paquete incluye metadatos de calibración para la cuantización y un cargador personalizado que requiere CUDA.

## Capacidades

- Clasificación de documentos a nivel de documento mediante preguntas booleanas tipadas (`is_dlp`, `is_*`).
- Interfaz de decisión con opciones definidas por el usuario: modos `choice`, `noul` y `score`, con devolución de probabilidades por opción.
- Evaluación de criterios personalizados pasados en la llamada (`instructions` y `criteria`), lo que permite adaptar la pregunta sin reentrenar.
- Soporte multilingüe para inglés, coreano y japonés, con augmentación específica para japonés.
- Detección de contenido sensible orientada a DLP (categorías tipadas configurables por el integrador).
- No genera texto libre: la salida es una distribución de probabilidad sobre opciones.
- No realiza extracción de fragmentos (spans) ni conteo de hallazgos; la decisión es a nivel de documento.
- Tool calling, function calling, agentes y razonamiento multi-paso: no documentados; la interfaz está diseñada para decisión puntual, no para flujos agénticos.

## Casos de uso

- Clasificación DLP en pasarelas de correo corporativo: el modelo recibe el cuerpo del mensaje y una pregunta tipada (`is_dlp`) y devuelve la probabilidad de que contenga datos sensibles, permitiendo umbrales de bloqueo o cuarentena antes del envío.
- Etiquetado de documentos en repositorios internos: se formula una batería de preguntas `is_*` (por ejemplo, presencia de identificadores personales o credenciales) y se obtiene una decisión por categoría sin necesidad de extraer el fragmento exacto.
- Cumplimiento normativo en Corea y Japón: el soporte nativo de coreano y japonés, junto con la augmentación japonesa, lo hace adecuado para revisiones de contenido en esos idiomas dentro de flujos de protección de datos.
- Moderación de contenido en plataformas con tráfico multilingüe EN/KO/JA: la interfaz de opciones permite definir criterios de política y obtener una probabilidad calibrada por criterio, facilitando la revisión humana de casos límite.
- Enriquecimiento de pipelines de eDiscovery o auditoría interna: clasificación por lotes de documentos con preguntas tipadas configurables, integrable como paso previo a la revisión legal.
- Investigación académica en clasificación de seguridad: la licencia permite investigación no comercial y el paquete autocontenido facilita reproducir la inferencia sin dependencias privadas, siempre sobre hardware NVIDIA con CUDA.
- Pruebas de concepto internas no comerciales: validación de la interfaz `decide()` con criterios propios antes de solicitar una licencia comercial a QueryPie.

## Benchmarks y rendimiento

Los datos disponibles corresponden al checkpoint fuente sin fusionar en BF16, no a este paquete fusionado y cuantizado a 8 bits. La model card advierte que no constituyen un benchmark nuevo del paquete publicado.

| Metrica | Resultado |
|---|---:|
| Macro-F1 global (excluyendo biométrico) | 97,77 % |
| Macro-F1 inglés (EN) | 97,79 % |
| Macro-F1 coreano (KO) | 97,83 % |
| Macro-F1 japonés (JA) | 98,13 % |
| Registros de evaluación | 6.281 |

`is_biometric` tiene cero filas positivas y queda excluido de los resúmenes macro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 13,0 GB en 8 bits; se recomienda al menos 16 GB de VRAM para cargar pesos y overhead del cargador, y 24 GB o más para margen con lotes mayores. Cifra exacta no disponible.
- GPU validadas: NVIDIA H200 con CUDA según la model card. Otras GPU NVIDIA con CUDA probablemente compatibles, pero no validadas oficialmente.
- GPU de consumo: por tamaño (13 GB en 8 bits) podría caber en RTX 4090 (24 GB) o RTX 3090 (24 GB); no está validado por el autor.
- Despliegue: cargador personalizado de Transformers con `AutoModel.from_pretrained(..., trust_remote_code=True, device="cuda:0")` y llamada a `decide()`. Los pipelines genéricos de generación de texto y la inferencia alojada no están validados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QEV2.1-12B-8BIT | 12B | No disponible | Decisión tipada DLP (EN/KO/JA) | QueryPie AI Research License v1.0 (comercial con permiso) | Hugging Face, solo inferencia |
| google/gemma-4-12B-it | 12B | No disponible | Generación de texto general | Licencia upstream de Gemma | Hugging Face |
| Clasificadores DLP dedicados (reglas/regex) | No aplica | No aplica | Reglas deterministas | Variable | Amplia |

La comparación con clasificadores DLP basados en reglas es cualitativa: QEV2.1 ofrece generalización semántica y multilingüe, mientras que las reglas son deterministas y auditables pero frágiles ante variaciones. No se dispone de benchmarks comparativos directos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el corpus interno corporativo puede introducir sesgos de dominio no declarados.
- Riesgo de alucinación: la salida es una distribución de probabilidad, no texto; el riesgo se traslada a falsos positivos o negativos en la clasificación, no a invención de contenido.
- Limitaciones de idioma: solo EN, KO y JA validados; otros idiomas no están soportados oficialmente.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar documentos largos con garantías.
- Licencia: el uso comercial requiere permiso escrito previo de QueryPie; las operaciones de negocio, desarrollo de producto y pruebas de concepto con motivación comercial no están cubiertas por el permiso de investigación gratuito.
- Producción: el autor no valida pipelines genéricos de generación ni inferencia alojada; requiere `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Hardware: solo H200/CUDA validado; CUDA es obligatorio.
- Granularidad: decisión a nivel de documento, sin extracción de spans ni conteo de hallazgos.
- Datos: no se distribuyen datos de entrenamiento, calibración ni evaluación, lo que limita la auditoría independiente.
- `is_biometric` sin filas positivas: esa categoría no está realmente evaluada.

## Enlaces

- Hugging Face: https://huggingface.co/querypieai/QEV2.1-12B-8BIT
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Contacto comercial de QueryPie: https://www.querypie.com/en/contact-us
- README en coreano: README.ko.md (en el repositorio)
- README en japonés: README.ja.md (en el repositorio)
- Documentación de evaluación: EVALUATION.md, evaluation.json, evaluation/ (en el repositorio)
- Manifiesto e integridad: MANIFEST.sha256, provenance.json, validation.json (en el repositorio)
- Licencias: LICENSE, LICENSES/Apache-2.0.txt, THIRD_PARTY_LICENSES.md, NOTICE (en el repositorio)
