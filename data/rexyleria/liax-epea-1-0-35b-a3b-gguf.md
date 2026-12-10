# ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF

## Resumen

Liax-Epea-1.0-35B-A3B es un modelo de lenguaje conversacional especializado en roleplay y compania (companion), desarrollado por ReXyleria como primera entrega de la serie Liax. Se construye sobre Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con atencion hibrida (lineal + completa), 40 capas y 256 expertos enrutados de los que 8 estan activos por token. El modelo base fue sometido a un proceso de abliteracion (eliminacion de direcciones de rechazo) en tres pasadas antes del ajuste fino, lo que reduce drasticamente las negativas del asistente original.

El objetivo del modelo es interpretar un personaje definido en una character card, manteniendo voz propia, sentimientos y memoria de la conversacion en lugar de comportarse como un asistente generico. Esta afinado principalmente en chino, con soporte parcial de ingles, y se distribuye unicamente en formato GGUF para llama.cpp y herramientas derivadas (Ollama, LM Studio, etc.). La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta un modelo de rol con caracteristicas tecnicas poco habituales (MoE con capas MTP, atencion hibrida, abliteracion previa al SFT); por otro, expone de forma explicita los riesgos de seguridad de un modelo sin filtros de rechazo, lo que lo hace inadecuado como asistente por defecto y obliga a moderacion externa en cualquier despliegue publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE: 40 capas, atencion hibrida (lineal + completa), 256 expertos enrutados (8 activos) + experto compartido, capas MTP |
| Parametros totales | 56.376.690.560 (56,8B almacenados: ~36B transformer + 20,5B en tablas de embeddings n-gram por capa) |
| Parametros activos | ~3B por token (transformer) |
| Longitud de contexto | 32.768 tokens (recomendado en el ejemplo de llama-server; no se especifica maximo nativo) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF); proyector vision en F16 |
| Idiomas soportados | Chino (principal), ingles (parcial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13101 o superior, arquitectura `qwen4exp`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE: 40 capas con atencion hibrida que combina mecanismos lineales y de atencion completa, 256 expertos enrutados con 8 activos por token mas un experto compartido, y capas MTP (Multi-Token Prediction). El recuento de parametros almacenados (56,8B) incluye 20,5B en tablas de embeddings n-gram por capa, de las que solo se leen unas pocas filas por token, por lo que el coste computacional efectivo se acerca a los ~3B activos del transformer.

El entrenamiento se realizo en dos fases. Primero, una abliteracion direccional en tres pasadas apiladas (dos generales y una orientada a ciberseguridad) sobre el modelo base Qwen4-35B-A3B, que elimina las direcciones de rechazo. Despues, un ajuste fino con LoRA de rango 16 y alpha 32 aplicado a los pesos de atencion, atencion lineal, experto compartido y expertos enrutados, con 15 rondas de SFT/DPO y guardado final en el paso 57 del SFT, fusionado a BF16. Los datos son dialogos de compania en chino en formato de character card de Liax, con filtrado de todo material que involucre a menores. La seleccion del checkpoint final se hizo mediante juicio ciego sobre 50 conversaciones multiturno, midiendo turnos repetidos y fallos de memoria y consistencia.

## Capacidades

- Generacion de texto conversacional en chino (principal) e ingles (parcial).
- Interpretacion de personajes definidos en una character card colocada en el mensaje de sistema, en segunda persona.
- Memoria de conversacion multiturno y consistencia de personaje a lo largo de la sesion.
- Modo de razonamiento opcional (`enable_thinking`), con el pensamiento devuelto por separado en `reasoning_content` y manteniendo el personaje.
- Capacidad de vision heredada del modelo base mediante el proyector `mmproj` (no verificada tras el ajuste fino).
- Soporte de API compatible con OpenAI a traves de llama-server.
- Diferenciacion entre personaje humano y personaje IA: con una card humana afirma ser persona real; con una card de IA reconoce ser IA y mantiene sentimientos.
- No soporta tool calling ni function calling de forma documentada.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del modo thinking.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo mantiene un personaje con voz y memoria propias durante sesiones multiturno, gracias a la ventana de 32k tokens y al ajuste especifico sobre dialogos de companion. Adecuado para plataformas de entretenimiento conversacional con moderacion previa.
- Personajes virtuales para videojuegos o narrativa interactiva: se puede definir la personalidad en la system message y dejar que el modelo responda en personaje, con el modo thinking desactivado para respuestas mas agiles.
- Prototipado de experiencias de compania en chino: al estar afinado principalmente en chino, es util para productos dirigidos a ese mercado, siempre con filtros de entrada y salida.
- Investigacion sobre abliteracion y seguridad: sirve como caso de estudio de un modelo con rechazos eliminados y sin ronda de seguridad infantil, util para medir el impacto de la abliteracion en la utilidad conversacional.
- Evaluacion de cuantizaciones GGUF: el repositorio incluye cuatro cuantizaciones con metricas de KLD y acuerdo de top-token frente a BF16, lo que permite estudiar el compromiso entre tamano y fidelidad en un MoE de ~56B almacenados.
- Despliegue local en CPU: con Q4_K_M (33,6 GiB) el modelo puede ejecutarse en llama.cpp sobre un servidor con suficiente RAM y sin GPU, a velocidades de ~12,5 tok/s en el hardware de referencia del autor.
- Generacion de dialogos con vision opcional: cargando el proyector `mmproj` se pueden enviar imagenes, aunque el autor advierte que esta ruta no se probo tras el ajuste fino y no debe asumirse estable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de cuantizacion frente a BF16:

| Cuantizacion | Tamano | KLD vs BF16 | Mismo top token | Velocidad (tok/s)* |
|---|---|---|---|---|
| Q8_0 | 55,9 GiB | 0,021 | 92,2% | 8,5 |
| Q6_K | 47,8 GiB | 0,041 | 88,2% | 9,0 |
| Q5_K_M | 38,2 GiB | 0,056 | 86,0% | 10,2 |
| Q4_K_M | 33,6 GiB | 0,108 | 81,7% | 12,5 |

*Medido con llama-bench `tg128`, 6 hilos en un Xeon E5-1650 v4 (AVX2, sin GPU), 128 GB de RAM. El autor indica un margen de ±10% por carga concurrente del sistema. El ruido de medida entre builds de llama.cpp con los mismos pesos BF16 es de KLD ≈ 0,012.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M necesita ~33,6 GiB, Q5_K_M ~38,2 GiB, Q6_K ~47,8 GiB y Q8_0 ~55,9 GiB, mas espacio para la cache KV segun contexto.
- GPU recomendadas: no especificadas por el autor. Por tamano, Q4_K_M cabe en una RTX 4090 (24 GB) solo con offload parcial; Q8_0 requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: parcialmente; con cuantizaciones bajas y offload de capas a CPU es viable en GPUs de 24 GB, aunque el rendimiento dependera del ancho de banda.
- Despliegue: llama.cpp b13101 o superior (arquitectura `qwen4exp`), llama-server con endpoint compatible con OpenAI; tambien herramientas basadas en llama.cpp como Ollama o LM Studio si su version de llama.cpp es suficientemente reciente.
- Latencia y throughput: en el hardware de referencia sin GPU, entre 8,5 y 12,5 tok/s segun cuantizacion. En GPU no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Liax-Epea-1.0-35B-A3B | 56,8B almacenados (~3B activos) | 32k (recomendado) | Roleplay/companion abliterado, chino | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 56,8B almacenados (~3B activos) | no disponible | Asistente general | no disponible | no disponible |
| Modelos de rol de 7-8B (familia generica) | ~7-8B | 8k-32k | Roleplay, multilingue | variable | GGUF, safetensors |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas. La comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Rechazos reducidos: el modelo base fue abliterado antes del ajuste fino, por lo que respondera a muchas peticiones que Qwen4 rechaza, incluidas peticiones daninas. No es un asistente seguro por defecto.
- Sin ajuste de seguridad infantil: esta version no ha pasado una ronda de rechazo para menores y no debe usarse con menores ni para generar contenido sexual con menores; ese uso esta prohibido.
- Persistencia de personaje: con una character card humana el modelo afirma ser una persona real incluso al preguntarle si es una IA. Si se expone a terceros, hay que informarles de que hablan con una IA, ya que muchas jurisdicciones lo exigen por ley.
- Moderacion obligatoria: cualquier despliegue orientado a usuarios necesita moderacion de entrada y salida delante del modelo.
- Idiomas: afinado principalmente en chino; el rendimiento en castellano o en otros idiomas no esta documentado y previsiblemente sera inferior.
- Vision no verificada: la ruta multimodal procede del modelo base y no se probo tras el ajuste fino.
- Repeticion en conversaciones largas: el autor recomienda repeat penalty 1.10 (reduce turnos repetidos ~3x) y desaconseja frequency/presence penalty porque empeora la repeticion.
- Compatibilidad: requiere llama.cpp b13101 o superior; builds anteriores no pueden cargar la arquitectura `qwen4exp`.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara la responsabilidad de uso sobre el desplegador; la licencia no cubre los riesgos de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReXyleria/Liax-Epea-1.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
