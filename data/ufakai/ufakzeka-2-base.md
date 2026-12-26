# ufakai/ufakzeka-2-base

## Resumen

ufakzeka-2-base es el modelo base de la familia ufakzeka-2, un modelo de lenguaje de 1,51 mil millones de parametros entrenado por ufak AI (autor ufakai) a partir de Qwen/Qwen3.5-2B-Base. Se trata de una bifurcacion de continuacion de preentrenamiento orientada al turco como idioma prioritario: el autor conserva la parte textual del modelo original, sustituye el vocabulario por uno de 65.536 tokens que anade 20.000 tokens nuevos aprendidos de texto turco y sigue entrenando sobre 35 mil millones de tokens, aproximadamente el 70 % en turco.

Resuelve un problema concreto: los modelos pequenos de proposito general tokenizan mal el turco (3,33 caracteres por token en Qwen3.5-2B-Base frente a 4,66 en ufakzeka-2-base), lo que encarece la inferencia y degrada las tareas en ese idioma. La continuacion de preentrenamiento con un tokenizador adaptado mejora las metricas turcas (GSM8K-tr, matematicas turcas no vistas, XQuAD-tr F1, ARC-TR, HellaSwag-TR, PIQA-TR, XCOPA tr) a costa de retroceder en tareas en ingles y de codigo.

