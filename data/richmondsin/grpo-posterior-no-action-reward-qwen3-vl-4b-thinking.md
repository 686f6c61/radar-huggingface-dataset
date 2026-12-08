# richmondsin/grpo-posterior-no-action-reward-qwen3-vl-4b-thinking

## Resumen

grpo-posterior-no-action-reward-qwen3-vl-4b-thinking es un modelo multimodal de tipo image-text-to-text obtenido al fusionar (merge) un adaptador LoRA sobre el modelo base Qwen/Qwen3-VL-4B-Thinking, desarrollado por Qwen (Alibaba). El autor de la ficha y del ajuste es richmondsin, en el marco de un trabajo de investigacion sobre aprendizaje por refuerzo con creencias verificables (RLVB) publicado en arXiv:2611.32884 por Richmond Sin Jing Xuan, Peilin Feng, Wenbin Wang y Soujanya Poria.

El modelo es un ablation especifico de ese estudio: se entrena con GRPO una linea de creencia (belief line) que incluye una puntuacion de creencia, pero se anula la recompensa por accion (act_score 0, accept_rule 0, accept_only 0, em_more 0). El objetivo del trabajo es estudiar si los agentes "perezosos" responden en contra de sus propias creencias y como el refuerzo sobre creencias verificables les ensena a actuar segun lo que creen.

Se trata de un modelo de 4.437.815.808 parametros (aproximadamente 4,4 mil millones), con pesos en safetensors y bf16, disenado para razonamiento multimodal con modo thinking. Su relevancia es fundamentalmente de investigacion: permite reproducir y analizar el comportamiento de un agente entrenado con GRPO cuando se elimina la senal de recompensa por accion, manteniendo la senal sobre la creencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje, con modo thinking |
| Parametros totales | 4.437.815.808 (aproximadamente 4,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-VL-4B-Thinking) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors bf16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |
| Tamano del repo | 8,9 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Thinking |
| Tipo de ajuste | LoRA fusionado (r 16, alpha 32, escala 2.0, 252 modulos) |
| Metodo de entrenamiento | GRPO con creencias verificables (RLVB), ablation sin recompensa por accion |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Thinking: un transformer multimodal que procesa imagenes y texto conjuntamente y que incorpora un modo de razonamiento explicito (thinking) antes de emitir la respuesta. Sobre esa base se aplica un adaptador LoRA de rango 16 y alpha 32, entrenado con GRPO (Group Relative Policy Optimization) dentro del marco RLVB del paper citado.

El detalle del entrenamiento es el de un ablation controlado: se mantiene la linea de creencia con su puntuacion (line_score decision, line_wide, line_target 0.1) y se anulan todas las senales de recompensa por accion (act_score 0, accept_rule 0, accept_only 0, em_more 0), con phase 25, phase_set 200, set_keep 0 y update 50. La fusion se realiza con la regla W <- W + (lora_alpha / r) * B @ A, es decir, escala 2.0, calculada en fp32 y almacenada en bf16. Se fusionaron 252 modulos; el resto de tensores son identicos byte a byte al modelo base (8875631616 bytes totales), y los ficheros de configuracion, tokenizer, chat template, processor y generation config son los del base sin cambios. El autor advierte que, al estar fusionado en bf16, las salidas pueden diferir ligeramente respecto a base + adaptador en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa pares imagen-texto y produce respuestas razonadas.
- Modo thinking: hereda el razonamiento explicito del base Qwen3-VL-4B-Thinking, con etiquetas think en la salida.
- Comprension de imagenes: descripcion, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento de tipo agente: el ajuste RLVB esta orientado a que el modelo actue de forma coherente con sus propias creencias en tareas de agente.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del base).
- Tool calling / function calling: no confirmado en la informacion proporcionada; probable herencia del base, sin verificar.
- Capacidades especiales: ablation de investigacion sobre recompensa por creencia frente a recompensa por accion.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: reproducir el ablation sin recompensa por accion y comparar el comportamiento del agente frente a variantes con recompensa por accion, usando el modelo como checkpoint de referencia.
- Analisis de coherencia creencia-accion: estudiar en que casos el modelo responde en contra de la creencia que el mismo ha expresado, que es el fenomeno central del paper.
- Evaluacion de agentes multimodales: emplear el modelo en entornos con observaciones visuales para medir si la politica aprendida actua conforme a la creencia inferida.
- Experimentos de vision-lenguaje en laboratorio: tareas de VQA y razonamiento visual donde se quiera un modelo de 4,4 B con modo thinking y bajo coste de inferencia.
- Base para nuevos ajustes LoRA: al ser un merge limpio sobre Qwen3-VL-4B-Thinking, sirve como punto de partida para experimentos posteriores de fine-tuning.
- Docencia y divulgacion: ejemplo didactico de como se fusiona un adaptador LoRA y de como se disena un ablation de recompensas en GRPO.
- Generacion de datos sinteticos multimodales: producir trazas de razonamiento sobre imagenes para posteriores etapas de entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para este checkpoint; el paper asociado (arXiv:2611.32884) esta referenciado pero sus resultados no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9 GB solo para pesos (4,4 B parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, 12-16 GB para inferencia comoda.
- Cuantizacion a 8 bits: aproximadamente 5-6 GB de pesos; a 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion o lotes grandes; L40S y A10G como opciones intermedias.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en RTX 3090/4080 (16 GB) con cuantizacion; en GPUs de 8 GB solo con cuantizacion agresiva a 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido; llama.cpp/Ollama si se generan pesos GGUF a partir del safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| grpo-posterior-no-action-reward-qwen3-vl-4b-thinking | 4,4 B | no disponible | imagen-texto | no disponible | Ablation RLVB sin recompensa por accion |
| Qwen/Qwen3-VL-4B-Thinking (base) | 4,4 B | no disponible | imagen-texto | no disponible en esta ficha | Modelo base sin ajuste; referencia directa |
| Qwen2.5-VL-3B / 7B | 3 B / 7 B | no disponible | imagen-texto | Apache 2.0 (segun version publica) | Alternativas de la misma familia para VLM de tamano pequeno |
| LLaVA-OneVision-7B | 7 B | no disponible | imagen-texto | Apache 2.0 (segun version publica) | VLM abierto de referencia en tareas visuales |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de investigacion derivado de un ablation: no esta pensado como modelo de produccion y su comportamiento puede ser menos estable que el del base.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que verificar la licencia del base Qwen3-VL-4B-Thinking antes de cualquier despliegue.
- Idiomas soportados no documentados en esta ficha; dependen del base y no se han verificado.
- Riesgo de alucinacion inherente a los modelos de 4,4 B con modo thinking, especialmente en tareas visuales complejas.
- La fusion en bf16 puede introducir diferencias numericas respecto a base + adaptador en tiempo de ejecucion, segun advierte el propio autor.
- El entrenamiento esta orientado a coherencia creencia-accion; no se ha validado su utilidad fuera de ese marco experimental.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del corpus de entrenamiento del base.
- Longitud de contexto no confirmada en esta ficha; conviene consultar la model card del base para planificar cargas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-no-action-reward-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Pagina del proyecto RLVB: https://declare-lab.github.io/RLVB/
