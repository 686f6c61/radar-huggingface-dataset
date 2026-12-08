# Sentovara/OMQ-8.1B

## Resumen

OMQ-8.1B es un modelo de lenguaje de 8.100 millones de parametros construido mediante *model stitching* (ensamblaje de bloques) a partir de tres modelos donantes de la familia de 7B: allenai/OLMo-2-1124-7B, mistralai/Mistral-7B-v0.3 y Qwen/Qwen2.5-7B. Lo desarrolla Sentovara, con Jonathan Harriss al frente, aplicando la receta "Frankenstein": se toman bloques de capas de cada donante y se conectan mediante uniones calculadas en forma cerrada, sin ningun paso de entrenamiento y sin modificar ningun peso original.

El modelo resuelve un problema de investigacion: demostrar que es posible ensamblar un LM funcional a partir de familias distintas con solo dos uniones (una matriz y un offset cada una, calculadas sobre 20.000 frases de WikiText-2), en lugar de las nueve uniones de la receta original. La relevancia es metodologica: explora los limites del *zero-training stitching* y mide cuanto rendimiento se pierde al reducir el numero de uniones.

Arquitectura transformer densa (no MoE) de 8.1B parametros, con 33 capas efectivas: 10 de OLMo-2 (capas 0-9 mas embeddings de entrada), 16 de Mistral-7B-v0.3 (capas 8-23) y 7 de Qwen2.5-7B (capas 21-27 mas cabeza de salida). El texto entra por el tokenizer de OLMo y sale por el vocabulario de Qwen. El modelo pesa 16,3 GB en disco y requiere un loader propio; no carga con `AutoModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso ensamblado por *model stitching* (10 capas OLMo-2 + 16 capas Mistral-7B-v0.3 + 7 capas Qwen2.5-7B) |
| Parametros totales | 8.100 millones |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (las uniones se calcularon sobre frases de hasta 64 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,3 GB); requiere loader propio `frankenstein.py`, no compatible con `AutoModel` |

## Arquitectura y entrenamiento

OMQ-8.1B es un transformer denso formado por concatenacion de bloques de tres modelos distintos. El bloque de entrada (capas 0-9 de OLMo-2-1124-7B, 2,43B parametros, 30% del total) procesa el texto con el tokenizer de OLMo. El bloque central (capas 8-23 de Mistral-7B-v0.3, 3,49B parametros, 43%) ocupa la parte media. El bloque de salida (capas 21-27 de Qwen2.5-7B mas su cabeza de salida, 2,18B parametros, 27%) genera la respuesta en el vocabulario de Qwen. Los tres bloques conservan sus pesos originales intactos.

La innovacion tecnica son las dos uniones que conectan los bloques: cada una es una matriz mas un offset calculados en un unico paso en forma cerrada a partir de 20.000 frases de WikiText-2. No se ejecuto ningun paso de entrenamiento ni se modifico ningun peso donante. Sobre texto no visto, las uniones alcanzan una similitud coseno de 0,70 y 0,78 con la senal propia del siguiente donante. La receta original Frankenstein usaba nueve uniones sobre diez familias; OMQ reduce a dos uniones sobre tres familias, lo que segun el autor implica perder menos rendimiento. El autor reporta que la eleccion del donante en cada posicion importa: otros dos trios (Granite/Mistral/Qwen y Granite/OLMo/Qwen) puntuaron mas bajo en la comprobacion del proyecto (80,7% y 72,5% frente a 82,8%).

## Capacidades

- Generacion de texto fluido en ingles.
- Retencion de hechos simples: "The capital of France is" produce "Paris, which is also the largest city in the country."; "Two plus two equals" produce "four."; "Water is made of hydrogen and" produce "oxygen.".
- Sin *instruction tuning*: no sigue instrucciones ni mantiene formato conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Generacion lenta: el texto se relee por los tres bloques para cada token nuevo.

## Casos de uso

- Investigacion sobre *model stitching*: sirve como caso de estudio reproducible para medir la perdida de rendimiento al reducir el numero de uniones entre familias de modelos; el codigo de construccion esta publicado en el repositorio Frankenstein.
- Experimentos de ensamblaje de modelos: permite a un investigador partir de tres donantes Apache 2.0 y replicar el pipeline con el loader incluido, comparando variantes de trios.
- Docencia sobre arquitecturas transformer: ilustra de forma tangible como se componen capas, embeddings y cabezas de salida de modelos distintos y que papel juega cada bloque.
- Pruebas de completado de texto corto en ingles: adecuado para tareas de continuacion de frases y verificacion de hechos simples en entornos controlados.
- Benchmark de referencia para metodos *zero-training*: sus resultados en ARC-Easy, PIQA y la comprobacion del proyecto permiten comparar futuras tecnicas de stitching sin entrenamiento.
- Validacion de infraestructura de inferencia no estandar: util para probar pipelines que no dependen de `AutoModel` y que requieren cargar pesos safetensors con un loader a medida.

## Benchmarks y rendimiento

Resultados publicados por el autor, sobre las mismas preguntas que Frankenstein:

| Test | OMQ | Control sin informacion | Azar | Frankenstein (diez familias) | Los tres donantes por separado |
|---|---|---|---|---|---|
| ARC-Easy (500 preguntas) | 70,2% | 24,8% | 25% | 47,8% | 76,6% a 80,8% |
| PIQA (500 preguntas) | 68,0% | 51,6% | 50% | 63,2% | 77,0% a 80,0% |
| Comprobacion del proyecto (600 preguntas) | 82,8% | 60,5% | 50% | 75,7% | 91,7% a 94,7% |

El autor advierte que cada resultado proviene de una sola ejecucion y que las puntuaciones sobre 500 o 600 preguntas conllevan una incertidumbre de unos dos puntos. Un modelo recargado desde los ficheros guardados puntua dentro de una pregunta del modelo recien construido (496 frente a 497 de 600). OMQ queda por debajo de cada uno de sus donantes y por encima de Frankenstein.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en GPU para cargar el modelo en precision nativa (16,3 GB de pesos mas overhead).
- GPU recomendadas: A100 40/80 GB, H100, L40S; cualquier GPU con 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o RTX 5090 (24 GB o mas), segun el requisito de ~20 GB indicado por el autor.
- Opciones de despliegue: solo el loader propio `frankenstein.py` incluido en el repositorio (requiere torch, transformers y safetensors); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: generacion lenta por diseno, ya que el texto se relee por los tres bloques para cada token nuevo; no se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ARC-Easy / PIQA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMQ-8.1B | 8,1B | no disponible | 70,2% / 68,0% | Apache 2.0 | Hugging Face, loader propio |
| Qwen2.5-7B (donante) | 7,6B | no disponible en la informacion | 76,6% a 80,8% / 77,0% a 80,0% (rango de los tres donantes) | Apache 2.0 | Hugging Face, ecosistema estandar |
| Mistral-7B-v0.3 (donante) | 7,2B | no disponible en la informacion | 76,6% a 80,8% / 77,0% a 80,0% (rango de los tres donantes) | Apache 2.0 | Hugging Face, ecosistema estandar |
| OLMo-2-1124-7B (donante) | 7B | no disponible en la informacion | 76,6% a 80,8% / 77,0% a 80,0% (rango de los tres donantes) | Apache 2.0 | Hugging Face, ecosistema estandar |
| Frankenstein (diez familias) | no disponible | no disponible | 47,8% / 63,2% | no disponible | Hugging Face (Sentovara/Frankenstein) |

Los rangos de rendimiento de los donantes se presentan agregados en la model card; no se desglosan por modelo individual.

## Limitaciones y advertencias

- No ha recibido *instruction tuning*: no sigue instrucciones ni mantiene dialogos; solo completa texto.
- Se repite en salidas largas, segun reconoce el autor.
- Las uniones se calcularon sobre frases de hasta 64 tokens, lo que limita la fiabilidad en contextos mas largos.
- Generacion lenta por el paso del texto por los tres bloques en cada token.
- Solo soporta ingles.
- No carga con `AutoModel`; requiere el loader del repositorio, lo que complica su integracion en pipelines estandar.
- Riesgo de alucinacion no evaluado de forma especifica; el modelo retiene hechos simples pero no hay medicion sistematica de veracidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Los resultados de benchmarks provienen de una sola ejecucion con incertidumbre de unos dos puntos; no deben tratarse como cifras estables.
- Licencia Apache 2.0, pero cada bloque donante conserva su licencia Apache 2.0 original; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El modelo puntua por debajo de cada uno de sus donantes, por lo que no es una alternativa practica a los modelos originales para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/OMQ-8.1B
- Receta Frankenstein: https://huggingface.co/Sentovara/Frankenstein
- Metodo completo (write-up): https://huggingface.co/Sentovara/Frankenstein/blob/main/WRITEUP.md
- Scripts de construccion: https://huggingface.co/Sentovara/Frankenstein/tree/main/code
- Donante OLMo-2-1124-7B: https://huggingface.co/allenai/OLMo-2-1124-7B
- Donante Mistral-7B-v0.3: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Donante Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
