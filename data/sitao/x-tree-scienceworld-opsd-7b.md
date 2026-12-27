# sitao/X-Tree-ScienceWorld-OPSD-7B

## Resumen
X-Tree-ScienceWorld-OPSD-7B es un modelo de lenguaje especializado en agentes, derivado de Qwen2.5-7B-Instruct y desarrollado por Sitao Cheng (y colaboradores) en el marco del paper *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization* (ICLR 2027). Está entrenado específicamente para resolver tareas del entorno ScienceWorld, un banco de pruebas de razonamiento cientifico y experimentacion en texto.

La propuesta tecnica del modelo es la destilacion on-policy (OPSD) guiada por un banco de habilidades extraido de trayectorias previas mediante un arbol reutilizable (X-Tree), sin llamadas adicionales a un LLM durante la mineria. El modelo tiene 7.615.616.512 parametros, una ventana de contexto de la familia Qwen2.5 (no se detalla en la informacion proporcionada) y se distribuye bajo licencia Apache-2.0 en formato safetensors. Es relevante porque demuestra un metodo barato de generalizacion para agentes: transferir conocimiento procedimental de un profesor que lee el arbol de habilidades a un alumno que solo ve la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) con fine-tuning para agentes |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo no declara GGUF ni AWQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano de repo 15.2 GB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen2.5-7B-Instruct y se afina en tres fases. Primero, un calentamiento mediante SFT sobre 200 trayectorias. Segundo, destilacion on-policy (OPSD) combinando GRPO con recompensa de resultado y un termino de destilacion por token con compuerta (coeficiente c = 0.01, agudeza de compuerta β = 5). El profesor lee el banco de habilidades X-Tree en su prompt; el estudiante solo recibe la tarea. Se ejecutaron 100 pasos de GRPO con 8 rollouts por tarea sobre el harness ScienceWorld de RLVMR, en configuracion fold G0/G1 (tipos de tarea vistos).

La innovacion clave es el X-Tree: un arbol de habilidades reutilizables minado de las trayectorias de agente sin invocar un LLM, que se usa como guia de entrenamiento. El objetivo es mejorar la generalizacion del agente sin aumentar la longitud de contexto del estudiante ni coste de inferencia adicional.

## Capacidades
- Generacion de texto y razonamiento en tareas de agente en entornos textuales (ScienceWorld).
- Ejecucion de secuencias de acciones multi-paso con un limite de 30 acciones por episodio en evaluacion.
- Aprendizaje y aplicacion de routines/habilidades procedimentales inducidas por el X-Tree.
- Uso como agente con prompt conversacional en ingles.
- No se declara soporte explicito de tool calling, function calling, vision ni audio en la informacion proporcionada.
- No se declara modo thinking ni etiquetas think.

## Casos de uso
- Evaluacion automatica de agentes en ScienceWorld: ejecutar el script de evaluacion del repo sobre los folds G0 y G1 para reproducir los resultados del paper.
- Investigacion en destilacion on-policy: usar el modelo como estudiante de referencia en experimentos OPSD con un banco X-Tree propio.
- Entrenamiento de agentes en entornos textuales con recompensa de resultado: servir como punto de partida para GRPO sobre ScienceWorld o dominios similares.
- Generacion de trayectorias de agente etiquetables: usar el modelo para producir rollouts que alimenten un nuevo arbol de habilidades.
- Prototipado de agentes de laboratorio simulado: integrar el modelo en un bucle de accion-observacion con el harness RLVMR para tareas de tipo cientifico.
- Comparativas de metodos de refuerzo: usar el checkpoint como baseline de OPSD frente a GRPO puro o SFT en los mismos folds.
- Fine-tuning ligero en un dominio de agente especifico: reaprovechar el warm start y las capacidades de agente de Qwen2.5-7B-Instruct con pesos ya ajustados a tareas ScienceWorld.

## Benchmarks y rendimiento
No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card solo especifica la metodologia de evaluacion (maximo 30 acciones, exito si score = 100, folds G0 y G1) y el comando de evaluacion, sin tablas de resultados.

## Requisitos de hardware
- VRAM estimada en precision completa BF16/FP16: ~15,2 GB solo de pesos mas activaciones y KV cache; en la practica, al menos 24 GB recomendados.
- Cuantizacion a 8 bits: ~8 GB; a 4 bits: ~4-5 GB, lo que permite ejecucion en GPUs de consumo de 8 GB en adelante (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque la informacion no confirma cuantizaciones publicadas.
- GPUs recomendadas para inferencia en BF16: A100, H100, L40S o RTX 4090 (en 4090 cabe con margen limitado).
- Despliegue: transformers (libreria declarada), text-generation-inference (tag endpoint compatible); vLLM y llama.cpp no estan declarados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-7B | 7,6 B | No disponible | Agente ScienceWorld con destilacion OPSD | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | No disponible en la informacion | Modelo instructivo general | Apache-2.0 | Hugging Face |
| Otros agentes ScienceWorld basados en modelos de 7B | No disponible | No disponible | Agente multivision? no disponible | No disponible | No disponible |

El unico comparable claro con datos disponibles es el modelo base Qwen2.5-7B-Instruct; no se dispone de datos de otros agentes ScienceWorld en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos: no hay informacion sobre sesgos; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta garantizado.
- Alucinacion: el modelo se ha especializado en ScienceWorld y puede degradarse fuera de ese dominio textual; no hay evaluacion general (MMLU, HumanEval, GSM8K) publicada.
- Contexto: la ventana de contexto no esta documentada en la model card; el episodio de evaluacion se limita a 30 acciones.
- Licencia: Apache-2.0 permiten uso comercial, pero al derivar de Qwen2.5-7B-Instruct conviene revisar tambien la licencia del modelo base.
- Produccion: los resultados del paper se reportan solo en folds G0/G1 (tipos de tarea vistos); la generalizacion a tareas no vistas no esta garantizada por la informacion disponible.
- El metodo OPSD depende de un banco de habilidades X-Tree; sin el, el comportamiento puede degradarse.
- No se declara soporte de tool calling ni de cuantizacion publicada; verificar el formato del prompt ScienceWorld del harness RLVMR antes de integrar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: https://arxiv.org/abs/2609.32993
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Pagina del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
