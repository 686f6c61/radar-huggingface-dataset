# rahulxc/ggllm

## Resumen

GGLLM es un modelo de lenguaje de 13,8 millones de parametros desarrollado por rahulxc (proyecto vibedatascience) que genera codigo de R basado en ggplot2 y tidyverse a partir de una descripcion en lenguaje natural y un esquema de datos. No es un modelo de proposito general: esta entrenado desde cero especificamente para traducir peticiones como "body_mass_g vs flipper_length_mm colored by species with a trend line" en pipelines de R validos que se ejecutan con `ggplot_build()`. El modelo se entreno en su totalidad en una CPU de 2 nucleos, lo que lo convierte en un ejemplo de modelo de dominio muy especializado y de bajo coste.

La arquitectura es un transformer decoder de 8 capas con d_model 384, 6 cabezas de atencion (2 KV), SwiGLU, RoPE, QK-norm, memoria de n-gramas con hashing y embeddings atados, con un vocabulario de 584 tokens. El contexto no esta publicado como valor numerico, pero el diseno del prompt (esquema + peticion) sugiere entradas cortas. Los pesos se distribuyen en safetensors fp16 (28 MB) y tambien como copia en JavaScript para ejecucion integra en el navegador.

Su relevancia actual es acotada pero clara: demuestra que un modelo de 13,8M de parametros, entrenado con 68.000 filas generadas sinteticamente y validado ejecutando el codigo en R, puede resolver tareas de visualizacion de datos con alta precision en plantillas conocidas y un 81,7% en formulaciones nunca vistas. Es una pieza util para integrar generacion de graficos en herramientas de analisis sin depender de APIs externas ni de GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (8 capas, d_model 384, 6 cabezas, 2 KV, SwiGLU, RoPE, QK-norm, memoria de n-gramas con hashing, embeddings atados) |
| Parametros totales | 13.822.720 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; copia web en fp16) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, 28 MB), config.json, copia en JavaScript (weights.bin fp16 + model.json) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de 8 capas con dimension de modelo 384, 6 cabezas de atencion de las cuales 2 son de clave-valor, activacion SwiGLU, RoPE para posiciones relativas, QK-norm y embeddings atados entre entrada y salida. Incorpora una memoria de n-gramas con hashing, un mecanismo que permite recuperar secuencias frecuentes de codigo sin aumentar el numero de parametros. El vocabulario es de 584 tokens, disenado para el dominio del codigo R y los identificadores de columna, no para lenguaje natural general.

El entrenamiento parte de cero y se apoya en un corpus generado: 60.000 filas de esquema + peticion + codigo construidas sobre esquemas aleatorios perfilados, con multiples formulaciones por tipo de peticion (una de cada cinco reservada para validacion), un 15% con peticiones de estilo ("polished", "dark mode") y 8.000 filas de plantillas originales. Los nombres de columna y cadenas entrecomilladas se sustituyen por marcadores (`@N1@`, `@C1@`, `@D1@`, `@S1@`) para que el modelo funcione con cualquier data frame. Se verifico una muestra de 1.500 filas ejecutando `ggplot_build()` en R (1.499 construyeron correctamente) y despues se hizo un ajuste fino en tres fases (1.800 + 1.100 + 600 pasos de 32 filas) en una CPU de 2 nucleos. La perdida es entropia cruzada calculada solo sobre los tokens de codigo, no sobre el esquema ni la peticion.

## Capacidades

- Generacion de codigo R con ggplot2 y tidyverse: pipelines con `ggplot()`, `aes()`, `geom_point()`, `geom_smooth()`, `geom_boxplot()`, `facet_wrap()` y funciones de dplyr como `group_by()`, `summarize()`, `arrange()`, `count()` y `head()`.
- Analisis exploratorio de datos (EDA): a partir de "do eda" o "explore the data" produce entre 5 y 7 graficos (distribuciones, conteos, boxplot, dispersion, filas por ano).
- Exploracion de una sola columna: "explore genre" o "tell me about tempo" genera entre 3 y 6 graficos sobre esa variable.
- Rankings y agregaciones: "top 10 subgenres" o "top 5 genre by average energy" producen `count`, `head`, `fct_reorder` y barras horizontales; tambien admite "bottom 5".
- Series temporales: "energy over time" o "average energy by decade" generan resumenes anuales o por decada como lineas.
- Estilizado: peticiones como "make it polished", "dark mode" o "on a paper background" aplican un color de fondo, un color de resaltado y titulo alineado a la izquierda.
- Adaptacion a esquemas arbitrarios mediante marcadores de columna, con etiquetas de perfil (`num_skew` para ejes logaritmicos, `cat_few` para 6 niveles o menos, `cat_many` para mas de 15 niveles que se agrupan en los 10-15 principales).
- Ejecucion en navegador: la copia en JavaScript produce la misma salida que PyTorch y puede combinarse con R via webR.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito. El idioma de trabajo es exclusivamente ingles.

## Casos de uso

