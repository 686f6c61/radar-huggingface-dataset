# ya9919/laya-finance-matched-sft-continued-200k

## Resumen

`ya9919/laya-finance-matched-sft-continued-200k` es un checkpoint de investigacion de 421 millones de parametros desarrollado por el autor `ya9919` en el marco del proyecto S²-MAS, un entorno de simulacion multiagente a escala social orientado al estudio de decisiones financieras de hogares. El modelo no es un generador de texto conversacional: es un clasificador de opciones con cabeza de decision (decision head) que puntua menus completos de respuestas candidatas para preguntas de eleccion financiera, como la tenencia de tarjetas de credito, cuentas de deposito o cuentas de valores.

Tecnicamente se construye sobre el encoder `answerdotai/ModernBERT-large`, al que se anade una cabeza de decision Laya de dos capas. Este checkpoint concreto es el control de continuacion por entropia cruzada (CE) dentro de la ruta de puntuacion de opciones del benchmark comun del proyecto: parte del modelo SFT `ya9919/YN-421m-sft-200k` y vuelve a leer los mismos 200.000 ejemplos durante una pasada adicional, seleccionando el checkpoint tras 50.688 presentaciones adicionales.

Su relevancia es metodologica: sirve como referencia controlada frente a la variante RLCD200 bajo un presupuesto de entrenamiento identico, y frente a la Laya nativa original. Sobre un conjunto de test de 240.458 registros QA alcanza un 73,8986 % de accuracy y un F1 macro por pregunta del 36,1732 %, sin decisiones invalidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT-large) con cabeza de decision Laya de dos capas |
| Parametros totales | 421.293.830 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia reportada en BF16 nativo) |
| Idiomas soportados | Ingles (en) |
| Licencia | S²-MAS Controlled Model Research License v1.2 (no comercial, sin redistribucion) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| Precision de inferencia | PyTorch BF16 nativo |
| Modelo base | ya9919/YN-421m-sft-200k |
| Libreria | laya |
| Descargas | 21 |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder `answerdotai/ModernBERT-large` como columna vertebral y conserva la cabeza de decision original de dos capas del framework Laya. La inferencia puntua conjuntamente el estado del hogar, la pregunta y el menu completo de candidatos, emitiendo una puntuacion por opcion en lugar de generar texto libre. Esto elimina la posibilidad de respuestas invalidas fuera del menu, algo que el checkpoint confirma con cero decisiones invalidas en el test comun.

El entrenamiento es una continuacion por entropia cruzada desde el checkpoint SFT ajustado. Se utilizan 200.000 filas distintas de la particion fija de entrenamiento decision-QA, con una pasada completa adicional que aporta 200.000 exposiciones terminales; el checkpoint final se selecciona tras 50.688 presentaciones de esta etapa, acumulando 250.688 exposiciones y 200.000 filas distintas. La seleccion se realiza sobre un conjunto de desarrollo fijo de 20.000 ejemplos, antes de tocar el test. No se reporta en la informacion disponible el volumen total de tokens de preentrenamiento del encoder base, la composicion del dataset mas alla de la particion decision-QA, ni si hubo etapas de RLHF o DPO en este checkpoint (la variante RLCD200 es un metodo separado de comparacion).

## Capacidades

- Clasificacion de opciones financieras: puntua menus de candidatos para preguntas de eleccion binaria o multiple sobre productos y habitos financieros del hogar.
- Puntuacion condicionada por estado: la inferencia requiere proporcionar un estado de hogar junto con la pregunta y el menu.
- Cero decisiones invalidas: al restringir la salida al menu de candidatos, no emite opciones fuera del conjunto definido.
- Respuesta a preguntas de finanzas de consumo: tarjetas de credito activas, cuentas de deposito a la vista en renminbi, cuentas de valores y depositos a plazo no vencidos, entre otras.
- Evaluacion a escala de agentes sinteticos: disenado para integrarse en el motor de simulacion S²-MAS con millones de hogares sinteticos.
- Idioma: unicamente ingles.
- No soporta generacion de texto libre, tool calling, function calling, razonamiento multi-paso ni modos de pensamiento; su salida es una distribucion sobre opciones.

## Casos de uso

- Simulacion de decisiones de consumo a escala: el modelo puntua, para cada hogar sintetico, la probabilidad de cada opcion de un menu financiero, alimentando el motor de transicion de estados del proyecto S²-MAS con 12 millones de agentes bajo condiciones emparejadas.
- Investigacion economica con datos de encuesta: permite estimar la distribucion de respuestas de hogares ante preguntas de tenencia de productos financieros, usando datos de encuesta reales como referencia de aprendizaje.
- Benchmark de metodos de decision: sirve como control de continuacion CE frente a variantes RLCD y a la Laya nativa, con presupuesto de entrenamiento identico y test comun de 240.458 registros.
- Validacion de pipelines de QA financiero: al no producir decisiones invalidas, es util para verificar que un pipeline de evaluacion restringe correctamente las salidas al menu de candidatos.
- Analisis de sensibilidad por version de pregunta: su F1 macro por pregunta permite comparar el rendimiento entre las 119 versiones de pregunta del test y detectar clases minoritarias mal cubiertas.
- Estudio de estabilidad de checkpoints: la seleccion sobre 20.000 ejemplos de desarrollo y el seguimiento de exposiciones acumuladas permiten analizar la curva de aprendizaje de una continuacion corta sobre un SFT ya ajustado.
- Reproduccion academica de comparativas controladas: util para replicar la comparacion CE frente a RLCD200 bajo el mismo presupuesto de pasada adicional.

