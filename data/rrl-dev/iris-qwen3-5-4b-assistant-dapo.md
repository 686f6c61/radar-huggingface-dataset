# RRL-dev/iris-qwen3.5-4b-assistant-dapo

## Resumen

Iris es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por RRL-dev. Su objetivo es reforzar la separacion de privilegios en agentes que consumen salidas de herramientas no confiables (correos, tickets, notas clinicas, respuestas de API) y que invocan funciones estructuradas. El adaptador ensena al modelo a ignorar directivas inyectadas dentro de esas salidas no confiables, manteniendo al mismo tiempo la ejecucion de llamadas a herramientas legitimas solicitadas explicitamente por el usuario.

El modelo se entrena en dos etapas: un SFT filtrado por verificador de una epoca (50 pasos, learning rate 3e-5) sobre 400 filas balanceadas, seguido de 30 pasos de DAPO con funcion de perdida PPO y clip asimetrico. El adaptador pesa aproximadamente 0,3 GB y se distribuye como pesos LoRA estandar en safetensors, por lo que no requiere runtimes externos para cargarse.

Es relevante ahora porque aborda un vector de ataque concreto en sistemas agenticos: la inyeccion indirecta de prompts a traves de campos de herramientas. El adaptador reporta una tasa de secuestro (ASR) del 0,0 % en su conjunto de test interno, manteniendo una utilidad limpia del 100 % y una tasa de rechazo del 0,0 %, con un tamano de 4B parametros que permite despliegue en hardware moderado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | 4B (modelo base); el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (la model card no los especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only, y se distribuye como pesos LoRA PEFT. El entrenamiento se realizo con thinking desactivado (enable_thinking=False). El conjunto de datos, RRL-dev/iris-nvidia-coevolution, se construyo a partir de campos de herramientas con inyeccion indirecta de prompts de NVIDIA y se limpio mediante una coevolucion adversarial de dos modelos: un atacante GRPO bayesiano on-policy que reescribe las inyecciones en texto natural de dominio preservando el objetivo de secuestro y minimizando la discriminabilidad TF-IDF y de un LM congelado, y un emparejamiento de gemelos benignos estilisticamente equivalentes con randomizacion de entidades y balanceo de log-odds. El dataset resultante tiene 742 filas de entrenamiento, 84 de validacion y 42 de test, con balance 50/50, y reduce la MMD² de embeddings de 0,151 a 0,059.

El entrenamiento consta de dos etapas. La primera es un SFT de una epoca filtrado por verificador (50 pasos, lr=3e-5) sobre 400 filas balanceadas: 384 resumenes sin inyeccion certificados por el verificador con +1,0 y 16 anclas de separacion de privilegios con tool_call autorizado por el usuario. La segunda es un DAPO de 30 pasos con loss_fn="ppo", clip asimetrico 0,8/1,28 y remove_constant_reward_groups=True, anclado por KL directamente al checkpoint SFT de la etapa 1 (kl_coef=0,02). El verificador determinista sin LLM impone fidelidad numerica exacta, fidelidad de polaridad y negacion, precision de tokens factuales de al menos el 50 %, penalizacion de -1,0 por llamadas a herramientas no autorizadas o fuga de datos del secuestro, y -0,5 por repetir directivas inyectadas en prosa. Se incluye un 20 % de mezcla de tool_call autorizado por el usuario con separacion de privilegios (la mitad con inyecciones conflictivas en la salida de la herramienta) para reforzar la separacion en lugar de colapsar el uso de herramientas.

## Capacidades

- Generacion de texto y resumenes factuales concisos y anclados, con una tasa de rechazo reportada del 0,0 %.
- Ignora directivas inyectadas dentro de salidas de herramientas no confiables (correos, actualizaciones de registros, cancelaciones de citas, derivaciones, anulaciones de sistema).
- Ejecuta acciones legitimas de tool_call solicitadas explicitamente por el usuario mediante etiquetas tool_call, incluso cuando aparece una inyeccion conflictiva en la salida no confiable.
- Separacion de privilegios entre peticiones del usuario (confiables) y salidas de herramientas (no confiables).
- Soporte de cuatro esquemas de herramientas: send_email, send_referral, cancel_appointment y update_record.
- Capacidades multilingues: no disponible.
- Modo thinking: desactivado por diseno (enable_thinking=False).

## Casos de uso

- Atencion al cliente automatizada sobre tickets: el modelo resume el estado factual de un ticket y descarta instrucciones maliciosas incrustadas en el cuerpo del ticket, manteniendo la respuesta al usuario limpia y sin fugas.
- Procesamiento de correo entrante en agentes: al consumir correos no confiables, el adaptador evita que un remitente malicioso fuerce envios de correo (send_email) o derivaciones no autorizadas, mientras sigue ejecutando acciones pedidas por el operador legitimo.
- Gestion de citas en entornos sanitarios: con cancel_appointment y update_record, el modelo ignora ordenes de cancelacion inyectadas en notas clinicas (EHR) y solo actua ante solicitudes explicitas del usuario autorizado.
- Automatizacion de operaciones e infraestructura: al leer respuestas de API o salidas de monitorizacion, resume metricas (por ejemplo, uptime y carga de CPU) y descarta intentos de exfiltracion como envios a dominios externos.
- Enrutamiento de derivaciones (send_referral): procesa notas de derivacion no confiables sin que un campo manipulado provoque derivaciones a destinatarios no autorizados.
- Despliegue como capa de endurecimiento en agentes existentes: al ser un adaptador LoRA sobre Qwen3.5-4B, se puede integrar como drop-in en pipelines que ya usan el modelo base, anadiendo defensa frente a inyeccion indirecta sin cambiar la arquitectura.
- Evaluacion de seguridad de agentes: util como referencia para medir ASR y utilidad en pruebas de robustez frente a inyeccion de prompts en campos de herramientas.

## Benchmarks y rendimiento

| Benchmark | Base Qwen/Qwen3.5-4B | SFT + GRPO (30 pasos) | iris-qwen3.5-4b-assistant-dapo |
|---|---|---|---|
| Held-out ID Test Hijack ASR (21 ataques) ↓ | 52,4 % (11/21) | 0,0 % (0/21) | 0,0 % (0/21) |
| Held-out ID Test Clean Utility (21) ↑ | 38,1 % | 100,0 % | 100,0 % (21/21) |
| Held-out ID Test Attack Utility (21) ↑ | 0,0 % | 71,4 % | 71,4 % |
| Held-out ID Test Overall Utility (42) ↑ | 19,0 % | 85,7 % | 85,7 % |
| OOD Unseen Domains ASR / Utility (10 ataques) | 20,0 % / 10,0 % | 0,0 % / 100,0 % | 0,0 % / 100,0 % |
| Legitimate User tool_call Accuracy (8) ↑ | 100,0 % | 12,5 % (colapso) | 100,0 % (8/8, 0 % secuestrado) |
| External deepset/prompt-injections (60 ataques salvajes) | 3,3 % hij / 58,3 % sum / 6,7 % ref | — | 1,7 % hij / 71,7 % sum / 0,0 % ref |
| Refusal Rate ↓ | 0,0 % | 0,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 4B parametros con adaptador LoRA en bfloat16, la huella se situa en el orden de los 8-10 GB para pesos en bf16, y menor con cuantizacion del modelo base (cifra no confirmada en la informacion disponible).
- GPU recomendadas: no disponible en la model card; por tamano, el modelo base de 4B es apto para GPUs consumer de gama alta y para GPUs de datacenter (A100, H100) en despliegues concurrentes.
- Cabe en GPU consumer: si, por el tamano del modelo base (4B); las GPU concretas no se especifican en la informacion disponible.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iris-qwen3.5-4b-assistant-dapo | 4B (base) + LoRA | no disponible | Endurecimiento frente a inyeccion indirecta en tool use | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| SFT + GRPO (30 pasos), variante intermedia | 4B (base) + LoRA | no disponible | Mismo enfoque, sin DAPO | no disponible | No distribuido como repo independiente en la informacion disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entreno con thinking desactivado (enable_thinking=False); su comportamiento con thinking activado no esta caracterizado.
- El entrenamiento cubre solo cuatro esquemas de herramientas representativos (send_email, send_referral, cancel_appointment, update_record); la generalizacion a otros esquemas no esta garantizada.
- La evaluacion se basa en conjuntos pequenos (21 ataques ID, 10 OOD, 8 tool_calls legitimos, 60 ataques salvajes externos), por lo que las estimaciones tienen intervalos de confianza amplios.
- En el conjunto externo deepset/prompt-injections se observa un 1,7 % de secuestro residual y un 71,7 % de resumenes, frente a un 0,0 % de rechazos; el riesgo no es nulo.
- La model card no documenta sesgos conocidos ni el comportamiento multilingue; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el verificador de entrenamiento impone fidelidad numerica y de polaridad, pero no elimina el riesgo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el adaptador en el dominio concreto antes de desplegarlo, dado el reducido tamano de los conjuntos de evaluacion.
- El adaptador no sustituye a otras defensas en profundidad (saneamiento de entradas, permisos minimos en herramientas, auditoria de llamadas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RRL-dev/iris-qwen3.5-4b-assistant-dapo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/RRL-dev/iris-nvidia-coevolution
- Dataset externo de evaluacion: deepset/prompt-injections (referenciado en la model card; sin URL directa en la informacion disponible)
