# veeso/usem-lab-potion-2m-embedded-en

## Resumen

`veeso/usem-lab-potion-2m-embedded-en` es un artefacto de laboratorio publicado por el desarrollador veeso dentro del estudio µSEM (issue `veeso/esp-agent#88`). Se trata de un modelo de embeddings estaticos derivado de `minishlab/potion-base-2M` mediante model2vec, en el que se ha sustituido el vocabulario general en ingles por uno adaptado a comandos y manuales de sistemas embebidos. El objetivo del experimento es comprobar si un vocabulario especializado puede reemplazar al ingles general en tareas de enrutado de comandos y recuperacion de documentacion tecnica sin degradar el rendimiento.

El autor lo describe explicitamente como "un artefacto de laboratorio, no un lanzamiento". El candidato seleccionado es `c3-embedded-adapted`, con una matriz de 16.000 x 64 pesos en F32 (1.024.000 parametros, unos 4,3 MB empaquetados). El modelo base Potion 2M tiene 29.528 x 64 (1.889.792 parametros, 8 MB empaquetados).

La relevancia actual es limitada pero concreta: demuestra que es viable ejecutar busquedas semanticas y enrutado de comandos en microcontroladores como el ESP32-S3 (240 MHz, sin PSRAM) con latencias de 574 µs por busqueda en caliente y 3.013 µs por turno, sin asignaciones de memoria tras el calentamiento. Publicado el 11 de diciembre de 2026, cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec, sin transformer; lookup de vectores por token y pooling) |
| Parametros totales | 1.024.000 (candidato C3, matriz 16.000 x 64 en F32); el modelo base Potion 2M tiene 1.889.792 (29.528 x 64) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings estaticos, sin ventana de contexto definida) |
| Tipos de cuantizacion | F32 en los pesos publicados; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, tokenizer.json, config.json, recipe.json, reference.json y model.bin (imagen empaquetada por esp-agent-pack) |

## Arquitectura y entrenamiento

Modelo de embeddings estaticos generado con model2vec a partir de `minishlab/potion-base-2M`. No emplea atencion ni transformer en inferencia: cada token se mapea a un vector de 64 dimensiones y la representacion de la secuencia se obtiene por pooling. El vocabulario final conserva 15.483 tokens de Potion, anade 517 palabras de dominio y descarta 14.045. Aproximadamente 9.827 entradas aparecen en el texto de entrenamiento; las otras 6.173 son tokens de Potion cuyos vectores estan mas cerca de ese corpus (1.577 de ellos son no ASCII, casi todos caracteres sueltos de otros alfabetos).

El ajuste se realizo con fine-tuning contrastivo usando `MultipleNegativesRankingLoss`, lotes sin duplicados de 2.048, semilla 42 y ejecucion en CPU. La rejilla de busqueda cubrio tasas de aprendizaje de 0,01 y 0,05 con 1 a 3 epocas; el candidato C3 se entreno con lr 0,01 y 3 epocas. Dado que las filas de Potion tienen norma mediana en torno a 70, esos learning rates las desplazan solo alrededor de un 1%. El dataset es `veeso/usem-lab-en-splits` en la revision `fe1cb89b2a2ae34fc2c6e22122ed3fd32f2cfdcd` y la receta se fijo sobre validacion antes de puntuar el split de test una unica vez.

## Capacidades

- Generacion de embeddings de frases para busqueda semantica y recuperacion de documentacion tecnica.
- Enrutado de comandos: clasificacion de comandos de usuario contra un conjunto de acciones predefinidas mediante similitud vectorial.
- Recuperacion de pasajes en manuales (evaluado con Hit@3 sobre preguntas de manual).
- Recuperacion sobre texto general en ingles (evaluado con Hit@3 sobre preguntas de SQuAD).
- Inferencia en microcontroladores: ejecutable en ESP32-S3 a 240 MHz sin PSRAM, con busquedas en caliente sin asignaciones de memoria.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es un modelo de embeddings, no generativo.

## Casos de uso

- Enrutado de comandos en dispositivos embebidos: el modelo compara el embedding de la frase del usuario con los embeddings de acciones predefinidas; con 574 µs por busqueda en caliente en ESP32-S3, es viable en un bucle de interaccion en tiempo real sin conexion a red.
- Busqueda semantica en manuales tecnicos offline: indexando pasajes de documentacion y recuperando los tres mas cercanos (Hit@3 del 65,6% en test), util para asistentes de campo sin conectividad.
- Asistente de voz o texto en microcontroladores: integrado con un reconocedor de voz local, permite resolver consultas sobre el propio dispositivo con un coste de memoria minimo (heap y pila constantes, sin asignaciones tras el calentamiento).
- Filtrado y clasificacion de intenciones en firmware: descartar comandos ambiguos o fuera de dominio antes de invocar acciones, reduciendo acciones erroneas (10 acciones erroneas en test frente a 12 del Potion 2M original).
- Deteccion de similitud entre descripciones de incidencias y entradas de una base de conocimiento tecnica, con un modelo de 4,3 MB embebible en el propio producto.
- Prototipado de recuperacion de informacion en ingles general: con Hit@3 del 61,7% en SQuAD, sirve como linea base ligera para tareas de QA extractivo en entornos con recursos muy limitados.
- Experimentacion academica sobre vocabularios especializados: el artefacto incluye receta, referencia de vectores y script de reproduccion, lo que facilita replicar el estudio y comparar variantes de vocabulario.

## Benchmarks y rendimiento

Datos de test (438 comandos, 745 negativos, 442 preguntas de manual, 141 preguntas de SQuAD):

