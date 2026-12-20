# Tugrases/trenet-plus-v4-nano

## Resumen

trenet+-v4-nano es un modelo de lenguaje conversacional en turco de 23,5 millones de parametros, desarrollado por Tugrases y entrenado desde cero. Forma parte de la familia trenet y es el miembro mas pequeno de su cuarta generacion, con un tokenizer nuevo, una arquitectura propia denominada trenet4 y datos de conversacion depurados de fugas de test. Su objetivo es ofrecer conversacion cotidiana breve en turco (saludos, memoria de corto plazo dentro del dialogo, aritmetica basica y logica sencilla) en un tamano que cabe en cualquier equipo.

Es relevante como experimento de investigacion sobre modelos de lenguaje pequenos para una lengua concreta: con 23,5 M de parametros iguala o supera en pruebas de conversacion a su predecesor trenet+-v2.5 de 55 M, y su tokenizer de 8.192 tokens logra 1,86 tokens por palabra en turco, mas eficiente que los de Gemma-3, Llama-3 o Qwen2.5 pese a tener un vocabulario mucho menor. El autor lo presenta explicitamente como una prueba de investigacion, no como una herramienta para uso serio.

La arquitectura es un transformer decoder-only de 12 capas y dimension 384 con FFN ReLU², contexto de 2.048 tokens y entrenamiento en dos fases: preentrenamiento y ajuste fino conversacional multiturno de aproximadamente 144 M de tokens objetivo. La licencia es MIT y los pesos se distribuyen en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (denominada trenet4); 12 capas, dimension 384, FFN ReLU² |
| Parametros totales | 23.533.506 (23,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que funciona en CPU) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,1 GB con model.safetensors, config.json, tokenizer.json y codigo de ejecucion) |

## Arquitectura y entrenamiento

El modelo usa una arquitectura transformer decoder-only propia llamada trenet4, con 12 capas, dimension de modelo 384 y una red feed-forward con activacion ReLU². El tokenizer es un BPE byte-level de 8.192 tokens disenado especificamente para turco, con un pre-segmentador que separa sufijos y divide los digitos uno a uno; segun el autor, consigue 1,86 tokens por palabra en texto periodistico turco, frente a 2,02 de Gemma-3, 2,07 de Llama-3 y 2,44 de Qwen2.5, acercandose a tokenizers especializados de 32-50K. El vocabulario reducido deja mas parametros disponibles para el propio modelo.

El entrenamiento consta de preentrenamiento y un ajuste fino conversacional multiturno de aproximadamente 144 M de tokens objetivo. El autor no publica el dataset ni los detalles completos del entrenamiento, y senala que los datos de conversacion se depuraron para evitar fugas de los conjuntos de test. El modelo se entreno en un equipo domestico con una sola tarjeta grafica. En inferencia, el autor recomienda decodificacion greedy con penalizacion de repeticion (mejor resultado en sus pruebas) y sugiere temperatura 0,3 para respuestas mas variadas.

## Capacidades

- Conversacion cotidiana breve en turco: saludos, cortesia y respuestas empaticas.
- Memoria dentro de la conversacion a corto plazo: recuerda nombre, ciudad, preferencias o profesion mencionados en turnos previos.
- Aritmetica basica de cuatro operaciones y problemas verbales de un solo paso.
- Logica sencilla y ordenacion (por ejemplo, comparaciones transitivas de longitud) y preguntas linguisticas como antonimos.
- Seguimiento de instrucciones cortas de una frase o listas simples.
- Generacion de texto en turco con contexto de 2.048 tokens.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Prototipado de chatbots turcos de bajo coste: el modelo gestiona conversaciones multiturno cortas (saludos, memoria de nombre y ciudad) con 2.048 tokens de contexto, adecuado para demos academicas o pruebas de concepto en CPU o GPU de gama baja.
- Asistente de practica de turco para principiantes: puede mantener intercambios simples y responder a preguntas de vocabulario basico (antonimos, ordenaciones), aunque sus respuestas de conocimiento general no son fiables.
- Investigacion sobre tokenizacion y eficiencia en lenguas morfologicamente ricas: su tokenizer BPE de 8.192 tokens con pre-segmentacion de sufijos sirve como referencia reproducible para estudios de compresion en turco.
- Linea base (baseline) en experimentos de modelos pequenos: con 23,5 M de parametros y resultados publicados frente a trenet+-v1.5 y v2.5 bajo el mismo protocolo de evaluacion, es util como punto de comparacion en papers y benchmarks de modelos diminutos.
- Juguete educativo de inferencia local: el repositorio incluye chat.py y funciona en CPU, lo que permite ensenar conceptos de generacion autoregresiva, decodificacion greedy y penalizacion de repeticion sin infraestructura.
- Evaluacion de seguridad y alucinacion en modelos diminutos: al ser un modelo que "uydurur" (inventa) con tono seguro en preguntas de cultura general, sirve para estudiar y medir tasas de alucinacion en modelos de muy baja capacidad.

