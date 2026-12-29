# SZLHOLDINGS/SZL-Khipu-1.5B-abstain

## Resumen
SZL-Khipu-1.5B-abstain es un modelo de generacion de texto derivado de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, publicado por SZLHOLDINGS bajo licencia Apache 2.0. Se distribuye como adaptador y en formato GGUF para llama.cpp, con 1.942 descargas y 3,2 GB de tamano de repositorio. El modelo se presenta como una iteracion centrada en la capacidad de "abstencion" (abstenerse de responder cuando no hay base suficiente) y en la validez de planes generados.

El problema que pretende resolver es el de fiabilidad en tareas de generacion estructurada: planes validos, fundamentacion (grounding) y abstencion ante informacion insuficiente. Es relevante como ejemplo de adaptador pequeno, desplegable en local con llama.cpp, pero la evidencia publicada es muy limitada: evaluaciones con muestras de 5-11 casos, no verificadas, sin benchmarks estandar ejecutados y con un estado de publicacion marcado como no promovido por el propio autor.

La arquitectura heredada es la de Qwen2.5-1.5B-Instruct (transformer decoder-only de 1,5B parametros), aunque la model card no documenta de forma independiente la arquitectura ni el proceso de entrenamiento del adaptador. El contexto, los idiomas y los detalles de cuantizacion no estan declarados de forma explicita mas alla de la etiqueta `en` en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; detalles del adaptador no disponibles) |
| Parametros totales | 1,5B (segun el nombre del repositorio; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles); base en 4-bit (bnb-4bit) |
| Idiomas soportados | Ingles (`en` en metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF (adaptador + GGUF) |

## Arquitectura y entrenamiento
El modelo es un adaptador sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, es decir, sobre una version cuantizada a 4 bits del Qwen2.5-1.5B-Instruct afinada por Unsloth. La model card etiqueta la relacion como `szl-kind:adapter` y declara la libreria `llama.cpp`, lo que indica que el artefacto principal esta pensado para inferencia local en GGUF. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el adaptador.

La evidencia de entrenamiento y evaluacion se presenta mediante "receipts" firmados (`training_receipt.signed.json` y `eval_receipt.signed.json`) con verificacion de firma contra una clave embebida, pero el propio autor marca el `keyId` como no emparejado con un registro de claves publicado y el estado `GITHUB` como `GAP` (repositorio nombrado sin commit). Esto significa que la trazabilidad del entrenamiento no es auditable de forma independiente a partir de la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Generacion de planes estructurados: el autor reporta una tasa de exito del 100% (11/11) en su conjunto "plan valid".
- Fundamentacion (grounding): el autor reporta un 80% (4/5) en su conjunto "grounding".
- Abstencion: el autor reporta un 50% (3/6) en su conjunto "abstention", lo que indica que la capacidad de abstenerse esta presente pero no consolidada.
- Soporte de tool calling / function calling: no disponible (no documentado de forma especifica para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Generacion de planes validos en pipelines de automatizacion: el modelo puede producir planes estructurados que cumplen un esquema, con una tasa reportada de 11/11 en el conjunto del autor; util como primer filtro antes de ejecutar acciones.
- Asistentes conversacionales en local: al ser un adaptador de 1,5B en GGUF, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp, para chat en ingles con baja latencia.
- Clasificacion con abstenccion en entornos de bajo riesgo: el modelo puede integrarse para que, ante consultas ambiguas, emita una abstenccion en lugar de una respuesta inventada; la tasa reportada del 50% sugiere que requiere validacion adicional antes de produccion.
- Fundamentacion de respuestas sobre contexto: puede usarse para verificar que las afirmaciones del modelo se apoyan en el texto proporcionado, aunque el 80% reportado obliga a supervision humana.
- Prototipado rapido de agentes: al ser ligero y ejecutable con llama.cpp, sirve para validar flujos de tool calling y planificacion antes de migrar a modelos mayores.
- Educacion e investigacion sobre alineacion y abstenccion: el modelo y sus receipts firmados permiten estudiar mecanismos de abstenccion en modelos pequenos, siempre que se acepte que la evidencia es limitada y no auditada externamente.

## Benchmarks y rendimiento
Los unicos datos disponibles son los declarados por el autor en el `model-index`, con muestras muy pequenas (n entre 5 y 11) y sin verificacion independiente. No se han ejecutado benchmarks estandar (MMLU, HumanEval, GSM8K) segun la propia model card (`STD BENCH: NOT_RUN`).

| Tarea | Conjunto | Metrica | Resultado | Verificado |
|---|---|---|---|---|
| Plan valid | SZL plan valid (n=11) | pass rate | 1,0 (11/11) | No |
| Grounding | SZL grounding (n=5) | pass rate | 0,8 (4/5) | No |
| Abstention | SZL abstention (n=6) | pass rate | 0,5 (3/6) | No |

No hay comparacion con modelos similares en la informacion proporcionada. Las muestras de 5, 6 y 11 casos no son estadisticamente significativas para inferir rendimiento general.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,2 GB y el modelo base es de 1,5B en 4 bits, por lo que la inferencia en GGUF Q4 deberia caber en torno a 1-2 GB de VRAM, pero esta cifra es una estimacion, no un dato publicado.
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (libreria declarada), y por compatibilidad con GGUF, tambien Ollama y otros runners basados en llama.cpp; vLLM y TGI no estan documentados para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B-abstain | 1,5B (sin verificar) | No disponible | 11/11 plan, 4/5 grounding, 3/6 abstention (n muy pequena) | Apache 2.0 | Hugging Face, GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (segun documentacion publica de Qwen2.5) | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |
| Otros adaptadores de abstenccion de 1,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias
- La evaluacion se basa en conjuntos propios de 5, 6 y 11 casos, sin verificacion independiente; no permite conclusiones sobre rendimiento general.
- La tasa de abstenccion del 50% indica que la mitad de los casos de abstencion fallan; no es adecuado para produccion sin supervision.
- No se han ejecutado benchmarks estandar (`NOT_RUN`), por lo que no hay comparacion objetiva con el estado del arte.
- Estado de publicacion marcado como `HUB_PR_UNMERGED` y `publication_eligible: UNKNOWN`; el autor indica que el modelo permanece "gated y unpromoted" mientras no se resuelva la condicion de abstenccion restringida.
- Evidencia de entrenamiento firmada pero con `keyId` no emparejado a un registro publico de claves, y `GITHUB` marcado como `GAP` (repositorio sin commit).
- Solo soporta ingles segun los metadatos; no hay soporte multilingue documentado.
- Longitud de contexto no declarada; no se puede asumir el contexto del modelo base sin confirmacion.
- Riesgo de alucinacion inherente a modelos de 1,5B; no hay datos de evaluacion de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el estado de publicacion y las advertencias del autor sugieren precaucion antes de desplegar en entornos productivos.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- Revision citada: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain/tree/7d587d6875251a3cf206148d6197202dbe74d442
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio fuente citado (sin commit): szl-holdings/szl-atelier (no hay URL directa en la informacion disponible)
- Receipts firmados: `eval_receipt.signed.json` y `training_receipt.signed.json` en el repositorio de Hugging Face (no se proporcionan URLs directas)
