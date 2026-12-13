# viswamaicoe/Pictor-27B-4bit

## Resumen

Pictor-27B-4bit es una cuantización a 4 bits del modelo Pictor-27B, desarrollado por CodeImageGen (Wang, Liang, Leng y Zheng) y publicado en el artículo arXiv:2612.02434 sobre generación de imágenes basada en código. Pictor-27B no es un modelo de difusión: recibe un prompt de texto y escribe un programa JavaScript que, al renderizarse en un navegador headless (Chrome), produce la imagen. Esta versión cuantizada, publicada por el usuario viswamaicoe, reduce el peso de 50 GiB a 16,7 GiB para que quepa en una sola máquina pequeña (una DGX Spark) y pueda servirse con vLLM usando kernels Marlin.

El modelo base es Qwen3.8-27B, un transformer de 64 capas con atención completa y atención lineal, del que se conservan 26.895.998.464 parámetros. La cuantización es GPTQ de 4 bits por peso (redondeo al más cercano, simétrico, grupos de 128, sin datos de calibración), aplicada a las proyecciones de atención, atención lineal y MLP de las 64 capas decodificadoras; embeddings, cabeza de salida, normas y los pequeños parámetros de atención lineal se mantienen en fp16. La cabeza MTP opcional del original (decodificación especulativa) no está incluida.

