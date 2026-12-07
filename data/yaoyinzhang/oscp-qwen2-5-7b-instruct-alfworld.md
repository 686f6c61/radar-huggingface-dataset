# yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-ALFWorld

## Resumen

OSCP-Qwen2.5-7B-Instruct-ALFWorld es un checkpoint de ajuste fino mediante aprendizaje por refuerzo (RL) construido sobre Qwen/Qwen2.5-7B-Instruct. Lo publica el equipo de Yaoyin Zhang, Chongjun Tu, Zhibo Wang, Wei Cheng, Shuang Li, Difan Zou y Gang Yu como artefacto oficial del articulo "OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents". El modelo esta especializado en actuar como agente dentro del entorno ALFWorld, un benchmark de tareas de manipulacion de texto en el que el agente debe navegar por habitaciones, recoger objetos y ejecutar acciones para completar instrucciones en lenguaje natural.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) combinado con la senal OSCP (Ordered State-Change Prediction), una innovacion del articulo que aprovecha la estructura secuencial de los cambios de estado del entorno para mejorar la senal de recompensa. Se realizaron 155 actualizaciones de RL. El checkpoint resultante alcanza un 89,55 % de exito en el split no visto (OOD, 134 partidas) y un 87,86 % en el split visto (ID, 140 partidas), superando la media de tres semillas reportada en el articulo (84,6 % ± 4,4 %).

Es relevante porque demuestra que un modelo denso de 7B parametros, ajustado con RL sobre un unico entorno de agente, puede igualar o superar metodos que requieren consultas auxiliares o snapshots estructurados del estado: en inferencia opera directamente sobre observaciones estandar del entorno, sin sobrecarga adicional. Su licencia Apache-2.0 y su tamano lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste fino por RL (GRPO + OSCP) |
| Parametros totales | 7B (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 en safetensors) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7B parametros con atencion causal estandar, tokenizer BPE y capacidad conversacional. Sobre esa base se aplica un proceso de RL con GRPO, un algoritmo de optimizacion de politica que estima ventajas relativas dentro de grupos de muestras generadas, evitando la necesidad de un modelo critico separado. La contribucion del articulo, OSCP (Ordered State-Change Prediction), anade una senal de prediccion ordenada de cambios de estado que guia la recompensa durante el entrenamiento del agente en ALFWorld.

El entrenamiento se realizo sobre ALFWorld durante 155 actualizaciones de RL. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico adicionalmente DPO o RLHF sobre la base. El checkpoint se publica con los pesos finales del mejor seed (seed=0, paso 155), segun la model card. Una innovacion destacable es que, en inferencia, el modelo opera directamente sobre observaciones estandar del entorno, sin consultas auxiliares ni snapshots estructurados del estado, lo que reduce la sobrecarga frente a metodos alternativos.

## Capacidades

- Generacion de texto conversacional y razonamiento de agente en entornos de texto.
- Planificacion multi-paso y seleccion de acciones en ALFWorld (navegacion, recogida de objetos, uso de receptaculos, transformacion de objetos).
- Seguimiento de instrucciones en lenguaje natural expresadas como objetivos de episodio.
- Actuacion directa sobre observaciones estandar del entorno, sin overhead de estado estructurado.
- Soporte de tool calling / function calling: no documentado especificamente en la model card; heredado potencialmente de Qwen2.5-7B-Instruct, pero no verificado para este checkpoint.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito para este checkpoint.

## Casos de uso

- Investigacion en RL para agentes: punto de partida reproducible para comparar algoritmos de RL (GRPO, PPO, DPO) sobre ALFWorld, usando el checkpoint como baseline fuerte de 7B con 89,55 % en OOD.
- Evaluacion de agentes en entornos de texto: banco de pruebas para medir generalizacion ID/OOD en tareas de manipulacion domestica simulada, con splits vistos y no vistos ya reportados.
- Destilacion de politicas de agente: generar trayectorias de alta calidad (longitud media de 19-20 pasos) para entrenar modelos mas pequenos o para imitacion supervisada.
- Prototipado de asistentes de planificacion domestica: simulacion de instrucciones tipo "pon la taza en el microondas" para validar pipelines de agente antes de pasar a entornos reales o roboticos.
- Benchmarking interno de infraestructura de inferencia: modelo de 7B en bfloat16 (repo de 4,9 GB) util para medir latencia y throughput de vLLM, TGI o llama.cpp en tareas de agente con contexto multi-turno.
- Educacion y demos: ejemplo didactico de como GRPO y una senal de recompensa estructurada (OSCP) mejoran el rendimiento de un LLM en tareas secuenciales, con codigo y scripts en el repositorio GitHub del articulo.

## Benchmarks y rendimiento

| Metrica | Este checkpoint (seed=0, paso 155) | Media 3 semillas del articulo (Tabla 1) |
|---|---|---|
| ALFWorld Unseen (OOD, 134 partidas) | 89,55 % (120/134), longitud media 19,48 | 84,6 % ± 4,4 % |
| ALFWorld Seen (ID, 140 partidas) | 87,86 % (123/140), longitud media 20,56 | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 15-16 GB para los pesos (7B × 2 bytes) mas overhead de activaciones y cache KV; en la practica, 18-24 GB para inferencia comoda con contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: aproximadamente 4-5 GB, aunque la model card no publica pesos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 sin cuantizar; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090/3090 a bfloat16, y en GPUs de 8-12 GB con cuantizacion 4/8 bits (no verificada oficialmente para este checkpoint).
- Opciones de despliegue: transformers (ejemplo oficial en la model card), vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF. El repositorio GitHub del articulo incluye scripts de evaluacion y entrenamiento (`examples/oscp/run_alfworld_oscp.sh`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSCP-Qwen2.5-7B-Instruct-ALFWorld | 7B | no disponible | 89,55 % (mejor seed) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base, sin RL) | 7B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Media 3 semillas del articulo OSCP | 7B | no disponible | 84,6 % ± 4,4 % | Apache-2.0 | no disponible |

No se dispone en la informacion proporcionada de resultados de otros agentes comparables (por ejemplo, variantes RL sobre Llama o Mistral en ALFWorld) para completar la tabla.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste RL se realizo unicamente sobre ALFWorld; el rendimiento en otros entornos o tareas generales puede degradarse respecto a la base Qwen2.5-7B-Instruct.
- Idioma: la model card declara solo ingles; el comportamiento en castellano no esta validado.
- Riesgo de alucinacion: como todo LLM, puede generar acciones o afirmaciones no validas; en entornos de agente esto se traduce en acciones invalidas que el entorno debe rechazar.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; hereda los sesgos de Qwen2.5-7B-Instruct y de los datos de ALFWorld.
- Licencia: Apache-2.0 permite uso comercial, pero al derivar de Qwen2.5-7B-Instruct conviene revisar tambien las condiciones de la licencia del modelo base.
- Reproducibilidad: el checkpoint publicado corresponde al mejor seed (seed=0, paso 155); la varianza entre semillas reportada (± 4,4 %) indica que el rendimiento puede fluctuar.
- Sin datos publicados de cuantizacion oficial, latencia ni throughput; el despliegue en produccion requerira validacion propia.
- Contexto maximo no especificado en la model card; para tareas de agente con historial largo conviene verificar el limite efectivo del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio GitHub oficial del articulo OSCP (referenciado en la model card, ruta `examples/oscp/run_alfworld_oscp.sh`): no se proporciona URL directa en la informacion disponible
- Articulo: Zhang, Yaoyin et al. "OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents", arXiv preprint, 2026 (URL no disponible en la informacion proporcionada)
