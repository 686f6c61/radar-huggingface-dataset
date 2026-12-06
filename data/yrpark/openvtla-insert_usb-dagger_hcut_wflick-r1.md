# yrpark/openvtla-insert_USB-dagger_hcut_wflick-r1

## Resumen

openvtla_insert_USB_dagger_hcut_wflick (r1) es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-insert_USB`, un modelo de vision-lenguaje-accion (VLA) orientado a manipulacion robotica con sensores tactiles. Lo desarrolla el usuario yrpark y se distribuye a traves de Hugging Face con la libreria openpi, el framework de entrenamiento e inferencia de Physical Intelligence. El modelo parte de un checkpoint de simulacion del entorno `insert_USB` y se especializa en la tarea de insertar un conector USB guiado por vision y tacto.

La relevancia de este checkpoint es acotada: se trata de un experimento de investigacion (exp `r1`, config `openvtla_insert_USB_dagger_hcut_wflick`) centrado en politicas de imitacion con refuerzo iterativo de datos (DAgger) y en el uso de senales tactiles como `GelSight`. Incorpora una innovacion concreta: el corte de la camara base cuando el efector esta en contacto, de modo que la politica debe decidir la accion a partir de la senal tactil y no solo de la imagen.

El modelo se entrena con flow matching como funcion de perdida, LoRA sobre los modulos `gemma_2b_lora` y `gemma_300m_lora`, un horizonte de accion de 50 pasos y 18 tokens tactiles. El repositorio ocupa 6,4 GB y contiene el checkpoint final (`4999/`) listo para servir con `scripts/serve_policy.py`. No hay evaluacion en simulador publicada y las descargas y likes son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en openpi (pi0.5) con adaptadores LoRA sobre gemma_2b_lora y gemma_300m_lora, entrada multimodal vision + tacto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint openpi (`params/` y `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con DAgger sobre `yrpark/openvtla-insert_USB` (paso 19999), que a su vez es un modelo OpenViTac de simulacion. La arquitectura sigue el esquema openpi/pi0.5: un backbone de vision-lenguaje con adaptadores LoRA (`gemma_2b_lora` y `gemma_300m_lora`) que produce acciones mediante flow matching. La entrada combina imagenes de camaras (`base_0_rgb`, `left_wrist_0_rgb`) con senales tactiles codificadas en 18 tokens (`cls_pool2`) procedentes de sensores GelSight.

El entrenamiento usa datos de demostraciones (`openvitac/insert_USB_gelsight`) y de DAgger (`openvitac/insert_USB_dagger_gelsight`), con 91 episodios y 14.956 frames muestreados 50:50. Se ejecutaron 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200 durante aproximadamente 2 horas y 55 minutos. La perdida final de entrenamiento fue 0,0008. La innovacion tecnica principal es el corte de camara en contacto: cuando el efector no esta abierto y el detector de contacto `insert_USB.npz` se activa, la camara `base_0_rgb` se elimina de la entrada tanto en entrenamiento como en inferencia. Ademas, en entrenamiento se aplica un dropout de `left_wrist_0_rgb` con probabilidad 0,5 en frames de contacto (finger < 0,035 m), forzando a la politica a decidir tambien a partir del tacto.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea `insert_USB` en simulacion.
- Fusion multimodal de vision (camaras base y muneca) y tacto (GelSight, 18 tokens).
- Politica de imitacion entrenada con flow matching y refinada con DAgger.
- Decision basada en tacto cuando la vision base se suprime por contacto.
- Robustez ante oclusion parcial de la camara de muneca en frames de contacto (dropout 0,5 en entrenamiento).
- No se documentan capacidades de lenguaje general, codigo, matematicas, tool calling ni agentes multi-paso.
- No se documentan capacidades multilingues.

## Casos de uso

- Investigacion en politicas VLA tactiles: sirve como punto de partida reproducible para experimentos de DAgger en tareas de insercion precisa, gracias a la configuracion y logs publicados.
- Benchmark de fusion vision-tacto: permite comparar el rendimiento de una politica que depende del tacto en frames de contacto frente a variantes solo visuales.
- Estudio de tecnicas de aumento de datos: el dropout condicionado por contacto es un mecanismo reutilizable en otras tareas de ensamblaje.
- Simulacion de ensamblaje de conectores: la tarea `insert_USB` es representativa de inserciones con tolerancias estrechas en lineas de montaje simuladas.
- Base para ajuste fino en nuevos objetos: al partir de un checkpoint openpi, puede reentrenarse con LoRA sobre demos propias de otras tareas de insercion.
- Validacion de infraestructura de serving: el comando `serve_policy.py` permite desplegar el checkpoint en un checkout de `tactile_base` para pruebas de latencia y throughput en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. Solo se conoce la perdida final de entrenamiento (0,0008 en los ultimos 5 pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,4 GB, lo que da una cota inferior orientativa del peso en disco, pero no se especifica el consumo en GPU.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `scripts/serve_policy.py` de `tactile_base` (checkout con `uv run`), colocando el checkpoint en `checkpoints/openvtla_insert_USB_dagger_hcut_wflick/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_insert_USB_dagger_hcut_wflick (r1) | no disponible | no disponible | sin evaluacion publicada | other | Hugging Face (0 descargas) |
| yrpark/openvtla-insert_USB | no disponible | no disponible | no disponible | other | Hugging Face |
| Otros modelos openpi/pi0.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental de investigacion: sin evaluacion en simulador publicada, por lo que no hay evidencia de rendimiento en la tarea.
- Especifico de la tarea `insert_USB` en simulacion; no es un modelo de proposito general.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial requiere consultar al autor.
- Dependencia de un stack concreto (`tactile_base` commit f26255b, `openpi`, detectores de contacto `.npz`); la reproducibilidad exige replicar esa configuracion.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`, lo que limita la reanudacion del entrenamiento.
- Riesgo de sobreajuste a las 91 episodios y 14.956 frames del dataset; la generalizacion a otras geometrias o sensores no esta validada.
- El corte de camara en contacto puede degradar el rendimiento si el detector de contacto falla en inferencia.
- Sin datos sobre sesgos, idiomas ni alucinacion, ya que no es un modelo de lenguaje general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_hcut_wflick-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` en el repositorio de codigo
- Detector de contacto: `src/openpi/tactile/contact_probes/insert_USB.npz` en el repositorio de codigo
