# RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity

## Resumen

NexteraBERTv2-JaEn-tiny-toxicity es un modelo de clasificacion de texto en japones e ingles desarrollado por RikkaBotan, un investigador independiente japones. Se trata de un fine-tuning del encoder NexteraBERTv2-JaEn-tiny (52,1 millones de parametros) sobre el conjunto de datos de toxicidad de JGLUE (LLM-jp Toxicity Dataset), disenado para detectar contenido toxico en entornos bilingues japones-ingles.

El modelo resuelve una tarea concreta de moderacion de contenido: clasificar si un texto o par de textos contiene toxicidad. Su relevancia radica en que cubre la combinacion de idiomas japones e ingles, un nicho poco servido por los modelos de moderacion habituales, que suelen estar optimizados para ingles. Su tamano compacto (52,1M de parametros) permite desplegarlo en CPU o GPU de consumo con baja latencia.

La arquitectura subyacente es un encoder de tipo transformer con un mixer denominado BGM2S, segun los ficheros del repositorio. El modelo se distribuye con licencia MIT, lo que facilita su uso comercial, aunque el conjunto de datos de entrenamiento tiene licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (NexteraBERT v2) con mixer BGM2S |
| Parametros totales | 52.057.872 (52,1M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (longitud maxima durante el fine-tuning) |
| Tipos de cuantizacion | GGUF (convertido y cuantizado via NexteraBERTv2.cpp); cuantizaciones concretas no disponibles |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo se basa en NexteraBERTv2-JaEn-tiny, un encoder de 52,1 millones de parametros con una arquitectura propia denominada NexteraBERT v2. Los ficheros del repositorio indican la presencia de un mixer llamado BGM2S, con un kernel opcional de CPU (`bgm_kernels.py`), lo que sugiere una variante de atencion o mezcla de secuencias disenada para ejecucion eficiente en CPU. El codigo del modelo es personalizado y requiere `trust_remote_code=True` para cargarse con `transformers`.

El fine-tuning se realizo sobre el conjunto de datos de toxicidad de JGLUE (LLM-jp Toxicity Dataset), con 1.598 ejemplos de entrenamiento. La receta de ajuste emplea una tasa de aprendizaje de 5e-5, 2 epocas, tamano de lote de 64, weight decay de 0,01, optimizador AdamW con betas (0,9, 0,98), decaimiento lineal con 5% de warm-up, longitud maxima de 512 tokens y semilla 19. La seleccion de hiperparametros se hizo maximizando la puntuacion media de validacion, conservando la ultima epoca. La model card indica que este repositorio contiene la misma configuracion entrenada una vez mas sobre los 1.598 ejemplos completos, tras una validacion cruzada de 5 folds cuyos resultados se reportan en la model card del modelo base.

## Capacidades

- Clasificacion de toxicidad en texto, tanto en formato de frase unica como de par de frases (el tokenizador acepta dos secuencias).
- Soporte bilingue japones-ingles en la misma tarea de clasificacion.
- Salida de etiquetas de clase mediante `AutoModelForSequenceClassification` (el mapeo `id2label` se consulta en la configuracion del modelo).
- Ejecucion en CPU mediante el kernel opcional BGM2S incluido en el repositorio.
- Inferencia en entornos con `transformers` (con `trust_remote_code=True`) y mediante GGUF a traves de NexteraBERTv2.cpp.
- No dispone de generacion de texto, tool calling, agentes, vision ni modo de razonamiento; es un modelo exclusivamente discriminativo de clasificacion.

## Casos de uso

- Moderacion de foros y comunidades bilingues japones-ingles: el modelo clasifica comentarios de usuario en ambos idiomas con una unica pasada de inferencia, lo que permite filtrar contenido toxico en plataformas que atienden a ambas comunidades sin desplegar dos modelos separados.
- Filtrado previo en pipelines de datos de entrenamiento: al procesar corpus web en japones e ingles, el modelo actua como filtro de toxicidad de bajo coste (52,1M de parametros) antes de alimentar modelos mayores, reduciendo el volumen de datos que requieren revision manual.
- Moderacion en tiempo real en aplicaciones de chat: con 512 tokens de contexto y un encoder compacto, la latencia es baja incluso en CPU, lo que permite integrarlo en el flujo de mensajes de una aplicacion de mensajeria o asistente conversacional.
- Clasificacion de pares de frases para deteccion de toxicidad en conversaciones: la API del tokenizador admite dos secuencias, de modo que se puede evaluar la toxicidad de una respuesta en el contexto de un mensaje previo, util en sistemas de evaluacion de respuestas de asistentes.
- Investigacion en NLP japones: el modelo sirve como linea base reproducible para experimentos de clasificacion de toxicidad sobre JGLUE, con receta de fine-tuning documentada (hiperparametros, semilla y seleccion de modelo).
- Despliegue en entornos con recursos limitados: gracias a la disponibilidad de GGUF y al kernel de CPU, puede ejecutarse en servidores sin GPU o en dispositivos perifericos para tareas de moderacion de bajo volumen.
- Analisis de sesgos y auditoria de contenido: al ser un clasificador bilingue de toxicidad con licencia MIT, puede integrarse en herramientas internas de auditoria de datos o de evaluacion de calidad de corpus.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados en el split de test del conjunto de toxicidad de JGLUE (puntuaciones multiplicadas por 100):

| Split | Metrica | Puntuacion |
|---|---|---:|
| test | accuracy | 84,27 |
| test | MCC | 68,56 |

La model card del modelo base NexteraBERTv2-JaEn-tiny reporta 84,83 de accuracy media en test para toxicidad, correspondiente a la media de los cinco modelos de la validacion cruzada de 5 folds. El modelo de este repositorio es la misma configuracion entrenada una vez mas sobre los 1.598 ejemplos completos de entrenamiento. No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en precision completa (52,1M de parametros en fp32) y alrededor de 0,1 GB en fp16/bf16, mas el overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere GPU de datacenter. Funciona en RTX 4090, RTX 3060 o GPUs integradas con suficiente memoria.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en GPUs integradas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (PyTorch), y NexteraBERTv2.cpp con ficheros GGUF para ejecucion en CPU. No se mencionan integraciones con vLLM, TGI, Ollama o llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo y la longitud maxima de 512 tokens, se espera una latencia de milisegundos por peticion en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-tiny-toxicity | 52,1M | 512 tokens | Clasificacion de toxicidad (ja/en) | MIT | Hugging Face (safetensors y GGUF) |
| NexteraBERTv2-JaEn-tiny | 52,1M | 512 tokens | Encoder base multiuso (ja/en) | MIT | Hugging Face |
| Otros clasificadores de toxicidad ja/en | No disponible | No disponible | Clasificacion de toxicidad | No disponible | No disponible |

No se han identificado en la informacion disponible alternativas concretas de la misma categoria con las que comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card. Al entrenarse sobre el LLM-jp Toxicity Dataset, hereda los sesgos y la distribucion de dicho conjunto, que no se detalla.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion de toxicidad, con un MCC de 68,56 en test que indica un margen de error considerable.
- Limitaciones de contexto e idioma: la longitud maxima es de 512 tokens, por lo que textos mas largos deben truncarse o dividirse. El soporte se limita a japones e ingles; otros idiomas no estan cubiertos.
- Restricciones de licencia: el modelo tiene licencia MIT, permisiva para uso comercial. El LLM-jp Toxicity Dataset tiene licencia CC BY 4.0, cuyos terminos no cambian por la licencia del modelo; si se redistribuye el modelo, conviene mantener la atribucion correspondiente al conjunto de datos.
- Requiere `trust_remote_code=True` para cargar el modelo, lo que implica ejecutar codigo personalizado del autor; en produccion conviene auditar los ficheros `modeling_nexterabert_v2.py`, `configuration_nexterabert_v2.py` y `loading.py`.
- El modelo es un clasificador binario o multietiqueta segun la configuracion; no genera explicaciones ni puntuaciones de toxicidad por categoria, solo la etiqueta predicha.
- No se han publicado mediciones de latencia, throughput ni evaluaciones fuera del conjunto JGLUE, por lo que el rendimiento en dominios distintos (redes sociales, soporte al cliente, etc.) es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny
- Version GGUF cuantizada: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-tiny-toxicity-gguf
- Repositorio GitHub (NexteraBERTv2.cpp): https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
