# softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt

## Resumen

Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt es una variante experimental del modelo Qwen4-35B-A3B de Qwen, adaptada por el usuario softache para mejorar el comportamiento en conversaciones en ruso. El modelo parte de la cuantizacion NVFP4 para el runtime Basalt y aplica una correccion sobre la capa `lm_head` orientada a reducir la mezcla de idiomas (fugas de latin, caracteres CJK y transcripciones forzadas de terminos ingleses) sin degradar el rendimiento en otros idiomas ni en codigo.

La modificacion se inspira en el enfoque de Russian Fix LoRA, pero emplea ajustes de probabilidad mas suaves y reentrena detectores en la capa de salida que regulan la fuerza de la correccion segun el contexto y deciden en que idioma continuar el siguiente token. La correccion se aplica sobre `lm_head` en FP32 y se cuantiza a INT8, mientras que los expertos se mantienen en NVFP4. El modelo esta pensado para despliegue con el runtime Basalt y no es compatible con otras cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), INT8 (`lm_head`), BF16 en el origen de `lm_head` |
| Idiomas soportados | Ruso (principal); el modelo base soporta multiples idiomas, no detallados |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos para runtime Basalt (formato NVFP4); GGUF no disponible en esta version |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos. Sobre esa base cuantizada en NVFP4 se aplica un ajuste en la capa `lm_head`: la correccion se suma al sesgo original en FP32 y el resultado se cuantiza a INT8. Los pesos de los expertos permanecen en NVFP4.

El ajuste consiste en modificar de forma moderada las probabilidades de los tokens cirilicos y latinos, y en reentrenar detectores en la capa de salida que deciden, en funcion del contexto, la fuerza de la correccion y el idioma del siguiente token. A diferencia del enfoque Russian Fix LoRA, que eleva la probabilidad de cirilico y elimina por completo los caracteres CJK, esta variante busca un equilibrio que preserve respuestas correctas en otros idiomas y en codigo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ruso con menor incidencia de inserciones en latin, CJK y transcripciones forzadas de terminos ingleses.
- Cambio controlado a otros idiomas cuando el contexto lo requiere (el autor reporta 50/55 aciertos en la tarea de cambio a ingles con T=0.7).
- Preservacion de terminos tecnicos en ingles dentro de respuestas en ruso (50/50 en la prueba reportada).
- Generacion de codigo Python basico: el autor reporta 25/25 soluciones correctas en funciones sencillas de manual.
- Aritmetica basica: 25/25 en las pruebas reportadas.
- Modo de razonamiento configurable (`reasoning off` y `reasoning xhigh`), segun se desprende de los experimentos del autor.
- Soporte de tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en ruso: el modelo reduce las fugas de latin y CJK en respuestas rusas, lo que mejora la legibilidad en dialogos multi-turno. El autor reporta una tasa de inserciones del 3,49% con T=0.7 frente al 40,05% del NVFP4 original.
- Traduccion y cambio de idioma bajo demanda: los detectores reentrenados permiten mantener el ruso como idioma por defecto y cambiar a ingles cuando el usuario lo pide, con 50/55 aciertos en T=0.7 y 47/55 en T=1.0.
- Generacion de codigo en entornos rusoparlantes: el modelo conserva terminos tecnicos en ingles (50/50) y genera funciones Python correctas en las pruebas del autor, lo que lo hace adecuado para asistentes de programacion en ruso.
- Atencion al cliente automatizada en ruso: la reduccion de mezcla de idiomas y la capacidad de cambiar a ingles cuando el cliente lo solicita lo hacen apto para bots de soporte multi-idioma.
- Procesamiento de documentacion tecnica en ruso: el modelo evita transcribir nombres de librerias y terminos ingleses al cirilico, lo que reduce errores en documentacion y manuales.
- Despliegue con runtime Basalt en infraestructura con soporte NVFP4: al estar optimizado para esa cuantizacion, es adecuado para entornos que ya usan Basalt y requieren un modelo ruso de 35B con 3B activos.