## Benchmarks y rendimiento

Test comun: 240.458 registros QA, 119 versiones de pregunta y 8.275 grupos de encuestado/hogar. La accuracy pondera cada registro por igual; las decisiones invalidas cuentan como incorrectas. El F1 macro por pregunta promedia sobre todas las clases candidatas definidas en cada version y pondera las 119 versiones por igual.

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones invalidas |
|---|---:|---:|---:|
| Este checkpoint | 73,8986 | 36,1732 | 0 |
| SFT200 (padre) | 73,8753 | 35,9949 | 0 |
| Laya nativa original, referencia BF16 emparejada | 60,1972 | 29,5995 | 0 |

Diferencias reportadas en el paper: frente al padre SFT200, +0,0233 puntos de accuracy (IC 95 % −0,0288 a 0,0731) y +0,1783 puntos de F1 macro (0,0762 a 0,2770). Frente a RLCD200 bajo el mismo presupuesto de pasada adicional, +0,1229 puntos de F1 (IC 95 % 0,0330 a 0,2073). El intervalo de accuracy frente al padre incluye el cero, por lo que la mejora en accuracy no es concluyente.

## Requisitos de hardware

- VRAM estimada: con 421 millones de parametros, en BF16 el peso ocupa aproximadamente 0,85 GB; en FP32, unos 1,7 GB. La inferencia BF16 con activaciones y menu de candidatos se mantiene holgadamente por debajo de 4 GB.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; una RTX 4090 o A100 no aportan ventaja por capacidad, solo por throughput en lotes grandes.
- Consumer GPU: si, cabe en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la model card indica usar la interfaz de inferencia nativa de Laya con la configuracion de encoder, tokenizer y cabeza de decision suministrados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al tratarse de un encoder con cabeza de clasificacion, esos runtimes de generacion no son aplicables directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy test comun (%) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este checkpoint (CE continuation) | 421 M | No disponible | 73,8986 | S²-MAS v1.2, solo investigacion | Hugging Face, 21 descargas |
| ya9919/YN-421m-sft-200k (padre) | 421 M | No disponible | 73,8753 | S²-MAS v1.2 | Hugging Face |
| Laya nativa original (referencia BF16) | No disponible | No disponible | 60,1972 | No disponible | Referencia del paper |
| RLCD200 (misma ruta, presupuesto igual) | 421 M (presumible) | No disponible | No disponible (F1 0,1229 puntos inferior) | S²-MAS v1.2 | Hugging Face |

No se dispone de comparacion con modelos de clasificacion financiera de proposito general ni con LLMs generativos, ya que la tarea (puntuacion de menus cerrados condicionada por estado del hogar) no es directamente comparable.

## Limitaciones y advertencias

- Licencia restrictiva: S²-MAS Controlled Model Research License v1.2 permite unicamente uso cientifico no comercial, prohibe la redistribucion y prohibe la ingenieria inversa, extraccion o destilacion no autorizadas. No es apta para produccion comercial.
- Idioma unico: solo ingles; no hay soporte multilingue verificado.
- Tarea acotada: no genera texto ni razona; solo puntua opciones de un menu predefinido. Usarlo fuera de ese esquema produce resultados sin sentido.
- Requiere estado del hogar: sin un estado valido en la entrada, la inferencia no es significativa, segun advierte la propia model card.
- F1 macro bajo en terminos absolutos (36,17 %): el rendimiento en clases minoritarias dentro de cada version de pregunta es debil, aunque la accuracy agregada sea alta.
- Mejora no concluyente en accuracy: el intervalo de confianza frente al padre incluye el cero; la ventaja solida esta en F1 macro.
- Riesgo de sesgo: entrenado con datos de encuesta reales sobre finanzas de hogares; puede heredar sesgos de representacion de la encuesta original. No se documenta analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede asignar probabilidad alta a opciones incorrectas en hogares atipicos.
- Motor privado: la implementacion del motor GENESE/MAS no es publica, lo que limita la reproducibilidad completa del entorno de simulacion.
- Ecosistema reducido: 21 descargas y 0 likes; sin pipeline declarado ni soporte de runtimes estandar, la integracion depende de la libreria Laya.
- Fecha de creacion futura en los metadatos (2026-10-19): conviene verificar la procedencia y vigencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ya9919/laya-finance-matched-sft-continued-200k
- Modelo base SFT: https://huggingface.co/ya9919/YN-421m-sft-200k
- Repositorio del proyecto S²-MAS: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-421m-ce-200k/blob/main/LICENSE
- Ejemplos QA en JSON: qa_examples.json (referenciado en la model card del repositorio)
- Encoder base: https://huggingface.co/answerdotai/ModernBERT-large
