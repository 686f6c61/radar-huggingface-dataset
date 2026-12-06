# querypieai/QEV1.1-9B-8BIT

## Resumen

QEV1.1-9B-8BIT es un modelo especializado en clasificación de documentos para prevención de fuga de datos (DLP, Data Loss Prevention) desarrollado por QueryPie AI. No es un modelo generativo de propósito general: se construye sobre el backbone de Qwen/Qwen3.5-9B-Base y se publica como un clasificador de decisiones tipadas que devuelve probabilidades sobre opciones predefinidas en lugar de texto libre. Su interfaz `decide()` evalúa preguntas binarias del tipo `is_dlp` y otras preguntas directas de tipo `is_*`, manteniendo el esquema QEV (`choice`, `noul`, `score`) del proyecto original.

La relevancia del modelo está en su enfoque de despliegue autocontenido: el repositorio incluye el backbone fusionado completo, tokenizador, una cabeza de punteros en FP32, metadatos de calibración y un cargador personalizado de Transformers, sin necesidad de descargar el modelo base por separado ni adaptadores externos. La versión publicada aplica cuantización LLM.int8 (bitsandbytes, umbral 6.0) sobre un checkpoint BF16 previamente fusionado con LoRA, lo que reduce el peso del repositorio a 11,0 GB.