Es relevante porque demuestra, con evaluaciones reproducibles y un criterio de seleccion preinscrito, que rehacer el vocabulario y continuar el preentrenamiento en un modelo de ~2B mejora el rendimiento en lenguas de recursos medios sin aumentar el numero de parametros. El checkpoint publicado corresponde al paso 33.378 en bf16 para transformers y no tiene ningun entrenamiento de chat, instrucciones, preferencias o refuerzo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5_text, modelo de texto de Qwen3.5; el autor indica que conserva la parte textual del base) |
| Parametros totales | 1.507.483.456 (1,51 B segun metadatos del Hub; la model card compara con 2,27 B de Qwen3.5-2B-Base, 1,88 B en su modelo de texto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el modelo base (no se publica GGUF del base; el chat tiene GGUF en ufakai/ufakzeka-2-GGUF con formato llama.cpp) |
| Idiomas soportados | tr, en (prioridad turca: ~70 % de los 35 mil millones de tokens de continuacion) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, bf16, libreria transformers |

Datos adicionales relevantes: vocabulario de 65.536 tokens con 20.000 tokens nuevos aprendidos de texto turco; tamano del repositorio 3,0 GB; rendimiento del tokenizador de 4,66 caracteres turcos por token.

## Arquitectura y entrenamiento

El punto de partida es Qwen/Qwen3.5-2B-Base en una revision fijada. El autor conserva la parte de texto del modelo (la ficha lo etiqueta como qwen3_5_text) y realiza dos intervenciones: reconstruye el vocabulario a 65.536 tokens, incorporando 20.000 tokens obtenidos de corpus turcos, y continua el preentrenamiento sobre 35 mil millones de tokens con aproximadamente un 70 % de contenido turco. El checkpoint liberado es el paso 33.378 en bf16 y fue el punto de partida de todas las etapas de post-entrenamiento del modelo de chat ufakai/ufakzeka-2.

La mezcla de datos combina corpus web y educativos, matematicas, QA y datos sinteticos: HuggingFaceFW/fineweb-2, fineweb-edu, finepdfs-edu, HPLT3.0, DocHPLT-v3-clean, UltraData-Stack-v3-L2, finemath, turkish-nlp-suite/AkademikDerlem, sinteticos de BILGEM-AI (BILGE-Synthetic-Stories, BILGE-Synthetic-Web, BILGE-Synthetic-Math), epfml/FineWeb2-HQ-QA y datos de NVIDIA (OpenMathReasoning, Nemotron-SFT-Math-v4). La comparacion de la model card usa como referencia un "plain cooldown", es decir, un descenso de tasa de aprendizaje de la misma duracion y calendario aplicado sobre los datos principales de preentrenamiento en lugar de sobre la mezcla curada (no liberado). La seleccion entre ambos se hizo con una regla escrita antes de la comparacion: elegir la mezcla curada si estaba al menos 3 puntos por delante en GSM8K-tr con pocos ejemplos y como maximo 1 punto por detras en la media de tareas turcas. La mezcla curada quedo 18,6 puntos por delante en GSM8K-tr y 16,2 puntos por delante en la media, por lo que fue la base elegida.

No se indica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion: la model card afirma explicitamente que no ha habido entrenamiento de chat, instrucciones, preferencias ni refuerzo. El codigo de reconstruccion del vocabulario, el entrenador de continuacion de preentrenamiento y los filtros de datos estan en el repositorio https://github.com/ufakai/ufakzeka-2.

## Capacidades

- Generacion de texto por continuacion de prompt (modelo de continuacion, no de instrucciones): completa secuencias, no sigue peticiones ni responde como asistente.
- Buen rendimiento en tareas turcas de comprension y razonamiento linguistico: ARC-TR, HellaSwag-TR, PIQA-TR, XCOPA tr y TurkishMMLU (por logit de letra).
- Razonamiento matematico en turco: GSM8K-tr y matematicas turcas no vistas, con 4 ejemplos en el prompt.
- Comprension lectora extractiva: XQuAD-tr con F1 de 61,4 y EM de 45,9 a 4 tiros.
- Capacidad multilingue limitada a tr y en; el turco es el idioma prioritario, con tokenizador optimizado (4,66 caracteres por token).
- Generacion de codigo debil en formato de continuacion (MBPP+ 4,0 % pass@1 y HumanEval+ 17,1 %).
- No dispone de tool calling, soporte de agentes, modo de pensamiento ni vision: no se mencionan en la informacion disponible y el modelo carece de post-entrenamiento.
- Apta como base para continuacion de preentrenamiento y fine-tuning supervisado (es el origen de todas las etapas de ufakai/ufakzeka-2).

## Casos de uso

- Continuacion de preentrenamiento en turco: partir de este checkpoint para adaptar el modelo a dominios turcos concretos (legal, sanitario, financiero) sin tener que reconstruir el vocabulario ni repetir la fase inicial; se ahorra el coste del reemplazo de tokenizador y se parte de un modelo ya desplazado hacia el turco.
- Fine-tuning supervisado para asistentes turcos de dominio: usar el checkpoint como inicializacion de un SFT sobre pares instruccion-respuesta en turco. Es exactamente el flujo que siguio el autor para producir ufakai/ufakzeka-2, cuyo rendimiento en forma de chat alcanza MBPP+ 39,2 y HumanEval+ 29,3.
- Evaluacion y ablacion de tokenizadores: el modelo sirve como referencia publicada y reproducible para investigar el efecto de rehacer vocabularios en lenguas de recursos medios, con un tokenizador de 65.536 tokens, 20.000 de ellos turcos, y comparaciones directas en bits por byte (independientes del tokenizador).
- Clasificacion de texto y puntuacion por verosimilitud: con puntuacion log-likelihood se puede usar como modelo de scoring para moderacion, deteccion de idioma o seleccion de candidatos en tareas de reescritura; la model card usa este modo en TurkishMMLU (logit de letra).
- Generacion aumentada por recuperacion en turco: para dominios con corpus propio, el modelo responde por continuacion a prompts de tipo pregunta-contexto con 4 ejemplos, con F1 61,4 en XQuAD-tr, y puede afinar-se o complementarse con reglas para no alucinar cuando la respuesta no esta en el texto.
- Modelo de tamano pequeno para entornos con recursos limitados: 1,51 B de parametros permiten ejecutar inferencia en una GPU de consumo o incluso en CPU con cuantizacion, aunque la cuantizacion debe hacerse por cuenta del usuario porque no hay GGUF del base publicado.
- Investigacion sobre contaminacion de benchmarks en turco: el propio autor documenta solapamiento de HellaSwag-TR con los datos de preentrenamiento y publica un conjunto de matematicas turcas no vistas (300 problemas, 296 evaluados), util para metodologia de evaluacion.

## Benchmarks y rendimiento

Todos los numeros son ejecuciones unicas con decodificacion codiciosa, en formato de continuacion con pocos ejemplos o por log-likelihood, sin plantilla de chat. ± es la semianchura del intervalo de Wilson al 95 %. "Plain cooldown" es un descenso de aprendizaje de la misma duracion sobre los datos principales de preentrenamiento (no liberado). Las celdas de Qwen3.5-2B-Base y Kumru-2B-Base son ejecuciones del mismo codigo de evaluacion.

Tabla turca:

| Tarea (formato, items) | ufakzeka-2-base | plain cooldown | Qwen3.5-2B-Base | Kumru-2B-Base |
|---|---:|---:|---:|---:|
| TurkishMMLU test (logit de letra, 900, 100 por asignatura) | 44,7 ±3,2 | 42,3 ±3,2 | 44,2 ±3,2 | 20,7 ±2,6 |
| GSM8K-tr test (4 tiros, 1.315) | 45,6 ±2,7 | 27,0 ±2,4 | 36,7 ±2,6 | 2,2 ±0,8 |
| Matematicas turcas no vistas (4 tiros, 296 de 300) | 88,9 ±3,6 | 47,6 ±5,7 | 60,5 ±5,5 | 2,0 ±1,7 |
| XQuAD-tr (4 tiros, 1.175 con respuesta): F1 / EM | 61,4 / 45,9 ±2,8 | 58,7 / 39,5 ±2,8 | 52,2 / 38,6 ±2,8 | 21,2 / 11,7 ±1,8 |
| XQuAD-tr sin respuesta con "metinde yok" (300) | 23,0 ±4,7 | 39,3 ±5,5 | 90,7 ±3,3 | 21,7 ±4,6 |
| Bits por byte en documentos tr / en / matematicas / codigo (menor es mejor) | 0,6279 / 0,9890 / 0,4051 / 0,5267 | 0,6250 / 0,9830 / 0,4228 / 0,5157 | 0,9790 / 0,9628 / 0,3241 / 0,4494 | 0,6803 / 1,1443 / 0,8143 / 0,5322 |

Codigo (formato de continuacion):

| Tarea | ufakzeka-2-base | Plain cooldown (misma duracion) | Qwen3.5-2B-Base sin poda |
|---|---:|---:|---:|
| MBPP+ pass@1 | 4,0 | 23,0 | 43,4 |
| HumanEval+ pass@1 | 17,1 | no disponible | 29,3 |

Comparativa de parametros y tokenizador:

| Modelo | Parametros (miles de millones; texto entre parentesis) | Caracteres turcos por token |
|---|---:|---:|
| ufakzeka-2-base | 1,51 | 4,66 |
| Qwen3.5-2B-Base | 2,27 (1,88) | 3,33 |
| Kumru-2B-Base | 2,38 | 4,72 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 (formato publicado) los pesos de 1,51 B parametros ocupan aproximadamente 3,0 GB, cifra coherente con el tamano del repositorio (3,0 GB); en fp32 serian unos 6,0 GB. Con cuantizacion de 8 bits serian ~1,5 GB y con 4 bits ~0,8 GB, pero la cuantizacion no esta publicada para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM en bf16, incluidas RTX 4090, RTX 3090, L4, A10G, A100 y H100; el modelo cabe con holgura en todas ellas.
- GPU de consumo: si, cabe en tarjetas de gama media como RTX 3060 (8 GB y superiores) en bf16 y en equipos mas modestos tras cuantizar a 4 u 8 bits; al no haber GGUF del base, el proceso de cuantizacion debe hacerse manualmente.
- Opciones de despliegue: transformers (formato y libreria oficiales del repositorio), endpoints compatibles segun los tags del Hub; para llama.cpp, Ollama o vLLM hay que convertir los pesos o cuantizarlos, ya que no se publica GGUF del modelo base. El GGUF oficial solo existe para el modelo de chat en ufakai/ufakzeka-2-GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La mejora en caracteres por token (4,66 frente a 3,33 en Qwen3.5-2B-Base) reduce el numero de tokens necesarios para el mismo texto turco, lo que en la practica baja el coste de secuencia, pero no se publican mediciones.
- Nota de despliegue: el repositorio no incluye plantilla de chat, por lo que la inferencia debe plantearse como continuacion de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ufakzeka-2-base | 1,51 B | no disponible | GSM8K-tr 45,6; matematicas turcas no vistas 88,9; XQuAD-tr F1 61,4; MBPP+ 4,0; HumanEval+ 17,1 | apache-2.0 | Hugging Face (ufakai/ufakzeka-2-base), safetensors bf16 |
| Qwen3.5-2B-Base | 2,27 B (1,88 B texto) | no disponible | GSM8K-tr 36,7; matematicas turcas no vistas 60,5; XQuAD-tr F1 52,2; MBPP+ 43,4; HumanEval+ 29,3; bits por byte en tr 0,9790 | no disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3.5-2B-Base) |
| Kumru-2B-Base | 2,38 B | no disponible | TurkishMMLU 20,7; GSM8K-tr 2,2; XQuAD-tr F1 21,2; bits por byte en tr 0,6803 | no disponible en la informacion proporcionada | Hugging Face (vngrs/Kumru-2B-Base) |
| ufakai/ufakzeka-2 (chat, derivado) | no disponible (parte de este base) | no disponible | MBPP+ 39,2 y HumanEval+ 29,3 en forma de chat; "metinde yok" 99,7 % | apache-2.0 (segun el base) | Hugging Face (modelo de chat y variante GGUF) |

