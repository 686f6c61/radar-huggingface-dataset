# teal33t/periscope-v1-qwen4-35b-lora

## Resumen

Periscope v1 es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales) por el autor teal33t. Su proposito es concreto: recibe el texto de un post de filtracion de ransomware y devuelve una evaluacion estricta en JSON con la empresa afectada, su industria y pais, los tipos de datos expuestos, una valoracion de severidad, un resumen breve y las evidencias citadas literalmente del texto original. Cuando el post no identifica una empresa, el modelo se abstiene en lugar de inventar una respuesta.

El adaptador ocupa 114 MB (28,5 millones de parametros entrenables) y se distribuye tanto en formato PEFT (safetensors) como en GGUF para llama.cpp. La relevancia de este lanzamiento radica en su enfoque de evaluacion: el autor publica un benchmark de 445 filas etiquetadas en cuatro tareas (company_profile, file_tree_triage, volume_audit y abstention) donde exige validez JSON estricta, conformidad con el esquema y citas de evidencia literales, reportando tasas de exito del 96,9% frente al 0,0% del modelo base sin ajuste. Es un ejemplo de adaptacion SFT de bajo coste para una tarea de triaje de ciberseguridad muy acotada.

El modelo esta orientado exclusivamente al ingles y su licencia es Apache 2.0. La documentacion del autor advierte que el benchmark no se ha publicado y que ciertas rutas de despliegue (pesos en BF16 o servido con vLLM como modulo LoRA) no fueron probadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B; modelo base MoE de 35B |
| Parametros totales | 35B en el modelo base; 28,5M parametros entrenables en el adaptador (rango 32, alpha 64, 130 pares LoRA) |
| Parametros activos | no disponible (el modelo base es MoE, pero no se especifica el numero de parametros activos) |
| Longitud de contexto | no disponible (la configuracion de ejemplo usa max_seq_length=4096) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes), requisito del entrenamiento y del benchmark; GGUF para llama.cpp |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se entrena con tecnicas de SFT sobre el modelo base Qwen4-35B-A3B, que es una arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales. El adaptador es un LoRA de rango 32 con alpha 64, que modifica 130 pares de capas y suma 28,5 millones de parametros entrenables (114 MB en disco). El entrenamiento se realizo con Unsloth y PEFT sobre la version 4-bit (bitsandbytes NF4) del modelo base, y el procedimiento de inferencia documentado carga precisamente esa comunidad 4-bit: Unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit.

La innovacion tecnica del proyecto no esta en el modelo sino en el diseno de la tarea: se definen cuatro tareas (company_profile, file_tree_triage, volume_audit y abstention), cada una con un system prompt especifico almacenado en system_prompts.json, y se verifican las respuestas mediante un verificador que exige JSON valido, conformidad de todos los campos con el esquema y que cada cadena de evidencia aparezca literalmente en la entrada. El autor no detalla la composicion exacta del dataset de entrenamiento ni el numero de tokens, aunque si documenta que 214 de las 445 filas del benchmark pertenecen a 7 grupos de filtraciones que no estan representados en el conjunto de entrenamiento, y que el split de validacion empleado para seleccionar el mejor checkpoint contiene 203 filas de esos grupos.

## Capacidades

- Generacion de texto en ingles con formato de salida estricto (JSON valido) para tareas de triaje.
- Extraccion estructurada de entidades: empresa afectada, industria (18 clases), pais, tipos de datos expuestos, severidad y accion recomendada.
- Citacion literal de evidencias: las cadenas de evidencia deben aparecer textualmente en el post de entrada.
- Abstención controlada: el modelo devuelve una decision de no respuesta cuando el post no identifica una empresa, en lugar de alucinar.
- Evaluacion de afirmaciones (claim_assessment) y propuesta de accion (recommended_action) en el dominio de filtraciones de ransomware.
- Soporte de modos de pensamiento: el chat template se invoca con enable_thinking=False en el ejemplo, lo que indica que las etiquetas think del modelo base pueden desactivarse.
- Capacidades de tool calling, agentes y multilingues: no documentadas; el modelo esta especializado en una unica tarea y solo en ingles.

