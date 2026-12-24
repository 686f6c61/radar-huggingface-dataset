# turkishai/ufakzeka-2-base

## Resumen

ufakzeka-2-base es el modelo base de ufakzeka-2, un modelo de lenguaje "primero en turco" de 1.507.483.456 parámetros (1,51 mil millones) desarrollado por ufak AI a partir de Qwen/Qwen3.5-2B-Base. El repositorio `turkishai/ufakzeka-2-base` es un espejo comunitario del original `ufakai/ufakzeka-2-base`, con los pesos sin modificar y solo atribución y licencia añadidas.

El modelo conserva la parte de texto del base original, sustituye su vocabulario por uno de 65.536 tokens que incorpora 20.000 tokens nuevos aprendidos de texto turco, y continúa el preentrenamiento con 35.000 millones de tokens, aproximadamente el 70 % en turco. El checkpoint publicado corresponde al paso 33.378 en bf16 para transformers y es el punto de partida de todas las etapas de post-entrenamiento del modelo de chat `ufakai/ufakzeka-2`.

Es relevante porque demuestra una estrategia concreta de adaptación de vocabulario y preentrenamiento continuado para lenguas de recursos medios: mejora el rendimiento en tareas turcas respecto al base original (por ejemplo, GSM8K-TR pasa de 36,7 a 45,6) y aumenta la eficiencia de tokenización en turco (4,66 caracteres por token frente a 3,33), a costa de degradar tareas en inglés y de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`qwen3_5_text`), parte de texto de Qwen/Qwen3.5-2B-Base |
| Parametros totales | 1.507.483.456 (1,51 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; pesos publicados en bf16. No hay GGUF del modelo base publicado |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base (2,27 mil millones de parámetros totales, de los cuales 1,88 mil millones corresponden al modelo de texto) y conserva únicamente su parte de texto. La innovación principal es la reconstrucción del vocabulario: se reemplaza el tokenizador original por uno de 65.536 tokens al que se añaden 20.000 tokens nuevos derivados de texto turco. Esto eleva la eficiencia de tokenización en turco a 4,66 caracteres por token, frente a 3,33 del Qwen3.5-2B-Base y 4,72 de Kumru-2B-Base.

Tras el cambio de vocabulario, se realiza un preentrenamiento continuado de 35.000 millones de tokens, en torno al 70 % en turco, sobre una mezcla curada que incluye HuggingFaceFW/fineweb-2, fineweb-edu, finemath, openbmb/UltraData-Stack-v3-L2, HPLT3.0, DocHPLT-v3-clean, finepdfs-edu, turkish-nlp-suite/AkademikDerlem, BILGEM-AI/BILGE-Synthetic-Stories, BILGE-Synthetic-Web, BILGE-Synthetic-Math, epfml/FineWeb2-HQ-QA, nvidia/OpenMathReasoning y nvidia/Nemotron-SFT-Math-v4. El checkpoint publicado es el paso 33.378. No ha recibido entrenamiento de chat, instrucciones, preferencias ni refuerzo: no incluye plantilla de chat y no sigue peticiones.

## Capacidades

- Continuación de texto y modelado de lenguaje en turco e inglés; es un modelo base sin post-entrenamiento.
- Buenas puntuaciones en tareas turcas de matemáticas (GSM8K-TR 45,6; matemáticas turcas no vistas 88,9), comprensión lectora (XQuAD-tr F1 61,4) y sentido común (ARC-TR, HellaSwag-TR, PIQA-TR, XCOPA tr por encima del base original).
- Capacidad multilingüe limitada a turco e inglés, con mejor rendimiento relativo en turco.
- No soporta tool calling ni function calling (sin entrenamiento de instrucciones).
- No soporta agentes ni razonamiento multi-paso guiado por instrucciones.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No tiene capacidades de visión ni de audio.

## Casos de uso

- Preentrenamiento continuado en turco: el vocabulario ampliado y el checkpoint base permiten partir de un modelo ya adaptado al turco para seguir entrenando con datos propios, evitando reconstruir el tokenizador.
- Fine-tuning supervisado para dominios turcos específicos (legal, sanitario, académico): el modelo parte de un base con buen modelado de lenguaje turco y es el punto de inicio oficial de todos los modelos post-entrenados de ufakzeka-2.
- Investigación sobre tokenización y eficiencia multilingüe: el modelo sirve para estudiar el impacto de sustituir el vocabulario y continuar el preentrenamiento en caracteres por token y bits por byte.
- Evaluación comparativa de modelos pequeños de lenguas de recursos medios: permite replicar los resultados publicados frente a Qwen3.5-2B-Base y Kumru-2B-Base con el mismo código del repositorio de código.
- Generación de texto turco en tareas de continuación controlada (redacción asistida no instructiva, completado de documentos) siempre que no se requiera seguir instrucciones ni seguridad.
- Base para experimentos de destilación o preentrenamiento con mezclas de datos propias, aprovechando los filtros y el trainer publicados en el repositorio de código.
- Referencia para medir contaminación y generalización en benchmarks turcos (el propio autor advierte de solapamiento en HellaSwag-TR).

## Benchmarks y rendimiento

Resultados de ejecuciones greedy en few-shot o puntuación por log-likelihood, sin plantilla de chat, con el tokenizador propio de cada modelo. ± es el semiancho del intervalo de Wilson al 95 %.

| Tarea (formato, elementos) | ufakzeka-2-base | Qwen3.5-2B-Base | Kumru-2B-Base |
|---|---:|---:|---:|
| Parámetros (mil millones, solo texto entre paréntesis) | 1,51 | 2,27 (1,88) | 2,38 |
| Caracteres turcos por token | 4,66 | 3,33 | 4,72 |
| TurkishMMLU test (letter logit, 900) | 44,7 ±3,2 | 44,2 ±3,2 | 20,7 ±2,6 |
| GSM8K-TR test (4-shot, 1.315) | 45,6 ±2,7 | 36,7 ±2,6 | 2,2 ±0,8 |
| Matemáticas turcas no vistas (4-shot, 296 de 300) | 88,9 ±3,6 | 60,5 ±5,5 | 2,0 ±1,7 |
| XQuAD-tr (4-shot, 1.175 respondibles): F1 / EM | 61,4 / 45,9 ±2,8 | 52,2 / 38,6 ±2,8 | 21,2 / 11,7 ±1,8 |
| XQuAD-tr no respondibles con "metinde yok" (300) | 23,0 ±4,7 | 90,7 ±3,3 | 21,7 ±4,6 |
| Bits por byte en documentos de evaluación tr / en / math / code (menor es mejor) | 0,6279 / 0,9890 / 0,4051 / 0,5267 | 0,9790 / 0,9628 / 0,3241 / 0,4494 | no disponible |

Datos adicionales de la model card:

| Tarea | ufakzeka-2-base | Cooldown plano | Qwen3.5-2B-Base |
|---|---:|---:|---:|
| MBPP+ pass@1 | 4,0 % | 23,0 % | 43,4 % |
| HumanEval+ pass@1 | 17,1 % | 29,3 % | 29,3 % |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 3,0 GB de pesos (tamaño del repositorio), más overhead de KV cache y activaciones; se recomienda reservar al menos 4-6 GB.
- En cuantización de 8 bits o 4 bits, la huella de pesos baja aproximadamente a 1,5 GB y 0,75-1 GB respectivamente, aunque el autor no publica cuantizaciones del modelo base.
- GPU recomendadas: cualquier GPU con 6-8 GB o más de VRAM puede ejecutar el modelo en bf16; GPUs profesionales como A100 y H100 son suficientes con holgura y permiten lotes mayores.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090, y también en GPUs de 8 GB en bf16 con contexto moderado.
- Opciones de despliegue: transformers (formato publicado); no hay GGUF del base, por lo que llama.cpp/Ollama no están disponibles para esta variante (los GGUF existen solo para el modelo de chat `ufakai/ufakzeka-2-GGUF`). vLLM y TGI no están documentados específicamente para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Rendimiento clave |
|---|---:|---|---|---|---|
| ufakzeka-2-base | 1,51 mil millones | No disponible | Apache 2.0 | Turco primero, base | GSM8K-TR 45,6; TurkishMMLU 44,7; XQuAD-tr F1 61,4 |
| Qwen/Qwen3.5-2B-Base | 2,27 mil millones (1,88 solo texto) | No disponible | No disponible en la información | Modelo base generalista | GSM8K-TR 36,7; TurkishMMLU 44,2; XQuAD-tr F1 52,2; mejor en código (MBPP+ 43,4) y en responder "no está en el texto" (90,7 %) |
| vngrs/Kumru-2B-Base | 2,38 mil millones | No disponible | No disponible en la información | Base en turco | TurkishMMLU 20,7; GSM8K-TR 2,2; XQuAD-tr F1 21,2 |
| ufakai/ufakzeka-2 (chat) | No disponible | No disponible | Apache 2.0 | Chat/instrucciones | MBPP+ 39,2; HumanEval+ 29,3; "metinde yok" 99,7 % |

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no tiene plantilla de chat ni entrenamiento de preferencias o refuerzo; no debe usarse directamente en productos de cara al usuario.
- Código débil en forma de completado: MBPP+ 4,0 % y HumanEval+ 17,1 %, por debajo del cooldown plano y del Qwen3.5-2B-Base.
- Por debajo del Qwen3.5-2B-Base en todas las tareas de inglés y código evaluadas, en Global-MMLU tr y Belebele, y en reconocer preguntas no respondibles de XQuAD-tr.
- Rara vez indica que una respuesta no está en el texto: solo el 23,0 % de aciertos en XQuAD-tr no respondibles con cuatro ejemplos en el prompt, frente al 90,7 % del base original y el 99,7 % del modelo de chat.
- HellaSwag-TR se solapa con datos de preentrenamiento, por lo que su puntuación no mide generalización.
- Sesgos y alucinaciones propios de modelos entrenados con texto web; no tiene entrenamiento de seguridad.
- Licencia Apache 2.0 sin restricciones comerciales aparentes, pero el espejo comunitario pide citar a los autores originales.
- No hay cuantizaciones GGUF ni plantilla de chat publicadas para esta variante base.

## Enlaces

- [Hugging Face: turkishai/ufakzeka-2-base](https://huggingface.co/turkishai/ufakzeka-2-base)
- [Repositorio original: ufakai/ufakzeka-2-base](https://huggingface.co/ufakai/ufakzeka-2-base)
- [Revisión original](https://huggingface.co/ufakai/ufakzeka-2-base/tree/cc5362653ba9920eed418db871296eadf66fadcf)
- [Modelo de chat: ufakai/ufakzeka-2](https://huggingface.co/ufakai/ufakzeka-2)
- [GGUF del modelo de chat: ufakai/ufakzeka-2-GGUF](https://huggingface.co/ufakai/ufakzeka-2-GGUF)
- [Código: https://github.com/ufakai/ufakzeka-2](https://github.com/ufakai/ufakzeka-2)
- [Paper: https://arxiv.org/abs/2612.39131](https://arxiv.org/abs/2612.39131)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