Comparativa en tokenizacion: ufakzeka-2-base tokeniza 4,66 caracteres turcos por token, frente a 4,72 de Kumru-2B-Base y 3,33 de Qwen3.5-2B-Base.

## Limitaciones y advertencias

- Code en forma de continuacion debil: MBPP+ 4,0 % pass@1 frente a 23,0 del "plain cooldown" y 43,4 de Qwen3.5-2B-Base; HumanEval+ 17,1 frente a 29,3 del modelo original.
- Retrocede por debajo de Qwen3.5-2B-Base en todas las tareas en ingles y de codigo evaluadas, en Global-MMLU tr y Belebele, y en la capacidad de responder "metinde yok" a preguntas sin respuesta de XQuAD-tr.
- Suele no declarar que un dato no esta en el texto: con 4 ejemplos en el prompt solo responde "metinde yok" en el 23,0 % de las preguntas de XQuAD-tr sin respuesta (39,3 % en el plain cooldown y 90,7 % en Qwen3.5-2B-Base).
- HellaSwag-TR se solapa con los datos de preentrenamiento, por lo que su puntuacion no mide generalizacion (ver notas de contaminacion en la model card).
- No ha recibido entrenamiento de chat, instrucciones, preferencias ni seguridad: no seguira peticiones, no tiene plantilla de chat y no debe usarse tal cual en productos de cara al usuario.
- Como cualquier modelo entrenado con texto web, completa prompts con hechos incorrectos y puede reproducir sesgos de los datos; no hay filtrado de salidas ni alineacion.
- Licencia Apache 2.0: permite uso comercial sin restricciones explicitas conocidas, pero el modelo base no esta preparado para produccion conversacional; para chat debe usarse ufakai/ufakzeka-2.
- Longitud de contexto no documentada en la informacion disponible; no se debe asumir el contexto del modelo Qwen3.5-2B-Base sin verificarlo en la configuracion publicada.
- Sin GGUF del modelo base: las herramientas tipo llama.cpp, Ollama o LMO no lo ejecutan sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufakai/ufakzeka-2-base
- Repositorio de codigo (vocabulario, entrenador y filtros): https://github.com/ufakai/ufakzeka-2
- Paper: https://arxiv.org/abs/2612.39131
- Modelo de chat derivado: ufakai/ufakzeka-2 (referenciado en la model card; URL no disponible en la informacion proporcionada)
- Versiones GGUF del chat: ufakai/ufakzeka-2-GGUF (referenciado en la model card; URL no disponible en la informacion proporcionada)
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Comparativa externa: `vngrs/Kumru-2B-Base` (referenciado en la model card; URL no disponible en la informacion proporcionada)
- Datasets citados: HuggingFaceFW/fineweb-2, HuggingFaceFW/fineweb-edu, HuggingFaceFW/finepdfs-edu, HuggingFaceTB/finemath, openbmb/UltraData-Stack-v3-L2, HPLT/HPLT3.0, HPLT/DocHPLT-v3-clean, turkish-nlp-suite/AkademikDerlem, BILGEM-AI/BILGE-Synthetic-Stories, BILGEM-AI/BILGE-Synthetic-Web, BILGEM-AI/BILGE-Synthetic-Math, epfml/FineWeb2-HQ-QA, nvidia/OpenMathReasoning, nvidia/Nemotron-SFT-Math-v4 (todos en Hugging Face, ruta base https://huggingface.co/datasets/)
