# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3500.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3500.5304` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas de ALFWorld (entornos domesticos de TextWorld). No es un modelo de proposito general: es un checkpoint de investigacion concebido para actuar como agente en tareas de manipulacion simbolica descritas en lenguaje natural.

El checkpoint publicado corresponde al paso 3.500 de un plan de entrenamiento de 5.304 pasos, por lo que se trata de una instantanea intermedia y no del modelo final. El entrenamiento combina filas expertas del dataset ALFWorld con filas de reflexion generadas por un modelo Qwen (Qwen3.8-27B-FP8) y filtradas mediante un procedimiento denominado MemoSim-r2. La nomenclatura del repositorio codifica toda la configuracion del entrenamiento.

Con 3.606.752.256 parametros y un tamano de repositorio de 7,2 GB, el modelo se distribuye en formato safetensors y hereda la licencia Llama 3.2. Su relevancia es acotada: sirve como referencia reproducible para experimentos de ajuste fino sobre ALFWorld con Llama 3.2 3B, y su interes principal esta en la metodologia de generacion de datos (reflexiones simuladas) mas que en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parametros. El ajuste es completo (full fine-tune), no LoRA ni adaptadores, realizado con LlamaFactory SFT en bf16, optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, longitud maxima de 4.096 tokens y semilla 0. Un paso equivale a una actualizacion del optimizador sobre 16 filas (batch efectivo).

Los datos de la etapa 1 (`ILSR.3500.5304`) combinan 21.335 filas expertas liberadas de ALFWorld (procedentes de `osunlp/early-experience`, archivo `alfworld/expert_sft.jsonl`) con 21.086 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim-r2, filtradas con el modelo base mediante los criterios D-108 y D-128. En total, 42.421 filas mezcladas y barajadas, lo que representa 1,32 epocas al paso 3.500. El checkpoint publicado es una instantanea a mitad del schedule (3.500 de 5.304 pasos); no incluye el estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos ALFWorld: interpretacion de observaciones textuales, seleccion de acciones y planificacion de secuencias de comandos.
- Razonamiento multi-paso orientado a la resolucion de tareas domesticas simbolicas (buscar, coger, calentar, colocar objetos).
- Reflexion sobre alternativas de accion, habilidad inducida por las filas de reflexion del dataset de entrenamiento.
- Soporte de tool calling y function calling: no disponible como capacidad verificada; el modelo base lo soporta parcialmente, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades multilingues: no disponibles; el entrenamiento se realiza exclusivamente sobre texto en ingles de ALFWorld.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de metodologias de sintesis de datos para agentes: el checkpoint permite reproducir el efecto de anadir reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) sobre el rendimiento en ALFWorld, comparando con el modelo base sin ajustar.
- Investigacion en aprendizaje por imitacion con datos expertos: util para estudiar como 21.335 trayectorias expertas combinadas con 21.086 reflexiones afectan a la tasa de exito en tareas de manipulacion simbolica.
- Baseline para experimentos de ajuste fino con LlamaFactory: la configuracion exacta (lr 1e-5, AdamW 8-bit paginado, bf16, 4.096 tokens) queda documentada en el nombre y la model card, lo que facilita replicaciones.
- Analisis de checkpoints intermedios: al ser una instantanea al paso 3.500 de 5.304, sirve para estudiar la evolucion del rendimiento a lo largo del entrenamiento y detectar sobreajuste o mesetas.
- Agente de referencia en entornos TextWorld: puede integrarse en pipelines de evaluacion de agentes basados en lenguaje para tareas domesticas, con 50 pasos maximos por episodio y temperatura 0.4.
- Docencia y divulgacion sobre agentes LLM: modelo pequeno (3,6B) que cabe en hardware modesto y permite demostrar el ciclo observacion-accion-reflexion en un entorno controlado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 80,5 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos al update 3.500 de 5.304 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni comparaciones directas con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits: alrededor de 2,5 GB (aunque el repositorio no publica pesos cuantizados, es posible cuantizarlo a partir de los safetensors).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion por lotes; RTX 4090 (24 GB), RTX 3090 (24 GB) o RTX 4080 (16 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en 6 GB o mas en 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI, previa conversion a GGUF o cuantizacion; el repositorio solo incluye safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | 4.096 | 80,5 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible en esta ficha | llama3.2 | Hugging Face |
| Otros ajustes ALFWorld sobre Llama 3.2 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con el modelo base en ALFWorld no se ha publicado en la informacion disponible; el dato de 80,5 corresponde unicamente a este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.304, por lo que no representan el modelo final del entrenamiento y su rendimiento puede mejorar o degradar en los pasos restantes.
- Dominio muy restringido: entrenado exclusivamente sobre ALFWorld (tareas domesticas de TextWorld en ingles); su uso fuera de ese entorno degrada gravemente la calidad de las respuestas.
- Riesgo de alucinacion: al ser un ajuste fino sobre Llama 3.2 3B, conserva la tendencia del modelo base a inventar acciones u objetos no presentes en la observacion.
- Limitacion de contexto: la longitud maxima de entrenamiento es de 4.096 tokens, muy inferior a la ventana nativa del modelo base (128K); no se garantiza un comportamiento correcto mas alla de ese limite.
- Idioma: no hay evidencia de capacidades multilingues; el dataset y las reflexiones estan en ingles.
- Licencia: hereda la licencia Llama 3.2, que impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; el nombre "Built with Llama" debe conservarse.
- Sin estado del optimizador: el repositorio contiene solo pesos, lo que impide reanudar el entrenamiento desde el paso 3.500.
- Sin pesos cuantizados publicados: cualquier despliegue en hardware limitado requiere conversion manual a GGUF o cuantizacion.
- Procedencia incompleta: la seccion "Provenance" de la model card aparece vacia en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`), referenciado en la model card
- LlamaFactory (framework de SFT): no se proporciona URL en la informacion disponible
- ALFWorld (benchmark): no se proporciona URL en la informacion disponible
- verl-agent (evaluacion de referencia): no se proporciona URL en la informacion disponible
