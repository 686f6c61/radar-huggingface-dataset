# whab13/userlm-gemma4-12b

## Resumen

UserLM-Gemma4-12B es un modelo de lenguaje de 11.907.350.320 parametros (aproximadamente 12B) desarrollado por el usuario whab13 como un fine-tune completo del modelo base google/gemma-4-12B. Su proposito no es actuar como asistente, sino como simulado de usuario: interpreta un brief privado que describe a una persona (objetivos, identidad, recursos disponibles, temperamento y estilo de escritura) y genera el lado humano de una conversacion multi-turno con un asistente de IA, incluyendo el mensaje inicial, las respuestas a cada replica del asistente y la decision de abandonar la conversacion.

El modelo resuelve un problema concreto en el ciclo de desarrollo de asistentes: la falta de usuarios sinteticos realistas para pruebas, evaluacion y generacion de datos de entrenamiento conversacional. A diferencia de un simple generador de prompts, UserLM reacciona al contenido efectivo de cada respuesta del asistente, insiste cuando recibe respuestas vagas o parciales y escribe con el registro que define el brief. Esto lo hace util tanto para testing automatizado de asistentes como para la sintesis de datos multi-turno.

La relevancia actual del modelo radica en su enfoque de entrenamiento: un fine-tune supervisado sobre conversaciones humano-asistente reales, seguido de 365 pasos de aprendizaje por refuerzo contra modelos asistente abiertos de entre 1.7B y 12B parametros. La licencia es Apache 2.0, aunque el autor advierte que uno de los datasets supervisados empleados tiene caracter no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), clase `Gemma4UnifiedForCausalLM` en transformers; cargable en vLLM como `Gemma4ForCausalLM` |
| Parametros totales | 11.907.350.320 (aproximadamente 12B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento (el trainer leia los primeros 32.000 tokens); `--max-model-len 32768` en vLLM |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con la salvedad de un dataset supervisado no comercial) |
| Formato de pesos | safetensors (bf16, 23.8 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) del modelo preentrenado Gemma 4 12B base, con arquitectura transformer densa. El entrenamiento se desarrollo en dos fases: primero un ajuste supervisado sobre el lado del usuario en conversaciones reales humano-asistente, y despues 365 pasos de aprendizaje por refuerzo contra modelos asistente abiertos de entre 1.7B y 12B parametros. La recompensa del RL premiaba tres comportamientos: perseguir los objetivos definidos en el brief, reaccionar al contenido real de cada respuesta (rebatir una respuesta incorrecta o incompleta en lugar de agradecerla) y escribir con el estilo propio de un usuario real.

El entrenamiento cubre conversaciones de hasta 30 mensajes del usuario, con una ventana de lectura de 32.000 tokens. El checkpoint principal (`main`) contiene los mismos pesos que la revision `rl21-step70`. El modelo se probo con vLLM 0.33.0 y con transformers 5.20.2 sobre PyTorch 2.14. Un detalle tecnico relevante: el `config.json` del checkpoint declara la clase `Gemma4UnifiedForCausalLM`, que vLLM 0.33 no registra, por lo que el autor proporciona un override (`--hf-overrides '{"architectures": ["Gemma4ForCausalLM"]}'`) para cargar los mismos pesos mediante la implementacion `Gemma4ForCausalLM`.

## Capacidades

