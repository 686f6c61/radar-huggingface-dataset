# SZLHOLDINGS/A11OY-MINI

## Resumen

A11OY-MINI es un adaptador PEFT publicado por SZLHOLDINGS bajo licencia Apache 2.0 en el Hub de Hugging Face. Segun los metadatos del repositorio, se trata de un ajuste fino (fine-tuning) sobre el modelo base Qwen/Qwen3.5-0.8B, con 772.845.888 parametros totales y un tamano de repositorio de 0,8 GB. La model card, sin embargo, declara de forma explicita que el modelo base figura como "UNKNOWN" y que el repositorio "no contiene pesos" ("Weights: none"), lo que genera una contradiccion directa con los metadatos tecnicos del Hub.

El modelo se presenta como un artefacto de investigacion dentro de lo que el autor denomina "familia Uchuy, linea L", con un nombre secundario en quechua ("Uchuy MINI", propuesto en un registro de nombres denominado Chakana). La model card esta estructurada en torno a un "evidence lattice" (reticulo de evidencia) que documenta el estado de verificacion de cada componente: licencia presente, pero base, entrenamiento, evaluacion, firma y conjunto de validacion todos como "UNKNOWN", y benchmarks estandar como "NOT RUN".

La relevancia de esta ficha es fundamentalmente critica: se trata de un ejemplo de publicacion con trazabilidad incompleta, donde los metadatos del Hub y el contenido de la model card se contradicen. Para desarrolladores e investigadores, A11OY-MINI debe evaluarse con maxima cautela antes de cualquier uso en produccion, dado que no hay evidencia verificable de entrenamiento, evaluacion ni pesos cargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (model card no la especifica; el modelo base declarado en metadatos es Qwen/Qwen3.5-0.8B, pero la propia card lo marca como UNKNOWN) |
| Parametros totales | 772.845.888 (dato de safetensors del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no se listan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | en (segun metadatos del Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

La informacion disponible no permite determinar la arquitectura con certeza. Los metadatos del Hub indican `library_name: peft`, lo que sugiere que el repositorio contiene pesos de un adaptador (posiblemente LoRA u otra variante PEFT) sobre un modelo base. El campo `base_model` de los metadatos apunta a Qwen/Qwen3.5-0.8B, un modelo de ~0,8B parametros, lo que seria coherente con el recuento de 772.845.888 parametros del safetensors. Sin embargo, la model card declara explicitamente `BASE: UNKNOWN` y `Weights: none`, y el bloque de quickstart advierte que "Base model is UNKNOWN in this card YAML (verification pending)".

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El "evidence lattice" de la model card marca `TRAIN: UNKNOWN` y `EVAL: UNKNOWN`. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. En resumen: no es posible reconstruir el proceso de entrenamiento ni verificar que los pesos publicados correspondan al modelo base declarado.

## Capacidades

- Generacion de texto: el pipeline declarado es `text-generation`, por lo que la capacidad esperada es la generacion autoregresiva de texto en ingles.
- Idiomas: unicamente ingles segun el campo `language: en` de los metadatos; no se declara soporte multilingue.
- Tool calling / function calling: no documentado.
- Razonamiento multi-paso y agentes: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no documentadas.
- Codigo y matematicas: no documentado ni evaluado.
- Nota critica: la model card indica "This repo has no weights. Nothing to load", por lo que las capacidades anteriores son inferencias a partir de los metadatos y no estan verificadas empiricamente.

## Casos de uso

Dada la ausencia de evidencia de entrenamiento, evaluacion y pesos cargables, los casos de uso realistas son limitados y de naturaleza experimental o de auditoria:

- Auditoria de publicaciones en el Hub: usar el repositorio como caso de estudio para analizar discrepancias entre metadatos y model card, y para disenar politicas de verificacion de artefactos.
- Investigacion sobre trazabilidad de modelos: el "evidence lattice" y el fichero `RESURRECTION_RECEIPT.json` sirven como ejemplo de esquema de documentacion de evidencia (aunque sin firma).
- Pruebas de carga de adaptadores PEFT: si en el futuro se confirma la presencia de pesos, podria probarse la carga mediante `peft` sobre Qwen/Qwen3.5-0.8B en entornos controlados.
- Evaluacion de riesgos de cadena de suministro de modelos: util para demostrar por que no debe desplegarse un modelo sin benchmarks ni validacion de pesos.
- Docencia sobre buenas practicas de model cards: contraste entre una card con "UNKNOWN" sistematico y los requisitos de transparencia.
- No recomendado para: atencion al cliente, generacion de codigo en produccion, agentes autonomos ni cualquier escenario que requiera fiabilidad, dado que no hay benchmarks ni pesos verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lista explicitamente MMLU-Pro, GPQA-Diamond, GSM8K, MATH-500, IFEval, BBH, ARC-C, TruthfulQA, SimpleQA y AbstentionBench como "NOT RUN", sin intervalo de confianza ni procedencia de resultados.

| Benchmark | Resultado | Procedencia |
|---|---|---|
| MMLU-Pro | NOT RUN | ninguna |
| GPQA-Diamond | NOT RUN | ninguna |
| GSM8K | NOT RUN | ninguna |
| MATH-500 | NOT RUN | ninguna |
| IFEval | NOT RUN | ninguna |
| BBH | NOT RUN | ninguna |
| ARC-C | NOT RUN | ninguna |
| TruthfulQA | NOT RUN | ninguna |
| SimpleQA | NOT RUN | ninguna |
| AbstentionBench | NOT RUN | ninguna |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, ya que no se confirma la presencia de pesos. Si se asume un modelo de ~0,8B parametros en fp16, la estimacion teorica seria de ~1,6 GB de VRAM para los pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: para un modelo de esa escala, cualquier GPU consumer con 4 GB o mas de VRAM seria suficiente en teoria (RTX 3050, RTX 4060, etc.); en fp32 se necesitarian ~3,1 GB solo para pesos.
- Cabe en GPU consumer: probablemente si, si los pesos existen y son consistentes con el recuento de parametros.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el despliegue requeriria cargar el modelo base y aplicar el adaptador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria con datos verificables. El unico punto de referencia es el modelo base declarado en metadatos (Qwen/Qwen3.5-0.8B), pero la propia model card lo marca como UNKNOWN, por lo que la comparacion no puede establecerse con rigor.

| Modelo | Parametros | Contexto | Licencia | Estado de evidencia |
|---|---|---|---|---|
| A11OY-MINI | 772.845.888 (metadatos) | no disponible | apache-2.0 | pesos no confirmados, benchmarks NOT RUN |
| Qwen/Qwen3.5-0.8B (base declarado) | ~0,8B | no disponible en esta ficha | no disponible en esta ficha | no verificado como base real |
| Alternativas de ~0,8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contradiccion entre metadatos y model card: el Hub declara 772.845.888 parametros y formato safetensors, pero la card afirma "Weights: none" y "Base model: UNKNOWN". No es posible saber que contiene realmente el repositorio.
- Sin evidencia de entrenamiento: `TRAIN: UNKNOWN` en el evidence lattice; no hay dataset, tokens ni metodologia documentados.
- Sin evaluacion: todos los benchmarks estandar estan como NOT RUN; no hay resultados que permitan estimar calidad.
- Sin firma ni validacion: `SIGNED: UNKNOWN`, `HELD-OUT: UNKNOWN`; el unico recibo (`RESURRECTION_RECEIPT.json`) es "unsigned".
- Riesgo de alucinacion: no evaluado; sin benchmarks de TruthfulQA ni SimpleQA no puede cuantificarse.
- Idioma: solo ingles declarado; sin soporte multilingue documentado.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de NOTICE y de base license verificada introduce riesgo legal si el modelo base tuviera otra licencia.
- Estado del proyecto: la card indica "Research artifact. Not promoted, not autonomous, not a producti..." (texto truncado), y el estado del borrador es `HUB_PR_UNMERGED`.
- GitHub: `GITHUB: GAP`, repositorio nombrado sin commit fijado (`REPO_NAMED_NO_COMMIT`).
- Recomendacion: no desplegar en produccion sin antes verificar la integridad de los pesos, la identidad del modelo base y ejecutar una evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/A11OY-MINI
- Revision referenciada: https://huggingface.co/SZLHOLDINGS/A11OY-MINI/tree/91c318fb7c9b83e45a2c73eb9a5de918c610fde2
- Recibo sin firmar: https://huggingface.co/SZLHOLDINGS/A11OY-MINI/blob/91c318fb7c9b83e45a2c73eb9a5de918c610fde2/RESURRECTION_RECEIPT.json
- Space de inferencia (propuesto, no vinculado): https://huggingface.co/spaces/SZLHOLDINGS/szl-model-inference-lab
- GitHub fuente (nombrado, sin commit): szl-holdings/a11oy
- Modelo base declarado en metadatos: https://huggingface.co/Qwen/Qwen3.5-0.8B
