# ponnamudi/gemma-spice-energy

## Resumen

`ponnamudi/gemma-spice-energy` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo multimodal `google/gemma-4-E2B-it`, desarrollado por el usuario ponnamudi en el marco de la White Circle Halo Competition (pista `ft-gemma`, dominio de ciencias de la vida). El adaptador especializa un LLM generalista de 2B parametros en una tarea cientifica concreta: predecir la energia de formacion cuantica de una molecula, en Hartree, a partir de sus numeros atomicos y sus coordenadas cartesianas 3D en bohr. La evaluacion se realiza en kcal/mol (1 Hartree = 627,509474 kcal/mol).

El interes del trabajo no reside en superar a los potenciales interatomicos especializados (MACE-OFF23/24 o AIMNet2, que alcanzan MAE de 0,5-1,5 kcal/mol en SPICE), sino en medir hasta donde se puede llevar un LLM de texto de 2B parametros alimentado con coordenadas 3D crudas mediante LoRA SFT. El resultado es notable en terminos de formato: el adaptador pasa de una tasa de parseo del 92,99 % en el modelo base a un 100 % y reduce el MAE de 7.612,51 a 40,68 kcal/mol sobre el split de test completo de SPICE 2.0.1 (194.350 conformeros).

Se trata de un artefacto muy especializado, con 64 descargas y sin likes, orientado a la reproducibilidad de un experimento de competicion mas que a un uso general en produccion. El repositorio ocupa 0,1 GB y contiene unicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Gemma-4 E2B, con torres de vision y audio) |
| Parametros totales | no disponible (adaptador LoRA con r=32; el modelo base es de 2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con Halo 1.3.0 mediante SFT con LoRA de rango 32, alpha 64 y dropout 0,05, aplicado a los modulos `q_proj`, `k_proj`, `v_proj` y `o_proj`. Las torres de vision y audio del modelo base quedan excluidas del ajuste. Se usa atencion `eager`, requisito para la compatibilidad con la torre de audio de Gemma-4 E2B, con longitud maxima de secuencia de 4096 y `packing: false`. El batch efectivo es de 16 (4 por dispositivo con 4 pasos de acumulacion de gradiente), learning rate de 1,0e-4 con decaimiento coseno, 32 pasos de warmup y semilla 20261206.

El entrenamiento cubre 20.000 pasos, equivalentes a 320.000 conformaciones y aproximadamente 0,198 epocas sobre el dataset `ponnamudi/spice-energy-full`, derivado de SPICE 2.0.1 con un split a nivel de molecula sin solapamiento (revision `380f2a7b46d873a5a854437ad763ab8ea5893e70`). La perdida de entrenamiento desciende de 3,650 en el paso 10 a 1,121 en el paso 20.000, con una meseta clara a partir del paso 5.010 (1,154). No se menciona RLHF ni DPO; es SFT puro sobre pares entrada-salida de energia. El modelo base empleado es la revision `4adf15748de9e1a0097b6274cee9c15836c41c37` de `google/gemma-4-E2B-it`.

## Capacidades

- Prediccion de energia de formacion molecular en Hartree a partir de numeros atomicos y coordenadas cartesianas 3D en bohr.
- Generacion de salida numerica en formato parseable de forma consistente (100 % de tasa de parseo en el test evaluado).
- Inferencia determinista con `do_sample=False` y `max_new_tokens=16`, suficiente para emitir el valor escalar de energia.
- Conserva las capacidades del modelo base Gemma-4 E2B (texto, vision y audio), aunque el adaptador no las especializa y las torres correspondientes no se ajustaron.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso especifico para esta tarea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Cribado conformacional a gran escala: dado un conjunto de conformeros generados por dinamica molecular o metodos generativos, el adaptador permite estimar energias de formacion de forma rapida en GPU de consumo, sirviendo como prefiltro antes de un calculo DFT o de un potencial interatomico especializado.
- Docencia e investigacion en quimica computacional: ilustra de forma reproducible como un LLM generalista de 2B parametros puede aproximar una magnitud cuantica a partir de coordenadas crudas, util como caso de estudio en cursos de ML para ciencias.
- Reproduccion de experimentos de competicion: el adaptador y su configuracion (Halo 1.3.0, `gemma4-e2b-spice-lora-20k.yaml`) permiten replicar el resultado del track `ft-gemma` y comparar variantes de hiperparametros.
- Generacion de baselines de referencia: proporciona una cota inferior de rendimiento (MAE de 40,68 kcal/mol) frente a la cual medir mejoras de arquitecturas equivariantes o de entrenamientos con mas epocas.
- Analisis de sensibilidad geometrica: al evaluar conformeros de la misma molecula, permite estudiar como varia la energia predicha con la geometria y detectar conformeros anomalos dentro de un pipeline de validacion.
- Prototipado de asistentes cientificos multimodales: integrado en un flujo que recibe estructuras moleculares y devuelve magnitudes fisicas, sirve para validar interfaces de LLM con datos cientificos antes de invertir en modelos especializados.

## Benchmarks y rendimiento

Evaluacion completa sobre el split de test retenido de SPICE 2.0.1 (194.350 conformeros), con `do_sample=False`, `max_new_tokens=16` y atencion `eager`:

| Modelo | Ejemplos evaluados | Tasa de parseo | MAE (kcal/mol) | RMSE (kcal/mol) |
|---|---|---|---|---|
| Baseline `google/gemma-4-E2B-it` | 194.350 / 194.350 | 92,99 % (180.734 / 194.350) | 7.612,51 (subconjunto parseado) | 10.584,54 (subconjunto parseado) |
| **`ponnamudi/gemma-spice-energy`** | **194.350 / 194.350** | **100,00 %** | **40,68** | **58,44** |

El adaptador reduce el MAE 187,1 veces (99,47 % de reduccion de error) y el RMSE 181,1 veces (99,45 %) respecto al baseline zero-shot, medido en la misma configuracion dual-T4 FP16 con `batch_size=4`. Una ejecucion previa del baseline en RTX 6000 PRO con bf16 dio 7.292,44 kcal/mol de MAE y 92,94 % de tasa de parseo. La mejora en cumplimiento de formato numerico valido es de 7,01 puntos porcentuales. No se han publicado comparaciones directas con MACE-OFF23/24 ni AIMNet2 en esta ficha; la model card solo cita sus rangos tipicos (0,5-1,5 kcal/mol de MAE en SPICE) como referencia cualitativa.

## Requisitos de hardware

- VRAM estimada: el modelo base es de 2B parametros; en bf16 ocupa aproximadamente 4-5 GB de pesos, mas el adaptador LoRA (0,1 GB) y el overhead de activaciones. El entrenamiento se realizo en configuracion dual-T4 con FP16 y `batch_size=4`.
- GPU recomendadas: T4 (validada en la evaluacion), RTX 6000 PRO (usada en una ejecucion previa del baseline), y por tamano cualquier GPU consumer con 8 GB o mas en bf16.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, incluso con margen para lotes mayores.
- Opciones de despliegue: `transformers` con `peft` (carga del adaptador y `merge_and_unload`), y por tanto compatible con los runners habituales que soporten el modelo base (vLLM, TGI) siempre que se fusionen los pesos; llama.cpp y Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. La generacion se limita a 16 tokens nuevos por conformero, lo que mantiene el coste por inferencia bajo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MAE en SPICE 2.0.1 (kcal/mol) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ponnamudi/gemma-spice-energy` | 2B (base) + LoRA r=32 | 4096 | 40,68 | Gemma Terms of Use | Hugging Face |
| Baseline `google/gemma-4-E2B-it` (zero-shot) | 2B | no disponible | 7.612,51 | Gemma Terms of Use | Hugging Face |
| MACE-OFF23/24 | no disponible | no aplica | 0,5-1,5 (rango citado) | no disponible | no disponible |
| AIMNet2 | no disponible | no aplica | 0,5-1,5 (rango citado) | no disponible | no disponible |

La comparacion con potenciales interatomicos especializados es cualitativa: la model card solo cita su rango tipico de MAE, sin ejecutar una evaluacion propia en el mismo split. No se dispone de datos de parametros, contexto ni licencia de MACE-OFF23/24 ni de AIMNet2 en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada: un MAE de 40,68 kcal/mol esta muy lejos de los 0,5-1,5 kcal/mol de los potenciales interatomicos equivariantes, por lo que no es apto para calculos termodinamicos o de reactividad que requieran exactitud quimica.
- Entrenamiento incompleto: solo 20.000 pasos (~0,198 epocas) por restricciones de computo; la model card senala como siguiente paso el entrenamiento a epocas completas y la resta de energia basal por atomo.
- El modelo no codifica simetria E(3) ni funciones de base radial; depende de que el LLM aprenda la invariancia a partir de los datos, lo que limita su generalizacion a geometrias fuera de distribucion.
- Tasa de parseo del 100 % medida con `max_new_tokens=16` y decodificacion determinista; no se garantiza con otras configuraciones de muestreo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede emitir valores numericos plausibles pero fisicamente incorrectos; no debe usarse sin validacion cruzada.
- Limitaciones de contexto e idioma: la ventana de 4096 tokens limita el numero de atomos por molecula que caben en una sola pasada; no se documentan idiomas soportados.
- Licencia: hereda los Gemma Terms of Use, con las restricciones de uso comercial que estos imponen; es necesario revisarlos antes de cualquier despliegue en produccion.
- El adaptador requiere el modelo base `google/gemma-4-E2B-it` en la revision indicada y atencion `eager`; otras configuraciones pueden romper la compatibilidad con la torre de audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ponnamudi/gemma-spice-energy
- Dataset de entrenamiento: https://huggingface.co/datasets/ponnamudi/spice-energy-full
- Space de la competicion (writeup): https://huggingface.co/spaces/ponnamudi/halo-competition-submission
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
