# thestarfarer/Ministral-3-14B-pocket-rp-judge

## Resumen

Ministral-3-14B Pocket RP-Judge es un adaptador LoRA de rango 32 entrenado sobre el modelo base Mistral AI `Ministral-3-14B-Base-2512`. Su funcion es actuar como juez local de ventanas de roleplay de foro: recibe una ventana de 512 tokens y emite una linea JSON con siete ejes de evaluacion (`own_side`, `pure_rp`, `speaker_names`, `prose_quality` de 0 a 7, `coherent`, `english` y `questionable`). Lo desarrolla el usuario `thestarfarer` y se publica bajo licencia Apache 2.0.

El adaptador destila el comportamiento de juicio de un modelo comercial fronterizo: el profesor etiqueto 122.350 ventanas de entrenamiento de roleplay de foro, de las cuales 112.129 pares (ventana, veredicto) se usaron para entrenar el LoRA y 10.221 se reservaron como conjunto de validacion separado a nivel de conversacion. La motivacion es economica y operativa: sustituir llamadas a una API tarificada por un juez local de 14B que, segun el autor, procesa unas 35.000 evaluaciones por hora en una unica A100.

Es relevante ahora porque demuestra un patron practico de destilacion de criterio subjetivo (calidad de prosa, coherencia, fidelidad al roleplay) en modelos abiertos pequenos, con analisis explicito de calibracion frente al profesor, gestion del sesgo del argmax en las notas altas mediante lectura de probabilidades y despliegue sencillo con vLLM y `LoRARequest`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA r32/alpha 64 (rsLoRA) sobre transformer denso Mistral `Ministral-3-14B-Base-2512` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 14B, tamano del adaptador no desglosado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 640 tokens durante entrenamiento; ventanas de 512 tokens validadas; 1024 y 2048 en evaluacion provisional |
| Tipos de cuantizacion | No disponible (entrenado en bf16; no constan cuantizaciones publicadas del adaptador) |
| Idiomas soportados | Ingles (solo ventanas de roleplay de foro en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Ministral-3-14B-Base-2512`, un transformer denso de 14B de Mistral AI. El LoRA tiene rango 32 con alpha 64 usando rsLoRA. Se entreno durante 1 epoca con 7.009 pasos, tasa de aprendizaje constante de 1e-5, longitud de contexto 640, precision bf16, en una unica A100-40GB durante aproximadamente 7,5 horas. El conjunto de entrenamiento consta de 112.129 pares (ventana, veredicto) extraidos de 122.350 ventanas de roleplay de foro recortadas a 512 tokens, con una muestra por turno, una cabecera de tarea fija de 15 tokens y las claves del veredicto en orden fijo. Se mantuvo la distribucion natural de notas sin sobremuestreo, y la validacion usa 10.221 pares separados a nivel de conversacion para que ninguna ventana de validacion comparta hilo ni autor con el entrenamiento.

La innovacion tecnica principal no esta en la arquitectura, sino en el protocolo de lectura. El estudiante entrenado con la distribucion natural solo recupera el 22 % de las muestras que el profesor puntuo con 5 o mas mediante argmax. En lugar de reentrenar, el autor propone leer las probabilidades del token correspondiente al digito de `prose_quality` y puntuar cada muestra por P(5)+P(6)+P(7). Con ese criterio, seleccionando las 1.500 primeras se recupera el 93 % de los cincos del profesor con precision del 28 %, y las 3.000 primeras cubren el 100 %. El modelo "sabia" la nota; el argmax simplemente era conservador. Asi se convierte en una etapa de recuperacion (retrieval) para seleccionar muestras de nota alta antes de un re-ranker mas fuerte.

## Capacidades

- Evaluacion de ventanas de roleplay de foro en un unico pase, devolviendo una linea JSON con siete ejes: `own_side`, `pure_rp`, `speaker_names`, `prose_quality` (0-7), `coherent`, `english` y `questionable`.
- Salida estructurada con claves en orden fijo; el 0,00 % de las 10.221 salidas de validacion fueron malformadas.
- Clasificacion binaria de paso/fallo (flags limpios y `prose_quality` >= 3) con F1 de 0,804 frente al profesor (precision 0,821, recall 0,788).
- Puntuacion ordinal de calidad de prosa con concordancia exacta del 0,701, dentro de ±1 del 0,998, QWK de 0,820 y MAE de 0,301.
- Deteccion de contenido sospechoso (`questionable`, kappa 0,816) y de pureza de roleplay (`pure_rp`, kappa 0,890).
- Extraccion de nombres de hablante (`speaker_names`, coincidencia flexible del 0,838).
- Recuperacion de notas altas por lectura de probabilidades P(5)+P(6)+P(7) en la posicion del digito de `prose_quality`.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito; es un juez de tarea unica.
- Solo ingles y solo roleplay de foro; no multilingue.

## Casos de uso

- Filtrado de datos para entrenamiento de modelos de roleplay: el adaptador evalúa cada ventana de 512 tokens y genera etiquetas de paso/fallo y nota de prosa, sustituyendo el coste por token de una API de modelo fronterizo por inference local.
- Seleccion de muestras de maxima calidad: ordenar los candidatos por P(5)+P(6)+P(7) y pasar el top-N a un re-ranker mas potente, usando el juez como etapa de recuperacion con 93 % de recall de los cincos del profesor en 1.500 muestras.
- Control de calidad de contenido sospechoso: usar el eje `questionable` (kappa 0,816) y `pure_rp` (kappa 0,890) para filtrar ventanas fuera de personaje o de contenido inapropiado antes de incorporarlas a un dataset.
- Anonimizacion y analisis de hablantes: la extraccion de `speaker_names` (coincidencia flexible del 0,838) permite identificar quien habla en cada ventana para auditoria o para separar por autor en splits de entrenamiento.
- Limpieza de idioma: el eje `english` descarta ventanas en otros idiomas, coherente con el hecho de que el modelo solo esta calibrado para ingles.
- Monitorizacion de corpus en produccion: el autor proceso 42.679 ventanas no evaluadas en 80 minutos con 4 fallos de parseo y una tasa de paso del 48,5 % frente al 48,2 % del profesor en la region contigua del corpus, lo que valida la calibracion a nivel de poblacion.
- Evaluacion comparativa de autores y conversaciones: agregar notas de prosa y tasas de paso por hilo permite identificar autores de alta calidad; en la revision manual, 8 de las 10 mejores ventanas por P(5+) provenian de una unica conversacion que tambien dominaba las notas maximas del profesor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La model card solo reporta concordancia con el profesor en el conjunto de validacion de 10.221 pares:

| Eje | Metrica | Valor |
|---|---|---|
| Decision de paso (flags limpios y pq >= 3) | F1 / precision / recall | 0,804 / 0,821 / 0,788 |
| `prose_quality` | Exacta / dentro de ±1 / QKW / MAE | 0,701 / 0,998 / 0,820 / 0,301 |
| `pure_rp` | kappa | 0,890 |
| `questionable` | kappa | 0,816 |
| `own_side` | kappa | 0,437 |
| `speaker_names` | coincidencia flexible | 0,838 |
| Salidas malformadas | porcentaje | 0,00 % |

| Seleccion top-N por P(5+) | Recall de cincos del profesor | Precision |
|---|---|---|
| 461 (= recuento de cincos del profesor) | 48 % | 48 % |
| 1.000 | 80 % | 37 % |
| 1.500 | 93 % | 28 % |
| 3.000 | 100 % | 15 % |

Media de calificaciones: estudiante 2,77 frente a profesor 2,86. Los errores se concentran en la frontera 2/3 ("funcional pero plano" frente a "aceptable").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre Minstrel 3 14B, cabe en una A100-40GB junto con el base en bf16.
- GPU recomendadas: A100-40GB, la unica documentada por el autor durante entrenamiento y evaluacion.
- Consumidor: no hay datos publicados sobre ejecucion en GTX/RTX; el modelo base de 14B en bf16 no cabe en una RTX 4090 (24 GB) sin cuantizacion del base, que no esta documentada.
- Despliegue: vLLM con `enable_lora=True`, `max_lora_rank=32`, `max_model_len=1536`, `dtype="bfloat16"` y `LoRARequest`; no constan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 35.000 veredictos por hora en una A100 segun el autor; 42.679 ventanas en 80 minutos en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia |
|---|---|---|---|---|
| Ministral-3-14B Pocket RP-Judge | LoRA sobre 14B | 512 tokens validados | Juez de roleplay de foro | Apache 2.0 |
| Ministral-3-14B-Base-2512 | 14B | no disponible | Modelo base generalista | no disponible |
| Modelo profesor comercial (sin identificar) | no disponible | no disponible | Juez de referencia | comercial con API tarificada |

No hay resultados publicados que comparen este adaptador con otros jueces abiertos de roleplay; no disponible.

## Limitaciones y advertencias

- Calibrado unicamente para ventanas de roleplay de foro en ingles; el rendimiento fuera de ese dominio no esta validado.
- Calibrado contra el criterio de un unico profesor comercial; hereda sus sesgos de gusto y su rubrica.
- Sesgo del argmax en notas altas: con decodificacion greedy el modelo solo recupera el 22 % de las notas 5+ del profesor; es obligatorio usar la lectura por probabilidades P(5)+P(6)+P(7) para seleccion de calidad.
- `own_side` es el eje mas debil, con kappa 0,437 frente a 0,8-0,9 en el resto.
- La calibracion en ventanas largas de 1024 y 2048 tokens no esta validada; las etiquetas generadas a esas longitudes son provisionales hasta que exista una comprobacion con el profesor.
- Los errores se concentran en la frontera entre nota 2 y 3, lo que puede afectar al filtrado fino de muestras mediocres.
- Depende del modelo base `mistralai/Ministral-3-14B-Base-2512`, cuyas condiciones de uso deben respetarse ademas de la licencia Apache 2.0 del adaptador.
- Es un juez de tarea unica: no hacerle preguntas abiertas, codigo ni tool calling.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/thestarfarer/Ministral-3-14B-pocket-rp-judge
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Base-2512
- Paper, blog o repositorios adicionales: no disponible
