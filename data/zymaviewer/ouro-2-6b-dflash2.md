# zyMaViewer/Ouro-2.6B-DFlash2

## Resumen

Ouro-2.6B-DFlash2 es un modelo borrador (draft model) de decodificación especulativa entrenado específicamente para acelerar la inferencia del modelo recurrente ByteDance/Ouro-2.6B. Lo publica el usuario zyMaViewer junto con el código LoopAhead, un trabajo académico que propone decodificación especulativa guiada por previsión para transformers con bucles. No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica en profundidad.

Técnicamente es una red de cinco capas y 2048 dimensiones ocultas que comparte los embeddings de tokens y la cabeza de lenguaje del objetivo. Tras un token ancla, propone siete tokens en paralelo (bloque de tamaño 8) que el objetivo, con 4 bucles y 192 capas desplegadas, valida. Con 314.156.288 parámetros y pesos BF16 de 0,628 GB, el checkpoint es muy ligero y está pensado para cargarse junto al modelo objetivo en SGLang.

Su relevancia es práctica: los transformers recurrentes y con bucles son costosos de decodificar porque cada token exige múltiples pasadas por la misma pila de capas, y este borrador recupera parte de ese coste. La model card reporta una aceleración media de 3,37× sobre decodificación autorregresiva en cinco benchmarks, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Draft de decodificación especulativa DFlash2 sobre transformer recurrente con bucles (looped transformer); 5 capas, hidden size 2048 |
| Parámetros totales | 314.156.288 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; en evaluación se usan límites de generación/contexto de 1.024/2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), 0,628 GB |

## Arquitectura y entrenamiento

El borrador es una red de cinco capas con tamaño oculto 2048 que se apoya en el modelo objetivo Ouro-2.6B, un transformer recurrente con bucles (4 bucles, 192 capas desplegadas). Comparte con el objetivo los embeddings de tokens y la cabeza de lenguaje, y captura cinco capas de características del decodificador (índices cero-based 1, 48, 95, 142 y 189). Usa convolución con kernel 2 y tamaño de grupo 16, y un selector de candidatos de rango 256 con top-k 16. El bloque de decodificación es de tamaño 8: un token ancla más siete propuestas en paralelo.

El entrenamiento parte de un objetivo congelado que genera continuaciones para 20.000 prompts de entrenamiento y 256 prompts de validación disjuntos, extraídos de Alpaca, CodeAlpaca y el split de entrenamiento de GSM8K; las respuestas fuente se descartan. La generación usa temperatura 0, semilla 1234, EOS normal y límites de 1.024/2.048 tokens. SpecForge entrena el borrador durante 16.000 actualizaciones AdamW con batch efectivo 8, learning rate 0,0006, 4% de warmup, clipping de gradiente 1,0 y 512 anclas. El objetivo combina la pérdida de tokens `lk_lambda`, la pérdida del selector (coeficiente 1) y la ponderación D-PACE (alpha 0,5). La validación cada 1.000 actualizaciones selecciona el paso 15.000 por máximo `eval/simulated_acc_len`.

## Capacidades

- Propuesta de tokens especulativos: genera siete tokens candidatos en paralelo tras un token ancla para que el modelo objetivo los verifique.
- Aceleración de inferencia de modelos recurrentes: diseñado para el objetivo Ouro-2.6B con 4 bucles y 192 capas desplegadas.
- Integración con SGLang: la model card incluye un ejemplo de servicio que registra el objetivo recurrente y el borrador, captura las cinco capas de características y usa verificación nativa de SGLang y CUDA Graph.
- Compartición de vocabulario: reutiliza embeddings y cabeza de lenguaje del objetivo, lo que reduce el tamaño del checkpoint.
- No realiza generación autónoma ni tool calling por sí mismo; su salida depende siempre de la verificación del objetivo.
- Capacidades multilingües: solo inglés según la model card.

## Casos de uso

