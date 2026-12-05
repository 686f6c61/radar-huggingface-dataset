# yrpark/openvtla-gear_assembly-dagger_sel_vdrop_head-r1_s43

## Resumen

openvtla_gear_assembly_dagger_sel_vdrop_head (r1_s43) es un checkpoint de politica robotica (vision-language-action, VLA) desarrollado por el usuario yrpark, especializado en la tarea de ensamblaje de engranajes (gear assembly) en simulacion con realimentacion tactil. Se construye como un fine-tune con DAgger sobre el modelo base `yrpark/openvtla-gear_assembly`, partiendo del paso 19999 de este ultimo, y se enmarca en el ecosistema OpenPi (pi0.5) y la libreria tactile_base del mismo autor.

El modelo incorpora una innovacion concreta: un dropout de camara condicionado al contacto (contact-gated camera dropout) aplicado solo durante el entrenamiento. Cuando el gripper esta en contacto con el objeto (gripper no abierto, dedo a menos de 0.035 m y el detector de contacto tactil dispara), la camara `base_0_rgb` se elimina por completo de la entrada con probabilidad 0.5, forzando a que la accion sea decidible tambien a partir de la senal tactil. En inferencia se usan todas las camaras.

Se trata de un modelo muy especializado y de nicho, con 0 descargas y sin evaluacion en simulador publicada aun (marcada como pendiente), orientado a investigacion en manipulacion robotica con sensores tactiles tipo GelSight. El repositorio ocupa 6,4 GB e incluye el checkpoint final de openpi en el directorio `4999/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en OpenPi (pi0.5) con modulo tactil OpenViTac; LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats) |
| Tamano del repositorio | 6,4 GB |
| Tokens tactiles | 18 (cls_pool2) |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de una politica VLA del ecosistema OpenPi (pi0.5) que combina un backbone de lenguaje (Gemma 2B y Gemma 300M, ambos con adaptadores LoRA) con entradas visuales y tactiles. La senal tactil se procesa mediante OpenViTac, que aporta 18 tokens tactiles por paso (agregacion cls_pool2). La salida es una accion continua sobre un horizonte de 50 pasos, entrenada con perdida de flow matching (behavior cloning).

El entrenamiento parte del checkpoint `yrpark/openvtla-gear_assembly` en el paso 19999, conservando sus estadisticas de normalizacion. Los datos combinan demos de `openvitac/gear_assembly_gelsight` y datos de DAgger de `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4.551 frames), muestreados 50:50. Se realizaron 5.000 pasos con batch 64, semilla 43, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos. La perdida final de entrenamiento se situa en 0,0006-0,0007 en los ultimos pasos registrados. La innovacion tecnica principal es el dropout de camara condicionado al contacto descrito en el resumen, que no anade una perdida extra sino que modifica la distribucion de entradas durante el entrenamiento.

## Capacidades

- Generacion de acciones de manipulacion robotica para la tarea especifica de ensamblaje de engranajes en simulacion.
- Percepcion multimodal: integra imagenes de camara (incluida `base_0_rgb`) y senal tactil de sensores GelSight.
- Razonamiento de accion guiado por contacto: el dropout de camara fuerza a decidir acciones a partir del tacto cuando hay contacto fisico.
- Aprendizaje por imitacion con DAgger, lo que permite corregir desviaciones respecto a la politica base.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision general, audio ni modo thinking.
- Capacidades multilingues: no disponibles (es un modelo de accion, no de texto general).

## Casos de uso

- Investigacion en manipulacion con tacto: servir como politica de referencia para experimentos de ensamblaje de engranajes en simulador, comparando el efecto del dropout de camara condicionado al contacto frente a la politica base.
- Entrenamiento por DAgger en robotica: usar el checkpoint como punto de partida para nuevas rondas de DAgger con correcciones humanas o de experto en el mismo entorno.
- Estudio de robustez ante oclusion: analizar como el modelo mantiene el rendimiento cuando la camara principal desaparece, gracias al entrenamiento con dropout de camara.
- Fusion vision-tacto: emplear los 18 tokens tactiles y la integracion OpenViTac como base para investigar arquitecturas que combinen imagen y tacto en tareas de precision.
- Evaluacion de politicas VLA en simulacion: desplegar el modelo con `serve_policy.py` para medir tasas de exito en la tarea de gear assembly frente a variantes del mismo autor.
- Reproducibilidad de experimentos: reutilizar la configuracion `openvtla_gear_assembly_dagger_sel_vdrop_head`, la semilla 43 y el log de entrenamiento para replicar o extender el fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion en simulador figura como pendiente en la model card; solo se reporta la perdida final de entrenamiento (0,0006-0,0007 en los ultimos pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,4 GB, lo que da una referencia del orden de magnitud de los pesos, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponibles de forma explicita; el entrenamiento se realizo en 1x NVIDIA B200.
- Compatibilidad con GPU de consumo: no confirmada; el uso de LoRA sobre Gemma 2B y 300M sugiere que podria caber en GPUs de gama alta, pero no hay datos publicados.
- Opciones de despliegue: servidor de politicas de tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint` con la configuracion y el directorio del checkpoint indicados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_gear_assembly_dagger_sel_vdrop_head (r1_s43) | no disponible | no disponible (horizonte 50) | evaluacion pendiente; perdida final 0,0006-0,0007 | other | Hugging Face (0 descargas) |
| yrpark/openvtla-gear_assembly (base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Otros modelos VLA con tacto del ecosistema OpenPi/OpenViTac | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea de ensamblaje de engranajes en simulacion; no es un modelo de proposito general.
- Evaluacion en simulador pendiente: no hay evidencia publicada de tasa de exito ni de robustez fuera del conjunto de entrenamiento.
- Licencia "other": es necesario revisar los terminos exactos del autor antes de cualquier uso comercial; no se concede uso comercial de forma implicita.
- Idiomas no especificados: al ser un modelo de accion, las capacidades linguisticas no estan documentadas.
- Sin descargas ni validacion por la comunidad (0 descargas, 0 likes), lo que reduce la confianza en su reproducibilidad fuera del entorno del autor.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, por lo que el comportamiento ante camaras ausentes en produccion no esta garantizado.
- Dependencia fuerte del codigo y la configuracion de tactile_base (commit 0b372d3) y de las estadisticas de normalizacion incluidas en `assets/`; el `train_state/` no se incluye, lo que impide reanudar el entrenamiento desde el checkpoint.
- Riesgo de sobreajuste a la simulacion y al montaje fisico concreto (sensores GelSight, umbrales de contacto de 0.035 m); la transferencia a un robot real no esta demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly_dagger_sel_vdrop_head-r1_s43
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger (referenciada en la model card): `docs/dagger.md` dentro de tactile_base
- Dataset de demos: `openvitac/gear_assembly_gelsight`
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight`
- Detector de contacto: `src/openpi/tactile/contact_probes/gear_assembly.npz`
