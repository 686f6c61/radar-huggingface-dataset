# oneiron-dev/platos-imprint-mamba2-2.7b-qwen1.5b-v1

## Resumen

`platos-imprint-mamba2-2.7b-qwen1.5b-v1` es un release de investigacion de oneiron-dev que contiene puentes (bridges) y modulos matematicos para transferir hechos entre Qwen2.5 1.5B (Transformer) y Mamba-2 2.7B (modelo de espacio de estados, SSM, sin atencion). No es un modelo entrenado ni afinado: es un conjunto de artefactos que permiten escribir hechos en los pesos de Mamba-2 a partir de lo que sabe Qwen2.5 1.5B, sin fine-tuning.

El resultado principal reportado es que, tras la escritura y con Qwen descargado de memoria, la recuperacion de parafraseos de hechos que Mamba-2 no conocia pasa del 19,0% al 57,0% (200 reformulaciones de 100 hechos). El coste es "spillover": las respuestas a otras preguntas sobre los mismos sujetos cambian aproximadamente un tercio de las veces. Es relevante para investigacion en interpretabilidad mecanica y edicion de modelos, especialmente por comparar como un Transformer y un SSM almacenan hechos.

El repo pesa 0,9 GB y contiene los puentes y modulos, no un modelo editado listo para cargar. Para reproducir la escritura hay que aportar ambos modelos base y codigo propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Puentes y modulos matematicos entre Mamba-2 (SSM) y Qwen2.5 (Transformer); el repo no contiene un modelo con arquitectura propia |
| Parametros totales | No disponible para el artefacto; modelos base: Mamba-2 2.7B y Qwen2.5 1.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (evaluado solo en respuestas de un token en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`trajectory_bridges.safetensors`), modulos matematicos y ficheros de resultados (`oneiron-release.json`) |

## Arquitectura y entrenamiento

El artefacto implementa un mecanismo de transferencia entre dos arquitecturas distintas: Qwen2.5 1.5B (Transformer con atencion) actua como donante y Mamba-2 2.7B (SSM puro, sin atencion) como receptor. La v2 usa destilacion de logits entre tokenizadores distintos ("word-complete cross-tokenizer logit distillation") sin etiquetas gold, aplicada en las capas atractor de sujeto de Mamba-2 (L14-L30). Los puentes mapean estados ocultos entre modelos mediante transformaciones tipo Procrustes (`map_layer_hidden` con direccion `q2m`).

No hay entrenamiento supervisado clasico ni RLHF/DPO documentado. La innovacion destacable es la escritura directa en pesos sin fine-tuning, con posibilidad de deshacerla guardando las salidas de capa previas a la escritura para los prompts escritos (no hace falta copia de los pesos). Tambien se mide propagacion recurrente en SSM puro: Mamba-2 amplifica el delta de estado de fin de sujeto en L30 hasta L63 en el token final, sin decaimiento exponencial.

## Capacidades

- Transferencia de hechos entre modelos de arquitecturas distintas (Transformer a SSM) mediante puentes y modulos matematicos.
- Escritura de hechos en pesos de Mamba-2 sin fine-tuning.
- Reversion de la escritura usando salidas de capa pre-escritura guardadas.
- Evaluacion de recuperacion de parafraseos en respuestas de un solo token en ingles.
- Analisis de propagacion de estados en SSM recurrente (L30 a L63).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: no es un modelo de proposito general.

## Casos de uso