## Casos de uso

- Triaje automatizado de posts en leak sites: el modelo analiza el texto de una publicacion y devuelve un JSON con la empresa, sector, pais, severidad y evidencias literales, reduciendo el trabajo manual de analistas de seguridad.
- Enriquecimiento de alertas en un SIEM: la salida JSON se puede inyectar directamente en un pipeline de deteccion para priorizar incidentes segun la severidad estimada.
- Evaluacion de volumen y arbol de ficheros filtrados: las tareas volume_audit y file_tree_triage permiten estimar el alcance de una filtracion a partir del listado de ficheros que el actor publica.
- Deteccion de abstención en informes no concluyentes: cuando un post no identifica a una empresa, el modelo lo declara explicitamente, evitando falsos positivos en un sistema de alertas.
- Analisis post-mortem de campanas de ransomware: el campo claim_assessment puntua la credibilidad de las afirmaciones del actor y recommended_action sugiere respuestas (p. ej. notificar, contactar, ignorar).
- Integracion en clientes de verificacion: el repositorio incluye un cliente Python (periscope_client.py) con un post-filtro que descarta evidencias no literales y mapea etiquetas de industria fuera del conjunto de 18 clases; el modelo se usa como backend de ese cliente.
- Investigacion academica sobre alucinacion y citacion de evidencias: el benchmark compara modelos base y ajustados en tasas de citacion literal y abstention, sirviendo de plantilla para evaluar modelos en tareas de extraccion fiable.

## Benchmarks y rendimiento

Los datos proceden del benchmark publicado en la model card: 445 filas etiquetadas en cuatro tareas. La columna "Base" se midio sobre una muestra estratificada de 100 filas, no sobre las 445 completas.

| Metrica (445 filas) | Base Qwen4-35B-A3B | Periscope v1 (35B) | Tras los chequeos del cliente |
|---|---|---|---|
| Validez JSON estricta | 0,0% | 100,0% | 100,0% |
| Pasa el verificador completo | 0,0% | 96,9% | 98,7% |
| Evidencia citada literalmente | 0,0% | 99,1% | 100,0% |
| Decision de abstención correcta | 0,0% | 96,4% | 96,4% |
| Filas de abstención decididas correctamente (44) | 0,0% | 100,0% | 100,0% |
| industry: exact match / macro-F1 (384) | 0,0% / 0,000 | 82,3% / 0,552 | 83,1% / 0,672 |
| country: exact match / macro-F1 (361) | 0,0% / 0,000 | 92,5% / 0,954 | 92,5% / 0,954 |
| severity: exact match / macro-F1 (204) | 0,0% / 0,000 | 75,5% / 0,567 | 75,5% / 0,567 |
| claim_assessment: exact match / macro-F1 (75) | 0,0% / 0,000 | 88,0% / 0,751 | 88,0% / 0,751 |
| recommended_action: exact match / macro-F1 (102) | 0,0% / 0,000 | 66,7% / 0,532 | 66,7% / 0,532 |

Porcentaje de filas que pasan el verificador por tarea: company_profile 96,4% (224 filas), file_tree_triage 99,0% (102), volume_audit 93,3% (75), abstention 100% (44). En las 214 filas pertenecientes a 7 grupos de filtraciones no vistas durante el entrenamiento, la validez JSON es del 100,0%, el pase completo del verificador del 95,8% y la citacion literal del 98,1%.