- Servicio de inferencia de Ouro-2.6B con baja latencia: cargar el borrador junto al objetivo en SGLang para reducir el tiempo por token en tareas de generación de código, donde la model card reporta 3,92× de aceleración en HumanEval+.
- Despliegue en GPUs de consumo: el borrador ocupa 0,628 GB en BF16 y la evaluación se realizó en una RTX 3090, por lo que es viable en hardware de gama alta de consumo junto al objetivo.
- Razonamiento matemático interactivo: con 2,41× en MATH500 y 3,65× en GSM8K, adecuado para asistentes que resuelven problemas paso a paso y necesitan respuestas rápidas.
- Evaluación de razonamiento multi-paso: 3,42× en BBH permite usar el modelo en pipelines de evaluación de agentes con muchas llamadas secuenciales.
- Generación de código en producción: 3,44× en MBPP+ lo hace útil en asistentes de autocompletado o revisión de código donde el throughput importa.
- Investigación sobre decodificación especulativa en transformers con bucles: el checkpoint y el código LoopAhead permiten reproducir y extender el método con los mismos datos y receta de entrenamiento.
- Prototipado de sistemas de decodificación especulativa: sirve como referencia para adaptar DFlash2 a otros objetivos recurrentes, ya que la receta de entrenamiento y el código están publicados.

## Benchmarks y rendimiento

Evaluación con decodificación greedy en RTX 3090, EOS normal y paradas por tarea, límites de generación/contexto de 1.024/2.048. HumanEval+ usa 164 prompts; el resto, 128. La referencia autorregresiva usa cinco prompts en el mismo backend y GPU. Speedup y MAT promediados por igual entre tareas; MAT es tokens decodificados dividido por pasos de verificación.

| Benchmark | Speedup sobre AR | MAT |
|---|---:|---:|
| HumanEval+ | 3,92× | 5,12 |
| MBPP+ | 3,44× | 4,36 |
| MATH500 | 2,41× | 2,70 |
| BBH | 3,42× | 4,55 |
| GSM8K | 3,65× | 4,71 |
| Media | 3,37× | 4,29 |

## Requisitos de hardware

- VRAM del borrador: 0,628 GB en BF16; hay que sumar la del objetivo Ouro-2.6B, que no se detalla en la información disponible.
- GPU de referencia en la evaluación: RTX 3090, por lo que el conjunto borrador más objetivo cabe en una GPU de consumo de gama alta.
- GPU recomendadas: RTX 3090 o superior para reproducir los resultados; A100/H100 para mayor throughput en producción, aunque no se aportan cifras específicas para estas.
- Despliegue: SGLang, con el ejemplo `examples/dflash2/serve.py` y el perfil `ouro-2.6b`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo los speedups relativos de la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-DFlash2 | 314 M (borrador) | no disponible (eval. 2.048) | Draft especulativo para Ouro-2.6B | Apache 2.0 | Hugging Face |
| ByteDance/Ouro-2.6B | no disponible | no disponible | Modelo objetivo recurrente | no disponible | Hugging Face |
| DFlash2 (Inco AI) | no disponible | no disponible | Método de drafting paralelo | no disponible | Blog y código |

No se dispone de datos de otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo independiente: sin el objetivo Ouro-2.6B no produce salida útil.
- Solo inglés según la model card; no se declara soporte multilingüe.
- Entrenado con datos de Alpaca, CodeAlpaca y GSM8K, lo que puede sesgar las propuestas hacia esos dominios y reducir la aceleración fuera de ellos.
- El rendimiento reportado se midió en RTX 3090 con decodificación greedy y límites concretos de 1.024/2.048 tokens; puede variar en otro hardware o configuraciones de muestreo.
- Riesgo de alucinación: las propuestas del borrador las verifica el objetivo, pero una verificación laxa o un uso incorrecto del pipeline podría degradar la calidad.
- Dependencia de SGLang y de la captura de las cinco capas de características; no hay soporte documentado para otros motores de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zyMaViewer/Ouro-2.6B-DFlash2
- Modelo objetivo: https://huggingface.co/ByteDance/Ouro-2.6B
- Paper: https://arxiv.org/abs/2611.40037
- Código LoopAhead: https://github.com/whucs21Mzy/loopahead
- Guía de entrenamiento DFlash2: https://github.com/whucs21Mzy/loopahead/blob/main/docs/dflash2.md
- Ejemplo de servicio SGLang: https://github.com/whucs21Mzy/loopahead/tree/main/examples/dflash2
- Blog DFlash 2 (Inco AI): https://inco.ai/blog/dflash2/
