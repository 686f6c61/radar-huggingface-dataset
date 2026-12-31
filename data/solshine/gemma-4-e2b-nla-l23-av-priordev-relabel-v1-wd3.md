# Solshine/gemma-4-e2b-nla-L23-av-priordev-relabel-v1-wd3

## Resumen

`gemma-4-e2b-nla-L23-av-priordev-relabel-v1-wd3` es un adaptador LoRA publicado por Solshine sobre el modelo base `google/gemma-4-E2B`. Implementa un *activation verbalizer* (AV) dentro de un esquema de *natural-language autoencoder* (NLA): recibe una activacion del residual stream de 1536 dimensiones capturada en la capa 23 y genera una descripcion breve en lenguaje natural de la informacion que el modelo debia haber integrado en ese punto para predecir su siguiente token. El objetivo es de interpretabilidad mecanistica: traducir estados internos del transformer a texto legible por un analista.

El adaptador se entrena con un recetario de supervision de horizonte largo y se distribuye en tres checkpoints (`step_005000`, `step_010000` y `step_014000`), con el entrenamiento detenido en el paso 14360 por cierre de ventana de computo, por debajo del horizonte preregistrado de 20000 pasos. Lo que distingue a esta version de su predecesora (`gemma-4-e2b-nla-L23-av-priordev-wd3-20k`) es exclusivamente el corpus de etiquetas: en lugar de resumenes tematicos cortos, las etiquetas se reescribieron como atribuciones de caracteristicas.

Su relevancia practica es limitada pero metodologicamente interesante. La model card documenta de forma explicita que el adaptador identifica documentos vistos en entrenamiento a partir de su activacion (81,7 % top-1 frente a un azar del 0,17 %), pero que sobre documentos no vistos su rendimiento de recuperacion cae al nivel del azar (0,5 %, p = 0,29) y dos jueces independientes puntuan sus descripciones con 0,06/3 y 0,19/3. El autor retira explicitamente la afirmacion anterior de que funcionaba como verbalizador sobre activaciones no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA (PEFT) sobre transformer `google/gemma-4-E2B`; verbalizador de activaciones en capa 23 (residual stream de 1536 dimensiones) |
| Parametros totales | No disponible (solo pesos del adaptador; el modelo base no se detalla en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (generacion evaluada con decodificacion greedy de 24 tokens) |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se listan variantes GGUF ni cuantizaciones del adapter) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA); incluye `adapter_config.json`, `nla_meta.yaml` e `inject_config.json` por checkpoint |
| Tamano del repositorio | 1,5 GB |
| Libreria | PEFT |
| Modelo base | `google/gemma-4-E2B` |
| Checkpoints publicados | `step_005000`, `step_010000`, `step_014000` |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador es una LoRA acoplada a `google/gemma-4-E2B` que actua como *activation verbalizer*: se le inyecta una activacion del residual stream de la capa 23 (vector de 1536 dimensiones) mediante un mecanismo de inyeccion configurable (`inject_config.json`) y produce una descripcion textual corta. El recetario es de supervision de horizonte largo, identico al de la version previa, con la unica variacion del corpus de etiquetas: las etiquetas originales eran resumenes tematicos breves (por ejemplo, identificaciones de casos judiciales) y las nuevas son atribuciones de caracteristicas que describen que informacion debia integrar el modelo.

El entrenamiento se detuvo en el paso 14360 al cerrarse la ventana de computo, sin alcanzar el horizonte preregistrado de 20000 pasos. El autor indica que el entrenamiento se realizo con 3 checkpoints intermedios guardados y que el conjunto de evaluacion se separo del corpus de entrenamiento por identificador de documento, pero que las dos convenciones de identificador no coincidian: 383 de los 580 documentos (66 %) del pool de evaluacion estan presentes literalmente en el corpus de entrenamiento, verificado por coincidencia exacta de texto, runs compartidos de 20 palabras y contencion de 8-gramas. Esta contaminacion condiciona todos los numeros reportados.

Como controles, el autor reporta resultados con activaciones barajadas entre documentos y con condicion de no inyeccion. Con activaciones barajadas, el step 14000 cae al azar (0,0 % con tf-idf, 0,17 % con embeddings semanticos); sin inyeccion de activacion, la salida colapsa a un unico texto. En comparacion, el adaptador supervisado predecesor con etiquetas originales alcanza un 0,3 % sobre los 383 documentos vistos, y el corpus original reentrenado con este recetario en dos semillas alcanza un 0,5 % cada uno: es decir, solo este adaptador identifica los documentos memorizados (313 frente a un maximo de 4 en los demas).

## Capacidades

