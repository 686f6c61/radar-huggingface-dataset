# vishuAIML/clauzient-inlegalbert-clauses

## Resumen

`vishuAIML/clauzient-inlegalbert-clauses` es un modelo de clasificación de texto basado en la arquitectura BERT, con 109.559.140 parámetros (~110 millones) y un tamaño de repositorio de 0,4 GB en formato safetensors. El nombre sugiere un ajuste fino orientado a la clasificación de cláusulas en el ámbito legal, probablemente partiendo de una base tipo InLegalBERT (modelo BERT preentrenado sobre corpus jurídicos indios), aunque la model card no lo confirma explícitamente. Lo desarrolla el usuario `vishuAIML`, un perfil individual sin trayectoria pública verificable en el ecosistema.

La relevancia de este modelo es limitada en el estado actual: no tiene descargas ni likes, la model card es la plantilla automática de Hugging Face sin ninguna sección completada, y no se declara licencia ni idiomas soportados. Es, por tanto, un artefacto experimental o un trabajo en curso más que un modelo listo para producción. Su interés potencial reside en el nicho: la clasificación automática de cláusulas contractuales es una tarea con demanda real en legaltech (revisión de contratos, extracción de obligaciones, detección de cláusulas abusivas), y un encoder BERT de 110M parámetros es barato de desplegar y rápido en inferencia.

No obstante, cualquier evaluación seria requiere validar el modelo contra un conjunto de datos propio, ya que no hay información sobre datos de entrenamiento, etiquetas, métricas ni procedencia del checkpoint base. La ficha que sigue refleja esta escasez de información de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, presumiblemente base; no confirmado en la model card) |
| Parametros totales | 109.559.140 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los BERT base suelen soportar 512 tokens, pero no se confirma) |
| Tipos de cuantizacion | No disponible (al ser un encoder de 110M, cuantizaciones INT8/INT4 son viables tecnicamente, pero no se documentan) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Libreria | transformers |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con 109.559.140 parámetros, lo que encaja con la configuración estándar de BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110M parámetros). El tag `arxiv:1910.09700` de la ficha de Hugging Face corresponde al artículo de Lacoste et al. sobre estimación de emisiones de carbono, no a un paper del modelo; es un artefacto de la plantilla automática y no debe interpretarse como referencia técnica.

No hay información sobre el checkpoint base del que parte el ajuste fino. El nombre "inlegalbert" sugiere que podría derivar de InLegalBERT, un BERT preentrenado sobre corpus legales indios, pero esto es una inferencia a partir del identificador y no está confirmado. Tampoco se documentan los datos de entrenamiento (número de ejemplos, dominio, esquema de etiquetas), el procedimiento de ajuste (learning rate, épocas, función de pérdida), ni si hubo validación o técnicas de regularización. La model card es la plantilla por defecto de Hugging Face sin ninguna sección rellenada, lo que impide cualquier evaluación de la calidad del ajuste.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado presumiblemente a clasificar cláusulas legales en categorías predefinidas (el esquema de etiquetas no se documenta).
- Extracción de embeddings de texto: los tags incluyen `text-embeddings-inference`, lo que indica compatibilidad con el servidor de embeddings de Hugging Face para generar representaciones vectoriales.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse en Hugging Face Inference Endpoints.
- Generación de texto: no. Es un encoder, no un modelo generativo.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o agentes: no disponible.
- Capacidades multilingües: no disponibles (no se declara ningún idioma).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Clasificación de cláusulas contractuales: el uso natural del modelo es etiquetar fragmentos de contratos (por ejemplo, cláusulas de confidencialidad, penalización, rescisión o jurisdicción) en un pipeline de revisión documental. Un encoder de 110M parámetros procesa cada fragmento en milisegundos en CPU, lo que permite clasificar contratos completos por lotes sin GPU.
- Enrutamiento de documentos legales: en un sistema de gestión documental, el modelo podría decidir a qué flujo o departamento enviar cada contrato según su tipo de cláusulas, reduciendo la revisión manual previa.
- Detección de cláusulas de riesgo: integrado en una herramienta de legaltech, podría marcar fragmentos que requieran revisión humana (cláusulas abusivas, limitaciones de responsabilidad) antes de la firma.
- Extracción de metadatos estructurados: combinado con un extractor posterior, la clasificación de cláusulas sirve para poblar campos estructurados de un repositorio contractual (fechas, partes, obligaciones).
- Filtrado previo en pipelines RAG legales: usar el modelo como clasificador para decidir qué fragmentos de un corpus jurídico merecen indexarse o recuperarse en un sistema de preguntas y respuestas sobre contratos.
- Anotación asistida para equipos jurídicos: el modelo puede pre-etiquetar grandes volúmenes de contratos y que los abogados solo revisen las discrepancias, acelerando la creación de datasets propios.
- Búsqueda semántica de cláusulas: usando los embeddings del encoder, construir un índice vectorial para localizar cláusulas similares entre contratos históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,44 GB en fp32 (110M parámetros × 4 bytes), ~0,22 GB en fp16, ~0,11 GB en INT8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GTX 1650 son suficientes. También funciona en CPU con latencias aceptables para clasificación por lotes.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (tag declarado), Hugging Face Inference Endpoints (tag declarado). No se documenta soporte para vLLM, llama.cpp u Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles. Para un BERT-base en GPU moderna, es razonable esperar miles de clasificaciones por segundo en batch, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vishuAIML/clauzient-inlegalbert-clauses | 109,6M | No disponible | Clasificación de cláusulas | No disponible | Hugging Face (0 descargas) |
| nlpaueb/legal-bert-base-uncased | ~110M | 512 tokens | Clasificación/embeddings legales | MIT (según el modelo original) | Hugging Face, ampliamente usado |
| casehold/legalbert | ~110M | 512 tokens | Clasificación legal | No disponible | Hugging Face |
| ProsusAI/finbert | ~110M | 512 tokens | Clasificación financiera | No disponible | Hugging Face |

La comparación es aproximada: los tres alternativos son BERT-base ajustados a dominios especializados, pero ninguno está específicamente orientado a clasificación de cláusulas contractuales. La ventaja de este modelo sería su especialización (si se confirma), y su desventaja, la ausencia total de documentación, licencia y validación frente a alternativas con model cards completas.

## Limitaciones y advertencias

- Model card vacía: todas las secciones son la plantilla por defecto, sin información sobre datos, entrenamiento, evaluación o uso previsto.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Idiomas no declarados: se desconoce si funciona en castellano o solo en inglés (o en el idioma del corpus base, posiblemente legal indio).
- Sin benchmarks ni métricas: no hay evidencia de calidad; cualquier uso requiere validación con datos propios.
- Riesgo de alucinación: bajo en sentido generativo (es un clasificador), pero riesgo de clasificaciones erróneas sin calibración conocida.
- Sesgos: desconocidos; si el corpus base es legal indio, puede arrastrar sesgos de esa jurisdicción y no transferir bien a contratos españoles o europeos.
- Cero tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un artefacto experimental sin validación comunitaria.
- El tag `arxiv:1910.09700` no es un paper del modelo, sino la referencia de la calculadora de emisiones de la plantilla; no debe citarse como base técnica.
- Fecha de creación futura (2026-12-04): metadato anómalo que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishuAIML/clauzient-inlegalbert-clauses
- Paper de referencia del tag (Lacoste et al., estimación de emisiones): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
