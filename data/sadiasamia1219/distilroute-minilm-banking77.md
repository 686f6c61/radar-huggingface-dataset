# sadiasamia1219/distilroute-minilm-banking77

## Resumen

distilroute-minilm-banking77 es un clasificador de intenciones (intent classification) para el dominio de banca y atencion al cliente. Lo desarrolla el usuario sadiasamia1219 y parte de `sentence-transformers/all-MiniLM-L6-v2` (22 millones de parametros) afinado para clasificacion sobre las 77 intenciones del dataset Banking77. El modelo se publica como ONNX cuantizado a int8 y esta pensado para enrutar mensajes de soporte bancario a la intencion correcta con latencia de milisegundos en CPU.

Su rasgo distintivo es el proceso de destilacion: el estudiante nunca vio etiquetas humanas. Se entreno sobre 9.003 mensajes etiquetados zero-shot por `gpt-oss-120b` (via Groq), lo que lo convierte en un ejemplo de destilacion de LLM a un modelo encoder pequeno. Sobre el conjunto de test humano de Banking77 alcanza una exactitud de 0,859, un 99 % de la del profesor (0,867), con un coste estimado de 0,03 USD por millon de mensajes frente a 216,15 USD del LLM.

Es relevante por su enfoque de cascada: el modelo incluye calibracion de confianza (temperature scaling, T = 0,842) y una senal de entropia para detectar mensajes fuera de dominio. La politica prevista es responder cuando la confianza es igual o superior a 0,8 y escalar al LLM en caso contrario, lo que eleva la exactitud global a 0,872 escalando solo el 14 % de los mensajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6), cabeza de clasificacion sobre 77 clases |
| Parametros totales | 22 millones (aproximado, segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el tokenizer; entrenado con secuencias de 64 tokens |
| Tipos de cuantizacion | int8 dinamica (ONNX); perdida de 0,5 puntos frente a fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8); incluye `route.py`, `spell.py` y `spell_vocab.json` en el repo |

## Arquitectura y entrenamiento

El modelo es un encoder transformer MiniLM de 6 capas (base `all-MiniLM-L6-v2`) al que se anade una cabeza de clasificacion lineal para las 77 intenciones de Banking77. Se afino en una Colab T4, se exporto a ONNX y se cuantizo dinamicamente a int8, con una perdida de 0,5 puntos de exactitud respecto a fp32. La inferencia usa `onnxruntime` y `tokenizers`, sin dependencia de PyTorch.

El entrenamiento se basa en destilacion desde `gpt-oss-120b`: 9.003 mensajes etiquetados zero-shot por el profesor, con los nombres de las intenciones y descripciones de una linea, en lotes de 20 mensajes barajados (el autor documenta que los lotes ordenados filtran la respuesta y anaden 8 puntos artificiales). Las etiquetas se publican en el dataset `sadiasamia1219/banking77-gpt-oss-labels`. La evaluacion se hace contra las etiquetas humanas del split de test intacto de Banking77, con intervalos de confianza por bootstrap pareado (10.000 remuestreos). El modelo incorpora calibracion de temperatura (T = 0,842 en `config.json`, ajustada sobre una porcion reservada de las etiquetas del profesor) y un corrector ortografico previo en `route.py` para mitigar el deterioro ante erratas.

## Capacidades

