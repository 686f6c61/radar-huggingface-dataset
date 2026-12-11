# Omega-Factory/Granite-4.2-30B-Turbo-GGUF

## Resumen

Granite-4.2-30B-Turbo-GGUF es una distribucion cuantizada y estructuralmente podada del modelo denso ibm-granite/granite-4.2-30b de IBM, publicada por Omega-Factory. El artefacto principal reduce el peso original en BF16 de 58,56 GB a 16,25 GB mediante una combinacion de poda de las capas feed-forward y cuantizacion GGUF, lo que permite ejecutar un modelo de aproximadamente 25.400 millones de parametros en hardware mas modesto sin renunciar de forma apreciable a las capacidades de razonamiento del modelo base.

El modelo conserva la arquitectura transformer densa del original (64 capas, contexto de 131.072 tokens) y se distribuye en tres variantes de cuantizacion: Q8_0 (casi sin perdida), Q4_K_M (recomendada) y Q2_K (orientada a entornos con recursos muy limitados). Omega-Factory publica una matriz de evaluacion pareada con intervalos de confianza y pruebas de McNemar para documentar el impacto real de la compresion frente al BF16 de referencia.

Su relevancia actual radica en que ofrece un camino practico para desplegar un modelo de clase 30B con licencia Apache 2.0 en GPUs de consumo o servidores de gama media mediante llama.cpp, Ollama o llama-server, manteniendo un rendimiento en tareas de matematicas y razonamiento cercano al del modelo original dentro del margen estadistico de la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (dense), 64 capas, FFN 32768 -> 27904 tras poda |
| Parametros totales | 25.451.565.056 (segun safetensors del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM con 64 capas y una anchura de FFN que, tras la poda estructural aplicada por Omega-Factory, pasa de 32768 a 27904. Esta build no entrena el modelo desde cero: parte de la revision `9e668ce1c538` de ibm-granite/granite-4.2-30b, poda las capas feed-forward y despues cuantiza el resultado en formato GGUF. El repositorio declara `base_model_relation: quantized` porque el campo del Hub no admite el valor "pruned"; la derivacion completa se documenta en la model card.

La cuantizacion se realizo con matrices de importancia (tag `imatrix`) y se verifico con evaluaciones pareadas frente al BF16 original sobre muestras de 200 preguntas en ARC-Challenge, GSM8K y MATH-500, incluyendo recuento de flips de McNemar (preguntas que se rompen y que se arreglan) e intervalos de confianza al 95%. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con contexto largo de hasta 131.072 tokens.
- Razonamiento aritmetico y resolucion de problemas matematicos (evaluado en GSM8K y MATH-500).
- Razonamiento de sentido comun y conocimiento general (evaluado en ARC-Challenge).
- Formato de pesos GGUF compatible con llama.cpp, llama-server y Ollama.
- Soporte de Flash Attention (`-fa on`) y offload completo de capas a GPU (`-ngl 99`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Capacidades de tool calling, agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en servidor con dos NVIDIA H200: la build Q4_K_M esta verificada sobre ese hardware y permite servir el modelo con contexto completo de 131.072 tokens mediante `llama-server`, adecuado para asistentes con documentos largos.
- Estaciones de trabajo con una sola GPU de 24 GB: la variante Q4_K_M (16,25 GB en disco) deja margen para cache KV y permite ejecutar el modelo con offload parcial o total segun la longitud de contexto.
- Prototipado local con Ollama: el comando `ollama run hf.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF` facilita pruebas rapidas de razonamiento y matematicas sin infraestructura dedicada.
- Evaluacion de modelos en pipelines de investigacion: las variantes Q8_0 y Q4_K_M mantienen el rendimiento del BF16 dentro del intervalo de confianza en ARC, GSM8K y MATH-500, por lo que sirven como sustituto economico en experimentos que no requieren precision completa.
- Generacion de respuestas tecnicas o analisis de documentacion en ingles: el contexto de 131.072 tokens permite procesar manuales, articulos o bases de codigo extensas en una sola pasada.
- Entornos de borde o con VRAM muy limitada: la variante Q2_K (10,55 GB) permite ejecutar el modelo donde Q4_K_M no cabe, asumiendo la caida documentada de rendimiento (por ejemplo, GSM8K baja del 92,50% al 50,50%).
- Servicio de chat interactivo: con `temperature` 0,6-0,7 y `min_p` 0,01 se obtiene un comportamiento conversacional alineado con los valores por defecto del modelo base.

## Benchmarks y rendimiento

Resultados pareados publicados por Omega-Factory (200 preguntas por tarea, decodificacion greedy con `temperature=0.0` y `seed=42`):

| Variante | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---|
| Base-BF16 | 95,50% | 92,50% | 41,00% | Referencia |
| Q8_0 | 93,00% (-2,50 pp) | 93,00% (+0,50 pp) | 40,00% (-1,00 pp) | Casi sin perdida |
| Q4_K_M | 93,00% (-2,50 pp) | 90,50% (-2,00 pp) | 39,00% (-2,00 pp) | Recomendada |
| Q2_K | 76,50% (-19,00 pp) | 50,50% (-42,00 pp) | 17,50% (-23,50 pp) | Entorno limitado |

Intervalos de confianza al 95% para Q4_K_M: ARC-MC [-5,43, 0,43], GSM8K [-5,67, 1,67], MATH-500 [-7,19, 3,19]. Todos cruzan cero, por lo que la build no se separa estadisticamente del BF16 a ese tamano de muestra. Los recuentos de McNemar para Q4_K_M muestran 7 preguntas rotas y 2 arregladas en ARC, 9 rotas y 5 arregladas en GSM8K, y 16 rotas y 12 arregladas en MATH-500.

## Requisitos de hardware

- VRAM estimada: el tamano en disco no equivale a VRAM; el consumo real depende de la cache KV, el backend y el contexto. Como referencia, Q4_K_M ocupa 16,25 GB en disco y Q8_0 27,05 GB.
- GPU verificada por el autor: 2x NVIDIA H200 para la build Q4_K_M con contexto de 131.072 tokens.
- GPU de consumo: Q4_K_M es viable en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto reducido o gestion cuidadosa de la cache KV; Q2_K (10,55 GB) cabe en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF.
- Parametros recomendados: `-ngl 99 -fa on` para offload completo con Flash Attention; `temperature=0.0, seed=42` para evaluacion determinista.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite-4.2-30B-Turbo-GGUF (este) | 25,45B | 131.072 | GGUF Q8_0/Q4_K_M/Q2_K | Apache 2.0 | Poda FFN + cuantizacion; benchmark pareado publicado |
| ibm-granite/granite-4.2-30b (base) | 25,45B | 131.072 | safetensors BF16 | Apache 2.0 | Referencia sin comprimir, 58,56 GB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); el rendimiento en otros idiomas no esta documentado.
- La poda de capas FFN altera el modelo respecto al original: aunque las metricas agregadas se mantienen dentro del intervalo de confianza, el recuento de flips de McNemar demuestra que hay prompts que cambian de resultado.
- Q2_K presenta una degradacion severa (GSM8K cae 42 puntos porcentuales); no es adecuada para tareas de matematicas o razonamiento.
- El modelo base puede alucinar; no se han publicado evaluaciones de veracidad o sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM por si anaden restricciones adicionales.
- El tamano en disco no es una medida de VRAM: es necesario perfilar el consumo real con la longitud de contexto y el backend de produccion.
- El campo `base_model_relation` no refleja la poda estructural; los usuarios deben leer la model card para conocer la derivacion exacta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Pagina de release y benchmarks: https://omega-factory.ai/models/granite-4-2-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
