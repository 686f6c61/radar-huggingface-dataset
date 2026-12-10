# SanityForFree/exit-advisor-qwen2.5-0.5b-lora

## Resumen

Exit Advisor es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario SanityForFree como proyecto final de un curso de IA generativa del Technion. No se trata de un modelo generalista, sino de un clasificador binario de decision muy especializado: recibe una conversacion SMS entre un reclutador y un candidato a un puesto de desarrollador Python y responde con una sola palabra, End o Stay, indicando si el siguiente mensaje del reclutador debe cerrar la conversacion.

El adaptador forma parte de un chatbot multiagente de reclutamiento por SMS, donde este componente actua como el agente que decide cuando termina el flujo conversacional. La relevancia de esta publicacion es limitada fuera de ese contexto: se trata de un adaptador pequeno (unos 35 MB) entrenado sobre un modelo de 0,5 mil millones de parametros, con un dataset de 122 filas y una evaluacion sobre 20 ejemplos.

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only de la familia Qwen2.5 de Alibaba, en su variante instruct mas pequena. El adaptador se entrena con SFT y LoRA, se fusiona en el modelo base en tiempo de carga y se ejecuta en CPU. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); adaptador de aproximadamente 35 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y ejecuta en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct mediante PEFT con LoRA de rango r=16, lora_alpha=32 y lora_dropout=0.05, con target_modules="all-linear", lo que cubre las proyecciones q, k, v, o, gate, up y down. El task_type es CAUSAL_LM. El entrenamiento se realizo con SFTTrainer de TRL durante 10 epocas, batch size 4 (31 pasos por epoca, 310 pasos en total), learning rate 2e-4 y semilla 42, sobre una CPU Intel i7 durante aproximadamente 68 minutos con un pico de 4,2 GB de memoria. Las versiones usadas fueron transformers 5.24.0, peft 0.22.0, trl 1.13.0 y torch 2.15.0.

Los datos de entrenamiento consisten en 122 filas en formato chat (system, user, assistant): 24 filas corresponden a los puntos de decision de 8 conversaciones etiquetadas del curso y 98 filas son sinteticas. El reparto de etiquetas es 55 End y 67 Stay. El conjunto de test tiene 20 puntos de decision de otras 7 conversaciones del curso (7 End, 13 Stay), con separacion por conversacion para evitar fuga de datos. El mensaje de sistema es identico en todas las filas y define el rol del agente, las reglas de decision y el formato de respuesta de una sola palabra.

## Capacidades

- Clasificacion binaria de decision conversacional: responde End o Stay ante una conversacion SMS reclutador-candidato.
- Deteccion de aceptacion de entrevista: identifica cuando el candidato acepta o propone una hora concreta de entrevista.
- Deteccion de rechazo o desinteres: reconoce cuando el candidato no esta interesado o pide no ser contactado.
- Deteccion de continuidad: mantiene la conversacion abierta cuando el candidato pregunta, describe experiencia o rechaza las horas ofrecidas.
- Procesamiento de conversaciones multi-turno en formato de lineas `Recruiter: ...` / `Candidate: ...`.
- Generacion de una unica palabra como salida, con decodificacion greedy y max_new_tokens=5.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Automatizacion del cierre de conversaciones en chatbots de reclutamiento: el adaptador decide en cada turno si el reclutador debe enviar un mensaje de cierre, evitando conversaciones que se alargan innecesariamente tras la aceptacion de una entrevista.
- Enrutado dentro de un sistema multiagente: al clasificar el estado de la conversacion, permite que otros agentes (redaccion de respuestas, programacion de entrevistas) activen sus flujos solo cuando corresponde.
- Filtrado de candidatos no interesados: detecta rapidamente cuando el candidato pide no ser contactado o rechaza el proceso, lo que permite cerrar el caso y actualizar el CRM.
- Prototipado rapido en CPU: al ejecutarse en un i7 sin GPU y ocupar unos 35 MB de adaptador, es adecuado para demos, pruebas de concepto y entornos con recursos muy limitados.
- Investigacion educativa sobre SFT y LoRA: sirve como ejemplo reproducible de ajuste fino con TRL sobre un modelo de 0,5B con un dataset minimo, util para cursos y talleres.
- Clasificacion de estados conversacionales en dominios acotados: el mismo esquema (system message con reglas, salida de una palabra) puede replicarse para otros flujos de decision binaria en SMS o chat.
- Baseline para comparar estrategias de prompting frente a fine-tuning: el contraste con el modelo base (65% de acierto respondiendo siempre Stay) ilustra el valor del ajuste supervisado en tareas de decision.

## Benchmarks y rendimiento

| Modelo | Precision | End | Stay |
|---|---|---|---|
| Qwen2.5-0.5B-Instruct base | 65% | 0/7 | 13/13 |
| Con este adaptador LoRA | 100% | 7/7 | 13/13 |

Evaluacion con decodificacion greedy, max_new_tokens=5 y la respuesta parseada como la palabra completa End o Stay. El conjunto de test tiene solo 20 filas, por lo que los resultados indican la direccion del cambio, no una precision exacta. El modelo base responde Stay en todos los casos, lo que explica su 0/7 en End.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en float32 para el modelo base de 0,5B; el adaptador anade unos 35 MB.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente si se desea acelerar.
- Cabe en cualquier GPU consumer e incluso en CPU: el autor lo ejecuta en un Intel i7 con un pico de 4,2 GB de memoria durante el entrenamiento.
- Opciones de despliegue: transformers + peft (merge_and_unload) y pipeline de text-generation; compatible con llama.cpp, Ollama o vLLM tras convertir o fusionar los pesos, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Exit Advisor (este adaptador) | 0,5B + LoRA | no disponible | Clasificador binario End/Stay sobre SMS de reclutamiento | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | no disponible | Modelo instruct generalista | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | Modelo instruct generalista de mayor tamano | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1B | no disponible | Modelo instruct generalista | Llama 3.2 Community License | Hugging Face |

La comparativa es orientativa: Exit Advisor no compite en capacidades generales, sino en una tarea de clasificacion muy concreta donde el modelo base falla por sesgo hacia Stay. Frente a alternativas generalistas, su ventaja es el coste minimo de inferencia y su especializacion; su desventaja es que no sirve para ninguna otra tarea.

## Limitaciones y advertencias

- Entrenado para un unico puesto (el system message nombra un rol de Python Developer) y solo sobre conversaciones SMS en ingles.
- Dataset muy pequeno: 122 filas de entrenamiento, 98 de ellas sinteticas, y un test de solo 20 filas.
- El 100% de precision en test no es extrapolable: el conjunto es demasiado reducido para estimar rendimiento en produccion.
- Solo decide End o Stay; no redacta respuestas, eso corresponde a otros agentes del chatbot.
- Riesgo de alucinacion y de salidas fuera de formato si la conversacion se sale de la distribucion de entrenamiento.
- No soporta otros idiomas distintos del ingles; su uso en castellano no esta validado.
- Depende de una revision concreta del modelo base (7ae557604adf67be50417f59c2c2f167def9a775); cargar otra revision puede degradar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SanityForFree/exit-advisor-qwen2.5-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de PEFT: https://github.com/huggingface/peft
- Repositorio de TRL: https://github.com/huggingface/trl
