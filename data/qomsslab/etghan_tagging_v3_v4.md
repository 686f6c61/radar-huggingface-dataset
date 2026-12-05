# QomSSLab/etghan_tagging_v3_v4

## Resumen

El modelo `QomSSLab/etghan_tagging_v3_v4` es un modelo de clasificación de tokens (token classification) desarrollado por QomSSLab, construido sobre la arquitectura XLM-RoBERTa. Está diseñado específicamente para tareas de etiquetado secuencial sobre texto en persa (código de idioma `fa`), lo que lo sitúa en el ámbito del procesamiento de lenguaje natural para una única lengua de bajos recursos relativos en el ecosistema de modelos abiertos.

El modelo cuenta con 558.867.482 parámetros totales según los pesos en formato safetensors, lo que corresponde a la variante base de XLM-RoBERTa (aproximadamente 560 millones de parámetros). Se distribuye a través de la librería Transformers y es compatible con endpoints de inferencia. El repositorio ocupa 2,3 GB, coherente con pesos en precisión completa o media para ese número de parámetros.

La relevancia de este modelo radica en su especialización: frente a los grandes modelos generativos multilingües, ofrece una solución compacta y dedicada al etiquetado de tokens en persa, tarea útil para extracción de entidades, etiquetado morfosintáctico o anotación lingüística. No obstante, la información pública disponible es muy limitada: no se detallan datos de entrenamiento, benchmarks ni condiciones de licencia, y el acceso está restringido mediante gating en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 558.867.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a XLM-RoBERTa, un transformer encoder de tipo RoBERTa entrenado de forma multilingüe en su origen, aquí adaptado mediante fine-tuning para clasificación de tokens sobre texto persa. El número de parámetros (558,9 millones) coincide con la configuración base de XLM-RoBERTa, con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, aunque estos detalles no se confirman explícitamente en la información disponible.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones técnicas específicas. Tampoco se documenta el esquema de etiquetas (tag set) empleado en la tarea de token classification, dato crítico para interpretar las salidas del modelo. Toda esta información debe considerarse no disponible.

## Capacidades

- Clasificación de tokens sobre texto en persa (token classification), orientada a tareas de etiquetado secuencial como reconocimiento de entidades nombradas o anotación lingüística.
- Procesamiento de texto monolingüe en persa (fa); no se documenta soporte para otros idiomas.
- Integración con la librería Transformers mediante el pipeline `token-classification`.
- Compatibilidad con endpoints de inferencia de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad generativa: es un modelo encoder de clasificación, no un modelo de generación de texto.

## Casos de uso

- Reconocimiento de entidades nombradas en persa: el modelo puede etiquetar personas, organizaciones y lugares en documentos persas, siempre que el esquema de etiquetas del fine-tuning coincida con el de la aplicación; requiere verificar el tag set antes de desplegar.
- Anotación lingüística asistida: útil para preetiquetar corpus persas (morfología, POS si el tag set lo contempla) y reducir el esfuerzo de anotación manual en proyectos de corpus.
- Extracción de información estructurada: a partir de las etiquetas de tokens, se pueden construir pipelines de extracción de campos en documentos persas (contratos, formularios, noticias).
- Preprocesado para sistemas de búsqueda o indexación en persa: el etiquetado de entidades permite enriquecer índices y mejorar la recuperación de información en esa lengua.
- Moderación o filtrado de contenido en persa: si el tag set incluye categorías relevantes, el modelo puede asistir en la detección de segmentos de interés en textos.
- Investigación en NLP para lenguas de bajos recursos: sirve como baseline especializado en persa para experimentos de etiquetado secuencial, con un tamaño manejable (560 M de parámetros) frente a modelos generativos de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (558,9 M de parámetros), más overhead de activaciones y tokenizador; en fp16, alrededor de 1,1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16 con lotes pequeños; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas (GTX 1660 en adelante con fp16, RTX 3060/4060 y superiores con holgura).
- Opciones de despliegue: pipeline `token-classification` de Transformers, servidores de inferencia compatibles con endpoints de Hugging Face, y en general cualquier stack que cargue safetensors con Transformers (por ejemplo, TGI si el formato es compatible). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 560 M de parámetros, la inferencia es ligera en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QomSSLab/etghan_tagging_v3_v4 | 558,9 M | no disponible | Token classification (persa) | no disponible | Gated en Hugging Face |
| xlm-roberta-base | ~560 M | 512 tokens | Encoder multilingüe base | MIT | Abierto |
| Modelos NER persas en Hugging Face | variable | variable | Token classification (persa) | variable | Variable |

La comparación con alternativas específicas para persa no puede completarse con datos verificables en la información proporcionada; se indica como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos persas no especificados, puede heredar sesgos del corpus de ajuste fino.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto libre, pero puede producir etiquetas incorrectas con alta confianza en dominios distintos al de entrenamiento.
- Limitaciones de contexto e idioma: monolingüe en persa; la longitud de contexto no se confirma, y XLM-RoBERTa base está limitado a 512 tokens en su configuración original.
- Restricciones de licencia: la licencia no está disponible, lo que impide determinar si el uso comercial está permitido; debe consultarse antes de cualquier despliegue en producción.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face, lo que añade fricción a la integración automatizada.
- Falta de documentación: no se detallan el tag set, los datos de entrenamiento ni métricas de evaluación, lo que dificulta validar su idoneidad para una tarea concreta.
- Madurez: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QomSSLab/etghan_tagging_v3_v4
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
