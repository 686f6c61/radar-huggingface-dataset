# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2500.5234` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, orientado a tareas de agente sobre el entorno ALFWorld (TextWorld, tareas domesticas en texto). El modelo se entrena en dos etapas: primero como *world model* (predecir la siguiente observacion a partir de estado y accion) y despues con filas de experto mediante SFT para imitar al agente experto en ALFWorld.

El checkpoint publicado corresponde al paso 2.500 de una agenda de 5.234 pasos de la segunda etapa, es decir, un snapshot intermedio y no el modelo final del entrenamiento. La relevancia es acotada: se trata de un experimento de investigacion reproducible (repositorio `imagined-experience`) sobre el uso de un world model para mejorar el aprendizaje por imitacion en entornos textuales, no de un modelo de proposito general.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer denso, alrededor de 3.606 millones de parametros, contexto de entrenamiento de 4.096 tokens), con licencia Llama 3.2 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (segun metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento); el modelo base soporta hasta 128.000 tokens segun la familia Llama 3.2, no verificado en este checkpoint |
| Tipos de cuantizacion | no disponible en la model card (al ser safetensors en bf16, admite cuantizacion posterior con herramientas estandar como llama.cpp o bitsandbytes) |
| Idiomas soportados | no disponible en la model card; hereda los del modelo base Llama 3.2 (multilingue, con foco en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT, en bf16, con learning rate 1e-5, agenda coseno con un 3 % de warmup por etapa, paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El entrenamiento se organiza en dos etapas secuenciales:

1. **Etapa world model (`WM.3719.3719`)**: 59.495 filas de transicion (estado, accion) -> siguiente observacion, combinando transiciones expertas reales con alternativas generadas por Llama-3.2-3B-Instruct mediante MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). Se completa una epoca exacta (3.719 de 3.719 pasos).
2. **Etapa de imitacion (`IL.2500.5234`)**: 21.335 filas expertas del conjunto `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El checkpoint publicado es un snapshot en el paso 2.500 de 5.234 (1,87 epocas sobre las filas expertas), por lo que el entrenamiento no esta terminado.

La innovacion metodologica es el uso de un world model entrenado sobre transiciones simuladas para inicializar el aprendizaje por imitacion del agente, en la linea del trabajo de *imagined experience*. El nombre del repositorio incluye la configuracion exacta de entrenamiento (`resume/`), hashes del dataset y commit de git, lo que facilita la reproducibilidad. No se mencionan tecnicas como RLHF, DPO, decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (acciones como `go to`, `take`, `put`, `clean`, `heat`, `cool`).
- Prediccion de la siguiente observacion del entorno a partir de estado y accion (etapa world model).
- Imitacion de politicas expertas en ALFWorld (etapa de aprendizaje por imitacion).
- Soporte de conversacion multi-turno y formato instruct heredado de Llama-3.2-3B-Instruct.
- Capacidad multilingue heredada del modelo base (no verificada en este checkpoint).
- No se documenta soporte de tool calling, function calling, agentes genericos fuera de ALFWorld, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- **Investigacion en agentes textuales sobre ALFWorld**: el checkpoint sirve como punto de partida o referencia intermedia para reproducir el experimento de *imagined experience* y comparar el efecto de la etapa world model frente al SFT directo sobre filas expertas.
- **Evaluacion de world models en entornos TextWorld**: el modelo puede usarse para predecir la siguiente observacion dada una accion, permitiendo medir la fidelidad de la simulacion de transiciones en tareas domesticas.
- **Ablaciones de aprendizaje por imitacion**: al existir checkpoints intermedios (paso 2.500 de 5.234), es posible estudiar la curva de rendimiento frente al numero de pasos y decidir si continuar el entrenamiento.
- **Generacion de datos sinteticos de trayectorias**: las predicciones del world model pueden emplearse para proponer transiciones alternativas que alimenten etapas posteriores de SFT, siempre que se valide su fidelidad.
- **Punto de partida para fine-tuning en tareas de planificacion textual**: un desarrollador puede continuar el ajuste con su propio conjunto de tareas domesticas o de manipulacion simbolica, aprovechando el formato instruct de Llama 3.2.
- **Estudio de reproducibilidad**: el repositorio incluye configuracion, hashes y commit, lo que permite auditar el pipeline completo y comparar resultados con el 66,4 % de exito reportado en el split *seen* de ALFWorld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 66,4 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint en el paso 2.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bf16, alrededor de 7,2 GB de pesos mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, aproximadamente 3,6-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones basadas en el tamano del repo, no publicadas por el autor).
- **GPU recomendadas**: A100 40 GB, H100 80 GB o L40S para inferencia en bf16 con lotes grandes; RTX 4090 24 GB y RTX 3090 24 GB son suficientes en bf16 con lotes moderados.
- **Consumer GPU**: cabe en GPUs de 8 GB en cuantizacion de 4 bits (por ejemplo, RTX 3060 Ti, RTX 4060) y en GPUs de 12-16 GB en 8 bits.
- **Opciones de despliegue**: vLLM, TGI, llama.cpp, Ollama y Transformers con bitsandbytes; al ser un modelo de 3B, el despliegue en local es sencillo.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | 4.096 tokens en entrenamiento | 66,4 % exito (seen, 128 episodios) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128.000 tokens (familia) | no disponible para ALFWorld | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente sobre ALFWorld (por ejemplo, variantes de ReAct o SFT expertas del dataset `osunlp/early-experience`) | variable | variable | no disponible en la informacion | variable | variable |

No se dispone de comparativas cuantitativas con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- **Checkpoint intermedio**: los pesos corresponden al paso 2.500 de 5.234 de la segunda etapa; no es el modelo final del entrenamiento y su rendimiento puede ser inferior al de la version completa.
- **Dominio muy restringido**: el ajuste esta especializado en ALFWorld (tareas domesticas en texto); su uso fuera de ese dominio degrada las capacidades instruct del modelo base.
- **Riesgo de alucinacion en world model**: las transiciones simuladas pueden ser inconsistentes con la dinamica real del entorno, lo que afecta a la planificacion del agente.
- **Idiomas no documentados**: la model card no especifica los idiomas soportados tras el ajuste; se asume herencia del modelo base, con foco en ingles.
- **Licencia Llama 3.2**: restricciones de uso comercial segun los terminos de la licencia Llama 3.2, incluida la politica de uso aceptable y los requisitos de atribucion; es necesario revisar la licencia antes de cualquier despliegue en produccion.
- **Sin datos de sesgo ni evaluaciones de seguridad**: no se han publicado analisis de sesgos, toxicidad ni evaluaciones de seguridad para este checkpoint.
- **Reproducibilidad dependiente del repositorio externo**: la configuracion completa y los hashes residen en `github.com/patrickamadeus/imagined-experience`, no en la model card.
- **Uso en produccion**: no se recomienda como modelo generalista; su valor es experimental y de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
