# Sentovara/OMQ-8.1B

## Resumen

OMQ-8.1B es un modelo de lenguaje de 8.100 millones de parametros construido mediante "model stitching" (ensamblaje de bloques) a partir de tres modelos base de 7B: OLMo-2-1124-7B, Mistral-7B-v0.3 y Qwen2.5-7B. Lo desarrolla Sentovara, liderado por Jonathan Harriss, siguiendo la receta Frankenstein: se concatenan bloques de capas de distintas familias de modelos y se conectan mediante "juntas" (joints) calculadas de forma cerrada, sin ningun paso de entrenamiento y sin modificar los pesos originales de los donantes.

El modelo ocupa 16,3 GB en disco y consta de tres bloques: las 10 primeras capas (mas los embeddings de entrada) de OLMo, 16 capas intermedias (8 a 23) de Mistral y las 7 ultimas capas (21 a 27, mas la cabeza de salida) de Qwen. Las dos juntas que los unen son una matriz y un offset cada una, calculadas a partir de 20.000 frases de WikiText-2.

Es relevante como demostracion experimental de que es posible combinar familias de modelos heterogeneas sin entrenamiento, aunque su rendimiento queda por debajo de cada donante individual en los benchmarks publicados y carece de instruction tuning, lo que lo situa como una prueba de concepto de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only ensamblado por stitching de bloques de tres familias (OLMo-2, Mistral, Qwen2.5) con juntas calculadas |
| Parametros totales | 8.100 millones (8,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las juntas se calcularon con frases de hasta 64 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (cada bloque conserva los pesos y la licencia Apache 2.0 de su donante) |
| Formato de pesos | Safetensors (repo de 16,3 GB) |

## Arquitectura y entrenamiento

OMQ-8.1B es un transformer decoder-only compuesto por tres bloques secuenciales extraidos de modelos distintos:

| Bloque | Donante | Capas tomadas | Parametros | Cuota |
|---|---|---|---|---|
| 1 | allenai/OLMo-2-1124-7B | 10 de 32 (capas 0-9) + embeddings de entrada | 2,43B | 30% |
| 2 | mistralai/Mistral-7B-v0.3 | 16 de 32 (capas 8-23) | 3,49B | 43% |
| 3 | Qwen/Qwen2.5-7B | 7 de 28 (capas 21-27) + cabeza de salida | 2,18B | 27% |

Cada junta entre bloques es una matriz y un offset calculados en un unico paso de forma cerrada, sin entrenamiento y sin alterar los pesos de los donantes. Las juntas se calcularon con 20.000 frases de WikiText-2; sobre texto no visto, la senal de salida de cada junta coincide con la del siguiente donante con coseno 0,70 y 0,78. El texto entra por el tokenizador de OLMo y sale con el vocabulario de Qwen.

No hubo RLHF, DPO ni instruction tuning. Se probaron otros dos trios con la misma receta: Granite/Mistral/Qwen obtuvo 80,7% y Granite/OLMo/Qwen 72,5% en la comprobacion del proyecto, frente al 82,8% de OMQ, lo que indica que la asignacion de donantes a cada posicion importa.

## Capacidades

- Generacion de texto en ingles fluido.
- Retencion de hechos simples ("The capital of France is" -> "Paris..."; "Two plus two equals" -> "four"; "Water is made of hydrogen and" -> "oxygen").
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Sin modo de razonamiento (thinking) ni capacidades de vision o audio.
- Multilingue limitado al ingles.
- No tiene instruction tuning: responde como modelo base, no como asistente.

## Casos de uso

- Investigacion sobre model stitching: sirve como referencia reproducible para estudiar la combinacion de familias de modelos sin entrenamiento, con scripts de construccion disponibles en el repositorio Frankenstein.
- Experimentos academicos de composicion de modelos: permite analizar el efecto de la posicion de cada donante (lectura, capa intermedia, escritura) comparando los tres trios documentados.
- Prototipado de pipelines de ensamblaje de modelos: util para validar tecnicas de juntas en forma cerrada antes de aplicarlas a modelos mayores.
- Evaluacion comparativa de tokenizadores y espacios de representacion: al entrar por el tokenizador de OLMo y salir por el vocabulario de Qwen, permite estudiar la compatibilidad entre espacios latentes.
- Demostraciones educativas de arquitecturas transformer: su construccion por bloques hace visible el papel de cada tramo de capas.
- Pruebas de concepto de reduccion de coste de entrenamiento: ilustra que se puede obtener un modelo funcional sin ningun paso de gradiente, aunque con perdida de rendimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados con las mismas preguntas que Frankenstein):