- Investigacion en interpretabilidad mecanica: comparar como un Transformer y un SSM representan y recuperan hechos, usando los puentes para alinear espacios ocultos entre Qwen2.5 1.5B y Mamba-2 2.7B.
- Edicion de modelos sin fine-tuning: escribir hechos concretos en Mamba-2 a partir de Qwen y medir la recuperacion en parafraseos no vistas (19,0% a 57,0% en el experimento reportado).
- Estudios de spillover: cuantificar cuanto cambian las respuestas a otras preguntas sobre los mismos sujetos tras una escritura (aproximadamente un tercio en el experimento).
- Reversion controlada de ediciones: probar protocolos de undo basados en salidas de capa pre-escritura en lugar de copias de pesos.
- Analisis de propagacion recurrente en SSM: medir como se amplifica un delta de estado entre capas (L30 a L63) en Mamba-2 sin atencion.
- Validacion de metodologias de destilacion entre tokenizadores distintos: reproducir la destilacion de logits word-complete usada en la v2.
- Investigacion sobre alineacion de representaciones: usar `map_layer_hidden` con transformaciones Procrustes para mapear estados ocultos de Qwen (1536) a Mamba-2 (2560).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Recuperacion de parafraseos, Mamba-2 sin tocar (m=100 hechos fallidos, n=200 parafraseos) | 19,0% |
| Control con hidden mapeado (v1, `arm_a_pk066i_ctrl`) | 27,5% |
| Escritura word-complete v2 (`arm_b_v4_subj_only`, L14-L30) | 57,0% (+29,5%; IC bootstrap emparejado [21,0%, 38,0%]) |
| Null con donante barajado | 22,5% |
| Recuperacion nativa de parafraseos de Qwen2.5 1.5B | 31,5% |
| Preservacion both-right | 94,0% (vs 89,0%) |
| Recuperacion ciega de pesos KDBR-5 | 97,1% (`EI_vs_W0 = 0.971`) |
| Pico de memoria GPU en la ejecucion del puente | 12,12 GB en RTX 4090 |

## Requisitos de hardware

- Pico de memoria GPU reportado: 12,12 GB en una RTX 4090 durante la ejecucion del puente.
- Cabe en GPU consumer: si, en RTX 4090 (y previsiblemente en GPUs con 16 GB o mas, aunque no se documenta).
- GPU de datacenter (A100, H100): no documentado; el artefacto es pequeno (0,9 GB) pero requiere cargar ambos modelos base.
- Despliegue: no es un modelo servible; se usa como libreria Python (`platos_imprint_load`) con PyTorch y safetensors. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| platos-imprint-mamba2-2.7b-qwen1.5b-v1 | Puentes/modulos de transferencia | No aplica (bases 2.7B y 1.5B) | No disponible | Apache-2.0 | Hugging Face, 0 descargas |
| platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1 | Edicion cargable sobre Mamba-2 | Base Mamba-2 2.7B | No disponible | No disponible | Hugging Face (mismo autor) |
| Qwen/Qwen2.5-1.5B | Transformer base | 1.5B | No disponible en esta ficha | No disponible | Hugging Face |
| AntonV/mamba2-2.7b-hf | SSM base | 2.7B | No disponible en esta ficha | No disponible | Hugging Face |

No hay modelos directamente comparables en la misma categoria (puentes de transferencia entre Transformer y SSM); la alternativa mas cercana es la variante multitoken del mismo autor.

## Limitaciones y advertencias

- Solo se han probado completions CounterFact de un token en ingles y en una sola ronda; chat y respuestas largas no estan testeados.
- Spillover: otras preguntas sobre los mismos sujetos cambian su respuesta aproximadamente un tercio de las veces.
- Deshacer una escritura requiere las salidas de capa guardadas antes de la escritura para los prompts escritos; no basta con los pesos.
- Ambos modelos base son pequenos, por lo que solo pueden transferir lo que ya saben.
- El repo no contiene un modelo editado listo para usar; hay que aportar ambos modelos base y codigo propio.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Apache-2.0 para el artefacto; las licencias de los modelos base deben verificarse por separado.
- Release de investigacion con 0 descargas y 0 likes; sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen1.5b-v1
- Fichero de metadatos: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen1.5b-v1/resolve/main/oneiron-release.json
- Variante multitoken: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1
- Modelo base Mamba-2: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Modelo base Qwen2.5 1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
