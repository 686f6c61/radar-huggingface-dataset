# Tonic/halo-ws-f-sft-v2

## Resumen

halo-ws-f-sft-v2 es un ajuste fino supervisado (SFT) mediante LoRA de rango 64 sobre el modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Tonic en el contexto de la competición White Circle Halo Competition (pista ft-hf, con fecha límite el 10 de diciembre de 2026). El modelo se ha entrenado con TRL y Halo sobre Modal, partiendo de los payloads verificados del conjunto de datos Tonic/halo-ws-data-ws4, y el adaptador final corresponde al checkpoint 1012.

El objetivo declarado es mejorar la capacidad del modelo base en una tarea concreta de escritura de bits de peso (weight-bit-writer) sobre trayectorias de mayor tamano. La model card reporta una comparacion A/B honesta frente al modelo base y frente a checkpoints intermedios, e incluye explicitamente un resultado negativo: la version v2 mejora respecto a sus propios checkpoints, pero queda por detras de la v1 en su checkpoint 300.

Se trata de un adaptador LoRA, no de un modelo completo entrenado desde cero. El repositorio ocupa 8,7 GB y no registra descargas ni likes en el momento de la consulta. La informacion publica sobre licencia, idiomas y pipeline es practicamente inexistente, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) con adaptador LoRA de rango 64 |
| Parametros totales | ~4 000 millones (modelo base Qwen3-4B-Instruct-2507); el adaptador LoRA anade un numero reducido de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin concretar) |
| Formato de pesos | safetensors (adaptador LoRA; libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 64 sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4 000 millones de parametros. El entrenamiento se realizo con TRL y Halo sobre la infraestructura Modal, partiendo de los payloads verificados del dataset Tonic/halo-ws-data-ws4. Se generaron checkpoints entre el 100 y el 1012, y el adaptador final publicado corresponde al checkpoint 1012.

La tarea de entrenamiento se orienta a la escritura de bits de peso (weight-bit-writer) sobre trayectorias de mayor tamano que en la version anterior. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. La model card documenta una evaluacion A/B sobre Daytona con RTX 4090, con 24 bloques y ficheros `Tonic/halo-ws-f-ab/ab_f_v2_v2_*.json`, lo que indica un proceso de validacion empirica acotado.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-4B-Instruct-2507.
- Escritura de bits de peso (weight-bit-writer) sobre trayectorias, que es la tarea especifica para la que se entreno el adaptador.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, segun el modelo base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este adaptador concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Experimentacion en competiciones de ajuste fino: el adaptador sirve como referencia reproducible para la pista ft-hf de la White Circle Halo Competition, con checkpoints intermedios y resultados A/B documentados.
- Investigacion sobre LoRA de rango 64: util para estudiar como escala el rendimiento con el numero de pasos de entrenamiento (checkpoints 300, 600 y 1012) en una tarea concreta.
- Generacion de bits de peso en pipelines de serializacion: el modelo se entreno especificamente para esta tarea y puede integrarse en flujos que requieran producir representaciones binarias de pesos.
- Evaluacion comparativa de estrategias de SFT: sirve como caso de estudio de resultado negativo, ya que la v2 no supera a la v1 en su mejor checkpoint, lo que resulta util para analizar decisiones de diseno.
- Prototipado rapido sobre el modelo base: al ser un adaptador LoRA, permite cargar el modelo base y aplicar el adaptador para experimentar con bajo coste de almacenamiento adicional.
- Reproduccion de experimentos: la model card incluye enlaces a los ficheros de evaluacion A/B, lo que facilita replicar la comparacion en hardware consumer como una RTX 4090.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la evaluacion A/B v2 sobre Daytona con RTX 4090, con 24 bloques:

| Armazon | match_rate (baseline_4k) | Error relativo corregido |
|---|---|---|
| base | 0,0 (parseado 0/24) | — |
| v2 ckpt-300 | 0,236 | 1,055 |
| v2 ckpt-600 | 0,344 | 0,852 |
| v2 final (ckpt-1012) | 0,467 | 0,893 |

La model card senala que la v2 mejora respecto a sus propios checkpoints, pero queda por detras de la v1 ckpt-300 (0,532 / 0,161). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de ~4 000 millones de parametros, la huella es la del modelo base mas el adaptador LoRA.
- GPU recomendadas: la evaluacion A/B se realizo en una RTX 4090 (Daytona), lo que confirma que cabe en una GPU consumer de gama alta.
- Cabe en GPU consumer: si, segun la evaluacion reportada en RTX 4090.
- Opciones de despliegue: transformers (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-ws-f-sft-v2 | ~4 000 M (base) + LoRA r64 | no disponible | match_rate 0,467 (ckpt-1012) | no disponible | Hugging Face, 0 descargas |
| halo-ws-f-sft-v1 (ckpt-300) | ~4 000 M (base) + LoRA | no disponible | match_rate 0,532; error rel. 0,161 | no disponible | Referenciado en la model card |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 000 M | no disponible | match_rate 0,0 (parseado 0/24) | no disponible en esta ficha | Hugging Face |

La comparativa se limita a las variantes mencionadas en la propia model card, ya que no se dispone de informacion sobre otros adaptadores o modelos comparables en la busqueda realizada.

## Limitaciones y advertencias

- Resultado negativo documentado: la v2 final (0,467) queda por detras de la v1 ckpt-300 (0,532) y presenta un error relativo corregido mayor (0,893 frente a 0,161).
- El modelo base no logra parsear ninguna de las 24 muestras de la evaluacion (0/24), lo que indica que la tarea es exigente y que el adaptador solo la resuelve parcialmente.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no se puede garantizar un comportamiento multilingue correcto.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un ajuste fino sobre un modelo de ~4 000 millones de parametros, persiste el riesgo habitual, especialmente fuera de la tarea de entrenamiento.
- Sesgos conocidos: no documentados en la model card.
- Ambito muy restringido: el adaptador esta especializado en la tarea de weight-bit-writer y no se ha validado su comportamiento en tareas generales.
- Sin descargas ni likes: el modelo es muy reciente y no cuenta con validacion independiente de la comunidad.
- La model card incluye un enlace de seguimiento (trackio) que apunta a un espacio de Hugging Face; su disponibilidad futura no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4
- Seguimiento de experimentos (trackio): https://Tonic-halo-trackio.hf.space?project=huggingface&runs=sft-gmm-halo-ws-f-sft-v2&sidebar=collapsed
- Resultados A/B referenciados: Tonic/halo-ws-f-ab (ficheros `ab_f_v2_v2_*.json` en Hugging Face)