- Generacion de graficos en cuadernos de analisis: un analista escribe el esquema de su data frame y una peticion en ingles; el modelo devuelve el pipeline de ggplot2 listo para ejecutar. Es adecuado porque el modelo fue entrenado con exactamente ese formato de entrada y valida la salida ejecutandola en R.
- Herramientas de BI y paneles internos: integrado como generador de codigo detras de un boton "crear grafico", permite a usuarios no expertos en R obtener visualizaciones sin escribir codigo, con la ventaja de que los pesos ocupan 28 MB y corren en CPU.
- Ensenanza de tidyverse: el modelo produce ejemplos idiomaticos de `fct_reorder`, `fct_lump`, `pivot_longer` con facetas y ejes logaritmicos, utiles como material didactico o como sugerencia en un editor.
- Automatizacion de informes exploratorios: dado un conjunto de esquemas de datos, generar de forma masiva los graficos de EDA (distribuciones, conteos, boxplots) para un informe reproducible en R Markdown.
- Prototipado rapido en ciencia de datos: para un data frame nuevo, obtener en segundos un primer borrador de visualizacion que el analista luego refina, reduciendo el tiempo de iteracion en la fase exploratoria.
- Aplicacion web sin backend de GPU: desplegar el modelo en JavaScript en el navegador del usuario y ejecutar el R resultante con webR, sin enviar datos a servidores externos, lo que resulta util por privacidad en datos sensibles.
- Generacion de codigo de estilo consistente en equipos: las peticiones de "polish" permiten homogeneizar el aspecto de los graficos (fondo, color de resaltado, titulo) en todos los informes de un equipo.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden la proporcion de peticiones cuyo codigo se ejecuta en R y hace lo solicitado:

| Test | v5 (anterior) | v8 (esta version) |
|---|---|---|
| 29 peticiones de 10 cuadernos de screencast no vistos, datos reales | 24,1% | 37,9% |
| 100 peticiones de estilo (polish) | 0% | 99,0% |
| 300 peticiones con formulacion nunca vista en entrenamiento | 73,0% | 81,7% |
| 40 peticiones naturales sobre datos reales de TidyTuesday | 95,0% | 90,0% |
| 150 plantillas originales | 100% | 100% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable dado que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 (28 MB de pesos mas overhead de ejecucion); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para CPU. Cualquier GPU moderna (RTX 3060 o superior) lo ejecuta con latencia despreciable.
- Cabe en GPU consumer: si, en todas, incluidas integradas.
- Opciones de despliegue: script CLI `serve_ggllm.py` con PyTorch y safetensors; ejecucion en navegador con `web/ggllm.js` y `web/weights.bin`; integracion con R via webR para validar la salida con `ggplot_build()`.
- Latencia y throughput: no disponibles como cifras publicadas; el autor indica que el entrenamiento se hizo en una CPU de 2 nucleos y que la inferencia en CPU es suficiente. La decodificacion es greedy (temperatura 0 en los ejemplos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GGLLM (este) | 13,8M | no disponible | Generacion de codigo R/ggplot2 desde esquema + peticion | MIT | Hugging Face, ejecucion en navegador |
| Modelos de codigo generalistas pequenos (p. ej. variantes de menos de 1B) | 100M-1B | 2K-8K tokens | Generacion de codigo multilingue | variable | Hugging Face |
| LLMs generalistas grandes con soporte de R | 7B-70B+ | 8K-128K tokens | Razonamiento y codigo general | variable | APIs y Hugging Face |

La comparacion directa no esta disponible en la informacion proporcionada. GGLLM se diferencia por su especializacion extrema: no compite en generacion de codigo general, sino en la tarea concreta de traducir esquema y peticion a ggplot2, donde su tasa de exito en plantillas es del 100% y del 81,7% en formulaciones nuevas, con un coste de hardware ordens de magnitud menor que cualquier LLM generalista.

## Limitaciones y advertencias

- Cobertura limitada del dominio: los totales y conteos mensuales no estan en los datos de entrenamiento (solo existen versiones anuales), por lo que las peticiones de resumen mensual fallan.
- Dificultad para copiar numeros pequenos como "top 3" en las peticiones de ranking.
- Los nombres de columna deben escribirse como en el esquema; se toleran plurales y mayusculas, pero no variaciones mayores.
- El modelo solo entiende ingles; las peticiones en castellano no estan soportadas.
- Riesgo de alucinacion en peticiones fuera de distribucion: aunque el codigo generado se valida ejecutandolo en R, un pipeline puede ejecutarse sin error y no hacer lo solicitado, como muestra el 37,9% de exito en cuadernos no vistos.
- No soporta tool calling, agentes, vision ni razonamiento multi-paso; no debe usarse como asistente general.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no incluye garantias; conviene validar siempre la salida con `ggplot_build()` antes de usarla en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahulxc/ggllm
- Demo Space: https://huggingface.co/spaces/rahulxc/ggllm
- Codigo y generadores de datos en GitHub: https://github.com/vibedatascience/ggllm
- Resultados detallados: `docs/results.json` dentro del repositorio
- Galeria de ejemplos sobre datos reales de TidyTuesday: `docs/gallery.png` dentro del repositorio