- Verbalizacion de activaciones: dado un vector de 1536 dimensiones de la capa 23, genera una descripcion breve (24 tokens, greedy) de la informacion integrada para predecir el siguiente token.
- Identificacion de documentos memorizados: con activaciones de documentos presentes en el corpus de entrenamiento, logra una recuperacion top-1 del 81,7 % (313/383) frente a un azar de 1/580 = 0,17 %.
- Atribucion de caracteristicas frente a resumen tematico: las etiquetas reescritas inducen descripciones del tipo "el modelo esta a mitad de lista de alimentos fermentados mesofilos (queso, yogur) y debe aportar...".
- Robustez a controles de inyeccion: la recuperacion cae al azar con activaciones barajadas, lo que indica que la salida depende de la activacion inyectada y no de un artefacto de formateo.
- Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el modelo declara solo ingles.
- Vision, audio o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Auditoria de comportamientos memorizados en `gemma-4-E2B`: el adaptador permite detectar si una activacion concreta proviene de un documento incluido en el corpus de entrenamiento, con una tasa de acierto del 81,7 % sobre ese subconjunto, lo que sirve para construir sondas de contencion y de contaminacion de datasets.
- Analisis de trayectorias de activacion en investigacion de interpretabilidad mecanistica: los tres checkpoints (5000, 10000 y 14000 pasos) permiten estudiar como evoluciona la capacidad discriminativa del verbalizador a lo largo del entrenamiento (26,6 % a 54,1 % top-1 con tf-idf en el pool completo).
- Generacion de etiquetas para construccion de datasets de atribucion de caracteristicas: el esquema de etiquetas reescritas ("feature attributions") puede reutilizarse como plantilla de anotacion para corpus de interpretabilidad de otros modelos de la familia Gemma.
- Linea base negativa para evaluar nuevos verbalizadores: la documentacion de controles (activaciones barajadas, no inyeccion, dependencia de la contaminacion del pool) convierte a este adaptador en una referencia contrastada frente a la que medir propuestas succesivas.
- Formacion de equipos de seguridad en interpretabilidad: la model card ofrece un caso de estudio detallado sobre sesgo de evaluacion, conflicto de interes de jueces y contaminacion de pools de prueba, util como material docente de metodologia.
- Investigacion de transferencia de etiquetas supervisadas a tareas no vistas: el contraste documentado entre 81,7 % sobre documentos vistos y 0,5 % sobre no vistos permite cuantificar experimentalmente la brecha de generalizacion de este tipo de recetario.

## Benchmarks y rendimiento

Evaluacion sobre un pool de 580 documentos, de los cuales 383 (66 %) estan presentes literalmente en el corpus de entrenamiento. Azar = 1/580 = 0,17 %. Generacion greedy de 24 tokens, recuperacion top-1 con dos scorers (tf-idf coseno y embeddings semanticos MiniLM). Los p-valores son el peor caso sobre cuatro sorteos independientes de permutaciones (3000 permutaciones, suelo 0,0003).

| Checkpoint | tf-idf top-1 (x azar) | Semantico top-1 (x azar) | Salidas unicas / 580 |
|---|---|---|---|
| step 5000 | 26,6 % (154x) | 24,3 % (141x) | 395 |
| step 10000 | 48,1 % (279x) | 42,2 % (245x) | 502 |
| step 14000 | 54,1 % (314x) | 47,1 % (273x) | 497 |
| step 14000, activaciones barajadas | 0,0 % (p = 1,0) | 0,17 % (p = 0,64) | 497 |
| step 14000, sin inyeccion (24 docs) | al azar 1/24 | al azar | 1 |

Desglose por contaminacion (scorer tf-idf; pool de candidatos completo, azar 1/580):

| Checkpoint | 383 documentos vistos en entrenamiento | 197 documentos no vistos |
|---|---|---|
| step 14000 | 81,7 % (313/383) | 0,5 % (1/197), p = 0,29, IC Wilson 95 % 0,5x-16,3x (azar) |
| step 14000, activaciones barajadas | 0,0 % | 0,0 % |
| Adaptador supervisado predecesor (etiquetas originales, step 5000) | 0,3 % (1/383) | 0,0 % (0/197) |
| Corpus original reentrenado con este recetario, dos semillas | 0,5 % (2/383) cada semilla | 0,0 % cada semilla |
| Adaptadores GRPO con recompensa densa (500 / 1000 pasos) | 0,5 % / 1,0 % | 1,5 % (3/197) nominal; no sobrevive a correccion por 14 tests |