- Clasificacion de texto en 77 intenciones fijas del dominio bancario (Banking77).
- Salida con intencion predicha, confianza calibrada, top-3 de candidatos y entropia de la prediccion.
- Deteccion de mensajes fuera de dominio mediante la entropia (mejor separacion que la confianza segun el autor).
- Politica de escalado integrada: umbral de confianza configurable (0,8 por defecto) para derivar al LLM.
- Correccion ortografica previa integrada en `route.py` (vocabulario de entrenamiento de Banking77, solo libreria estandar).
- Inferencia en CPU sin PyTorch (onnxruntime + tokenizers + numpy).
- No soporta tool calling, agentes ni generacion de texto: es un clasificador, no un modelo generativo.
- Solo ingles.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el modelo clasifica cada mensaje entrante en una de las 77 intenciones y lo dirige al equipo o flujo adecuado, con latencia p50 de 4,0 ms en CPU de portatil.
- Cascada con LLM para atencion al cliente: responder con el clasificador cuando la confianza es igual o superior a 0,8 y escalar al LLM en el resto; en Banking77 esto da 0,872 de exactitud con solo el 14 % de mensajes escalados.
- Filtrado previo en pipelines de alto volumen: a 0,03 USD por millon de mensajes en una t3.small, es viable procesar millones de consultas diarias antes de invocar modelos caros.
- Deteccion de mensajes fuera de alcance: usar la entropia para identificar consultas que no encajan en el dominio bancario y derivarlas a un canal generico o a un humano.
- Preetiquetado de datos para anotacion: generar etiquetas iniciales sobre nuevos mensajes y reservar la revision humana para los casos de baja confianza.
- Despliegue en el borde o en dispositivos modestos: al ser un ONNX int8 de 22 M de parametros y sin PyTorch, cabe en entornos con CPU limitada o incluso en movil.
- Prototipado rapido de un clasificador de intenciones en dominios nuevos: reutilizar la receta de destilacion (profesor LLM + encoder pequeno) para otros conjuntos de intenciones.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Exactitud en Banking77 test (3.080 consultas, etiquetas humanas) | 0,8594 (IC 95 %: 0,847-0,872) |
| Profesor LLM (gpt-oss-120b) zero-shot | 0,867 |
| Modelo + escalado al LLM por debajo de 0,8 de confianza | 0,872 |
| Misma arquitectura entrenada con las 10.003 etiquetas humanas | 0,927 |
| Latencia p50 / p95 en CPU de portatil | 4,0 / 7,9 ms |
| Coste por millon de mensajes | 0,03 USD (AWS t3.small) |
| Profesor LLM, coste por millon de mensajes | 216,15 USD |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para CPU. En GPU, el consumo es minimo (menos de 1 GB).
- GPU recomendadas: cualquiera; no requiere GPU. Funciona en CPU de portatil.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU sin problema.
- Despliegue: onnxruntime (via `route.py` del repo), sin necesidad de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 4,0 ms y p95 de 7,9 ms en CPU de portatil; el autor reporta unos 3 ms para la mayoria de mensajes en la cascada.
- Throughput: no disponible de forma explicita, pero coherente con latencias de milisegundos por mensaje en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distilroute-minilm-banking77 | 22 M | 512 tokens (entrenado a 64) | 0,859 (test) | Apache 2.0 | Hugging Face, ONNX int8 |
| gpt-oss-120b (profesor, zero-shot) | 120 B (aproximado) | no disponible | 0,867 | no disponible en la informacion | API (Groq) |
| MiniLM-L6 con etiquetas humanas (misma arquitectura) | 22 M | 512 tokens | 0,927 | Apache 2.0 (base) | Entrenamiento propio |

No se dispone de datos de otros clasificadores especificos de Banking77 en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el dominio bancario, en ingles y con 77 intenciones fijas; forzara cualquier mensaje a una de ellas, por lo que conviene usar el umbral de escalado y la entropia para el resto.
- El ruido del profesor es notable: cerca del 15 % de las etiquetas de entrenamiento son incorrectas (el profesor tiene 0,867 de exactitud); revisar 500 etiquetas seleccionadas por desacuerdo con el estudiante puede superar al profesor.
- Sensibilidad a erratas: sin el corrector, pierde 8 puntos con una errata y 30 con tres; con el corrector integrado, la perdida baja a 1,8 y 4,9 puntos (exactitud limpia 0,861). Las erratas foneticas y las palabras unidas son mas dificiles.
- El tokenizer trunca a 512 tokens, pero el modelo se entreno con 64; truncar a 64 pierde una pregunta al final de un ticket largo.
- La exactitud declarada (0,8594) figura como no verificada en el model-index.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea con alta confianza en casos limite.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset Banking77 (CC-BY-4.0) y de las etiquetas derivadas del profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sadiasamia1219/distilroute-minilm-banking77
- Dataset de etiquetas del profesor: https://huggingface.co/datasets/sadiasamia1219/banking77-gpt-oss-labels
- Repositorio del proyecto: https://github.com/sadiasamia121912/distilroute
- Documentacion de stress test: https://github.com/sadiasamia121912/distilroute/blob/main/docs/stress.md
- Documentacion de correccion ortografica: https://github.com/sadiasamia121912/distilroute/blob/main/docs/spellfix.md
- Documentacion de fuera de dominio: https://github.com/sadiasamia121912/distilroute/blob/main/docs/oos.md
- Documentacion de correccion de etiquetas: https://github.com/sadiasamia121912/distilroute/blob/main/docs/correction.md
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
