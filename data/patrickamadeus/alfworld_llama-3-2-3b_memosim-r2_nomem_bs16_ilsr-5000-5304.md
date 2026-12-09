# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5000.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5000.5304` es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, desarrollado por el usuario de Hugging Face `patrickamadeus`. Su proposito es resolver tareas del benchmark ALFWorld, un entorno de tareas domesticas basadas en texto derivado de TextWorld, donde un agente debe ejecutar secuencias de acciones (buscar objetos, desplazarlos, encender aparatos) mediante razonamiento multi-paso. No es un modelo de proposito general: es un artefacto de investigacion orientado a evaluar tecnicas de entrenamiento de agentes.

La relevancia tecnica del modelo reside en su metodologia de entrenamiento, etiquetada como MemoSim-r2. El conjunto de datos combina 21.335 filas expertas del dataset `early-experience` de osunlp con 21.086 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las propias alternativas del modelo base y de resultados simulados por MemoSim. El resultado es un modelo de 3.606.752.256 parametros (3,6 mil millones) que alcanza una tasa de exito del 86,7% en 128 episodios del split "seen" de ALFWorld.

El checkpoint publicado corresponde al paso 5.000 de una planificacion de 5.304 pasos, es decir, un 94,3% del entrenamiento programado, equivalente a 1,89 epocas sobre las 42.421 filas del conjunto. Solo se publican los pesos, sin estado del optimizador. El modelo hereda la licencia Llama 3.2 y la arquitectura transformer decoder-only de la familia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (heredados del modelo base Llama 3.2, sin confirmacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parametros, un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y tokenizador de la familia Llama 3. El ajuste fino es completo (todos los pesos actualizados), no LoRA ni adaptadores, realizado con LlamaFactory SFT en precision bf16, con optimizador paged AdamW de 8 bits, learning rate 1e-5, schedule coseno con un 3% de warmup por etapa, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento se estructura en una unica etapa etiquetada ILSR (expert + reflection), que mezcla y baraja 21.335 filas expertas procedentes del dataset `osunlp/early-experience` (fichero `alfworld/expert_sft.jsonl`) con 21.086 filas de reflexion generadas por Qwen3.8-27B-FP8. Estas reflexiones se construyen a partir de las alternativas del propio modelo base y de sus resultados simulados por MemoSim (r2), filtradas posteriormente con el modelo base segun los criterios D-108 y D-128. El batch efectivo es de 16 filas por paso, y cada paso equivale a una actualizacion del optimizador. El checkpoint publicado corresponde al paso 5.000 de 5.304, es decir, 1,89 epocas sobre el total de 42.421 filas.

La innovacion metodologica destacable es la generacion de datos de reflexion sinteticos mediante un modelo mayor (Qwen3.8-27B-FP8) y la simulacion de resultados de las alternativas del propio modelo base, lo que constituye una forma de destilacion de razonamiento orientada a tareas de agente. El nombre del modelo codifica toda la configuracion: benchmark, modelo, tecnica (MemoSim-r2), batch, etapa y progreso del schedule.

## Capacidades

- Razonamiento multi-paso sobre entornos textuales: planificacion y ejecucion de secuencias de acciones para completar tareas domesticas en ALFWorld.
- Generacion de texto y seguimiento de instrucciones, heredados del modelo base instructivo.
- Razonamiento sobre estados del entorno: interpretacion de observaciones textuales y seleccion de la siguiente accion valida.
- Capacidad de reflexion aprendida: el entrenamiento incluye filas de reflexion que modelan la evaluacion de alternativas y sus consecuencias simuladas.
- Soporte de tool calling / function calling: no confirmado de forma especifica para este ajuste; el modelo base Llama 3.2 Instruct lo soporta, pero el ajuste esta orientado a acciones textuales de ALFWorld.
- Soporte de agentes: si, es su proposito principal; el modelo actua como politica de agente en entornos de texto.
- Capacidades multilingues: no disponible de forma especifica; depende del modelo base.
- Capacidades especiales: no se documentan modos de pensamiento explicito ni vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion en agentes basados en lenguaje: el modelo sirve como politica de referencia para experimentos de aprendizaje por imitacion y reflexion en entornos textuales, comparando la tecnica MemoSim-r2 frente a otros esquemas de generacion de datos.
- Evaluacion de tecnicas de sintesis de datos: permite reproducir el pipeline de generacion de reflexiones con Qwen3.8-27B-FP8 y medir el impacto en la tasa de exito de ALFWorld, con el checkpoint intermedio como punto de comparacion.
- Reproduccion de resultados de ALFWorld: con 128 episodios del split "seen", 50 pasos y temperatura 0,4, el modelo permite replicar el 86,7% de exito reportado y servir de base para comparaciones controladas.
- Destilacion de razonamiento desde modelos mayores: el modelo es un ejemplo practico de como un modelo de 3B puede absorber patrones de reflexion generados por un modelo de 27B, util para estudiar la transferencia de capacidades.
- Baseline para ajuste fino de agentes: sirve como punto de partida para experimentos de full fine-tune con LlamaFactory sobre tareas de planificacion, dado que el pipeline y los hiperparametros estan documentados.
- Analisis de checkpoints intermedios: al ser un snapshot en el paso 5.000 de 5.304, permite estudiar la evolucion del rendimiento cerca del final del schedule y el efecto de completar o no el entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 86,7 | 128 episodios, 50 pasos, temperatura 0,4, pesos en la actualizacion 5.000 de 5.304 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 4 GB de pesos; con 4 bits, alrededor de 2,5 GB (requiere conversion a GGUF, no incluida en el repositorio).
- GPU recomendadas: A100, H100 o L40S para throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM y TGI para servicio con throughput; llama.cpp u Ollama tras conversion a GGUF; transformers con accelerate para uso directo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | 4.096 | 86,7 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (modelo base) | No disponible para ALFWorld sin ajuste | llama3.2 | Hugging Face |
| Alternativas de agente ALFWorld de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con el modelo base en ALFWorld no esta documentada en la informacion disponible; el ajuste esta especificamente disenado para esa tarea y no se han publicado resultados del base sin entrenamiento en este entorno.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta ajustado para ALFWorld y es probable que su rendimiento en tareas generales de texto se degrade respecto al modelo base, aunque no se han publicado mediciones.
- Checkpoint incompleto: los pesos corresponden al paso 5.000 de 5.304, por lo que no representan el modelo final del schedule; el rendimiento puede diferir del checkpoint completo.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint.
- Riesgo de alucinacion: como todo modelo generativo, puede producir acciones invalidas o inventar objetos y ubicaciones no presentes en el entorno.
- Sesgos: no documentados de forma especifica; hereda los sesgos del modelo base Llama 3.2 y de los datos de reflexion generados por Qwen3.8-27B-FP8.
- Limitaciones de contexto: la ventana de entrenamiento es de 4.096 tokens, inferior a la del modelo base (128K), lo que restringe tareas con historiales largos.
- Idiomas: no se documenta soporte multilingue especifico; el entrenamiento se realizo sobre datos de ALFWorld en ingles.
- Licencia: hereda la licencia Llama 3.2, que impone restricciones de uso comercial y requiere el cumplimiento de la politica de uso aceptable de Meta; el uso comercial esta sujeto a los terminos de dicha licencia.
- Uso en produccion: no recomendado como modelo de proposito general; es un artefacto de investigacion con 25 descargas y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.5000.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark): no disponible en la informacion proporcionada
- Paper de MemoSim: no disponible en la informacion proporcionada
- Repositorio de LlamaFactory: no disponible en la informacion proporcionada
