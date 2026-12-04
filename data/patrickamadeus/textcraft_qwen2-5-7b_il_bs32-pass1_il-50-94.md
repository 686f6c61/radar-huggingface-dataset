# patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94

## Resumen

textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen2.5-7B-Instruct, publicado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas del benchmark TextCraft. No se trata de un modelo de proposito general, sino de un checkpoint de investigacion entrenado mediante imitation learning (IL) sobre trayectorias expertas para tareas de manipulacion de texto estructurado. El nombre codifica toda la genealogia del entrenamiento: benchmark textcraft, modelo base Qwen2.5-7B, brazo IL, batch efectivo de 32 filas, y un snapshot en el paso 50 de un schedule de 94 pasos.

El modelo se distribuye como pesos unicamente (el estado del optimizador permanece en la maquina de entrenamiento) y conserva la licencia Apache 2.0 del modelo base. Su relevancia es acotada: sirve como artefacto reproducible para estudiar el efecto del imitation learning sobre tareas de agente con lenguaje, y como referencia intermedia de un schedule de entrenamiento que aun no ha finalizado. El checkpoint publicado corresponde al 53% de una epoca sobre 2.992 trayectorias expertas, por lo que es una instantanea a mitad de entrenamiento, no un modelo convergido.

Con 7.615.616.512 parametros (7,6 mil millones) y un contexto maximo de entrenamiento de 4.096 tokens, el modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct y sus capacidades linguisticas, pero su comportamiento esta condicionado al dominio TextCraft. No dispone de model card estandar de capacidades, benchmarks generales ni informacion sobre idiomas soportados mas alla de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5-7B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 15,2 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Etapa de entrenamiento | Imitation learning, paso 50 de 94 (0,53 epocas sobre 2.992 filas) |
| Batch efectivo | 32 filas por paso |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer denso con atención completa y las innovaciones propias de la familia Qwen2.5 (RoPE, atención con ventana deslizante en algunas capas del base, tokenizador multilingue). El ajuste no modifica la topologia: se trata de un full fine-tune con LlamaFactory SFT en bf16, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. No se empleo RLHF ni DPO en esta etapa; el paradigma es imitation learning supervisado sobre pares (estado, accion) extraidos de trayectorias expertas.

Los datos de entrenamiento son las 2.992 trayectorias expertas liberadas del benchmark TextCraft (osunlp/early-experience, fichero textcraft/expert_sft.jsonl), con una fila por paso. El checkpoint publicado corresponde al paso 50 de un schedule de 94, es decir, 0,53 epocas. El repositorio incluye un directorio `resume/` con la configuracion exacta de entrenamiento, hashes de dataset y commit git, lo que permite reproducibilidad completa. La innovacion tecnica destacable no esta en la arquitectura sino en la metodologia: la convencion de nombres codifica benchmark, modelo, brazo, batch y etapas, y el snapshot intermedio permite estudiar la curva de aprendizaje de IL sobre tareas de agente.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen2.5-7B-Instruct, aunque condicionados por el ajuste al dominio TextCraft.
- Ejecucion de tareas de agente sobre el entorno TextCraft: el modelo produce acciones (comandos de manipulacion de texto) dado un estado y un objetivo.
- Razonamiento multi-paso: cada episodio de evaluacion consta de 20 rondas, por lo que el modelo opera en bucles de decision secuenciales.
- Comprension de instrucciones en lenguaje natural para descomponer objetivos en acciones concretas.
- Capacidades multilingues: no disponibles de forma verificada en esta ficha; se heredan las del base pero no se han evaluado.
- Tool calling / function calling: no documentado para este checkpoint.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en imitation learning: el checkpoint sirve como punto de comparacion intermedio (paso 50 de 94) para estudiar como evoluciona la tasa de exito a lo largo del schedule y validar tecnicas de SFT sobre trayectorias expertas.
- Reproduccion de experimentos de agente: gracias al directorio `resume/` con configuracion, hashes y commit, un equipo puede reentrenar exactamente el mismo checkpoint y verificar resultados.
- Evaluacion de entornos TextCraft: el modelo permite medir el rendimiento de un agente entrenado por IL en las 170 metas sin trayectoria liberada, con 20 rondas por episodio y temperatura 0,4.
- Generacion de acciones en pipelines de manipulacion de texto estructurado: dado un estado textual y un objetivo, el modelo emite la siguiente accion, integrable en un bucle de agente externo.
- Baseline para comparativas de metodos de entrenamiento: sirve como referencia IL frente a otros brazos (por ejemplo, RL) del mismo proyecto imagined-experience.
- Estudio de la degradation de capacidades generales: al ser un full fine-tune sobre un dominio estrecho, permite analizar cuanto olvida el modelo de sus capacidades originales de Qwen2.5-7B-Instruct.
- Prototipado de agentes de texto en entornos controlados: util para validar arquitecturas de bucle agente antes de escalar a modelos mayores o datos mas diversos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de exito | 49,4 | 170 metas sin trayectoria liberada, 1 episodio por meta, 20 rondas, temperatura 0,4 (D-86); pesos en el update 50 de 94 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas para contexto completo de 4.096 tokens.
- VRAM en cuantizacion 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4,5 GB (aunque no se distribuyen pesos cuantizados oficialmente, pueden generarse con herramientas externas).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) suficiente para bf16 con contexto moderado; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8-12 GB como RTX 3060/4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), Transformers con accelerate.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94 | 7,6 B | 4.096 (entrenamiento) | 49,4 de exito | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 (nativo, segun familia Qwen2.5) | No evaluado en TextCraft en esta ficha | Apache 2.0 | Hugging Face |
| Checkpoints posteriores del mismo proyecto (paso 94) | 7,6 B | 4.096 | No disponible | Apache 2.0 | No disponible en la informacion |

La comparativa con otros modelos de la misma categoria (por ejemplo, Llama 3.1 8B Instruct o Mistral 7B Instruct) no es significativa porque este checkpoint esta especializado en TextCraft y no se han publicado evaluaciones generales. Se indica "no disponible" para esos cruces.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 de 94, 0,53 epocas): no es un modelo convergido y su rendimiento probablemente mejore al completar el schedule.
- Especializacion estrecha: el ajuste full fine-tune sobre 2.992 trayectorias de TextCraft puede degradar las capacidades generales del modelo base (olvido catastrofico).
- No se han publicado evaluaciones de sesgo, toxicidad ni alucinacion para este checkpoint.
- La tasa de exito del 49,4 se midio con temperatura 0,4 y 20 rondas; variaciones en estos parametros pueden alterar el resultado.
- Uso comercial permitido por la licencia Apache 2.0, pero la idoneidad practica fuera de TextCraft no esta demostrada.
- No se distribuyen pesos cuantizados ni versiones GGUF; cualquier cuantizacion debe generarla el usuario.
- El repositorio no incluye el estado del optimizador, por lo que la reanudacion exacta del entrenamiento requiere reconstruirlo.
- Idiomas soportados no verificados: se heredan del base, pero no hay evaluacion multilingue de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32-pass1_IL.50.94
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de trayectorias expertas: osunlp/early-experience (fichero textcraft/expert_sft.jsonl)
- Documentacion de metodologia: report/DESIGN.md y report/DECISIONS.md (D-86, D-107, D-108) en el repositorio del proyecto
- Convencion de nombres: HF_UPLOAD.md en el repositorio del proyecto
