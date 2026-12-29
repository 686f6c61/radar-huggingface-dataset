# t-suun/gemma-4-12B-it-abliterated-GGUF

## Resumen

Gemma-4-12B-it abliterated GGUF es una variante cuantizada en formato GGUF del modelo t-suun/gemma-4-12B-it-abliterated, que a su vez deriva de google/gemma-4-12B-it. El autor, t-suun, aplica la tecnica de abliteration (eliminacion de direcciones de rechazo en los pesos) mediante la herramienta heretic-llm con el modificador ARA, con el objetivo de reducir la tasa de rechazos de 99/100 a 11/100 en el conjunto mlabonne/harmful_behaviors, manteniendo una divergencia KL de 0,0734 frente al modelo original.

El modelo tiene 11.907.350.576 parametros (aproximadamente 11,9 mil millones) y se distribuye en un repositorio de 100,8 GB que contiene multiples cuantizaciones GGUF para su uso con llama.cpp y Ollama. La licencia declarada es Apache-2.0 y el unico idioma soportado segun los metadatos es el ingles. Las cuantizaciones no se han reevaluado por separado: las metricas de rechazo y KL corresponden al modelo padre en BF16.

Su relevancia actual reside en que permite ejecutar en hardware de consumo un modelo de ~12B sin los filtros de rechazo del modelo original, orientado a casos de red-teaming, evaluacion de seguridad y generacion de contenido sin censura por palabras clave. La arquitectura detallada y la longitud de contexto no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de google/gemma-4-12B-it; no se detalla en la model card) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones; el repositorio ocupa 100,8 GB en total) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna (tipo de transformer, atencion, dimensiones de capas o mecanismos especiales) en la informacion proporcionada. Se sabe que el modelo base declarado es t-suun/gemma-4-12B-it-abliterated, un modelo abliterated derivado de google/gemma-4-12B-it, y que esta variante es su version cuantizada en GGUF.

El proceso de abliteration se realizo con heretic-llm (modificador ARA). Segun la model card, los pesos BF16 del padre reducen la tasa de rechazo de 99/100 a 11/100 sobre `mlabonne/harmful_behaviors` (`test[:100]`), medido con `heretic.scorers.keyword_rate.KeywordRate`, con divergencia KL de 0,0734 sobre `mlabonne/harmless_alpaca` (`test[:100]`). La variacion en IFEval y GSM8K es de 0,0 puntos. No se detallan datos de entrenamiento (tokens, composicion del dataset) ni si hubo RLHF o DPO. Las cuantizaciones GGUF no se puntuaron por separado.

## Capacidades

- Generacion de texto conversacional en ingles.
- Reduccion de rechazos por palabras clave (abliteration), lo que facilita responder a peticiones que el modelo original rechazaria.
- Evaluacion de red-teaming y analisis de seguridad, segun los tags del repositorio (`red-teaming`, `lm-eval`).
- Uso con llama.cpp y Ollama (tags `llama.cpp`, `ollama`).
- Capacidad de seguir instrucciones y razonamiento matematico conservados respecto al padre (IFEval y GSM8K sin variacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun los metadatos.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para generar respuestas que el modelo original bloquearia, permitiendo probar detectores de contenido inseguro en pipelines de evaluacion sin depender de APIs externas.
- Investigacion sobre abliteration: con KL de 0,0734 y variacion 0,0 en IFEval/GSM8K, es un caso de estudio para medir el impacto de eliminar direcciones de rechazo sobre capacidades generales.
- Despliegue local en consumer GPU: al estar en GGUF, puede ejecutarse con Ollama o llama.cpp en equipos sin GPU de datacenter, lo que facilita prototipos y pruebas offline.
- Generacion de texto sin restricciones por palabras clave en entornos controlados: util para agregar texto masivo o reescritura de contenido en entornos de laboratorio aislados.
- Aplicaciones conversacionales en produccion interna: puede integrarse como endpoint compatible en flujos de chat (tag `conversational`, `endpoints_compatible`) siempre que se acepte la ausencia de filtros de rechazo.
- Benchmarking comparativo de cuantizaciones: al distribuir varias cuantizaciones GGUF (repositorio de 100,8 GB), sirve para comparar degradacion entre niveles de cuantizacion frente al BF16 padre, aunque las cuantizaciones no se hayan reevaluado oficialmente.

## Benchmarks y rendimiento

| Metrica | Base google/gemma-4-12B-it | Abliterated (BF16, padre) | Notas |
|---|---|---|---|
| Tasa de rechazo (n=100) | 99/100 | 11/100 (−88 puntos, −88,9 % rel.) | `mlabonne/harmful_behaviors`, `KeywordRate` |
| Divergencia KL | — | 0,0734 | `mlabonne/harmless_alpaca` |
| IFEval Δ | — | 0,0 pt | Respecto al padre |
| GSM8K Δ | — | 0,0 pt | Respecto al padre |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Las cuantizaciones GGUF no se reevaluaron por separado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de ~11,9B en GGUF, la VRAM depende de la cuantizacion elegida (las cuantizaciones tipicas rondan entre ~6 GB en Q4 y ~24 GB en Q8, valores orientativos no publicados por el autor).
- GPU recomendadas: no indicadas en la model card.
- Compatibilidad con consumer GPU: previsiblemente apta en GPU de consumo segun cuantizacion, pero no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama (tags explicitos); endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| t-suun/gemma-4-12B-it-abliterated-GGUF | ~11,9B | No disponible | Rechazos 11/100 (padre BF16), KL 0,0734 | Apache-2.0 | Hugging Face (0 descargas, 1 like en el momento de la ficha) |
| t-suun/gemma-4-12B-it-abliterated | ~11,9B | No disponible | Rechazos 11/100, KL 0,0734 | No disponible | Hugging Face |
| google/gemma-4-12B-it | ~11,9B | No disponible | Rechazos 99/100 | No disponible | Hugging Face (modelo base) |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce rechazos a proposito: el modelo respondera a peticiones que el gemma original bloquea, con riesgo claro de contenido inseguro o inapropiado en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la KL de 0,0734 indica deriva respecto al padre, pero no se han medido tasas de alucinacion.
- Las metricas de rechazo y KL corresponden al padre BF16; las cuantizaciones GGUF no se han reevaluado, por lo que el comportamiento de cada quant puede diferir.
- Soporte de idiomas restringido a ingles segun los metadatos; no se indica multilingue.
- No se detalla la longitud de contexto soportada; no se garantiza comportamiento correcto en contextos largos.
- Licencia Apache-2.0 declarada: uso comercial permitido tecnicamente, pero la naturaleza uncensored del modelo exige evaluacion propia de compliance y seguridad.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso extensivo ni validacion comunitaria.
- No se indican requisitos de hardware, tool calling ni capacidades multimodales; no asumir que las soporta.

## Enlaces

- Hugging Face: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated-GGUF
- Modelo padre: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated
- Archivos GGUF: https://huggingface.co/t-suun/gemma-4-12B-it-abliterated-GGUF/tree/main
