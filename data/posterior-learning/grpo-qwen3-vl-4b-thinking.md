# posterior-learning/grpo-qwen3-vl-4b-thinking

## Resumen

grpo-qwen3-vl-4b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-4B-Thinking desarrollado por el grupo posterior-learning (vinculado al DECLARE Lab de la Universidad Tecnologica de Singapur, segun la pagina del proyecto). El modelo resultante es un merge completo en bf16 del adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base, por lo que conserva la arquitectura y el tokenizador originales y solo modifica los pesos de 252 modulos LoRA.

El trabajo se enmarca en el paper "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), que estudia como el aprendizaje por refuerzo con recompensas verificables puede corregir el comportamiento de agentes que responden en contra de sus propias creencias internas. El modelo esta pensado como artefacto de investigacion reproducible: el entrenamiento se ejecuto con verl, un solo turno de accion por paso, learning rate 1e-5 y 50 pasos globales.

Con 4.437.815.808 parametros (aproximadamente 4,4 mil millones), es un modelo compacto de vision-lenguaje con capacidad de razonamiento explicito (modo thinking del modelo base). Su relevancia actual es doble: por un lado demuestra un pipeline completo de RL verificable sobre un VLM pequeno; por otro, al publicarse como modelo mergeado en safetensors, es directamente desplegable con transformers sin necesidad de aplicar el adaptador por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), con modo thinking; el adaptador LoRA se fusiona en los pesos |
| Parametros totales | 4.437.815.808 (4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-4B-Thinking) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; los pesos se publican en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 8,9 GB, pesos en bf16) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-VL de 4B parametros con capacidad de procesamiento de imagen y texto (pipeline image-text-to-text) y modo de razonamiento thinking del modelo base. Sobre el se entreno un adaptador LoRA con r=16 y lora_alpha=32 (escala 2,0) mediante GRPO en verl, usando la configuracion grpo_qwen3vl_4b_thinking_turn: un turno de accion de una linea por paso, learning rate 1e-5, 50 pasos globales y evidencia de orden pack-v51-ab41835. El adaptador se fusiono con la regla W <- W + (lora_alpha / r) * B @ A en fp32 y se almaceno en bf16.

El merge afecta a 252 modulos; el resto de tensores (461) son byte-identicos al modelo base, y los ficheros no-peso (config, tokenizer, chat template, processor configs, generation config) se copian sin cambios del base. El informe MERGE-REPORT.json verifica que 3 modulos aleatorios quedan dentro del redondeo bf16 de la operacion y que el total de bytes de tensores coincide con el base (8.875.631.616). La innovacion metodologica del paper es el uso de recompensas verificables sobre creencias del agente para ensenarle a actuar conforme a lo que cree, en lugar de contra ello.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes y texto conjuntamente (image-text-to-text).
- Modo thinking: el modelo base Qwen3-VL-4B-Thinking expone razonamiento explicito mediante etiquetas think; el ajuste GRPO se hizo sobre ese modo.
- Razonamiento de agente en un solo turno: el entrenamiento optimiza una accion de una linea por turno, orientada a tareas con recompensa verificable.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos, segun las capacidades del base.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada; depende del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL con recompensas verificables: reproducir o extender el experimento del paper cargando el modelo mergeado y comparandolo con el base para aislar el efecto del GRPO sobre el comportamiento del agente.
- Evaluacion de coherencia creencia-accion: construir bancos de pruebas donde el agente debe actuar segun la evidencia que ha observado, y medir la tasa de respuestas contradictorias con sus propias creencias.
- Agentes visuales de un solo paso: tareas donde el agente recibe una imagen y debe emitir una accion corta (por ejemplo, seleccionar un elemento de una interfaz o responder a una consulta visual), aprovechando el formato de entrenamiento de un turno por accion.
- Analisis de documentos e imagenes con razonamiento: extraer datos de capturas, formularios o graficos y justificar la respuesta con el modo thinking del base.
- Prototipado academico de bajo coste: con 4,4 B de parametros en bf16 (unos 8,9 GB de pesos), cabe en una unica GPU de 24 GB para inferencia, lo que facilita experimentos en laboratorios con recursos limitados.
- Baseline para comparativas de RL sobre VLMs: servir como referencia entrenada frente a Qwen3-VL-4B-Thinking sin ajustar en estudios de alineacion o de fidelidad a la evidencia.
- Generacion de datos sinteticos con verificacion: usar el modelo para producir trazas de razonamiento visual que luego se filtran con un verificador automatico, replicando el esquema de recompensas del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas del paper; solo se documenta el proceso de merge y la verificacion de integridad de pesos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB solo para pesos, mas KV cache y activaciones; en la practica, entre 12 y 16 GB para contextos moderados.
- Cuantizacion: no se documentan pesos GGUF ni AWQ/GPTQ en el repo; para reducir VRAM habria que cuantizar el modelo uno mismo a partir de los safetensors.
- GPU consumer: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y, con cuantizacion a 4-8 bits, en GPUs de 8-12 GB.
- GPU de datacenter: A100, H100 o L40S para mayor throughput y contextos largos.
- Despliegue: transformers (libreria declarada), compatible con endpoints; vLLM, TGI u Ollama requeririan verificar soporte de Qwen3-VL y del procesador multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grpo-qwen3-vl-4b-thinking | 4,4 B | no disponible | GRPO + LoRA sobre Qwen3-VL-4B-Thinking | no disponible | Hugging Face (posterior-learning) |
| Qwen/Qwen3-VL-4B-Thinking | 4,4 B | no disponible | Modelo base de Qwen | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-VL (otros tamanos) | variable | no disponible | Modelo base | no disponible en esta ficha | Hugging Face (Qwen) |

La comparativa cuantitativa de rendimiento con alternativas no esta disponible: el autor no publica metricas comparadas y la unica diferencia documentada frente al base es la fusion de 252 modulos LoRA.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en la informacion proporcionada, por lo que el uso comercial no esta garantizado y debe consultarse con el autor o el modelo base.
- Artefacto de investigacion: el ajuste es de 50 pasos globales sobre un unico run; no hay evidencia publicada de mejora general fuera de la tarea del paper.
- Riesgo de alucinacion: inherente a los modelos generativos; el modo thinking puede producir razonamientos plausibles pero incorrectos, especialmente en tareas visuales ambiguas.
- Diferencias por el merge en bf16: el autor advierte que las salidas pueden diferir ligeramente de la combinacion base + adaptador en tiempo de ejecucion.
- Idiomas y contexto no documentados: al no declararse, no se puede asumir cobertura multilingue ni una ventana concreta sin verificar el modelo base.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el base, arrastra los sesgos de sus datos de entrenamiento.
- Soporte de tool calling y agentes multi-paso no confirmado: el entrenamiento es de un turno por accion, lo que puede limitar el comportamiento en cadenas largas de herramientas.
- Fecha y procedencia: la model card indica noviembre de 2026 y un arXiv con identificador 2611.32884; conviene verificar la vigencia de estos metadatos antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/grpo-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto: https://declare-lab.github.io/RLVB/