- Simulacion de usuario multi-turno: genera el mensaje inicial, una respuesta a cada replica del asistente y la decision de abandonar la conversacion.
- Interpretacion de briefs de personaje: objetivos, identidad, recursos disponibles, temperamento y estilo de escritura.
- Reaccion al contenido efectivo: detecta respuestas vagas, parciales o incorrectas y presiona para obtener concrecion.
- Decision de salida: puede terminar la conversacion de forma silenciosa o con un ultimo mensaje que no recibe respuesta.
- Generacion de datos conversacionales: produce conversaciones multi-turno realistas para entrenamiento de asistentes.
- Conversaciones de hasta 30 mensajes del usuario por episodio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; el modelo opera dentro de un bucle conversacional gestionado por el harness.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Testing automatizado de asistentes conversacionales: el modelo actua como usuario sintetico que sigue un brief y evalua implicitamente la calidad de las respuestas del asistente, permitiendo ejecutar suites de pruebas multi-turno reproducibles contra cualquier modelo o sistema envuelto en la funcion `assistant`.
- Generacion de datos de entrenamiento multi-turno: se pueden producir conversaciones realistas a escala para ajustar o evaluar asistentes, aprovechando que el modelo reacciona al contenido de cada respuesta en lugar de limitarse a seguir un guion.
- Evaluacion de robustez ante usuarios dificiles: el brief permite definir temperamentos persistentes o exigentes, lo que sirve para medir como responde un asistente cuando el usuario rebate respuestas vagas o incompletas.
- Pruebas de abandono y retencion: el modelo decide cuando dejar la conversacion, lo que permite medir tasas de exito de un asistente en funcion de si el usuario simulado alcanza sus objetivos antes de marcharse.
- Simulacion de perfiles concretos para estudios de producto: un brief puede describir a un profesional con documentos a mano y un tono formal, lo que permite generar conversaciones representativas de segmentos de usuario especificos.
- Generacion de dialogos para investigacion en interaccion humano-IA: el harness devuelve las conversaciones como mensajes estilo OpenAI, lo que facilita su volcado a datasets y su analisis posterior.
- Pruebas de carga y concurrencia de asistentes: con el modelo servido en vLLM y el asistente en otra GPU, se pueden lanzar muchas conversaciones concurrentes desde un pool de hilos; el autor reporta 12 conversaciones concurrentes completadas en 59 segundos con el modelo en una H200 y el asistente en otra GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son de latencia: con el backend de transformers, una conversacion de seis mensajes del usuario tardo 52 segundos en una H200 (incluyendo las respuestas del asistente); con vLLM, 12 conversaciones concurrentes finalizaron en 59 segundos repartiendo el modelo y el asistente entre dos GPUs.

## Requisitos de hardware

- VRAM para inferencia: los pesos en bf16 ocupan 23.8 GB de memoria de GPU; el resto de `--gpu-memory-utilization` en vLLM se destina a la cache KV.
- GPU recomendadas: H200 para el modelo simulado (el autor la usa en sus pruebas); se requiere una GPU con al menos 24 GB de VRAM para los pesos en bf16, mas el espacio adicional para la cache KV del contexto de 32.768 tokens.
- Cabe en GPU de consumo: no disponible de forma confirmada; los 23.8 GB de pesos en bf16 dejan poco margen en tarjetas de 24 GB una vez reservada la cache KV, por lo que no se garantiza su viabilidad en ese rango.
- Opciones de despliegue: vLLM 0.33.0 (recomendado, con el override de arquitectura) y transformers 5.20.2 con PyTorch 2.14 (backend local sin batching). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: con transformers, 52 segundos por conversacion de seis mensajes del usuario en una H200; con vLLM, 12 conversaciones concurrentes en 59 segundos con modelo y asistente en GPUs separadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de simulacion de usuario en la documentacion proporcionada. Como referencia del modelo base, se incluye la siguiente tabla:

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| UserLM-Gemma4-12B | aproximadamente 12B | 32.768 tokens | Simulacion de usuario | Apache 2.0 |
| google/gemma-4-12B (base) | aproximadamente 12B | no disponible | Modelo base de proposito general | no disponible |
| Gemma-4-12B-it (usado como asistente en el ejemplo) | aproximadamente 12B | no disponible | Asistente conversacional | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- No es un asistente: su funcion es generar el lado del usuario, por lo que no debe desplegarse como chatbot de atencion al cliente ni como generador de respuestas.
- Riesgo de alucinacion: al simular a una persona, puede inventar detalles coherentes con el brief que no estan en el, especialmente en conversaciones largas.
- La ventana de entrenamiento cubre hasta 30 mensajes del usuario y 32.000 tokens; las conversaciones mas largas quedan fuera del regimen entrenado.
- La licencia es Apache 2.0, pero el autor advierte que uno de los datasets supervisados utilizados es no comercial; conviene revisar esa restriccion antes de un uso comercial del modelo.
- El checkpoint declara una clase de transformers (`Gemma4UnifiedForCausalLM`) que vLLM 0.33 no registra; sin el override de arquitectura, el despliegue en vLLM falla.
- El backend de transformers no aplica batching y es lento (52 segundos por conversacion de seis mensajes en una H200); para mas de unas pocas conversaciones es necesario vLLM.
- No se han publicado benchmarks estandar, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El autor no documenta sesgos especificos del modelo; al derivar de Gemma 4 y entrenarse sobre conversaciones humanas, puede heredar sesgos presentes en esos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whab13/userlm-gemma4-12b
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Paper referenciado (arxiv:2510.06552): https://arxiv.org/abs/2510.06552
- Paper referenciado (arxiv:2402.03300): https://arxiv.org/abs/2402.03300
- Harness de conversaciones: disponible en el repositorio del modelo (`harness.py`), descargable con `hf download whab13/userlm-gemma4-12b harness.py --local-dir .`
