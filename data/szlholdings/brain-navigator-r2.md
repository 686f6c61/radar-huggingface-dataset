# SZLHOLDINGS/brain-navigator-r2

## Resumen

brain-navigator-r2 es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a tareas de generación de texto con recuperación (retrieval) y comportamiento de agente gobernado. El repositorio se distribuye en formato PEFT con pesos en safetensors y se etiqueta como adaptador (`base_model_relation: adapter`) con licencia Apache 2.0.

El modelo está entrenado con Unsloth y se presenta dentro de una familia propia denominada Ñan (línea I5), con nombres alternativos en quechua solo a efectos de visualización. Su propósito declarado es servir como componente de navegación y recuperación dentro de un sistema de agentes con control de evidencia, incluyendo la capacidad de abstenerse cuando no encuentra información fiable.

La relevancia actual es limitada pero ilustrativa: se trata de un adaptador pequeño sobre un modelo de 0.8B parámetros, con evaluación propia muy reducida (n entre 5 y 6 por prueba) y sin benchmarks estándar ejecutados. Destaca por su transparencia al declarar un fallo en la puerta held-out (2/5) y por su enfoque en trazabilidad y recibos de auditoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-0.8B) |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre el modelo base Qwen/Qwen3.5-0.8B, entrenado con la librería Unsloth. La arquitectura subyacente es la del modelo base Qwen3.5 de 0.8B parámetros, de tipo transformer denso; el adaptador añade matrices de bajo rango para especializar el comportamiento en tareas de recuperación y navegación dentro de un agente gobernado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el repositorio contiene pesos de tipo "adapter+full" y que el entrenamiento se documenta mediante recibos (`merge_receipt.json`, `eval_report.json`) con hashes sha256 en la revisión `e92af1cdf7c9`. La evaluación se realizó sobre conjuntos propios muy pequeños (n=5 y n=6), sin benchmarks estándar ejecutados (`standard_benchmarks: NOT_RUN`).

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`.
- Recuperación (retrieval) orientada a nombres concretos ("named-N"), con una tasa de acierto declarada de 5/5 en el conjunto propio.
- Capacidad de abstención (abstain) cuando la información solicitada no está disponible, con 6/6 en el conjunto propio.
- Comportamiento de agente gobernado (`governed-agent`) con trazabilidad mediante recibos.
- Integración como adaptador PEFT sobre Qwen3.5-0.8B, lo que permite cargarlo junto al modelo base.
- No se declaran capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Navegación de base de conocimiento interna: el adaptador puede usarse para localizar entradas concretas por nombre dentro de un corpus estructurado, aprovechando su entrenamiento específico en tareas de retrieval con nombres propios.
- Sistemas de agentes con abstención controlada: en flujos donde el agente debe responder "no lo sé" cuando no encuentra evidencia, el adaptador ofrece un comportamiento entrenado para abstenerse, reduciendo respuestas inventadas.
- Componente de enrutamiento en pipelines RAG: al ser un adaptador ligero sobre un modelo de 0.8B, puede desplegarse como primer eslabón que decide si la consulta es recuperable o debe escalarse a un modelo mayor.
- Auditoría y trazabilidad de decisiones: el enfoque de recibos y evidencia del repositorio encaja en entornos donde cada respuesta debe poder rastrearse a un artefacto verificable.
- Prototipado de agentes gobernados: útil como ejemplo de integración PEFT + Unsloth para equipos que quieran replicar el patrón de adaptador especializado con control de evidencia.
- Evaluación comparativa de adaptadores pequeños: sirve como caso de estudio para medir el coste/beneficio de especializar un modelo de 0.8B frente a usar el modelo base sin adaptador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor | Tamano |
|---|---|---|---|---|
| retrieval hit (named-N) | SZL retrieval hit (named-N) | pass_rate | 1.0 (5/5) | n=5 |
| abstain (named-N) | SZL abstain (named-N) | pass_rate | 1.0 (6/6) | n=6 |
| canonical held-out gate | SZL canonical held-out gate | pass_rate | 0.4 (2/5) | n=5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card indica explícitamente `standard_benchmarks: NOT_RUN`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parámetros del Hub no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él. El tamaño del repositorio es de 6.1 GB, lo que incluye pesos del adaptador y posiblemente artefactos adicionales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un adaptador sobre un modelo base de 0.8B, es plausible que quepa en GPU de consumo, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: PEFT (carga del adaptador sobre Qwen3.5-0.8B); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brain-navigator-r2 (adaptador sobre Qwen3.5-0.8B) | No disponible (adaptador LoRA) | No disponible | 5/5 retrieval, 6/6 abstain, 2/5 held-out (datos del autor, no verificados) | apache-2.0 | Hugging Face (repo SZLHOLDINGS/brain-navigator-r2) |
| Qwen/Qwen3.5-0.8B (modelo base) | 0.8B (según nombre del modelo) | No disponible | No disponible en esta ficha | apache-2.0 (según model card) | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-0.8B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas equivalentes; la información proporcionada solo cubre este adaptador y su modelo base.

## Limitaciones y advertencias

- Los benchmarks declarados son propios del autor, con tamaños de muestra muy reducidos (n=5 y n=6) y sin verificación (`verified: false`).
- La puerta held-out canónica falla con 2/5 (0.4), lo que indica que la generalización a datos no vistos no está demostrada.
- No se han ejecutado benchmarks estándar (`standard_benchmarks: NOT_RUN`).
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de la capacidad de abstención declarada.
- La licencia es Apache 2.0, lo que permite uso comercial, pero el repositorio se marca como privado en la lectura en vivo y el estado del borrador es `HUB_PR_UNMERGED`.
- El recuento de parámetros del Hub no está verificado; no debe usarse para estimar requisitos de memoria.
- La evidencia de firma criptográfica está marcada como GAP (`SIGNED: GAP`), por lo que los recibos no están firmados.
- El modelo es un adaptador: requiere cargar el modelo base Qwen/Qwen3.5-0.8B para funcionar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2
- Revisión fijada: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/tree/e92af1cdf7c9faf7f375dccf68e366a2da906e8b
- `eval_report.json`: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/eval_report.json
- `merge_receipt.json`: https://huggingface.co/SZLHOLDINGS/brain-navigator-r2/blob/e92af1cdf7c9faf7f375dccf68e366a2da906e8b/merge_receipt.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- GitHub fuente (referenciado en la model card): szl-holdings/szl-forge (PINNED_COMMIT, sin URL directa proporcionada)