| Test | OMQ | Control sin informacion | Azar | Frankenstein (10 familias) | Donantes individuales |
|---|---|---|---|---|---|
| ARC-Easy (500 preguntas) | 70,2% | 24,8% | 25% | 47,8% | 76,6% - 80,8% |
| PIQA (500 preguntas) | 68,0% | 51,6% | 50% | 63,2% | 77,0% - 80,0% |
| Comprobacion del proyecto (600 preguntas) | 82,8% | 60,5% | 50% | 75,7% | 91,7% - 94,7% |

OMQ supera a Frankenstein (diez familias) pero queda por debajo de cada uno de sus tres donantes por separado. La incertidumbre en 500-600 preguntas es de aproximadamente dos puntos. Al recargar el modelo desde los archivos guardados se obtuvieron 496 de 600 frente a 497 de 600 del modelo recien construido.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para cargar el modelo en precision completa (indicado en la model card).
- GPU recomendadas: A100 40GB/80GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) si el margen de 20 GB es suficiente en la practica.
- No cabe en GPUs consumer de 8-16 GB sin cuantizacion, y no se documentan opciones de cuantizacion.
- Despliegue: no usa `AutoModel`; requiere el cargador `frankenstein` incluido en el repositorio (`fv.load(folder)`) con torch, transformers y safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la generacion es lenta porque el texto se relee por los tres bloques para cada token nuevo; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ARC-Easy | PIQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OMQ-8.1B | 8,1B | No disponible | 70,2% | 68,0% | Apache 2.0 | Hugging Face |
| OLMo-2-1124-7B (donante) | 7B | No disponible | 76,6% - 80,8% (rango de donantes) | 77,0% - 80,0% (rango de donantes) | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 (donante) | 7B | No disponible | Incluido en el rango anterior | Incluido en el rango anterior | Apache 2.0 | Hugging Face |
| Qwen2.5-7B (donante) | 7B | No disponible | Incluido en el rango anterior | Incluido en el rango anterior | Apache 2.0 | Hugging Face |
| Frankenstein (10 familias) | No disponible | No disponible | 47,8% | 63,2% | No disponible | Hugging Face (Sentovara) |

Los tres donantes rinden por encima de OMQ en ambos benchmarks; OMQ solo supera a Frankenstein, el experimento previo de la misma receta con diez familias y nueve juntas.

## Limitaciones y advertencias

- Rendimiento inferior a cualquiera de sus tres donantes individuales en ARC-Easy y PIQA.
- Sin instruction tuning: no sigue instrucciones ni mantiene formato de asistente.
- Se repite en salidas largas.
- Las juntas se calcularon con frases de hasta 64 tokens; el comportamiento con contextos largos no esta validado.
- Solo ingles.
- Generacion lenta por la relectura de los tres bloques en cada token.
- No carga con `AutoModel`; requiere el cargador propio del repositorio, lo que complica la integracion en stacks estandar.
- Riesgo de alucinacion propio de un modelo base sin alineacion; no se han publicado evaluaciones de sesgos.
- Resultados de una sola ejecucion con incertidumbre de unos dos puntos en 500-600 preguntas.
- Licencia Apache 2.0 en el conjunto, pero cada bloque conserva los pesos y la licencia de su donante; revisar `LICENSE` y `NOTICE`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/OMQ-8.1B
- Receta Frankenstein: https://huggingface.co/Sentovara/Frankenstein
- Metodo completo (write-up): https://huggingface.co/Sentovara/Frankenstein/blob/main/WRITEUP.md
- Scripts de construccion: https://huggingface.co/Sentovara/Frankenstein/tree/main/code
- Donante OLMo-2-1124-7B: https://huggingface.co/allenai/OLMo-2-1124-7B
- Donante Mistral-7B-v0.3: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Donante Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
