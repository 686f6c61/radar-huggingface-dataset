# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4500.5308

## Resumen

Este modelo es un fine-tune completo de `meta-llama/Llama-3.2-3B-Instruct` desarrollado por el usuario de Hugging Face `patrickamadeus`, orientado especificamente a tareas de agente en entornos de texto. El objetivo concreto es resolver ALFWorld, un benchmark de tareas domesticas en TextWorld donde el agente debe navegar por habitaciones, manipular objetos y completar instrucciones de varios pasos mediante comandos de texto. El modelo forma parte de una linea de experimentos que combina datos de expertos con datos de reflexion generados sinteticamente bajo una metodologia denominada MemoSim.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion publicado en un repositorio personal, con 41 descargas y ningun "like", que no esta pensado como modelo de proposito general sino como evidencia empirica de una receta de entrenamiento concreta. Aun asi, resulta interesante porque demuestra que un modelo de 3.600 millones de parametros, con un fine-tune completo y una mezcla de datos bien disenada, puede alcanzar un 86,7 % de exito en el split "seen" de ALFWorld con solo 1,70 epocas sobre 42.461 filas.

Arquitectonicamente hereda todo de Llama 3.2 3B Instruct: transformer decoder-only denso, sin mezcla de expertos, con contexto de 128.000 tokens en la version original. El checkpoint publicado es un snapshot intermedio del entrenamiento (paso 4.500 de 5.308), no el modelo final de la programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; contexto nativo del base: 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponible en la model card; hereda los del base Llama 3.2 (multilingue, con enfasis en ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (no LoRA) de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE y GQA. No incorpora innovaciones arquitectonicas propias: toda la aportacion esta en los datos y el procedimiento de entrenamiento. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0.

La etapa publicada (`ILSR.4500.5308`) combina 21.335 filas de expertos del dataset `osunlp/early-experience` (ALFWorld, `expert_sft.jsonl`) con 21.126 filas de reflexion generadas por `Qwen3.8-27B-FP8` a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (denominado "r2"), filtradas posteriormente con el modelo base. En total, 42.461 filas mezcladas y barajadas, lo que supone 1,70 epocas sobre 5.308 pasos de schedule. El checkpoint publicado es un snapshot en el paso 4.500, es decir, el entrenamiento no estaba terminado cuando se subieron los pesos. El batch efectivo es de 16 filas por paso de optimizador.

## Capacidades

- Generacion de texto y razonamiento multi-paso en entornos de texto estructurados (ALFWorld).
- Planificacion de acciones secuenciales: navegar entre ubicaciones, localizar objetos, aplicarlos y verificar el estado del mundo.
- Seguimiento de instrucciones de tarea expresadas en lenguaje natural dentro de una simulacion TextWorld.
- Generacion de comandos de accion en el formato esperado por el entorno ALFWorld.
- Capacidad de reflexion aprendida de los datos de entrenamiento (filas de reflexion generadas por un modelo mayor), lo que se traduce en correccion de trayectorias fallidas.
- Herencia de las capacidades generales de Llama 3.2 3B Instruct: generacion de texto, resumen, respuesta a preguntas y codigo basico.
- Soporte de tool calling y function calling: heredado del base Instruct, aunque no validado especificamente en este fine-tune.
- Capacidades multilingues: heredadas del base, sin evaluacion especifica en esta ficha.

## Casos de uso

- Investigacion en agentes LLM para entornos TextWorld: el modelo sirve como baseline reproducible para comparar recetas de datos (expertos solos frente a expertos + reflexion) en ALFWorld con un presupuesto de computo modesto.
- Generacion de trayectorias sinteticas para destilacion: al alcanzar 86,7 % de exito en el split "seen", puede usarse para producir rollouts de alta calidad que alimenten el entrenamiento de modelos mas pequenos o de politicas de RL.
- Evaluacion de metodologias de reflexion: las filas de reflexion generadas por Qwen3.8-27B y filtradas con el propio modelo base permiten estudiar el impacto de la destilacion de reflexiones en tareas de planificacion.
- Prototipado de asistentes domesticos simulados: util para validar pipelines de instrucciones de varios pasos (cocinar, limpiar, ordenar) antes de pasar a entornos reales o a modelos mayores.
- Benchmark de infraestructura de inferencia: con 3.600 millones de parametros y pesos en bf16 (unos 7,2 GB), es un candidato comodo para medir throughput y latencia en vLLM o TGI en una sola GPU.
- Fine-tune posterior sobre dominios especificos de agentes: al ser un full fine-tune del base Instruct, sirve como punto de partida para tareas de manipulacion de objetos en otros simuladores textuales (ScienceWorld, Jericho).

## Benchmarks y rendimiento

| Benchmark | Split | Episodios | Configuracion | Resultado |
|---|---|---|---|---|
| ALFWorld | seen | 128 (semillas 1000+) | 50 pasos, temperatura 0,4, pesos en el update 4.500 de 5.308 | 86,7 % de exito |

No se han publicado en la informacion disponible resultados para MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general. Tampoco se ofrece comparacion cuantitativa con el modelo base ni con otros fine-tunes de ALFWorld.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para inferencia con contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: en torno a 4 GB de pesos; no se publican pesos cuantizados en el repo, habria que generarlos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): alrededor de 2,3 GB de pesos, viable en GPUs de consumo con 6-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para servir en produccion con alto throughput; RTX 4090, RTX 3090, L4 o A10G para desarrollo y evaluacion.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. Para ALFWorld conviene integrarlo con el harness de `verl-agent` o un bucle de agente propio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_MemoSim) | 3,6 B | 4.096 en entrenamiento | 86,7 % | llama3.2 | Hugging Face, repo personal |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128.000 | no disponible en esta ficha | llama3.2 | Hugging Face oficial |
| Fine-tunes de ALFWorld sobre Llama 3.2 3B (otras recetas) | ~3,6 B | variable | no disponible | llama3.2 | Hugging Face, repos de investigacion |

No se dispone de datos comparativos de otros fine-tunes de ALFWorld en la informacion proporcionada, por lo que la comparacion cuantitativa con alternativas queda incompleta.

## Limitaciones y advertencias

- El checkpoint publicado es un snapshot intermedio (paso 4.500 de 5.308), no el modelo final; el rendimiento puede diferir del modelo completamente entrenado.
- El resultado de 86,7 % corresponde unicamente al split "seen" de ALFWorld; no se publican resultados en "unseen" ni en otros benchmarks, por lo que la generalizacion fuera de distribucion no esta caracterizada.
- El modelo esta especializado en el formato de acciones de ALFWorld; fuera de ese entorno su comportamiento puede degradarse respecto al base Instruct.
- Riesgo de alucinacion de comandos o de estados del mundo: como todo agente textual, puede emitir acciones invalidas o asumir estados incorrectos, especialmente en trayectorias largas.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad para este fine-tune; hereda los del base Llama 3.2, que no son despreciables.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribucion ("Built with Llama"). Es necesario revisar los terminos antes de un despliegue comercial.
- Idiomas: la model card no documenta evaluacion multilingue; el entrenamiento con datos de ALFWorld en ingles puede haber desplazado capacidades linguisticas hacia el ingles.
- Uso previsto: repositorio de investigacion con 41 descargas; no hay garantia de mantenimiento, soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (paper y benchmark): https://alfworld.github.io/
- verl-agent (harness de evaluacion citado): https://github.com/langfengQ/verl-agent
- LlamaFactory (framework de entrenamiento citado): https://github.com/hiyouga/LLaMA-Factory