## Benchmarks y rendimiento

Prueba de conversacion propia del autor: 190 preguntas de un turno y 44 de varios turnos (aritmetica, conocimiento, identidad, logica, Python, instrucciones, ortografia), con preguntas ausentes de los datos de entrenamiento y puntuacion automatica con el mismo criterio.

| Metrica | trenet+-v1.5 (25M) | trenet+-v2.5 (55M) | trenet+-v4-nano (23M) |
|---|---:|---:|---:|
| Un turno (/190) | 68 | 103 | 105 |
| Varios turnos (/44) | 16 | 25 | 23 |
| Bucle de repeticion | 0,3 % | 1,4 % | 0,0 % |

Benchmarks abiertos en turco (0-shot, log-probabilidad; el autor advierte que en este tamano todos los modelos estan cerca del azar):

| Benchmark | Azar | v1.5 | v2.5 | v4-nano |
|---|---:|---:|---:|---:|
| XCOPA-TR | 50,0 % | 54,4 % | 57,2 % | 55,0 % |
| HellaSwag-TR | 25,0 % | 25,4 % | 29,1 % | 25,4 % |
| WinoGrande-TR | 50,0 % | 49,5 % | 48,7 % | 47,1 % |
| ARC-Challenge-TR | 25,0 % | 24,3 % | 26,2 % | 24,9 % |
| Belebele-TR | 25,0 % | 30,3 % | 30,3 % | 29,9 % |
| TurkishMMLU | 20,0 % | 18,3 % | 19,3 % | 20,6 % |
| Media | 32,5 % | 33,7 % | 35,1 % | 33,8 % |

Ademas, el autor cita un 2,5 % en GSM8K-TR para matematicas de varios pasos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; 23,5 M de parametros en safetensors ocupan alrededor de 94 MB en FP32 (el repo completo pesa 0,1 GB). En FP16 serian unos 47 MB y en cuantizacion de 8 bits unos 24 MB, aunque el autor no publica cifras de cuantizacion.
- GPU recomendadas: cualquier GPU consumer sirve; el autor indica que funciona en CPU sin GPU. No se especifican modelos concretos como A100, H100 o RTX 4090 porque el modelo es demasiado pequeno para necesitarlos.
- Cabe en cualquier GPU consumer (incluidas integradas) y en CPU.
- Opciones de despliegue: el repositorio incluye codigo propio (trenet/ y chat.py) con dependencias torch, tokenizers y safetensors. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Conversacion un turno (/190) | Conversacion varios turnos (/44) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| trenet+-v4-nano | 23,5 M | 2.048 | 105 | 23 | MIT | Hugging Face (Tugrases) |
| trenet+-v2.5 | 55 M | no disponible | 103 | 25 | no disponible | Hugging Face (Tugrases) |
| trenet+-v1.5 | 25 M | no disponible | 68 | 16 | no disponible | Hugging Face (Tugrases) |

La comparativa se limita a la propia familia trenet, unica para la que hay datos en la informacion proporcionada. Frente a v2.5, con 2,4 veces mas parametros, v4-nano empata en conversacion de un turno, queda dos puntos por debajo en multiturno y elimina los bucles de repeticion. No hay datos disponibles para comparar con modelos turcos de terceros.

## Limitaciones y advertencias

- No es una fuente de conocimiento: el autor advierte que falla con frecuencia en preguntas de cultura general y responde con tono seguro inventando datos (alucinacion alta).
- Matematicas de varios pasos muy debiles: 2,5 % en GSM8K-TR.
- Pierde detalles en conversaciones largas y en informacion de varios turnos atras.
- No es capaz de escribir codigo, traducir ni generar textos largos; el propio autor lo situa fuera de su alcance.
- Solo soporta turco; no hay capacidades multilingues.
- Contexto limitado a 2.048 tokens.
- El autor lo califica explicitamente de experimento de investigacion y pide no usarlo en trabajos serios.
- Licencia MIT: uso comercial, modificacion y distribucion permitidos conservando el aviso de copyright.
- No se publican el dataset ni los detalles de entrenamiento, lo que dificulta auditar sesgos o contaminacion.
- Cero descargas y cero likes en el Hub en el momento de la consulta; sin comunidad ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-nano
