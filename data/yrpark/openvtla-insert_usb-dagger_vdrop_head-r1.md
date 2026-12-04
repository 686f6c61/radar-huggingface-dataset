# yrpark/openvtla-insert_USB-dagger_vdrop_head-r1

## Resumen

`openvtla_insert_USB_dagger_vdrop_head (r1)` es un ajuste fino por DAgger del modelo `yrpark/openvtla-insert_USB`, un policy de robotica basado en la familia OpenPI (pi0.5) y en el framework OpenViTac para manipulacion con percepcion tactil. Lo desarrolla el usuario independiente `yrpark` y esta orientado a una unica tarea de simulacion: insertar un conector USB con un gripper equipado con sensores GelSight. El modelo toma observaciones visuales y tactiles y produce acciones motoras mediante flow matching.

El interes tecnico reside en su estrategia de entrenamiento: un *contact-gated camera dropout* que, durante el entrenamiento y sin funcion de perdida adicional, elimina por completo la camara `base_0_rgb` en el 50 % de las muestras que estan en contacto fisico, forzando que la accion sea decidible solo a partir de la senal tactil. En inferencia se usan todas las camaras. Es un experimento de robustez sensorial, no un modelo de proposito general.

El checkpoint ocupa 6,4 GB y contiene unicamente el estado final (paso 4999) en formato openpi. La evaluacion en simulador esta pendiente segun la model card, por lo que no hay resultados de rendimiento publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPI pi0.5 (vision-language-action) con backbone Gemma (gemma_2b + gemma_300m), adaptado con LoRA; modulo tactil OpenViTac con 18 tokens tactiles (cls_pool2) |
| Parametros totales | no disponible (repo de 6,4 GB; el backbone base es Gemma 2B + 300M, mas cabezas de accion y encoder tactil, sin cifra oficial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en precision de entrenamiento; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (modelo de accion robotica, no conversacional) |
| Licencia | other (terminos no detallados en la model card) |
| Formato de pesos | checkpoint openpi (`4999/params/` para inferencia, `4999/assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo parte de `yrpark/openvtla-insert_USB` en el paso 19999, conservando sus estadisticas de normalizacion. La arquitectura combina el policy pi0.5 de OpenPI (backbone Gemma con adaptadores LoRA `gemma_2b_lora` y `gemma_300m_lora`) con un encoder tactil de OpenViTac que produce 18 tokens por `cls_pool2`. La cabeza de accion se entrena con flow matching como perdida de imitation learning (behavior cloning), con un horizonte de 50 pasos.

El ajuste fino por DAgger usa dos fuentes muestreadas al 50:50: las demos `openvitac/insert_USB_gelsight` y el dataset de correcciones `openvitac/insert_USB_dagger_gelsight` (91 episodios, 14 956 frames). El entrenamiento duro 5 000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, sobre una NVIDIA B200 en aproximadamente 3 horas. La perdida final de entrenamiento registrada fue 0,0003 en los ultimos 5 pasos logueados (hasta el paso 4950).

La innovacion destacable es el *contact-gated camera dropout*: en frames donde el gripper no esta abierto, el dedo esta a menos de 0,035 m y el detector de contacto `src/openpi/tactile/contact_probes/insert_USB.npz` se activa, se elimina `base_0_rgb` de la entrada con probabilidad 0,5. Esto obliga al modelo a apoyarse en la modalidad tactil para decidir la accion en fases de contacto, sin anadir terminos extra a la perdida.

## Capacidades

- Generacion de acciones motoras de manipulacion (no genera texto libre): predice secuencias de accion de horizonte 50 para la tarea de insercion de USB.
- Percepcion multimodal: combina imagenes de camara (`base_0_rgb` y otras) con senal tactil de sensores GelSight.
- Razonamiento guiado por contacto: capaz de decidir acciones a partir unicamente de la senal tactil cuando la vision se elimina durante el entrenamiento.
- Imitation learning con correcciones humanas (DAgger), lo que le permite recuperarse de estados de error introducidos por el policy base.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de codigo: no es un LLM de proposito general.
- Capacidades multilingues: no aplica.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la policy robotica.

## Casos de uso

- Insercion de conectores USB en simulacion: el modelo ejecuta la policy completa de aproximacion, alineacion y insercion sobre el entorno `insert_USB` de OpenViTac, usando vision y tacto de forma conjunta.
- Investigacion en robustez sensorial: sirve como banco de pruebas para estudiar cuanto depende una policy de la vision frente al tacto, gracias al dropout de camara condicionado por contacto.
- Entrenamiento DAgger reproducible: el checkpoint y los scripts de `tactile_base` permiten replicar el pipeline de correcciones humanas sobre un policy base y medir la mejora en recuperacion de errores.
- Desarrollo de policies tactiles para tareas de precision: el uso de 18 tokens tactiles con `cls_pool2` es un punto de partida para tareas que requieren contacto fino (ensamblaje, conexion de cables).
- Benchmark interno de flow matching en robotica: util para comparar variantes de perdida, horizontes y arquitecturas tactiles dentro del mismo entorno simulado.
- Base para nuevos ajustes finos: al conservar las norm stats del modelo original, se puede reutilizar como punto de partida para otras tareas de insercion o para transferir a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente. El unico dato de rendimiento es la perdida final de entrenamiento (0,0003 en los ultimos 5 pasos logueados), que no constituye una metrica de exito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repo pesa 6,4 GB y el backbone combina Gemma 2B y 300M con adaptadores LoRA, por lo que en fp16 se situaria en el rango de 8-16 GB, aunque no hay cifra confirmada.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia se espera que quepa en GPUs de gama alta (A100, H100) y probablemente en consumer de 24 GB (RTX 4090), sin confirmacion del autor.
- Cabe en consumer GPU: probablemente en RTX 4090 y similares con 24 GB, no verificado.
- Opciones de despliegue: servidor propio de OpenPI mediante `scripts/serve_policy.py` de `tactile_base`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de policy).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-insert_USB-dagger_vdrop_head-r1` | no disponible (Gemma 2B + 300M + tactil) | no disponible (horizonte 50) | Insercion USB en simulacion con tacto | other | Hugging Face |
| `yrpark/openvtla-insert_USB` (modelo base) | misma familia | no disponible | Insercion USB en simulacion | other | Hugging Face |
| OpenPI pi0.5 (referencia) | no disponible | no disponible | Policies VLA generales | no disponible | Repositorio OpenPI |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo cubre la tarea `insert_USB` en simulacion; no es transferible directamente a otras tareas sin reentrenamiento.
- Evaluacion pendiente: no hay resultados en simulador ni en hardware real, por lo que se desconoce su tasa de exito.
- Licencia `other` sin terminos detallados: es necesario contactar con el autor antes de cualquier uso comercial.
- Sin garantias de robustez fuera de la distribucion de entrenamiento: el dataset es pequeno (91 episodios, 14 956 frames) y procede de simulacion.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, lo que puede generar una discrepancia entre las condiciones de entrenamiento y las de despliegue.
- No incluye `train_state`, solo `params/` y `assets/`; no es posible reanudar el entrenamiento desde este checkpoint.
- Riesgo de sobreajuste a los sensores GelSight y a la configuracion concreta del gripper; no se documenta calibracion para otras configuraciones.
- No apto para generacion de texto, codigo ni tareas de lenguaje: su uso fuera de robotica no tiene sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_vdrop_head-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Repositorio `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` dentro de `tactile_base`
- Detector de contacto: `src/openpi/tactile/contact_probes/insert_USB.npz` en `tactile_base`
- Dataset de demos: `openvitac/insert_USB_gelsight`
- Dataset DAgger: `openvitac/insert_USB_dagger_gelsight`
