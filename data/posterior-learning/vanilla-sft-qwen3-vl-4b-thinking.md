# posterior-learning/vanilla-sft-qwen3-vl-4b-thinking

## Resumen

vanilla-sft-qwen3-vl-4b-thinking es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3-VL-4B-Thinking, publicado por el grupo posterior-learning (vinculado al proyecto RLVB de declare-lab). No se trata de un modelo entrenado desde cero, sino de la fusión de un adaptador LoRA sobre el modelo base de Alibaba, lo que da como resultado un checkpoint completo con los pesos ya integrados y listo para cargar con transformers.

El modelo se enmarca en la investigacion descrita en el paper arXiv:2611.32884, centrado en agentes que razonan y actúan en entornos multi-turno. Este checkpoint concreto corresponde a la variante "vanilla SFT" del suite de experimentos, es decir, el ajuste supervisado de referencia frente al que se comparan las variantes entrenadas con refuerzo. Por tanto, su interes principal es como linea base reproducible para investigadores que trabajen en agentes con creencias verificables.

Arquitectura Qwen3-VL de aproximadamente 4.440 millones de parametros, con capacidades de imagen-texto-a-texto y modo de razonamiento (thinking). El repositorio ocupa 8,9 GB en safetensors y bf16, y el ajuste afecta unicamente a 252 modulos LoRA, manteniendo el resto de tensores byte a byte identicos al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, vision-lenguaje) con modo thinking |
| Parametros totales | 4.437.815.808 (~4,44 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-4B-Thinking) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors bf16 admite cuantizacion posterior con herramientas estandar (GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Tipo de ajuste | SFT con LoRA fusionado (r 16, alpha 32, escala 2.0) |
| Modulos fusionados | 252 |
| Tamano del repo | 8,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL en su variante de 4B con modo thinking: un transformer multimodal que procesa entradas de imagen y texto y genera texto, con un modo de razonamiento explicito mediante etiquetas think. Sobre esta base se aplico un adaptador LoRA de rango 16 y alpha 32, entrenado con SFT supervisado en el suite vanilla_sft_turn_qwen3vl_4b_thinking_suite. El entrenamiento consistio en 50 pasos sobre 32 partidas (games), con learning rate 1e-5, usando como objetivo solo la linea de accion en un turno de una linea y manteniendo los pensamientos del modelo base a temperatura 1.0.

La fusion se realizo con la regla estandar W <- W + (lora_alpha / r) * B @ A (escala 2.0), calculada en fp32 y almacenada en bf16. Solo se modificaron 252 modulos; los 461 tensores restantes son byte a byte identicos al modelo base, y el total de bytes de tensores coincide con el del base (8.875.631.616). Los ficheros no de pesos (config, tokenizer, chat template, processor y generation config) son los del modelo base sin cambios. El autor advierte que, al fusionar en bf16, las salidas pueden diferir ligeramente respecto a ejecutar base + adaptador en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text): acepta imagenes y texto y produce respuestas en lenguaje natural.
- Modo thinking: razonamiento explicito previo a la respuesta mediante etiquetas think, heredado del modelo base.
- Razonamiento multi-turno orientado a agentes: el ajuste se diseno especificamente para decidir acciones en entornos de juego por turnos.
- Seguimiento de instrucciones de formato estricto: entrenado para emitir una linea de accion por turno.
- Comprension de imagenes: capacidades visuales del Qwen3-VL base.
- Tool calling / function calling: no confirmado en la informacion proporcionada (el base Qwen3-VL lo soporta, pero este checkpoint no lo documenta).
- Capacidades multilingues: no documentadas para este checkpoint.

## Casos de uso

- Linea base de investigacion en agentes: sirve como referencia SFT contra la que medir variantes entrenadas con RL en el marco del paper RLVB, permitiendo aislar el efecto del refuerzo frente al ajuste supervisado.
- Evaluacion de agentes en entornos por turnos: el modelo esta entrenado para emitir acciones de una linea por turno, lo que lo hace adecuado para bancos de pruebas de juego y simulaciones multi-paso.
- Experimentos de razonamiento con imagenes: al conservar las capacidades visuales del Qwen3-VL base, puede usarse en tareas de VQA y descripcion de escenas dentro de pipelines de investigacion.
- Reproduccion de resultados: al publicarse el adaptador con hash sha256 y el informe de fusion, permite reproducir exactamente el checkpoint descrito en el paper.
- Prototipado de asistentes con razonamiento explicito: util para estudiar como afecta el modo thinking a la calidad de las decisiones en tareas de agente.
- Analisis de creencias y coherencia accion-razonamiento: el contexto del paper (agentes que actuan contra sus propias creencias) lo convierte en una herramienta para estudiar desalineamientos entre lo que el modelo piensa y lo que hace.
- Fine-tuning posterior: al ser un checkpoint completo en bf16, puede servir de punto de partida para nuevos ajustes LoRA o SFT en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda un minimo de 16-24 GB para inferencia comoda.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 5-6 GB de pesos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): aproximadamente 3 GB de pesos, aunque la cuantizacion no esta publicada en el repo y requeriria convertirla.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16.
- GPU de consumo: cabe en tarjetas de 16 GB o superiores en bf16 con contexto moderado; en 4 bits podria ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servido; llama.cpp/Ollama solo tras conversion a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| posterior-learning/vanilla-sft-qwen3-vl-4b-thinking | ~4,44 B | no disponible | imagen-texto | no disponible | SFT LoRA fusionado, orientado a agentes |
| Qwen/Qwen3-VL-4B-Thinking | ~4,4 B | no disponible | imagen-texto | no disponible en esta ficha | Modelo base sin ajuste |
| Otros checkpoints del suite RLVB (posterior-learning) | ~4,4 B | no disponible | imagen-texto | no disponible | Variantes con RL frente a esta linea base SFT |

La comparacion con alternativas de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: disenado como linea base experimental, no como producto listo para produccion.
- Entrenamiento muy corto: 50 pasos sobre 32 partidas; el ajuste es limitado y puede no generalizar fuera del entorno del suite.
- Fusion en bf16: las salidas pueden diferir ligeramente de ejecutar base + adaptador en tiempo de ejecucion, lo que afecta a la reproducibilidad exacta.
- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base Qwen3-VL-4B-Thinking antes de cualquier despliegue.
- Idiomas no documentados: no hay garantia de rendimiento multilingue mas alla del comportamiento del base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje, agravado en tareas de agente donde una accion incorrecta tiene consecuencias.
- Contexto no documentado: se desconoce la ventana efectiva de este checkpoint, aunque hereda la del base.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este checkpoint.
- Tool calling no confirmado: no debe asumirse soporte de function calling sin verificacion empirica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper: https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
