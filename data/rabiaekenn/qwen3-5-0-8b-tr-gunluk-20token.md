# rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token

## Resumen

El modelo `rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token` es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario rabiaekenn, cuyo objetivo es ampliar el vocabulario del tokenizer con 20 palabras del turco coloquial extraídas de RE-64K y seleccionadas por su frecuencia en textos de Twitter y Ekşi Sözlük. La propuesta no busca mejorar el razonamiento ni el conocimiento del modelo, sino reducir la fragmentación de palabras turcas cotidianas en múltiples subtokens, un problema habitual en tokenizers entrenados predominantemente con corpus en ingles.

El modelo conserva la arquitectura del Qwen3.5-0.8B original (familia `qwen3_5_text`, transformer decoder-only) con 752.393.024 parametros reales en safetensors, y anade los nuevos tokens mediante una cadena de merge en lugar de `add_tokens`, inicializando sus embeddings con la media de los embeddings de los fragmentos originales (FVT), congelando el resto del modelo durante el warmup y aplicando despues un SFT sobre datos de Atlas mezclando ejemplos con y sin los nuevos tokens.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion sobre tokenizacion multilingue, con 0 descargas y 0 likes en el momento de la consulta, y con resultados mixtos segun la propia model card (60 de 62 usos correctos en continuacion de texto estilo tweet/Ekşi, pero solo 2 de 3 en conversacion y sin mejora en la tasa de acierto en primera prediccion). No dispone de licencia declarada ni de pipeline definido, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo con safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 1,5 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Fecha de creacion | 2026-12-04 |
| Fecha de actualizacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo parte del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 orientada a texto. Sobre esa base, el autor realiza una modificacion del tokenizer: anade 20 palabras del turco coloquial (fenerbahçe, galatasaray, şampiyon, falan, öyle, türkiye, ülkenin, senin, bunlar, muhtemelen, akp, sene, ediyorum, avrupa, tane, istanbul, maaş, adamlar, neredeyse, belki) seleccionadas de RE-64K por su alta frecuencia en tweets y Ekşi Sözlük y por quedar fragmentadas en varios subtokens en el tokenizer original de Qwen. Los tokens se incorporan como cadena de merge, no con `add_tokens`.

El proceso de entrenamiento tiene tres fases: (1) inicializacion FVT, donde el embedding de cada nuevo token se inicializa con la media de los embeddings de los fragmentos que lo componian; (2) warmup con el resto del modelo congelado, entrenando solo los embeddings de los nuevos tokens; (3) SFT sobre datos de Atlas, mezclando ejemplos que contienen y que no contienen los nuevos tokens para evitar el olvido catastrofico. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO. La model card reporta que la probabilidad asignada a estas palabras al leerlas es aproximadamente 10 veces mayor que en el modelo original, mientras que la tasa de acierto en primera prediccion no cambia y el comportamiento en ingles se mantiene estable en numero de tokens y predicciones.

## Capacidades

- Generacion de texto en turco e ingles, heredadas del Qwen3.5-0.8B base.
- Tokenizacion mejorada de 20 palabras del turco coloquial, con uso efectivo del nuevo token en el 60 de 62 casos medidos en continuacion de texto estilo tweet/Ekşi.
- Mayor probabilidad asignada a esas palabras al leerlas (aproximadamente 10 veces superior al modelo original).
- Capacidad de continuacion de texto conversacional y de estilo foro/red social.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a tr y en segun los tags del repositorio.

## Casos de uso