La relevancia de esta ficha es doble: por un lado, documenta el primer checkpoint cuantizado de Pictor-27B y su rendimiento medido con y sin la librería de herramientas `pictor-toolkit`; por otro, muestra un paradigma alternativo de generación de imágenes (código ejecutable en lugar de difusión) con un coste de tokens por imagen muy inferior cuando se usa el toolkit (450-492 tokens frente a 3.716-4.054 en solitario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con atención completa y atención lineal, 64 capas decodificadoras |
| Parametros totales | 26.895.998.464 (26,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 14.336 tokens (`max_model_len` en el ejemplo de uso) |
| Tipos de cuantizacion | GPTQ 4 bits por peso, grupos de 128, simétrico, sin calibración; embeddings, cabeza de salida, normas y parámetros pequeños de atención lineal en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato de checkpoint GPTQ), 17,8 GB de repo |

## Arquitectura y entrenamiento

El modelo base Pictor-27B se construye sobre Qwen3.8-27B, un transformer de 64 capas que combina atención completa con atención lineal, y está especializado en generar programas JavaScript que renderizan imágenes. El prompt de sistema del ejemplo de uso exige definir `async function render(stage)` sobre un elemento DOM de 512x512 y prohíbe llamar a servicios de generación de imágenes. No hay datos disponibles en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el artículo de referencia (arXiv:2612.02434) aborda el benchmarking y las recompensas del paradigma de generación de imágenes basada en código.

La cuantización de esta versión concreta se realizó con redondeo al más cercano, simétrico, 4 bits, grupos de 128 y sin datos de calibración, siguiendo el formato de checkpoint GPTQ. Se cuantizaron las proyecciones de atención, atención lineal y MLP de las 64 capas decodificadoras. La cabeza MTP opcional del modelo original, usada para decodificación especulativa, no se incluye en este checkpoint. El autor indica que no se ejecutó una comparación completa de benchmarks contra los pesos fp16; como referencia, el artículo reporta GenEval2 GM 49,5 para fp16 sobre los 800 prompts completos.

## Capacidades

- Generación de código JavaScript a partir de descripciones en lenguaje natural, con la imagen como resultado del renderizado del programa en Chrome headless.
- Generación de imágenes de estilo vectorial/ilustración, no fotorrealistas (el autor lo indica explícitamente).
- Dibujo manual de formas: el modelo puede construir cada elemento de la escena por sí mismo, a un coste de unos 4.000 tokens por imagen.
- Uso de una librería de herramientas externa (`pictor-toolkit`) con 146 objetos predefinidos y una herramienta de escena que coloca objetos para que recuentos, colores y posiciones coincidan con el prompt.
- Conversacional: la model card muestra el uso con plantilla de chat de Qwen y `enable_thinking=False`.
- No se documentan en la información disponible capacidades de tool calling genérico, agentes multi-paso, visión, audio ni multilingüismo más allá del prompt en inglés de los ejemplos.

## Casos de uso

- Generación de ilustraciones vectoriales a partir de texto en pipelines automatizados: el modelo escribe el programa JavaScript y un renderizador lo ejecuta en Chrome headless para producir el PNG, lo que permite integrarlo en flujos por lotes con `generate.py`.
- Prototipado rápido de assets gráficos para interfaces: al devolver código en lugar de píxeles, el resultado es editable y versionable en un repositorio, lo que encaja en equipos de front-end que necesitan ilustraciones reproducibles.
- Despliegue en hardware de gama única: con 16,7 GiB de pesos en 4 bits cabe en una DGX Spark y se sirve con vLLM 0.27.1, lo que permite ofrecer generación de imágenes sin infraestructura de GPU de gran tamaño.
- Servicio de alto rendimiento en lote: el autor mide unos 70-140 tokens de salida por segundo con 16 peticiones simultáneas, aproximadamente 7 segundos por imagen con el toolkit, adecuado para colas de generación por lotes.
- Investigación sobre generación de imágenes basada en código: al ser una cuantización del checkpoint de referencia, sirve para reproducir y comparar el paradigma código-frente-a-difusión con menos VRAM.
- Evaluación de cuantización: útil para estudiar la degradación de un modelo generador de código al pasar de fp16 a 4 bits GPTQ (GenEval2 GM 44,6-49,0 frente a 49,5 en fp16 sobre los 800 prompts).

## Benchmarks y rendimiento

Resultados reportados por el autor sobre este checkpoint, 200 prompts no vistos por fila, una muestra por prompt, juez GenEval2:

| Metrica | Modelo solo | Con toolkit |
|---|---|---|
| GenEval2 GM, cuarto reservado de los 800 prompts | 44,6 | 66,8 (+22,2; IC 95% +15,9 a +28,6) |
| Prompts estilo GenEval2 sobre objetos nuevos de la librería | 58,6 | 68,3 (+9,7; +2,8 a +16,7) |
| Prompts que terminan en imagen | 193 y 195 de 200 | 200 y 200 |
| Tokens de salida por imagen | 4.054 y 3.716 | 450 y 492 |
| Tiempo por imagen, 16 a la vez | ~26 s | ~7 s |

Referencia del modelo fp16 original según el artículo: GenEval2 GM 49,5 sobre los 800 prompts completos. No se ejecutó una comparación completa de benchmarks contra fp16 para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,7 GiB de pesos en 4 bits, más overhead de KV cache y activaciones; el autor lo valida en una DGX Spark (memoria unificada), por lo que en GPU discreta conviene prever al menos 20-24 GiB.
- GPU recomendadas: DGX Spark (validada por el autor); por tamaño, encaja en A100 40 GB, L40S, RTX 4090 24 GB y RTX 5090. No se documenta su funcionamiento en GPUs de 16 GB.
- Cabe en consumer GPU: sí, en RTX 4090/5090 de 24 GB o superiores, siempre que se ajuste el contexto a 14.336 tokens y se controle el tamaño de lote.
- Opciones de despliegue: vLLM 0.27.1 con torch 2.13 y kernels Marlin (probado por el autor); el formato GPTQ permite otros backends compatibles, pero no se documentan en la información disponible. Para el pipeline completo se usa el renderizador del repositorio de código y `generate.py`.
- Latencia y throughput: ~12 tokens de salida por segundo con una imagen; 70-140 tokens por segundo con 16 peticiones simultáneas; ~26 s por imagen en solitario y ~7 s con el toolkit a 16 en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pictor-27B-4bit (este) | 26,9 B | 14.336 | Código JS renderizado | Apache-2.0 | Hugging Face, 0 descargas |
| Pictor-27B (fp16) | 27 B aprox. | no disponible | Código JS renderizado | Apache-2.0 | Hugging Face (CodeImageGen) |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | LLM de texto | Apache-2.0 (según la model card) | Hugging Face |

No se dispone en la información proporcionada de resultados comparativos con modelos de difusión (Stable Diffusion, FLUX, etc.) ni con otros generadores de imágenes basados en código; esa comparación no está disponible.

## Limitaciones y advertencias

- Las imágenes son ilustraciones de estilo vectorial, no fotografías; el autor lo advierte explícitamente.
- La mejora con el toolkit solo está demostrada en prompts compuestos por objetos de la librería; en escenas de forma libre no se ha demostrado que el toolkit sea mejor que el modelo solo.
- La cuantización a 4 bits puede degradar la calidad del código generado; el autor no ejecutó una comparación completa contra fp16 y solo aporta datos parciales (44,6-49,0 frente a 49,5 en GenEval2 GM).
- No se incluye la cabeza MTP de decodificación especulativa del original, por lo que se pierde esa optimización de latencia.
- Riesgo de alucinación en el código: el programa puede no renderizar correctamente o fallar en tiempo de ejecución; el pipeline del toolkit repara o aplica fallback cuando un programa falla, pero el modelo en solitario no tiene esa garantía.
- Sin datos sobre sesgos, cobertura idiomática ni comportamiento fuera del inglés de los ejemplos; los idiomas soportados figuran como no disponibles.
- La licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada de Pictor-27B y de Qwen3.8-27B conviene conservar los avisos de atribución correspondientes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de esta cuantización.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/viswamaicoe/Pictor-27B-4bit
- Modelo base Pictor-27B: https://huggingface.co/CodeImageGen/Pictor-27B
- Artículo de referencia: arXiv:2612.02434, "Code-based Image Generation: Benchmarking, Baselines, and Improved Rewards" (Wang, Liang, Leng, Zheng, 2026)
- Repositorio de código con `pictor-toolkit`, renderizador, `generate.py` y `quantize_int4.py`: no disponible la URL exacta en la información proporcionada
