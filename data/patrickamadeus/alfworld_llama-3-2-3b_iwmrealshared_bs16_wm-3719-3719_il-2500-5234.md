# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, entrenado por el usuario `patrickamadeus` dentro de un proyecto de investigacion sobre modelos del mundo e imaginacion de experiencias para agentes. El modelo esta especializado en la tarea ALFWorld (entornos de tareas domesticas de TextWorld), un benchmark de agentes embodied en texto donde el modelo debe ejecutar secuencias de acciones para completar objetivos.

El entrenamiento se realizo en dos etapas con LlamaFactory SFT: una primera etapa de "world model" (59.495 filas de pares estado+accion -> siguiente observacion, completada en 3.719 pasos) y una segunda etapa de imitacion de experto (21.335 filas de `osunlp/early-experience`, de las cuales se han consumido 2.500 de los 5.234 pasos previstos, es decir, 1,87 epocas). El checkpoint publicado corresponde a ese punto intermedio de la segunda etapa.

Su relevancia es acotada: es un artefacto de investigacion reproducible (incluye configuracion, hashes de dataset y commit en `resume/`) que reporta un 74,2 % de exito en 128 episodios del split `seen` de ALFWorld. No es un modelo de proposito general, sino una pieza de un estudio sobre agentes que aprenden modelos del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 (3,61 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp32; no hay GGUF) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

Arquitectura estandar de Llama 3.2 3B: transformer decoder-only con atencion por grupos (GQA), RoPE y activacion SwiGLU. No hay innovaciones arquitectonicas propias; el interes esta en el procedimiento de entrenamiento. El ajuste es completo (todos los parametros), no LoRA, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima 4.096 tokens y semilla 0, gestionado con LlamaFactory SFT.

El entrenamiento consta de dos etapas secuenciales. La etapa 1 (`WM.3719.3719`) entrena un modelo del mundo con 59.495 filas que mapean (estado, accion) a la siguiente observacion; las filas combinan transiciones expertas con la observacion real siguiente y alternativas propuestas por Llama-3.2-3B-Instruct cuyo resultado devolvio el entorno real. Se completa 1,00 epoca en 3.719 pasos con batch efectivo 16. La etapa 2 (`IL.2500.5234`) parte de los pesos de la etapa 1 y entrena con 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`); el checkpoint publicado esta en el paso 2.500 de 5.234 (1,87 epocas). El nombre del repositorio codifica benchmark, modelo, brazo experimental (`IWMrealshared`), batch y el estado de cada etapa.

## Capacidades

- Generacion de texto y razonamiento sobre observaciones de entornos textuales.
- Ejecucion de planes de accion multi-paso en ALFWorld: el modelo recibe una observacion y un objetivo y emite la siguiente accion.
- Prediccion de transiciones de entorno (modelo del mundo): dado un estado y una accion, predecir la observacion resultante, capacidad adquirida en la etapa 1.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no evaluadas; hereda el comportamiento del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes con modelo del mundo: usar el checkpoint para estudiar como el preentrenamiento de transiciones (etapa 1) afecta al rendimiento de imitacion en ALFWorld, comparando con el brazo sin world model.
- Reproduccion de experimentos: el repo incluye `resume/` con configuracion exacta, hashes de dataset y commit, lo que permite reproducir el entrenamiento y el punto de corte en el paso 2.500.
- Evaluacion de planificacion en entornos textuales: servir el modelo como politica en ALFWorld con temperatura 0,4 y hasta 50 pasos por episodio, tal como se reporta en la model card.
- Generacion de datos sinteticos de transiciones: el modelo puede proponer acciones alternativas y observaciones candidatas para aumentar datasets de agentes, el mismo uso que se dio en la etapa 1.
- Linea base en benchmarks de agentes: comparar politicas de 3B ajustadas contra modelos mayores o contra el base sin ajustar en el split `seen`.
- Estudio de sobreajuste y checkpoints intermedios: al ser un snapshot en el paso 2.500 de 5.234, permite analizar la curva de aprendizaje y el efecto de continuar el entrenamiento.
- Prototipado de agentes domesticos en texto: entornos simulados de tareas del hogar para validar pipelines de decision antes de pasar a entornos con vision.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split `seen`) | Tasa de exito | 74,2 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 2.500 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas cache KV; con 4.096 tokens de contexto y batch pequeno, del orden de 9-12 GB en total.
- En cuantizacion de 8 bits: unos 3,6 GB de pesos; en 4 bits, unos 1,8 GB (no hay GGUF oficial publicado, habria que convertir los safetensors).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para entrenamiento o inferencia con batch alto; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto completo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF; al ser un Llama 3.2 3B estandar, es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMrealshared, paso 2500) | 3,61 B | 4.096 | 74,2 % exito (seen, 128 episodios) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base sin ajustar) | 3,21 B | 128.000 | no disponible | llama3.2 | Hugging Face, oficial |
| Modelos de agente ALFWorld de la literatura (p. ej. basados en modelos de 7B o mayores) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el base sin ajustar no esta publicada en la informacion disponible; el proyecto de origen (`imagined-experience`) menciona un brazo de ablacion IWM, pero sus resultados no se incluyen aqui.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.500 de 5.234): el rendimiento puede mejorar o degradarse al completar el schedule; no es la version final del entrenamiento.
- Especializacion estrecha: entrenado exclusivamente para ALFWorld y prediccion de transiciones; su utilidad fuera de ese dominio no esta evaluada y probablemente sea inferior a la del modelo base.
- No hay informacion sobre sesgos; al derivar de Llama 3.2 hereda los sesgos del modelo base, no medidos en este ajuste.
- Riesgo de alucinacion en observaciones generadas como modelo del mundo: las transiciones sinteticas de la etapa 1 pueden ser inexactas, aunque se filtraron con el resultado real del entorno.
- Longitud de contexto de entrenamiento limitada a 4.096 tokens, muy inferior a los 128.000 del modelo base; el comportamiento con contextos mas largos no esta garantizado.
- Idiomas no evaluados; el dataset de entrenamiento es en ingles (ALFWorld y `osunlp/early-experience`), por lo que el rendimiento en castellano puede degradarse respecto al base.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (atribucion, politica de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia adicional); revisar antes de desplegar en produccion.
- Repositorio con 30 descargas y 0 likes: no hay validacion comunitaria independiente del checkpoint.
- No se publican pesos cuantizados ni pipeline declarado; el despliegue requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.2500.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de la etapa de imitacion: `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`)
- Referencia de evaluacion citada: verl-agent (validacion con semillas 1000+)
