# SLM-Records/SLM-Archive__LowOnMind-5M

## Resumen

LowOnMind-5M es un modelo de lenguaje decoder-only de 4.920.384 parámetros entrenado desde cero por el autor DedeProGames y archivado en el Hub bajo la cuenta SLM-Records. Se trata del tercer y mayor punto de la curva de escalado de la familia LowOnMind (tras 300k y 1M), y usa exactamente el mismo tokenizador, dataset, presupuesto de tokens (200M) y forma de schedule que sus hermanos pequeños, lo que permite comparar pérdida de validación, bits por carácter y benchmarks de forma directa entre los tres modelos.

El modelo resuelve un problema de investigación más que de producto: estudiar el comportamiento de la ley de escalado en el régimen de modelos minúsculos entrenados con presupuesto fijo. Con 41 tokens por parámetro es el punto de la familia más cercano a la ratio Chinchilla óptima (unas 2 veces por encima, frente a 10x en el 1M y 34x en el 300k). Es además el primer modelo de la serie cuyo rendimiento en benchmarks es estadísticamente distinguible del azar.

Su relevancia ahora es metodológica: sirve como punto de referencia reproducible y barato (entrenado en una Tesla T4 en 27 minutos) para experimentos de escalado, tokenizadores y métricas de calidad léxica, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA, SwiGLU, RMSNorm, embeddings atados, QK-Norm por cabeza, RoPE precomputado) |
| Parametros totales | 4.920.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; al ser un modelo de 5M no se documentan esquemas de cuantizacion) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`, con `custom_code` en los tags) |

Detalle de dimensiones: `hidden_size` 192, `intermediate_size` 512 (ratio 2,667), 12 capas, 12 cabezas de query y 4 de key/value, `head_dim` 16, vocabulario de 1024 tokens, ratio de aspecto 16,0 y cuota de embeddings del 4,0 %.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso con las decisiones de diseño estándar de los modelos pequeños modernos: atención con query grouping (GQA, 12 cabezas Q y 4 KV), activación SwiGLU con ratio intermedio/hidden exactamente 8/3 = 2,667, RMSNorm, embeddings atados, normalización QK por cabeza, RoPE precomputado con reexpansión automática y proyecciones residuales inicializadas con `std / sqrt(2 * num_layers)`. El código de modelado es idéntico byte a byte al de los hermanos 300k y 1M. Dos desviaciones deliberadas respecto a ellos: el ratio de aspecto sube de 10,7 a 16,0 (dirección normal al escalar; GPT-2 small está en 64) y el ratio intermedio/hidden pasa a 2,667. El vocabulario se mantuvo fijado en 1024 tokens BPE byte-level a propósito, aunque un vocabulario mayor comprimiría mejor y mejoraría los resultados absolutos: con 1024 tokens la media es de aproximadamente 2,35 caracteres por token, de modo que 200M tokens son solo unos 470 MB de texto, y el modelo gasta capacidad en recomponer palabras a partir de fragmentos que un vocabulario de 4096 le daría hechas.

El entrenamiento usó 200M tokens de `HuggingFaceFW/fineweb-edu` (sample-10BT), secuencia de 512, batch de 64, AdamW con betas (0,9, 0,95) y decaimiento 0,1, learning rate pico de 1,2e-03 con decaimiento coseno hasta 1,2e-04 y 250 pasos de warmup, recorte de gradiente 1,0 y precisión float16 con GradScaler. Fueron 6.103 pasos de 32.768 tokens en una Tesla T4, con 27 minutos de reloj. No se menciona RLHF, DPO ni ajuste por instrucciones: es exclusivamente un modelo preentrenado. La pérdida de entrenamiento y la de validación siguieron juntas a lo largo del run, sin sobreajuste.

## Capacidades

- Generación de texto en inglés a nivel de modelo minúsculo entrenado sobre fineweb-edu.
- Modelado de lenguaje autoregresivo con contexto de 512 tokens.
- Rendimiento en benchmarks estadísticamente distinguible del azar (primera vez en la familia), según el autor.
- Capacidad de recomponer palabras a partir de fragmentos subword, ya que el vocabulario de 1024 tokens no contiene palabras largas como token único.
- Capacidad de generar vocabulario poco frecuente: nombres propios, topónimos y términos técnicos latinos aparecen en las muestras.
- No hay soporte documentado de tool calling, function calling, uso agéntico, modo de razonamiento ni multilingüismo.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Experimentos de ley de escalado: usarlo como punto intermedio de una curva con el 300k y el 1M, aprovechando que comparten tokenizador, dataset y presupuesto, para medir la ganancia marginal por parámetro añadido.
- Investigación sobre tokenizadores: comparar cómo penaliza un vocabulario de 1024 tokens frente a uno de 4096 en un mismo presupuesto de 200M tokens, sin cambiar nada más.
- Punto de referencia en la evaluación de métricas: la caída del porcentaje de palabras reales (96,3 % frente a 98,0 % del 1M) sirve para estudiar los límites de las métricas basadas en umbral de frecuencia.
- Docencia y reproducción de entrenamientos: el run completo ocupa 27 minutos en una T4 con 200M tokens, lo que permite replicarlo en un curso o taller con hardware modesto.
- Pruebas de infraestructura de inferencia: modelo de 5M parámetros con `custom_code` en `transformers` para validar pipelines de carga de pesos, tokenizador y generación antes de pasar a modelos grandes.
- Análisis de morfología y errores léxicos: generar 64 muestras incondicionales y clasificar no-palabras por tipo (nombres propios, tecnicismos latinos, malformaciones) como hace la ficha del autor.
- Verificación de pipelines de cuantización: con menos de 5M de parámetros es un sujeto barato para validar exportaciones a GGUF y comprobar que las herramientas de conversión no rompen arquitecturas con GQA y QK-Norm.

## Benchmarks y rendimiento

| Metrica | LowOnMind-300k | LowOnMind-1M | LowOnMind-5M |
|---|---:|---:|---:|
| Perdida de validacion | 3,2982 | 2,9908 | 2,5828 |
| Perplejidad de validacion | 27,06 | 19,90 | 13,23 |
| Bits per character | 2,030 | 1,836 | 1,586 |
| Tasa de palabras reales | no disponible | 98,0 % | 96,3 % |
| Parametros | 296.960 | 985.152 | 4.920.384 |
| Tokens por parametro | 673 | 203 | 41 |

Deltas declarados: -0,4080 nats respecto a LowOnMind-1M (5 veces más parámetros) y -0,7154 nats respecto a LowOnMind-300k (16,6 veces más). La perplejidad solo es comparable entre estos tres modelos porque comparten tokenizador; la cifra portable es bits por carácter (pérdida / ln 2 / 2,35 caracteres por token). La tasa de palabras reales se midió sobre 64 muestras incondicionales (5.398 palabras) contra un léxico de referencia de palabras que aparecen al menos 5 veces en una muestra de 20k documentos del corpus de entrenamiento; FineWeb-Edu sitúa la referencia en 98,4 % con el mismo léxico. La caída del 98,0 % al 96,3 % es estadísticamente real (z = 5,38) pero se explica por vocabulario real poco frecuente (`illuminator`, `phillipsburg`, `shima`) que cae por debajo del umbral, más términos con morfología de nombre propio o latino-técnica (`hymenola`, `almanine`, `perleti`, `amiravicis`), no por deletreo degradado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en precisión completa, dado que los pesos son 4.920.384 parámetros (unos 10 MB en fp16); el consumo real lo dominará el runtime y la caché KV, no los pesos.
- GPU recomendadas: innecesarias para inferencia; cabe en CPU y en cualquier GPU consumer, incluida una RTX 4090 o una GTX 1060.
- Cabe en GPU consumer: sí, en todas, incluidas integradas, por tamaño.
- Opciones de despliegue: `transformers` con `trust_remote_code` (los tags incluyen `custom_code`). Para llama.cpp, Ollama o vLLM habría que verificar conversión y soporte del código de modelado; no está documentado en la información disponible.
- Latencia y throughput: no disponibles. Como referencia de coste de entrenamiento, 27 minutos en una Tesla T4 para 200M tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| LowOnMind-5M | 4.920.384 | 512 | 200M | Apache 2.0 | Hugging Face |
| LowOnMind-1M | 985.152 | 512 | 200M | no disponible | Hugging Face (DedeProGames) |
| LowOnMind-300k | 296.960 | 512 | 200M | no disponible | Hugging Face (DedeProGames) |
| Modelos minúsculos de la misma categoría (Pythia-14M, SmolLM-135M) | no verificados en la información disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más informativa y con datos reales es la interna a la familia: frente al 1M, el 5M multiplica los parámetros por 5 y baja la pérdida de validación 0,4080 nats; frente al 300k, por 16,6 y baja 0,7154 nats. La única métrica donde el 5M es peor que el 1M es la tasa de palabras reales, por el problema de suelo del umbral de frecuencia ya descrito. No se incluyen comparativas contra modelos de otras familias porque la información proporcionada no contiene sus cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El corpus fineweb-edu hereda los sesgos de la web filtrada por nivel educativo en inglés.
- Riesgo de alucinación: alto en términos de utilidad práctica; es un modelo de 4,9M de parámetros con 200M tokens de entrenamiento y un vocabulario de 1024 tokens, sin ajuste por instrucciones ni alineamiento. No debe usarse para responder preguntas ni para generar contenido con pretensión factual.
- Limitaciones de idioma: solo inglés, declarado en la model card y en los metadatos.
- Limitación de contexto: 512 tokens.
- Limitación léxica: el vocabulario de 1024 tokens obliga a recompilar todas las palabras largas desde fragmentos, lo que penaliza la calidad ortográfica frente a un vocabulario mayor, como reconoce el propio autor.
- Restricciones de licencia: Apache 2.0, sin restricción documentada para uso comercial. En cualquier caso, el modelo no es apto para uso comercial como sistema generativo de contenido.
- Caveats para producción: requiere `trust_remote_code` para cargar el código de modelado personalizado; el repo figura con tamaño 0,0 GB en el Hub y 0 descargas y 0 likes, por lo que no hay evidencia de uso ni de mantenimiento; el prefijo `SLM-Archive` y los tags indican que se trata de un modelo archivado; no hay resultados de benchmarks estándar publicados; el rendimiento es solo estadísticamente distinguible del azar.
- Advertencia sobre la métrica de palabras reales: maneja un problema de techo además de uno de suelo: al mejorar, el modelo emite vocabulario real más raro (nombres, lugares, tecnicismos) que un léxico con umbral de frecuencia puntúa como erróneo, de modo que la tasa puede bajar mientras la calidad sube.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/SLM-Archive__LowOnMind-5M
- LowOnMind-300k: https://huggingface.co/DedeProGames/LowOnMind-300k
- LowOnMind-1M: https://huggingface.co/DedeProGames/LowOnMind-1M
- Autor (perfil): https://huggingface.co/DedeProGames
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