Evaluacion de calidad descriptiva sobre 16 documentos verificados como no vistos: dos jueces independientes puntuan 0,06/3 y 0,19/3; positivos en 1 y 2 de los 16 respectivamente; ninguno de los dos resultados es significativo frente a la linea base no entrenada. La media de 1,70/3 citada por una version previa de la model card corresponde a los 40 documentos juzgados (2,42/3 en el split contaminado frente a 0,63/3 en el limpio), y el autor la retira como cifra de cabecera. Una correccion de 30 de diciembre de 2026 retira tambien la afirmacion de que la recuperacion pool-wide fuera de datos no vistos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo del adaptador ocupa 1,5 GB, pero la huella en inferencia depende del modelo base `google/gemma-4-E2B` (unos 2 mil millones de parametros nominales, no cuantificados en la model card) y del overhead del mecanismo de inyeccion de activaciones.
- GPU recomendadas: no se listan modelos concretos. La etiqueta `consumer-gpu` sugiere orientacion a GPU de consumo, pero no se documentan requisitos reales.
- Encaje en GPU de consumo: plausible a partir del tamano declarado, sin validacion publicada en la informacion disponible.
- Opciones de despliegue: PEFT sobre el modelo base; vLLM, llama.cpp, Ollama y TGI no estan documentados en la model card. Requiere cargar `google/gemma-4-E2B`, aplicar el adapter y ejecutar la inyeccion de activaciones segun `inject_config.json`.
- Latencia y throughput: no disponibles.
- Nota: la generacion se evaluo en modo greedy con 24 tokens, lo que reduce el coste por consulta, pero el cuello de botella real es la extraccion de activaciones del modelo base, no la generacion del adaptador.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rol | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (`...priordev-relabel-v1-wd3`, step 14000) | LoRA AV | google/gemma-4-E2B | Verbalizar activacion capa 23 | CC BY 4.0 | 81,7 % top-1 en vistos; 0,5 % en no vistos (azar) | HF, 3 checkpoints |
| `gemma-4-e2b-nla-L23-av-priordev-wd3-20k` | LoRA AV predecesor | google/gemma-4-E2B | Verbalizar activacion capa 23 | CC BY 4.0 | 0,3 % top-1 en vistos (step 5000) | HF |
| Adaptadores GRPO de recompensa densa (500 / 1000 pasos) | LoRA RL | google/gemma-4-E2B | Verbalizar activacion capa 23 | no disponible | 0,5 % / 1,0 % en vistos; 1,5 % en no vistos (nominal, no significativo tras correccion) | HF (dentro del proyecto) |
| Corpus original reentrenado con este recetario (2 semillas) | LoRA AV | google/gemma-4-E2B | Control de etiquetas | CC BY 4.0 | 0,5 % top-1 en vistos | HF (dentro del proyecto) |

No se dispone de datos sobre verbalizadores NLA comparables de otros proyectos en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento sobre activaciones no vistas al nivel del azar: recuperacion top-1 del 0,5 % (1/197, p = 0,29) y puntuaciones de calidad de 0,06/3 y 0,19/3 con dos jueces, no significativas frente a la linea base no entrenada. No debe usarse como verbalizador fiable en produccion.
- Contaminacion grave del pool de evaluacion: 383 de los 580 documentos (66 %) estan literalmente en el entrenamiento. Las cifras pool-wide (54,1 % / 47,1 % en step 14000) estan dominadas por documentos memorizados y no deben citarse como rendimiento en generalizacion.
- Cifras retiradas por el propio autor: la media "1,70/3, usable" y la lectura de 273-314x como rendimiento en datos no vistos fueron retiradas; la correccion del 30 de diciembre de 2026 deja constancia de ello.
- Conflicto de interes declarado: el 0,63/3 del split limpio proviene de un juez con conflicto de interes divulgado.
- Resultados nominales no concluyentes: el 1,5 % (3/197) de los adaptadores GRPO no sobrevive a la correccion por los 14 tests del analisis y esos checkpoints carecen de control de no inyeccion.
- Entrenamiento incompleto: detenido en el paso 14360, por debajo del horizonte preregistrado de 20000 pasos.
- Idioma: solo ingles; no hay evaluacion en otros idiomas.
- Restricciones de licencia: el adaptador es CC BY 4.0, pero su uso hereda las condiciones del modelo base `google/gemma-4-E2B`, que deben verificarse por separado para uso comercial.
- Generacion corta: la evaluacion usa 24 tokens greedy, de modo que la utilidad practica para descripciones mas largas no esta caracterizada.
- Madurez: 0 descargas y 1 like en el momento de la ficha, actualizado el 31 de diciembre de 2026; proyecto de investigacion, no un componente de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Solshine/gemma-4-e2b-nla-L23-av-priordev-relabel-v1-wd3
- Modelo predecesor: https://huggingface.co/Solshine/gemma-4-e2b-nla-L23-av-priordev-wd3-20k
- Modelo base: `google/gemma-4-E2B`
- Paper y blog acompanantes mencionados en la model card: no disponibles como enlaces en la informacion proporcionada.