Velocidad medida con una RTX 5090 (32 GB): 14,2 tokens/s con todas las capas en VRAM (hasta 25,7 GB usados) y 4,1 tokens/s con parte de las capas en memoria del sistema. No se han publicado comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el benchmark uso hasta 25,7 GB con todas las capas en VRAM sobre una RTX 5090 de 32 GB; parte de las capas en memoria del sistema provoca caida de rendimiento a 4,1 tokens/s.
- GPU recomendadas: RTX 5090 de 32 GB (configuracion medida); no se documenta el soporte en A100, H100 u otras GPU.
- GPU de consumo: si cabe en una RTX 5090; el comportamiento en GPU de 24 GB o inferiores no esta documentado.
- Opciones de despliegue: el autor documenta el flujo Unsloth + PEFT sobre la build 4-bit bnb de Qwen4-35B-A3B, y distribuye el adaptador en GGUF para llama.cpp. El servido con vLLM como modulo LoRA no fue probado.
- Latencia y throughput: 14,2 tokens/s (todo en VRAM) y 4,1 tokens/s (parcialmente en sistema) medidos en el benchmark; el parametro max_new_tokens usado es 512.
- Alternativa ligera: el autor publica Periscope-Mini como GGUF de 4B que funciona en CPU (teal33t/periscope-mini-4b-gguf).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Periscope v1 (Qwen4-35B-A3B LoRA) | 35B base + 28,5M adaptador | no disponible (ej. con 4096) | 96,9% verificador en 445 filas | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Qwen4-35B-A3B (base) | 35B (MoE) | no disponible | 0,0% en JSON estricto y verificador segun el benchmark del autor (muestra de 100 filas) | no disponible en la informacion proporcionada | Hugging Face |
| Periscope-Mini (4B GGUF) | 4B | no disponible | no disponible | no disponible en la informacion proporcionada | teal33t/periscope-mini-4b-gguf |
| Modelos generalistas de extraccion JSON | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha identificado en la informacion disponible un tercer modelo especializado en triaje de filtraciones de ransomware que sirva como comparacion directa.

## Limitaciones y advertencias

- Validacion restringida: el adaptador se entreno y se evaluo sobre la build 4-bit (bitsandbytes NF4) del modelo base; cargarlo sobre pesos BF16 o servirlo con vLLM como modulo LoRA no se ha probado.
- Benchmark no publico: las 445 filas del benchmark no se han publicado, por lo que las cifras no son reproducibles de forma independiente.
- Abstención no medida en grupos no vistos: las 214 filas de grupos de filtraciones no vistos no incluyen filas de abstención, de modo que la abstención en dominios nuevos no esta evaluada.
- Sesgo linguistico: solo se ha entrenado en ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Falsos negativos en abstention: la decision de abstención tiene un 96,4% de acierto en el total; un 3,6% de errores implica casos en que el modelo no se abstiene o se abstiene indebidamente.
- Tareas con rendimiento moderado: recommended_action (66,7% exact match), severity (75,5%) e industry (82,3%, macro-F1 0,552) son las tareas mas debiles; el post-filtro del cliente solo corrige la industria y las evidencias no literales.
- Riesgo de alucinacion controlado parcialmente: el diseno exige citas literales y verificacion, pero el 3,1% de filas no supera el verificador antes de ejecutar el post-filtro del cliente (2,6% tras el).
- Contexto: no se documenta la longitud de contexto soportada; el ejemplo de inferencia usa 4096 tokens, lo que puede ser insuficiente para posts muy extensos.
- Licencia: Apache 2.0 permite uso comercial siempre que se conserve el aviso de licencia; debe verificarse ademas la licencia del modelo base Qwen4-35B-A3B, que no se detalla en la informacion proporcionada.
- Dependencia del entorno: el ejemplo de inferencia usa el tokenizador personalizado Qwen4Tokenizer, cuyo codigo se distribuye con el repositorio del modelo base; su carga es un requisito tecnico adicional en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teal33t/periscope-v1-qwen4-35b-lora
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF de 4B en CPU: https://huggingface.co/teal33t/periscope-mini-4b-gguf
- Codigo, cliente, verificador y harness de evaluacion en GitHub: https://github.com/teal33t/periscope-mini