El modelo está orientado a entornos empresariales multilingües con foco en japonés, además de inglés y coreano. Su licencia es restrictiva: permite investigación personal y académica no comercial, pero exige permiso escrito de QueryPie para cualquier uso comercial, lo que condiciona su adopción en producción sin un acuerdo previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base Qwen/Qwen3.5-9B-Base) con cabeza de punteros FP32 para decisión tipada |
| Parametros totales | 9B (según denominación del modelo base; no se detalla el recuento exacto en la información disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8bit LLM.int8 (bitsandbytes, umbral 6.0); checkpoint fuente en BF16 |
| Idiomas soportados | en, ko, ja |
| Licencia | QueryPie AI Research License v1.0 (uso comercial solo con permiso escrito) |
| Formato de pesos | safetensors (repositorio de 11,0 GB); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte del backbone decoder-only de Qwen/Qwen3.5-9B-Base (revisión `68c46c4b3498877f3ef123c856ecfde50c39f404`) y le añade una cabeza de punteros en FP32 que transforma la salida del modelo en probabilidades sobre opciones discretas. La interfaz `decide()` recibe un documento y una especificación de pregunta tipada (por ejemplo, `{"dlp": {"type": "noul", "instructions": "...", "criteria": {"false": "No", "true": "Yes"}}}`) y devuelve la distribución de probabilidad sobre las opciones, no texto generado. El flujo de publicación fusiona primero el adaptador LoRA en el checkpoint BF16 y después aplica la conversión a LLM.int8 con bitsandbytes; la cabeza de punteros, los embeddings, las rutas de normalización y las rutas de outliers permanecen en coma flotante.

El corpus de entrenamiento combina datos públicos de propósito general con datos internos corporativos de DLP y aumentación multilingüe, con un refuerzo específico para japonés. El repositorio no distribuye filas de entrenamiento, calibración, validación o test, ni etiquetas, ejemplos generados, estado del optimizador o archivos de adaptador; los nombres de datasets, rutas internas, recuentos de muestras y reglas de generación se declaran intencionadamente no divulgados. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de documentos a nivel de documento para DLP: evalúa `is_dlp` y preguntas directas `is_*` sobre contenido sensible.
- Decisión tipada con salida de probabilidades: devuelve `choice`, `noul` y `score` en lugar de texto generado.
- Multilingüe en inglés, coreano y japonés, con aumentación específica para japonés.
- Interfaz autocontenida: el paquete incluye backbone, tokenizador, cabeza de punteros, cargador personalizado, ejemplo de serving y metadatos de evaluación.
- Integración con Transformers mediante `AutoModel` y `decide()` con `trust_remote_code=True`.
- No soporta generación de texto validada: los pipelines genéricos de text-generation y el hosting de inferencia no están validados según la model card.
- No extrae spans ni recuentos de hallazgos: la interfaz realiza decisiones a nivel de documento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Clasificación DLP en pasarelas de correo corporativo: el modelo evalúa cada mensaje saliente con preguntas tipadas (`is_dlp`, tipos concretos) y devuelve probabilidades que el sistema puede umbralizar antes de bloquear o marcar el envío.
- Prevención de fuga en herramientas SaaS: integrado en un proxy de salida, clasifica documentos y prompts antes de que se envíen a servicios externos, usando la salida probabilística para decidir bloqueo o revisión humana.
- Cumplimiento normativo en entornos japonófonos: el foco en japonés y los resultados reportados de Macro-F1 del 98,46% en JA lo hacen adecuado para flujos de negocio en Japón donde otros clasificadores multilingües rinden peor.
- Etiquetado y triaje de repositorios documentales: procesa lotes de documentos para asignar etiquetas de sensibilidad y priorizar la revisión manual de los casos con menor confianza.
- Filtrado previo en pipelines de ingesta de datos: descarta o aísla documentos con contenido sensible antes de indexarlos en sistemas RAG o de búsqueda interna.
- Evaluación de políticas DLP personalizadas: la interfaz `noul` permite definir criterios propios por tipo de pregunta, de modo que el equipo de seguridad puede adaptar las políticas sin reentrenar el modelo.
- Investigación académica en clasificación de contenido sensible: la licencia permite uso académico no comercial, lo que facilita la reproducibilidad en estudios sobre DLP y privacidad.

## Benchmarks y rendimiento

Los resultados publicados corresponden al checkpoint fuente BF16 sin fusionar, no a este paquete fusionado y cuantizado a 8 bits. La model card indica que se trata de una referencia histórica y no de un benchmark nuevo del paquete 8bit. `validation.json` recoge comprobaciones de recarga serializada y un smoke test de nueve preguntas.

| Metrica | Resultado |
|---|---:|
| Macro-F1 global (excluyendo biométrico) | 97,72% |
| Macro-F1 EN | 96,69% |
| Macro-F1 KO | 98,29% |
| Macro-F1 JA | 98,46% |
| Registros de evaluación | 6.281 |

`is_biometric` tiene cero filas positivas y queda excluido de los resúmenes macro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,0 GB en 8bit LLM.int8; se recomienda al menos 16-24 GB de VRAM para margen de activaciones y contexto, aunque la cifra exacta no está publicada.
- GPU validadas: NVIDIA H200 con CUDA según la model card. No se documentan otras GPU validadas.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU consumer; el requisito de CUDA es explícito y la cuantización LLM.int8 de bitsandbytes funciona en GPU NVIDIA, pero la validación oficial solo cubre H200.
- Despliegue: `AutoModel.from_pretrained(..., trust_remote_code=True, device="cuda:0")` con el cargador personalizado. No se validan vLLM, llama.cpp, Ollama ni TGI; los pipelines genéricos de generación de texto no están soportados.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito de software: `trust_remote_code=True` obligatorio por el código personalizado de carga y la cabeza de punteros.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación DLP tipada en la documentación proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-9B-Base, pero no se han publicado comparativas directas con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QEV1.1-9B-8BIT | 9B | no disponible | Clasificación DLP tipada | QueryPie AI Research License v1.0 | Hugging Face, 105 descargas |
| Alternativas DLP comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial requiere permiso escrito previo de QueryPie o un acuerdo de licencia comercial separado; las operaciones de negocio, el desarrollo de producto y las pruebas de concepto con motivación comercial no están cubiertas por el permiso de investigación gratuito.
- Los resultados de evaluación publicados corresponden al checkpoint BF16 sin fusionar, no al paquete 8bit; la cuantización puede degradar ligeramente el rendimiento y no se ha publicado una reevaluación completa.
- La interfaz realiza decisiones a nivel de documento y no extrae spans ni recuentos de hallazgos, lo que limita su uso en flujos que requieran localización del contenido sensible.
- `is_biometric` no tiene filas positivas en la evaluación, por lo que su comportamiento en esa categoría no está validado.
- Solo se validan tres idiomas (en, ko, ja); el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgo en la información disponible; al ser un clasificador con salida probabilística, los errores se manifiestan como falsos positivos o negativos, no como texto inventado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor del modelo; conviene auditar el cargador antes de desplegarlo en producción.
- Hardware validado limitado a NVIDIA H200/CUDA; no hay garantías de funcionamiento en otras plataformas.
- Los datos de entrenamiento no se distribuyen ni se relicencian, lo que dificulta la auditoría externa del corpus y de los posibles sesgos.
- El repositorio no incluye scripts de entrenamiento, adaptadores ni estado del optimizador, aunque la publicación de pesos completos no impide técnicamente un fine-tuning posterior sujeto a los términos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/querypieai/QEV1.1-9B-8BIT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Contacto comercial de QueryPie: https://www.querypie.com/en/contact-us
- README en coreano: https://huggingface.co/querypieai/QEV1.1-9B-8BIT/blob/main/README.ko.md
- README en japonés: https://huggingface.co/querypieai/QEV1.1-9B-8BIT/blob/main/README.ja.md
- Documentación de evaluación: https://huggingface.co/querypieai/QEV1.1-9B-8BIT/blob/main/EVALUATION.md
- Licencia: https://huggingface.co/querypieai/QEV1.1-9B-8BIT/blob/main/LICENSE
