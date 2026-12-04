# paultang0516/hotpotqa-gigpo-qwen2.5-3b-r16

## Resumen

hotpotqa-gigpo-qwen2.5-3b-r16 es un conjunto de checkpoints del actor obtenidos al aplicar el algoritmo GiGPO (Group-in-Group Policy Optimization) sobre Qwen2.5-3B-Instruct en el experimento Search-R1 de question answering con busqueda, usando el dataset HotpotQA. Lo publica el usuario paultang0516 como material de investigacion reproducible; no es un modelo nuevo entrenado desde cero, sino un ajuste con aprendizaje por refuerzo sobre una base ya existente.

El modelo base es Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.000 millones de parametros con capacidad de instrucciones y soporte de tool calling. El entrenamiento se realizo en el cluster NCSA Delta con 128 preguntas por lote y 16 rollouts por pregunta, lo que encaja con la naturaleza de GiGPO: optimizacion de politica por grupos anidados para tareas de razonamiento multi-paso con llamadas a buscador.

Su relevancia es acotada pero clara: sirve como referencia practica de como se comporta un modelo pequeno cuando se le entrena con RL para intercalar busquedas en el razonamiento (estilo Search-R1). El repositorio publica dos pasos de entrenamiento (150 y 175), lo que permite comparar la evolucion de la politica. La licencia heredada es qwen-research, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | ~3.000 millones (heredados de Qwen2.5-3B-Instruct) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-3B-Instruct soporta 32.768 tokens, dato no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos, con normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). Sobre esa base no se ha cambiado la topologia; lo que se publica son pesos ajustados por RL.

El entrenamiento sigue el paradigma Search-R1 con el algoritmo GiGPO: dado un conjunto de preguntas de HotpotQA, el modelo genera multiples rollouts (16 por pregunta) en los que puede emitir llamadas a un buscador y consumir los resultados antes de responder. GiGPO agrupa los rollouts en dos niveles (dentro de la misma trayectoria y entre trayectorias) para estimar ventajas de politica con menor varianza, adecuado para tareas de razonamiento multi-paso con recompensa dispersa. El lote de entrenamiento fue de 128 preguntas y se conservan los pasos 150 y 175. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset mas alla de HotpotQA ni si hubo una fase adicional de DPO o RLHF.

## Capacidades

- Generacion de texto y razonamiento multi-paso con intercalado de llamadas a un buscador (patron de Search-R1).
- Question answering sobre documentos recuperados: el modelo esta entrenado para leer resultados de busqueda y sintetizar respuestas.
- Soporte de tool calling heredado de Qwen2.5-3B-Instruct, aunque el ajuste RL se centra en la herramienta de busqueda.
- Razonamiento agentico de varios pasos: formular subpreguntas, buscar, leer y responder.
- Capacidades multilingues heredadas del modelo base (no verificadas ni documentadas para este checkpoint).
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Investigacion en RL para agentes: comparar los checkpoints de los pasos 150 y 175 permite estudiar la evolucion de la politica GiGPO en tareas de QA con busqueda, con un coste computacional bajo al ser un modelo de 3B.
- Reproduccion de experimentos Search-R1: usar estos pesos como punto de partida o referencia para replicar el pipeline de entrenamiento en otros datasets.
- Prototipos de asistentes con busqueda web: integrar el modelo en un bucle de agente que consulte una API de busqueda y genere respuestas con citas, aprovechando que fue entrenado exactamente para ese flujo.
- Evaluacion de tecnicas de RL: servir de baseline para comparar GiGPO frente a PPO o GRPO en tareas de razonamiento con herramientas.
- Docencia y formacion: ejemplo didactico de como ajustar un modelo pequeno con RL para intercalar acciones externas en el razonamiento.
- Generacion de datos sinteticos de QA: usar el modelo para producir trayectorias de busqueda y respuesta que alimenten otros entrenamientos, siempre que la licencia lo permita en el contexto de investigacion.
- Analisis de robustez: estudiar alucinacion y fidelidad a las fuentes recuperadas en modelos pequenos entrenados con RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 6-7 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: aproximadamente 3-4 GB; en 4 bits: aproximadamente 2-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia comoda.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: transformers (carga por subfolder, como indica la model card), vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hotpotqa-gigpo-qwen2.5-3b-r16 | ~3B | no disponible | RL GiGPO sobre HotpotQA | qwen-research | Hugging Face (repo de investigacion) |
| Qwen2.5-3B-Instruct | ~3B | 32.768 tokens (segun documentacion del base) | SFT + preferencias | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Search-R1 (variantes sobre Qwen2.5) | 3B-7B segun variante | no disponible | RL para busqueda | segun variante | Repositorios de investigacion |
| Llama 3.2 3B Instruct | ~3B | 128.000 tokens | SFT + RLHF | Llama Community License | Hugging Face, Meta |

La comparativa directa con Search-R1 es la mas pertinente: este checkpoint es esencialmente una instancia concreta de ese paradigma sobre Qwen2.5-3B. Frente a Qwen2.5-3B-Instruct, la diferencia clave es el ajuste RL para busqueda y la licencia mas restrictiva (qwen-research frente a Apache 2.0 del base).

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; revisar el archivo LICENSE del repositorio antes de cualquier despliegue productivo.
- Es un artefacto de investigacion con dos checkpoints intermedios (pasos 150 y 175), no un modelo final pulido ni evaluado de forma exhaustiva.
- El ajuste se limita a HotpotQA y al flujo de busqueda de Search-R1; el rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: como cualquier modelo de 3B, puede inventar hechos o citas, especialmente si los resultados del buscador son pobres o contradictorios.
- Sesgos heredados del modelo base Qwen2.5, no auditados en este checkpoint.
- Idiomas soportados no documentados; el entrenamiento RL se realizo sobre un dataset predominantemente en ingles.
- Sin datos de benchmarks publicados, no es posible afirmar mejoras medibles frente al modelo base.
- El repositorio pesa 27,2 GB por incluir varios checkpoints; conviene descargar solo el subfolder necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paultang0516/hotpotqa-gigpo-qwen2.5-3b-r16
- Checkpoint paso 150: https://huggingface.co/paultang0516/hotpotqa-gigpo-qwen2.5-3b-r16/tree/main/global_step_150
- Checkpoint paso 175: https://huggingface.co/paultang0516/hotpotqa-gigpo-qwen2.5-3b-r16/tree/main/global_step_175
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset HotpotQA: https://hotpotqa.github.io/
- Search-R1 (paper y repositorio de referencia del paradigma): https://github.com/PeterGriffinJin/Search-R1
- NCSA Delta (infraestructura de entrenamiento): https://www.ncsa.illinois.edu/research/project-highlights/delta/
