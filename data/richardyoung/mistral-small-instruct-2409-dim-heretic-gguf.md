# richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-Instruct-2409-DiM-heretic, un derivado de Mistral Small Instruct 2409 (22.2 mil millones de parametros) sometido a un proceso de "abliteration" o "heretic" que elimina los mecanismos de rechazo y alineacion de seguridad del modelo original. El autor, richardyoung, publica esta version cuantizada para su uso con llama.cpp y Ollama, manteniendo el pipeline de text-generation y anadiendo la etiqueta imatrix, lo que indica que las cuantizaciones se generaron con matrices de importancia para preservar la calidad en tasas de compresion agresivas.

El modelo resuelve el problema de desplegar un modelo de 22B en hardware de consumo mediante cuantizaciones GGUF, al tiempo que ofrece una variante sin censura para investigacion sobre alineacion, robustez y comportamiento de modelos. Es relevante ahora porque combina un modelo base de calidad contrastada (Mistral Small 2409) con tecnicas de ablacion de seguridad y un formato de despliegue ampliamente adoptado.

La ficha se basa exclusivamente en la informacion disponible en la pagina de Hugging Face; los datos tecnicos no publicados se indican como no disponibles. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral Small Instruct 2409); detalles especificos de la ablacion no disponibles |
| Parametros totales | 22.247.282.688 (22,2 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE segun los datos disponibles) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (multiples niveles de cuantizacion; niveles concretos no disponibles); generadas con imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License, etiquetada como "other" en los tags) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Mistral Small Instruct 2409, un transformer decoder-only de 22,2 mil millones de parametros. Sobre este modelo base, el autor aplico un proceso de "heretic" o abliteration, una tecnica que identifica y modifica las direcciones de activacion asociadas a comportamientos de rechazo para reducir la negativa del modelo a responder determinadas peticiones. Los detalles concretos del proceso (capas intervenidas, metodos de identificacion de direcciones, datos de calibracion) no estan disponibles en la informacion proporcionada.

Las cuantizaciones GGUF se generaron con matrices de importancia (imatrix), una tecnica que pondera la importancia de cada peso durante la cuantizacion para minimizar la perdida de calidad, especialmente en niveles de compresion bajos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales en el derivado heretic.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Mistral Small Instruct 2409.
- Razonamiento y respuesta a instrucciones en formato chat.
- Generacion de codigo y matematicas (capacidades del modelo base; no verificadas especificamente en esta variante).
- Comportamiento sin censura: el proceso heretic reduce los rechazos ante peticiones que el modelo original declinaria.
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idiomas; el modelo base soporta mas idiomas, pero no se confirma en esta variante.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento, comparando respuestas con el modelo original en tareas controladas.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a un modelo que evade rechazos, midiendo tasas de deteccion.
- Despliegue local en hardware de consumo: las cuantizaciones GGUF permiten ejecutar un modelo de 22B en GPUs con VRAM limitada mediante llama.cpp u Ollama, sin infraestructura de servidor.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria filtros, en entornos de investigacion y con supervision humana.
- Experimentacion con tecnicas de cuantizacion: el uso de imatrix permite comparar la degradacion de calidad entre niveles de cuantizacion sobre un modelo de 22B, como referencia para estudios de compresion.
- Prototipado de pipelines de inferencia: integracion en flujos locales de generacion de texto para pruebas de concepto que requieran un modelo de mayor tamano que los tipicos 7B-8B, con la ventaja de no depender de APIs externas.
- Analisis de sesgos y contenido danino: estudio de los sesgos que emergen o se amplifican al eliminar la alineacion, con fines de documentacion y mitigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 22,2B en GGUF ocupa aproximadamente 13-14 GB en cuantizacion Q4_K_M, 17-18 GB en Q5_K_M, 22-24 GB en Q8_0 y en torno a 44 GB en FP16 (estimaciones basadas en el tamano de parametros; no confirmadas en la informacion proporcionada).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4-Q8; A100 40 GB o H100 para precision completa o contextos largos; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: si, en GPUs con 16-24 GB de VRAM usando cuantizaciones Q4-Q5; en GPUs de 8-12 GB requeriria cuantizaciones muy agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-DiM-heretic-GGUF | 22,2B | no disponible | mrl | GGUF | Variante sin censura, solo ingles, acceso restringido |
| Mistral Small Instruct 2409 (original) | 22,2B | 32k (segun documentacion publica de Mistral; no confirmado aqui) | Mistral Research License | safetensors | Modelo base alineado, multilingue |
| Modelos heretic/abliterated de 7B-8B | 7-8B | variable | variable | GGUF/safetensors | Menor calidad y capacidad, pero menor requisito de VRAM |

La comparativa con alternativas de la misma categoria se limita a lo anterior; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso heretic elimina los rechazos de seguridad: el modelo puede generar contenido danino, ofensivo o ilegal sin filtros, lo que lo hace inadecuado para produccion orientada al publico general.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la perdida de calidad inherente a la cuantizacion.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior al del modelo base.
- Licencia mrl (Mistral Research License): restringe el uso comercial; es imprescindible revisar los terminos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la distribucion y al uso en pipelines automatizados.
- Las cuantizaciones GGUF introducen degradacion adicional respecto al modelo base en safetensors; no se han publicado evaluaciones de esa perdida.
- No hay datos publicados sobre sesgos especificos de esta variante; se heredan los del modelo base y se anaden los derivados de la ablacion.
- Uso previsto: investigacion y experimentacion controlada; no se recomienda su empleo en aplicaciones comerciales o expuestas a usuarios sin supervision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-DiM-heretic
- Referencia arXiv indicada en los tags: arxiv:2611.17846 (no verificada en la informacion disponible)
- Mistral Small Instruct 2409 (modelo original de Mistral AI): no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
