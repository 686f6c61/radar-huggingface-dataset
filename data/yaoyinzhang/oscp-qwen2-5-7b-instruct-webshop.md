# yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-WebShop

## Resumen

OSCP-Qwen2.5-7B-Instruct-WebShop es un checkpoint de ajuste fino por refuerzo (GRPO) construido sobre Qwen/Qwen2.5-7B-Instruct y entrenado especificamente para la tarea de compra en entornos web simulados (WebShop). Lo desarrolla un equipo de investigacion academica liderado por Yaoyin Zhang y publicado en el articulo "OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents". El modelo implementa la tecnica OSCP (prediccion ordenada de cambios de estado) aplicada al aprendizaje por refuerzo de agentes, con 160 actualizaciones de RL sobre el entorno WebShop.

El problema que aborda es el de agentes que deben navegar un entorno de comercio electronico con observaciones parciales y objetivos en lenguaje natural, decidiendo secuencias de acciones (buscar, filtrar, seleccionar producto, comprar). La propuesta OSCP introduce una senal de prediccion de cambios de estado ordenados durante el entrenamiento, pero el checkpoint final opera en inferencia directamente sobre observaciones estandar del entorno, sin consultas auxiliares ni snapshots de estado adicionales.

Es relevante como referencia practica de RL aplicado a agentes LLM: reporta una tasa de exito del 78,2% en el split de 500 objetivos de test, frente al 73,9% ± 3,8% de la media de tres semillas del articulo. Esta construido sobre Qwen2.5-7B-Instruct (7 mil millones de parametros, licencia Apache-2.0), lo que lo hace desplegable en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con ajuste por RL (GRPO + OSCP) |
| Parametros totales | 7 mil millones (heredados de Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en bfloat16 en el ejemplo de carga |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parametros con atencion causal estandar. Sobre esa base se aplica un proceso de aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) guiado por la tecnica OSCP, que segun el articulo introduce prediccion ordenada de cambios de estado como senal auxiliar durante el entrenamiento. El entrenamiento se realiza sobre el entorno WebShop con 160 actualizaciones de RL.

El checkpoint final esta disenado para actuar en inferencia directamente sobre observaciones estandar del entorno, sin consultas auxiliares, snapshots estructurados de estado ni sobrecarga adicional. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del proceso GRPO descrito.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, conversational).
- Razonamiento orientado a agentes: planificacion de secuencias de acciones en entornos interactivos.
- Navegacion de entornos web simulados: busqueda, filtrado, seleccion de productos y finalizacion de compra en WebShop.
- Toma de decisiones bajo observaciones parciales con objetivos en lenguaje natural.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Evaluacion de agentes de compra en WebShop: sirve como checkpoint de referencia para medir tasas de exito y puntuacion de tarea en el split test_goals_0_499, con 78,2% de exito y 87,54 de score.
- Investigacion en RL para agentes LLM: permite reproducir y comparar la tecnica OSCP frente a otros metodos de RL sobre el mismo entorno y modelo base.
- Baseline en experimentos de agentes web: util para contrastar nuevos algoritmos de RL o de planificacion contra un resultado publicado y reproducible.
- Generacion de trayectorias sinteticas de interaccion: el modelo puede producir secuencias de acciones y observaciones para aumentar datos de entrenamiento de otros agentes.
- Prototipado de asistentes de compra conversacionales: dado un objetivo en lenguaje natural, el modelo emite acciones de busqueda y seleccion sobre un catalogo simulado.
- Estudio de robustez y alucinacion en agentes: al ser un ajuste especifico de dominio, permite analizar como el RL altera el comportamiento del modelo base en tareas acotadas.

## Benchmarks y rendimiento

Evaluado sobre test_goals_0_499 (500 objetivos de test, use_small=True, human_goals=False):

| Metrica | Este checkpoint (mejor semilla, seed=1, paso 160) | Media de 3 semillas del articulo (Tabla 1) |
|---|---|---|
| Tasa de exito en WebShop | 78,2% (391/500, longitud media 6,40) | 73,9% ± 3,8% |
| Puntuacion de tarea WebShop (x100) | 87,54 | 85,1 ± 2,3 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14-16 GB para los pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones a partir del tamano de 7B; no confirmadas en la model card).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para inferencia en bfloat16 con comodidad.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y device_map="auto"), vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSCP-Qwen2.5-7B-Instruct-WebShop | 7B | no disponible | 78,2% exito, 87,54 score | Apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros checkpoints de RL sobre WebShop | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye resultados de otros agentes comparables en WebShop, por lo que la comparativa cuantitativa con alternativas especificas no esta disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a WebShop; su rendimiento fuera de ese entorno no esta documentado.
- Idioma: solo se declara soporte de ingles.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen2.5-7B-Instruct hereda los sesgos del modelo base.
- Alucinacion: no se reportan tasas de alucinacion; en tareas de agente puede generar acciones invalidas o secuencias no ejecutables.
- Contexto: la longitud de contexto efectiva tras el ajuste no se especifica en la informacion disponible.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-7B-Instruct.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o indexados.
- Reproducibilidad: los resultados reportados corresponden a la mejor semilla (seed=1); la media de tres semillas del articulo es inferior (73,9%).

## Enlaces

- Hugging Face: https://huggingface.co/yaoyinZhang/OSCP-Qwen2.5-7B-Instruct-WebShop
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio GitHub oficial de OSCP (referenciado en la model card como examples/oscp/run_webshop_oscp.sh): no disponible como URL directa en la informacion proporcionada
- Articulo: OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents (arXiv preprint, 2026); URL no disponible en la informacion proporcionada
