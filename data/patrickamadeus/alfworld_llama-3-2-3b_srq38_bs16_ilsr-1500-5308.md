# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1500.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1500.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion de objetos en un hogar simulado. Lo publica el usuario de Hugging Face patrickamadeus y sigue el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina filas de trayectorias expertas con filas de reflexion generadas a partir de resultados reales de acciones alternativas del modelo base.

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 segun los safetensors) y se entrena con supervisión completa en bf16 sobre 42.457 filas: 21.335 trayectorias expertas de los juegos de entrenamiento de ALFWorld y 21.122 filas de reflexion escritas por Qwen3.8-27B y filtradas con el modelo base. El checkpoint liberado corresponde a la actualizacion 1.500 de un calendario de 5.308 (0,57 epocas).

Su relevancia es acotada y muy especifica: es un artefacto de investigacion para estudiar el aprendizaje de agentes con experiencia temprana y reflexion, no un modelo de proposito general. Reporta una tasa de exito del 82,0% en 128 episodios de `valid_seen` de ALFWorld, aunque sin conjunto de validacion separado, por lo que la cifra es optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; el modelo base soporta mas, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible (hereda el multilingueismo de Llama 3.2 Instruct, sin evaluacion publicada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Framework de entrenamiento | LlamaFactory, full fine-tune, bf16, gradient checkpointing |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 16 filas por update (4 por GPU) |
| Checkpoint | update 1.500 de 5.308 (0,57 epocas sobre 42.457 filas) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: un transformer decoder-only denso con atencion causal estandar y RoPE. El entrenamiento es un ajuste fino supervisado de todos los parametros con LlamaFactory, en bf16 y con gradient checkpointing, distribuido en 4 A100 de 40GB con DeepSpeed ZeRO-2 en paralelo de datos. La perdida se calcula sobre cada turno del asistente de cada fila, de modo que en las filas multiturno cada respuesta es un objetivo.

Los datos combinan dos fuentes. Por un lado, 21.335 filas expertas derivadas de los walkthroughs dorados incluidos en los juegos de entrenamiento de ALFWorld del dataset `osunlp/early-experience`. Por otro, 21.122 filas de reflexion: para cada estado experto, el modelo base propone acciones alternativas, cada una se ejecuta en el entorno y Qwen3.8-27B (sin modo thinking) redacta tres reflexiones con el prompt de la seccion 4.3 del paper. Se conserva una reflexion si es completa, evita las palabras prohibidas del release y lleva al modelo base a la accion experta; se usa la primera valida y se descarta el estado si ninguna lo es. El dataset resultante se publica como `patrickamadeus/early-experience-srr_Qwen3.8-27B`. No se documenta RLHF ni DPO, solo SFT.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama 3.2 3B Instruct, aunque el ajuste esta orientado a un dominio muy concreto.
- Actuacion como agente en ALFWorld: seleccion de acciones textuales (ir a, coger, examinar, calentar, limpiar, etc.) a partir de observaciones del entorno.
- Razonamiento multi-paso con reflexion: el entrenamiento incluye filas de reflexion sobre alternativas fallidas, lo que favorece la autocorreccion dentro de un episodio.
- Soporte de trayectorias multiturno con hasta 50 pasos por episodio en la evaluacion.
- Capacidades multilingues: no evaluadas en este checkpoint; se asumen las del modelo base.
- Tool calling / function calling: no documentado para este ajuste; el modelo base lo soporta, pero no hay evidencia de que se conserve tras el fine-tune.
- Vision y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el metodo de "early experience" comparando este checkpoint con el modelo base y con variantes sin reflexiones, usando ALFWorld `valid_seen` como banco de pruebas.
- Evaluacion de tecnicas de sintesis de datos: analizar como afecta mezclar filas expertas con reflexiones generadas por un modelo mayor (Qwen3.8-27B) al rendimiento del agente.
- Agente de referencia en entornos tipo ALFWorld: desplegarlo como baseline en pipelines de evaluacion de agentes textuales con tareas de manipulacion domestica.
- Estudio de generalizacion en agentes: comparar la tasa de exito en `valid_seen` frente a `valid_unseen` para medir sobreajuste a las partidas de entrenamiento.
- Generacion de trayectorias sinteticas: usar el modelo como generador de episodios para aumentar datos de entrenamiento de otros agentes en entornos similares.
- Docencia y demos: ilustrar en un cuaderno interactivo como un modelo de 3B puede resolver tareas secuenciales con planificacion cuando se le entrena con reflexiones.
- Analisis de robustez: probar la sensibilidad del agente a cambios de prompt o de temperatura (la evaluacion usa temperatura 0,4 y top-p 1,0) para caracterizar su estabilidad en produccion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 82,0% | 128 episodios, maximo 50 pasos, temperatura 0,4, top-p 1,0; sin conjunto de validacion separado, cifra optimista |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. Tampoco se aportan resultados de `valid_unseen` ni comparaciones numericas con el modelo base o con otros agentes ALFWorld en la model card.

## Requisitos de hardware

- VRAM estimada en bf16: unos 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2 GB (requiere convertir los safetensors, ya que no se publican GGUF).
- GPU recomendadas: A100 40GB u H100 para servir en bf16 con buen throughput; RTX 4090, RTX 3090 o L40S para inferencia en bf16 o fp16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 3090 (24 GB) y, con cuantizacion, en tarjetas de 8-12 GB como RTX 4070 o RTX 3060.
- Opciones de despliegue: vLLM y TGI para servidor en bf16; llama.cpp u Ollama tras convertir a GGUF; transformers con `AutoModelForCausalLM` para scripts de evaluacion.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld `valid_seen` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_SRq38) | 3,6B | 4.096 en entrenamiento | 82,0% | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible en esta ficha | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de la literatura (p. ej. los del paper de early experience) | variable | variable | no disponible | variable | variable |

No se dispone de resultados comparables de otros agentes ALFWorld en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta pensado para ALFWorld y no se ha evaluado en tareas generales; su uso fuera de ese entorno degradara con alta probabilidad el comportamiento del modelo base.
- Cifra de exito optimista: no hay conjunto de validacion separado; los checkpoints se comparan sobre el mismo conjunto de test, por lo que el 82,0% esta sesgado al alza.
- Riesgo de sobreajuste a las partidas de entrenamiento: el test usa `valid_seen`, no `valid_unseen`, y no se reportan resultados en partidas no vistas.
- Alucinacion: como todo modelo de lenguaje, puede inventar acciones u objetos inexistentes en el entorno; el bucle del agente debe validar las acciones contra el simulador.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2, sin evaluacion especifica tras el fine-tune.
- Idiomas: sin evaluacion multilingue; el entrenamiento es probablemente en ingles (ALFWorld y los walkthroughs estan en ingles).
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de cualquier despliegue productivo.
- Artefacto de investigacion: solo se liberan pesos, sin estado del optimizador, y el checkpoint corresponde al 28% del calendario de entrenamiento; no se garantiza que sea el mejor de la serie.
- Sin cuantizaciones oficiales: requiere conversion manual a GGUF u otros formatos para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de entrenamiento original: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