| Candidato | Enrutado de comandos | Acciones erroneas | Manual Hit@3 | SQuAD Hit@3 |
|---|---:|---:|---:|---:|
| C0 Potion 2M | 20,8% | 12 | 62,2% | 60,3% |
| C1 potion-adapted | 20,5% | 10 | 62,7% | 61,7% |
| C2 embedded-unadapted | 19,6% | 10 | 66,1% | 61,7% |
| C3 embedded-adapted | 19,9% | 10 | 65,6% | 61,7% |
| C4 embedded-student | 20,8% | 15 | 54,5% | 51,1% |

Datos de validacion (523 comandos, 767 negativos, 278 preguntas de manual, 182 preguntas de SQuAD):

| Candidato | Enrutado de comandos | Acciones erroneas | Manual Hit@3 | SQuAD Hit@3 |
|---|---:|---:|---:|---:|
| C0 Potion 2M | 19,1% | 15 | 61,2% | 63,7% |
| C1 potion-adapted | 19,3% | 15 | 61,9% | 63,7% |
| C2 embedded-unadapted | 19,1% | 10 | 61,9% | 58,2% |
| C3 embedded-adapted | 19,1% | 10 | 62,9% | 58,2% |
| C4 embedded-student | 20,8% | 17 | 51,4% | 50,5% |

En test, el Manual Hit@3 de C3 supera al de C0 en 3,4 puntos (intervalo del 95%: 0,2 a 6,6) y su enrutado de comandos queda 0,9 puntos por debajo (intervalo: -2,7 a 0,9). El resultado de enrutado supera por un solo comando el limite del estudio (mas del 95% de C0). En validacion ninguna de las dos diferencias es distinguible de cero. El autor senala que el enrutado es bajo en todos los modelos, C0 incluido, porque la politica de coincidencia por defecto rechaza la mayoria de comandos como inciertos.

En la linea base congelada de esp-agent, C0 supera 10 de 12 busquedas y 12 de 12 turnos; C3 supera 11 de 12 y 12 de 12, tanto en host como en ESP32-S3. En placa (ESP32-S3, 240 MHz, sin PSRAM), C3 tarda 574 µs por busqueda en caliente (C0: 613 µs) y 3.013 µs por turno (C0: 3.031 µs), con el mismo uso de heap y pila y sin asignaciones en busqueda caliente.

## Requisitos de hardware

- VRAM para inferencia: despreciable; el candidato C3 ocupa unos 4,3 MB empaquetados (8 MB el Potion 2M base) y los pesos son F32.
- GPU recomendadas: no se requiere GPU; el entrenamiento se ejecuto en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en microcontroladores como el ESP32-S3 a 240 MHz sin PSRAM.
- Opciones de despliegue: model2vec (libreria oficial), esp-agent con la imagen `model.bin` generada por `esp-agent-pack`, y cualquier runtime que cargue safetensors y tokenizer.json.
- Latencia y throughput: 574 µs por busqueda en caliente y 3.013 µs por turno en ESP32-S3; no se publican cifras de throughput en host ni en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Notas |
|---|---:|---:|---|---|---|
| usem-lab-potion-2m-embedded-en (C3) | 1.024.000 | 64 | no disponible | MIT | Vocabulario adaptado a embebidos, 4,3 MB empaquetados |
| minishlab/potion-base-2M (C0) | 1.889.792 | 64 | no disponible | MIT | Modelo base general en ingles, 8 MB empaquetados |
| BGE base (referencia del estudio) | no disponible | no disponible | no disponible | no disponible | Usado como profesor para el candidato C4 destilado |
| C4 embedded-student | 1.024.000 | 64 | no disponible | MIT | Destilado de BGE base; peor rendimiento en todas las metricas |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de embeddings estaticos de proposito general (por ejemplo, variantes de Model2Vec o fastText) en las mismas tareas.

## Limitaciones y advertencias

- Es un artefacto de laboratorio, no un lanzamiento; el autor lo declara explicitamente y lo vincula al trabajo futuro del issue `#111`.
- El enrutado de comandos es bajo (19,9% en test) porque la politica de coincidencia por defecto rechaza la mayoria de comandos como inciertos; las cifras solo son comparables entre candidatos, no como rendimiento absoluto.
- El vocabulario contiene 6.173 entradas rellenadas por proximidad vectorial, de las cuales 1.577 son no ASCII y quedan palabras inglesas no relacionadas; el autor estima que solo unas 9.800 entradas son utiles.
- El ajuste fino aporta poco: C2, sin entrenamiento, obtiene resultados practicamente identicos a C3.
- El modelo solo soporta ingles; no hay capacidades multilingues.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- Las piezas por palabra empeoran en SQuAD (de 1,0897 a 1,2795), lo que sugiere menor cobertura del vocabulario general.
- No se han publicado datos sobre sesgos, alucinacion (no aplica al no generar texto) ni comportamiento fuera del dominio de embebidos.
- La licencia MIT permite uso comercial, pero al ser un artefacto de laboratorio sin validacion externa, su uso en produccion requiere evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-potion-2m-embedded-en
- Dataset de evaluacion: https://huggingface.co/datasets/veeso/usem-lab-en-splits/tree/fe1cb89b2a2ae34fc2c6e22122ed3fd32f2cfdcd
- Issue del estudio µSEM: https://github.com/veeso/esp-agent/issues/88
- Issue de continuacion: https://github.com/veeso/esp-agent/issues/111
- Repositorio de reproduccion: https://github.com/veeso/usem
- Modelo base: https://huggingface.co/minishlab/potion-base-2M
