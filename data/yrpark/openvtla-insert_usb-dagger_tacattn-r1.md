# yrpark/openvtla-insert_USB-dagger_tacattn-r1

## Resumen

openvtla_insert_USB_dagger_tacattn (r1) es un ajuste fino mediante DAgger del modelo de politica robotica yrpark/openvtla-insert_USB, orientado a la tarea de insercion de un conector USB en simulacion. Lo desarrolla el usuario yrpark sobre la pila OpenViTac, que combina el framework openpi (la base de pi0.5) con un modulo tactil propio (tactile_base). No es un modelo de lenguaje general, sino un modelo vision-language-action (VLA) que genera acciones motoras a partir de observaciones visuales y tactiles.

El modelo parte del checkpoint de 19.999 pasos de openvtla-insert_USB y se reentrena con una mezcla al 50:50 de demostraciones originales y episodios de DAgger, incorporando una innovacion concreta: una perdida hinge que impone un suelo minimo a la atencion que los tokens de accion prestan a los tokens tactiles en los fotogramas de contacto. El objetivo es que la politica no ignore la senal tactil durante la insercion, sin forzar cambios en la accion por encima de ese umbral.

Es relevante como ejemplo de ajuste fino con refuerzo de modalidad tactil en robotica manipulativa, aunque su alcance es muy acotado: una unica tarea en simulacion, sin evaluacion publicada en el momento de redactar esta ficha y con un repositorio de 6,4 GB que contiene solo el checkpoint final en formato openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en openpi (pi0.5) con modulo tactil OpenViTac; ajuste fino con LoRA (gemma_2b_lora + gemma_300m_lora) |
| Parametros totales | no disponible (repo de 6,4 GB; pesos en formato openpi) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | other (ver model card) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openpi/pi0.5, un transformer vision-language-action que predice acciones mediante flow matching. Sobre esa base, OpenViTac anade un encoder tactil que aporta 18 tokens tactiles (agregacion cls_pool2) procedentes de sensores GelSight. El ajuste fino se realiza con LoRA sobre los modulos gemma_2b_lora y gemma_300m_lora, manteniendo congelado el resto del modelo.

El entrenamiento usa 91 episodios y 14.956 fotogramas, muestreados al 50:50 entre las demostraciones originales (openvitac/insert_USB_gelsight) y los episodios de DAgger (openvitac/insert_USB_dagger_gelsight). La funcion de perdida combina flow matching (comportamiento clonado) con una hinge con puerta de contacto: en los fotogramas en los que el gripper no esta abierto y el detector de contacto insert_USB.npz se activa, se penaliza con 1,0 x relu(0,04 - share) que la fraccion de atencion de los tokens de accion sobre los tokens tactiles (media sobre capas, cabezas y queries de accion) caiga por debajo de 0,04. Por encima de ese suelo no hay penalizacion, de modo que la accion no se ve forzada a cambiar por el tacto. Se entrenaron 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, en una NVIDIA B200.

## Capacidades

- Generacion de acciones motoras para una tarea de insercion de conector USB en simulacion.
- Fusion de observaciones visuales (camaras) y tactiles (GelSight) en un unico espacio de politica.
- Ajuste fino con DAgger para corregir errores de la politica base mediante datos de recuperacion.
- Atencion tactil reforzada en fotogramas de contacto, sin alterar la inferencia respecto al modelo base.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de vision general fuera de la tarea.

## Casos de uso

- Investigacion en manipulacion tactil: servir como referencia reproducible de como imponer un suelo de atencion a tokens tactiles en un VLA, comparando con el modelo base openvtla-insert_USB.
- Benchmark de DAgger en robotica: evaluar en simulador la mejora de robustez frente a la politica inicial en la tarea insert_USB, usando los mismos episodios de recuperacion.
- Estudio de fusion viso-tactil: analizar la distribucion de atencion sobre tokens tactiles con y sin la perdida hinge, midiendo el impacto en el exito de insercion.
- Base para nuevos ajustes finos: reutilizar el checkpoint 4999 como punto de partida para otras tareas de ensamblaje con sensores GelSight.
- Validacion de pipelines openpi: probar el flujo de servicio (`serve_policy.py`) y la integracion de checkpoints en un checkout de tactile_base antes de desplegar politicas en robot real.
- Docencia y divulgacion: ilustrar el ciclo completo de entrenamiento (demostraciones, DAgger, LoRA, perdida auxiliar) en un caso de tamano manejable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento reportado es la perdida final de entrenamiento, 0,0002-0,0003 en los ultimos 5 pasos registrados (hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,4 GB y el modelo base pi0.5 con LoRA sugiere un consumo en el rango de 8-16 GB en precision reducida, pero no hay dato confirmado.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; para inferencia se espera que funcione en GPUs con suficiente VRAM para pi0.5, sin cifra oficial.
- Cabe en GPU de consumo: no confirmado; probablemente en RTX 4090 o superiores segun el checkpoint, pero no disponible.
- Opciones de despliegue: script oficial `scripts/serve_policy.py` de tactile_base con `policy:checkpoint` y el config `openvtla_insert_USB_dagger_tacattn`; requiere colocar el checkpoint en `checkpoints/openvtla_insert_USB_dagger_tacattn/r1/4999`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_insert_USB_dagger_tacattn (r1) | no disponible | no disponible | Insercion USB en simulacion con tacto | other | Hugging Face (yrpark) |
| yrpark/openvtla-insert_USB | no disponible | no disponible | Insercion USB en simulacion con tacto | other | Hugging Face (yrpark) |
| openpi / pi0.5 (base) | no disponible | no disponible | Politica VLA general | no disponible | Repositorio openpi |

La comparativa se limita al modelo base del que deriva y a la pila openpi; no se dispone de datos de benchmarks para contrastar rendimiento entre ellos.

## Limitaciones y advertencias

- Alcance muy restringido: una unica tarea (insertar un conector USB) y solo en simulacion; no se ha validado en robot real.
- Evaluacion pendiente: no hay resultados de exito en simulador, por lo que no puede afirmarse que mejore al modelo base.
- Sin datos de sesgos, alucinacion o comportamiento fuera de distribucion; al ser un modelo de robotica, el riesgo se traslada a fallos fisicos en caso de despliegue real.
- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifican restricciones en la informacion disponible.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`, lo que impide reanudar el entrenamiento desde este repositorio.
- Dependencia fuerte del codigo tactile_base (commit df43501) y del detector de contacto insert_USB.npz; cambios en esos componentes pueden alterar el comportamiento.
- El suelo de atencion tactil solo se aplica en entrenamiento; en inferencia no hay garantia de que la politica use el tacto mas alla de lo aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_tacattn-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Codigo tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de tactile_base
