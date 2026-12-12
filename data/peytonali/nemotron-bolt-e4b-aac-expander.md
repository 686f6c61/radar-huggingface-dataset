# peytonali/nemotron-bolt-e4b-aac-expander

## Resumen

Nemotron Bolt E4B AAC expander es un ajuste fino de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 desarrollado por el usuario peytonali para una tarea muy concreta: la expansion de abreviaturas en comunicacion aumentativa y alternativa (AAC). Las personas que escriben en un dispositivo AAC mediante conmutadores, seguimiento ocular o un solo dedo deletrean cada letra, a menudo a pocas palabras por minuto. Este modelo convierte las iniciales de una frase en cinco frases completas ordenadas por probabilidad, usando el contexto de la conversacion previa: `h w y d` se convierte en "How was your day?".

El modelo se ha entrenado para la White Circle Halo Competition (pista ft-nemotron) con el framework Halo, en dos etapas de post-entrenamiento sobre el modelo base: 18 rondas de GRPO offline con recompensa programatica y un SFT posterior sobre respuestas con la frase correcta en primera posicion. El resultado es un modelo de aproximadamente 7.940 millones de parametros (BF16, safetensors) especializado en ingles, con licencia OpenMDW-1.1 y un GGUF de 4 bits publicado aparte para llama.cpp.