## Benchmarks y rendimiento

Resultados reportados por el autor con T=0.7 y `reasoning off`:

| Prueba | NVFP4 original | Russian Fix v1 | Qwen4 Soviet |
|---|---:|---:|---:|
| Respuestas rusas con inserciones ajenas | 149/372 | 24/372 | 13/372 |
| Tasa de respuestas con inserciones ajenas | 40,05% | 6,45% | 3,49% |
| Cambio a ingles bajo peticion | 51/55 | 44/55 | 50/55 |
| Preservacion de terminos ingleses | 50/50 | 50/50 | 50/50 |
| Aritmetica basica | 25/25 | 25/25 | 25/25 |
| Funciones Python simples (estructura) | 25/25 | 25/25 | 25/25 |

Resultados con T=1.0 y `reasoning xhigh`:

| Prueba | Original | Russian Fix v1 | Soviet |
|---|---:|---:|---:|
| Respuestas con inserciones ajenas | 27/372 | 4/372 | 3/372 |
| Frecuencia de error | 7,26% | 1,08% | 0,81% |
| Cambio a ingles bajo peticion | 44/55 | 35/55 | 47/55 |
| Presencia de traduccion de referencia | 46/55 | 39/55 | 43/55 |
| Preservacion de terminos ingleses | 48/50 | 49/50 | 49/50 |
| Aritmetica basica | 25/25 | 25/25 | 25/25 |
| Python, coincidencia con referencia | 22/25 | 21/25 | 21/25 |
| Python, correccion de soluciones | 25/25 | 25/25 | 25/25 |

Divergencia KL reportada por el autor (reduccion frente a Russian Fix):

| Area | Russian Fix | Soviet | Reduccion de desviacion |
|---|---:|---:|---:|
| Programacion | 0,03241 | 0,00182 | 94,4% |
| Matematicas | 0,03046 | 0,00444 | 85,4% |
| Ingles | 0,00259 | 0,00074 | 71,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio es de 68,8 GB, lo que da una referencia del espacio en disco necesario.
- GPU recomendadas: no disponible. El modelo requiere soporte para NVFP4, lo que en la practica limita el despliegue a hardware compatible con esa cuantizacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Basalt (unica opcion indicada por el autor). El autor senala que la correccion esta optimizada para NVFP4 Basalt y no es compatible con otras cuantizaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ruso (inserciones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt | 35B (3B activos) | no disponible | 3,49% (T=0.7) / 0,81% (T=1.0) | Apache 2.0 | Basalt NVFP4 |
| Qwen4-35B-A3B-Basalt (NVFP4 original) | 35B (3B activos) | no disponible | 40,05% (T=0.7) / 7,26% (T=1.0) | Apache 2.0 | Basalt NVFP4 |
| Qwen4-35B-A3B-Russian-Fix-LoRA | 35B (3B activos) | no disponible | 6,45% (T=0.7) / 1,08% (T=1.0) | no disponible | LoRA |

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como una solucion experimental con tecnicas simples de ajuste; la version de release aun no esta publicada.
- Compatibilidad restringida: la correccion esta optimizada para NVFP4 Basalt y no funciona con otras cuantizaciones.
- Tasa de error residual: aunque baja, la tasa de inserciones ajenas es del 0,81% en el mejor caso, lo que el autor califica como notable en textos largos.
- Calidad de prosa: el autor indica que la ausencia de inserciones en ingles no garantiza calidad de prosa; el analisis de traduccion y cambio de idioma queda pendiente.
- Impacto en codigo: el efecto exacto sobre la calidad de codigo no esta determinado; las pruebas se limitaron a funciones sencillas de manual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben verificarse.
- Idiomas: el modelo esta orientado al ruso; el soporte de otros idiomas depende del modelo base y no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 para Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Russian Fix LoRA: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
