# Penguin-N/schema-t31-dssat-think-r4

## Resumen

schema-t31-dssat-think-r4 es un checkpoint de politica de gestion de cultivos desarrollado por el equipo AgriManager (Penguin-N) y publicado como parte del benchmark AgriManager, aceptado en la pista Evaluations and Datasets de NeurIPS 2026. No es un asistente agronomico de proposito general: es un modelo Qwen/Qwen3-4B-Instruct-2507 afinado con GRPO para emitir una unica accion de manejo agricola en respuesta al prompt de un simulador de cultivos concreto (DSSAT en entrenamiento; WOFOST, DSSAT y Cycles en evaluacion).

El modelo resuelve el problema de generalizacion entre simuladores (transferencia cruzada T3.1, Tier 3): se entrena con el simulador DSSAT como fuente y se evalua en un panel de tres simuladores. La relevancia actual esta en que sirve como evidencia reproducible de que el aprendizaje por refuerzo con LLM puede transferirse entre entornos de simulacion agronomica, con semillas y manifiestos publicados para replicacion.

Arquitectura transformer heredada del modelo base (4B parametros), con formato de respuesta "think" en el que el razonamiento se emite dentro de etiquetas tool_call y la accion final dentro de etiquetas answer. El repositorio ocupa 17,7 GB y los pesos viven en ramas por checkpoint (step-100, step-200); la rama main no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers; tamano de repo 17,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros, y se afina con GRPO (Group Relative Policy Optimization) mediante VeRL 0.7.0. El ajuste corresponde al brazo T3.1 de transferencia cruzada entre simuladores con DSSAT como fuente, formato de respuesta "think" y semilla de entrenamiento 73 (replicate r4). Se publican dos revisiones, step-100 y step-200, siendo step-200 la terminal y la puntuada en el articulo; no hubo parada temprana y la regla de seleccion es el checkpoint terminal o ultimo valido, nunca el de mejor validacion.

Cada revision incluye un run_manifest.json con modelo base, semillas, calendario de entrenamiento, formato de respuesta y un SHA-256 por fichero. El entorno de entrenamiento es el bucle AgriManager sobre simuladores de cultivos; el modelo aprende a mapear el estado del simulador a acciones de manejo (riego, fertilizacion, etc.) en un formato estructurado. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la suite de evaluacion AgriManager-Framework/agrimanager-test-suite.

## Capacidades

- Generacion de acciones de manejo de cultivos en formato estructurado: razonamiento dentro de etiquetas tool_call y accion final dentro de etiquetas answer.
- Razonamiento de varios pasos en el bucle de simulacion AgriManager (modo "think").
- Interaccion con simuladores agronomicos: DSSAT (entrenamiento), WOFOST, DSSAT y Cycles (evaluacion).
- Transferencia cruzada entre simuladores como capacidad central evaluada (Tier 3).
- Generacion de texto en el dominio restringido de la gestion de cultivos; no se documentan capacidades generales de codigo, matematicas o vision.
- Soporte multilingue: no disponible.
- Tool calling / function calling general: no documentado; el formato tool_call se usa como contenedor del razonamiento, no como llamada a herramientas externas.
- Capacidades de agente: limitadas al bucle de entorno AgriManager.

## Casos de uso

- Evaluacion reproducible de metodos LLM-RL: el checkpoint sirve como referencia puntuable en el benchmark AgriManager con la suite held-out y el manifiesto de scoring, permitiendo comparar metodos de RL con semillas fijas.
- Investigacion en transferencia entre simuladores: permite estudiar como una politica entrenada en DSSAT se comporta en WOFOST y Cycles, aislando el efecto del simulador fuente.
- Desarrollo de politicas de manejo agricola en entorno simulado: el modelo emite acciones de gestion que pueden integrarse en el bucle AgriManager para experimentar con estrategias de riego y fertilizacion sin riesgo real.
- Base para nuevos afinamientos con GRPO: al ser Apache 2.0 y estar construido sobre Qwen3-4B, puede reutilizarse como punto de partida en otros brazos del benchmark o en variantes de simulador.
- Auditoria de metodologia: los manifiestos con SHA-256 y las tablas por semilla permiten verificar la reproducibilidad de resultados en publicaciones.
- Comparacion de formatos de respuesta: el evaluador rechaza puntuar el checkpoint en un formato distinto, lo que lo hace util para estudiar el impacto del modo "think" frente a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `results/tables/e4_by_seed.csv` del repositorio de codigo y al dataset `AgriManager-Framework/schema-results-t31` (directorio `schema-t31-dssat-think-r4/step-200/`) para los registros por episodio, pero no incluye cifras en el texto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 4B parametros en precision completa (fp16) se situaria en torno a 8-9 GB, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles. El autor advierte que la re-puntuacion en otros tipos de GPU cambia algunos episodios por split, lo que implica que el hardware afecta a los resultados de evaluacion.
- Cabe en GPU de consumo: no confirmado; por tamano del modelo base seria plausible en GPUs consumer con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: transformers con revision explicita (step-100 o step-200); el bucle de evaluacion oficial es `entrypoints/eval/e5_evaluate_checkpoint.sh` del repositorio de codigo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schema-t31-dssat-think-r4 | 4B | no disponible | Gestion de cultivos (simulacion) | Apache 2.0 | Hugging Face, revisiones step-100/step-200 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Otros brazos del benchmark AgriManager | no disponible | no disponible | Gestion de cultivos (simulacion) | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en simulacion (WOFOST, DSSAT, Cycles); las puntuaciones de simulador no son resultados de campo y sus recomendaciones no deben aplicarse a una explotacion agricola real.
- La referencia agronomica scriptada del articulo es un calendario codificado conservador, no calibrado con expertos ni con control optimo.
- Las puntuaciones usan decodificacion greedy; re-puntuar en otros tipos de GPU altera algunos episodios por split.
- El modelo no es un asistente agronomico de proposito general: espera el prompt de su simulador y responde con una unica accion.
- El evaluador rechaza puntuar el checkpoint en un formato de respuesta distinto al declarado en run_manifest.json.
- No hay informacion sobre sesgos, riesgo de alucinacion fuera del entorno de simulacion ni idiomas soportados.
- La rama main no contiene pesos; es obligatorio cargar una revision explicita.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero el uso fuera de simulacion no esta validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Penguin-N/schema-t31-dssat-think-r4
- Articulo (arXiv): https://arxiv.org/abs/2611.28844
- Codigo: https://github.com/AgriManager-Framework/AgriManager
- Suite de evaluacion held-out: https://huggingface.co/datasets/AgriManager-Framework/agrimanager-test-suite
- Dataset de resultados por episodio: https://huggingface.co/datasets/AgriManager-Framework/schema-results-t31
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