Su relevancia es practica: reduce el esfuerzo de tecleo de usuarios de AAC y demuestra que un modelo de ~8B post-entrenado con RL y SFT supera en esta tarea a modelos frontera como Kimi K3.1 Pro con thinking (68,0% frente a 58,4% en la metrica de frase encontrada). No obstante, el propio autor advierte que ningun usuario real de AAC ha probado el modelo y que parte del rendimiento en frases largas se debe a fraseologia aprendida de SODA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, tag `gemma4`); detalles internos no disponibles |
| Parametros totales | 7.941.100.832 (~7,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF de 4 bits publicado en repo aparte |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 (hereda la del modelo base) |
| Formato de pesos | safetensors; GGUF (4 bits) en repo separado |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16, un transformer decoder-only de la familia Gemma 4 segun el tag del repositorio, con unos 7,94B de parametros en BF16. Sobre esa base se aplican dos etapas de post-entrenamiento, ambas con LoRA de rango 32 sobre una unica H100 y posteriormente fusionadas:

1. **GRPO offline** (18 rondas): el modelo genera 8 respuestas por turno de dialogo de SODA y una recompensa programatica las puntua segun si la frase correcta aparece y en que posicion, el solapamiento de palabras, la coherencia con las iniciales tecleadas y el cumplimiento del formato de cinco lineas.
2. **SFT** sobre respuestas con la frase correcta primero y cuatro alternativas plausibles generadas por DeepSeek V4.1 Flash, sobre turnos de SODA, turnos del split de entrenamiento de AACConversations y 1.000 conversaciones AAC nuevas escritas por el profesor. Total: 18.169 filas, 2 epocas.

El prompt de inferencia desactiva el modo thinking y usa un system prompt fijo que describe la tarea; la evaluacion combina una respuesta greedy con 16 muestreadas a temperatura 1,0, priorizando las que encajan con lo tecleado y ordenandolas por votos agregados 1/rank. Una sola respuesta greedy tambien funciona, con menor puntuacion.

## Capacidades

- Expansion de abreviaturas AAC: convierte iniciales (y opcionalmente una palabra completa) en cinco frases completas ordenadas por probabilidad, respetando el numero de palabras y el orden.
- Generacion de texto conversacional en ingles.
- Razonamiento matematico basico: mantiene e incluso mejora ligeramente GSM8K respecto al base (94,3% frente a 92,0%).
- Formato de salida estricto: cinco lineas numeradas de 1 a 5, sin texto adicional.
- Uso de contexto conversacional multi-turno para desambiguar las iniciales.
- Modo thinking desactivable mediante `enable_thinking: False` en el servidor OpenAI de vLLM.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- **Tecleo asistido en dispositivos AAC**: el usuario introduce solo las iniciales de cada palabra y el modelo propone cinco frases completas; en el conjunto de evaluacion se logra un ahorro de tecleo del 38,4% frente a un -24,8% del modelo base.
- **Integracion en software de comunicacion aumentativa**: el prompt y el formato estan definidos de forma reproducible (`aac/task.py`), lo que facilita incrustar el modelo en aplicaciones de AAC existentes mediante una API compatible con OpenAI.
- **Desambiguacion con contexto de conversacion**: en conversaciones multi-turno el modelo usa los turnos previos para ordenar las propuestas, lo que resulta adecuado para dialogos cotidianos donde las iniciales son ambiguas.
- **Recuperacion cuando falla la primera propuesta**: si ninguna de las cinco frases es correcta, el usuario teclea tambien la palabra mas larga y el modelo vuelve a proponer; en evaluacion esto eleva la tasa de acierto.
- **Despliegue en portatil con GPU integrada**: con el GGUF de 4 bits y llama.cpp, el autor reporta unos 5 s por paso con una sola respuesta y unos 24 s con las 17 respuestas del ajuste completo en una Core Ultra 7 155H, lo que permite uso offline en hardware modesto.
- **Investigacion en post-entrenamiento con RL**: el pipeline GRPO offline mas SFT con recompensa programatica sirve como referencia reproducible para tareas de generacion restringida por formato.
- **Evaluacion comparativa de modelos frontera**: el conjunto de evaluacion publicado permite comparar modelos en una tarea de accesibilidad con metrica objetiva (frase encontrada, top-1, ahorro de tecleo).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre turnos de test de SODA y AACConversations (3 semillas x 1.000 de 3.067 items, vLLM, misma decodificacion para ambos modelos). "Found" indica que la frase correcta esta entre las cinco propuestas.

| Metrica | Base | Este modelo |
|---|---|---|
| Found, todos | 12,4% | 69,3% |
| Found, turnos de usuario AAC | 24,7% | 74,7% |
| Found, SODA 3-12 palabras | 14,2% | 78,8% |
| Found, SODA 13-25 palabras | 0,2% | 53,4% |
| Top-1 desde iniciales | 3,2% | 37,2% |
| Ahorro de tecleo | -24,8% | +38,4% |
| Found, greedy (una respuesta) | 7,8% | 54,2% |
| GSM8K, 300 problemas | 92,0% | 94,3% |

Comparativa con modelos frontera via Nebius Token Factory (una respuesta cada uno, emparejados en los mismos items, IC bootstrap al 95%):

| Modelo | Found | Top-1 |
|---|---|---|
| Este modelo | 68,0% | 37,8% |
| Kimi K3.1 Pro (con thinking) | 58,4% | 25,1% |
| GLM-5.4 | 36,4% | no disponible |
| DeepSeek V4.1 Flash | 32,6% | no disponible |

Rendimiento segun numero de respuestas muestreadas combinadas: 0 respuestas 54,0%, 2 respuestas 58,6%, 4 respuestas 62,2%, 8 respuestas 65,8%, 16 respuestas 69,3%. En items sin ninguna secuencia de 8 palabras compartida con el entrenamiento, el modelo encuentra el 68,7%.

## Requisitos de hardware

- **VRAM estimada en BF16**: unos 16 GB solo para pesos, mas overhead de contexto y KV cache; se recomienda al menos 24 GB para inferencia comoda.
- **VRAM estimada en 4 bits (GGUF)**: en torno a 4-5 GB de pesos, apto para GPU integradas y tarjetas de 8 GB.
- **GPU recomendadas**: H100 (usada en entrenamiento), A100 40/80 GB, RTX 4090 (24 GB) para BF16; RTX 3060/4060 (8-12 GB) o GPU integrada para el GGUF de 4 bits.
- **Consumer GPU**: si cabe en BF16 en RTX 4090 y en 4 bits en practicamente cualquier GPU moderna, incluida una Core Ultra 7 155H integrada.
- **Opciones de despliegue**: vLLM con servidor compatible OpenAI (usado en la evaluacion, con `enable_thinking: False`), llama.cpp con el GGUF de 4 bits; TGI y Ollama no se mencionan.
- **Latencia y throughput**: en Core Ultra 7 155H en 4 bits, unos 5 s por paso con una respuesta, 11,5 s con cinco y unos 24 s con las 17 del ajuste completo. No se publican cifras de throughput en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Found (AAC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron Bolt E4B AAC expander | ~7,94B | no disponible | 69,3% | OpenMDW-1.1 | Hugging Face (safetensors y GGUF 4 bits) |
| NVIDIA Nemotron-3.5-Bolt-E4B (base) | ~7,94B | no disponible | 12,4% | OpenMDW-1.1 | Hugging Face |
| Kimi K3.1 Pro (con thinking) | no disponible | no disponible | 58,4% | propietaria | Nebius Token Factory |
| DeepSeek V4.1 Flash | no disponible | no disponible | 32,6% | propietaria | Nebius Token Factory |

No se dispone de datos de contexto ni de parametros de los modelos frontera en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles; no hay soporte multilingue documentado.
- Los turnos AAC de entrenamiento y evaluacion son generados por modelos (AACConversations o el generador del proyecto); ningun usuario real de AAC ha probado el modelo.
- Parte de la puntuacion en frases largas se debe a fraseologia aprendida de SODA: 72,1% en items largos que comparten una secuencia de 8 palabras con el entrenamiento frente a 47,3% en el resto.
- En turnos de usuario AAC empata con Kimi K3.1 Pro en lugar de superarlo.
- El ajuste completo requiere 17 respuestas por paso, lo que eleva la latencia (unos 24 s en GPU integrada en 4 bits).
- Las alternativas del SFT provienen de un unico modelo profesor y arrastran sus sesgos y habitos de estilo.
- Riesgo de alucinacion: el modelo puede proponer frases que encajen con las iniciales pero no con la intencion real del usuario; el diseno de cinco propuestas mitiga parcialmente el problema.
- Licencia OpenMDW-1.1: conviene revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- No se documentan resultados de sesgo, seguridad ni robustez frente a entradas adversarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peytonali/nemotron-bolt-e4b-aac-expander
- GGUF de 4 bits: https://huggingface.co/peytonali/nemotron-bolt-e4b-aac-expander-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/peytonali/aac-expander-train
- Dataset de evaluacion: https://huggingface.co/datasets/peytonali/aac-expander-eval
- Dataset SODA: https://huggingface.co/datasets/allenai/soda
- Dataset AACConversations: https://huggingface.co/datasets/willwade/AACConversations
- Framework Halo: https://github.com/whitecircle/halo
- Codigo del proyecto (rama `work`): https://github.com/PeytonLi/halo
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