- Analisis de sentimiento en redes sociales turcas: el modelo puede procesar tweets y comentarios de Ekşi Sözlük con una tokenizacion mas eficiente de palabras coloquiales como "falan", "öyle" o "belki", reduciendo el numero de tokens por frase y, con ello, el coste de inferencia en pipelines de clasificacion a gran escala.
- Moderacion de contenido en plataformas turcoparlantes: al reconocer mejor terminos como "akp" o "şampiyon" como unidades, el modelo facilita la deteccion de temas politicos y deportivos en comentarios, aunque con las reservas de precision que se detallan en limitaciones.
- Generacion de respuestas en foros y comunidades: para tareas de continuacion de hilos al estilo Ekşi Sözlük, el modelo muestra su mejor comportamiento (60 de 62 usos correctos del nuevo token), por lo que encaja en asistentes de redaccion de respuestas informales.
- Investigacion sobre tokenizacion multilingue: sirve como caso de estudio reproducible para comparar estrategias de extension de vocabulario (FVT + warmup + SFT) frente a `add_tokens` ingenuo en modelos pequenos.
- Prototipado de bajo coste en turco: con 752 millones de parametros y safetensors de 1,5 GB, permite experimentar en una unica GPU consumer para tareas de generacion de texto informal sin requisitos de infraestructura elevados.
- Evaluacion de olvido catastrofico: el modelo documenta explicitamente el efecto de mezclar ejemplos con y sin los nuevos tokens durante el SFT, lo que lo hace util como referencia para disenar recetas de fine-tuning que preserven el comportamiento del modelo base en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas internas del experimento de tokenizacion:

| Metrica | Resultado reportado |
|---|---|
| Uso del nuevo token en continuacion de texto (150 tweets/Ekşi no vistos) | 60 de 62 apariciones |
| Incremento de probabilidad al leer las palabras objetivo | Aproximadamente 10x frente al original |
| Cambio en tasa de acierto en primera prediccion | Sin cambios |
| Efecto en ingles (numero de tokens y predicciones) | Sin cambios |
| Uso del nuevo token en conversacion (8 ejemplos manuales) | 2 de 3 apariciones en minuscula |
| Palabras bien aprendidas | falan, sene, ülkenin, ediyorum |
| Palabras por debajo del original | akp, fenerbahçe, avrupa |
| Palabras no aprendidas | muhtemelen, neredeyse, maaş |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,8-1 GB de pesos; en 4 bits, alrededor de 0,4-0,5 GB. No se publican ficheros GGUF en el repositorio, por lo que habria que generarlos a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060) es suficiente en fp16 para contextos moderados; para mayor throughput, A100 o H100 no aportan ventaja significativa a este tamano salvo en despliegues por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers con el tokenizer y los safetensors del repositorio; vLLM y TGI requeririan verificar compatibilidad con la arquitectura `qwen3_5_text` y con el tokenizer modificado; llama.cpp y Ollama requeririan conversion previa a GGUF, no disponible en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token | 752.393.024 | No disponible | tr, en | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-0.8B (base) | No disponible en la informacion | No disponible | No disponible | No disponible | Hugging Face |
| Otros ajustes turcos de Qwen3.5-0.8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico contraste documentado es frente al modelo base, donde el ajuste mejora la tokenizacion de 20 palabras coloquiales pero no la tasa de acierto en primera prediccion y mantiene el comportamiento en ingles.

## Limitaciones y advertencias

- La mejora se limita a 20 palabras concretas del turco coloquial; no implica una mejora general del modelo en turco ni en otras tareas.
- El resultado de 60 de 62 usos correctos se midio en continuacion de texto estilo tweet/Ekşi; en conversacion el uso baja drasticamente (2 de 3 apariciones en minuscula en 8 ejemplos manuales), por lo que la metrica automatica sobreestima el rendimiento real en chat.
- Las palabras que el modelo tiende a escribir en mayuscula (Fenerbahçe, İstanbul, Türkiye, Avrupa) no activan el nuevo token, que esta en minuscula, lo que anula la mejora en esos casos.
- Palabras poco frecuentes en el entrenamiento (muhtemelen, neredeyse, maaş) no se aprendieron.
- El modelo base ya presenta alucinaciones; el ajuste no las corrige y en algunos ejemplos manuales el modelo ajustado da respuestas mas cortas y, en 2 de 8 casos, fuera de tema.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; ademas, la licencia del modelo base Qwen3.5-0.8B condiciona cualquier redistribucion.
- No se documentan sesgos especificos, pero al entrenar sobre tweets y Ekşi Sözlük es previsible la presencia de sesgos propios de esas fuentes, incluyendo terminologia politica ("akp") y deportiva.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline definido ni cuantizaciones publicadas, lo que reduce su madurez para produccion.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre el numero de tokens de entrenamiento, lo que dificulta evaluar el olvido catastrofico fuera de las pruebas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
