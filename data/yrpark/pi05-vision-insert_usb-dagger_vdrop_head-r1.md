# yrpark/pi05-vision-insert_USB-dagger_vdrop_head-r1

## Resumen

`pi05_vision_insert_USB_dagger_vdrop_head (r1)` es un ajuste fino mediante DAgger del modelo `yrpark/pi05-vision-insert_USB`, un policy de robotica basado en la arquitectura pi0.5 (openpi) orientado a la tarea de insercion de un conector USB en simulacion. El autor, yrpark, lo publica como parte del ecosistema `tactile_base` y del conjunto de datos OpenViTac, y su proposito es servir de control "vision-only" frente a los modelos DAgger que incorporan senales tactiles sobre los mismos datos.

El modelo hereda la base pi0.5 (variante con Gemma 2B y Gemma 300M como componentes de lenguaje, segun los modulos LoRA empleados) y se entrena con flow matching como funcion de perdida de imitacion. Una innovacion destacable es el "contact-gated camera dropout": durante el entrenamiento se elimina la camara base con probabilidad 0,5 en las fases de contacto, forzando a la politica a decidir la accion tambien a partir de la senal tactil; en inferencia se usan todas las camaras.

Es relevante ahora porque documenta una receta reproducible de DAgger sobre pi0.5 con datos simulados y porque aísla el efecto de la vision frente a la tactil en tareas de contacto. El checkpoint final corresponde al paso 4999 (5k pasos de entrenamiento, batch 64, LoRA, semilla 42) y la evaluacion en simulador esta pendiente. El repositorio ocupa 6,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con LoRA sobre Gemma 2B y Gemma 300M; politica vision-only, sin tokens tactiles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint openpi en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robotica, no orientado a lenguaje natural) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `yrpark/pi05-vision-insert_USB` (paso 19999, cuyas estadisticas de normalizacion se conservan) sobre la base pi0.5 de openpi. La politica es vision-only: no recibe tokens tactiles y actua como control frente a los modelos DAgger con tacto sobre los mismos datos. Se emplea LoRA en los modulos `gemma_2b_lora` y `gemma_300m_lora`, con horizonte de accion 50 y perdida de flow matching (imitacion conductual).

Los datos combinan demostraciones de `openvitac/insert_USB_gelsight` y DAgger de `openvitac/insert_USB_dagger_gelsight`, con 91 episodios y 14.956 fotogramas muestreados 50:50 entre demostracion y DAgger. El entrenamiento consta de 5k pasos, batch 64, semilla 42, tasa de aprendizaje 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, ejecutado en una NVIDIA B200 entre el 2026-12-05 03:58 y las 06:42 KST. La perdida final de entrenamiento fue 0,0003 (ultimos 5 pasos registrados, hasta el paso 4950). El autor no incluye `train_state/`, solo `params/` y `assets/`.

La innovacion tecnica principal es el contact-gated camera dropout: en fotogramas de contacto (pinza no abierta, dedo a menos de 0,035 m y detector de contacto `src/openpi/tactile/contact_probes/insert_USB.npz` activo) se elimina `base_0_rgb` completa con p=0,5, sin perdida adicional, de modo que la accion debe ser decidible tambien desde el tacto. En inferencia se emplean todas las camaras.

## Capacidades

- Generacion de acciones de robot para la tarea de insercion de USB en simulacion (control de politica visomotora).
- Razonamiento visomotor a partir de imagenes de camara; no procesa lenguaje natural de usuario.
- No soporta tool calling ni function calling.
- No esta disenado para agentes multi-paso generales; su "razonamiento multi-paso" se limita a la secuencia de acciones del episodio.
- Capacidades multilingues: no aplica (no es un modelo de lenguaje conversacional).
- Capacidad especial: entrenamiento con dropout de camara condicionado por contacto para robustez ante perdida de vision (solo entrenamiento).
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del dominio robotico.

## Casos de uso

- Control de insercion de conectores USB en simulacion: el modelo genera acciones de pinza a partir de las camaras para completar la tarea `insert_USB` en OpenViTac; es adecuado porque fue entrenado especificamente sobre ese conjunto de datos.
- Control experimental vision-only frente a variantes tactiles: sirve como linea base para medir la contribucion del tacto en tareas de contacto, al compartir datos y receta con los modelos DAgger tactiles.
- Investigacion en imitacion conductual con DAgger: permite reproducir la receta (5k pasos, LoRA, flow matching, semilla 42) y comparar curvas de perdida y comportamiento.
- Estudio de robustez ante oclusion de camara: el dropout condicionado por contacto permite analizar como afecta la perdida de vision en fases de contacto.
- Desarrollo de pipelines de evaluacion en simulador: el checkpoint se integra con `scripts/serve_policy.py` de tactile_base para servir la politica y ejecutar rollouts.
- Docencia y divulgacion sobre politicas pi0.5: ejemplo concreto de ajuste fino con LoRA y datos mixtos demostracion/DAgger en una tarea manipulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluacion en simulador figura como pendiente y solo se reporta la perdida final de entrenamiento (0,0003 en los ultimos 5 pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,3 GB, lo que da una cota inferior orientativa del espacio en disco, no de VRAM.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200; no se documentan requisitos de inferencia.
- Cabe en GPU consumer: no disponible (no se confirma).
- Opciones de despliegue: servidor de openpi/tactile_base mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_insert_USB_dagger_vdrop_head --policy.dir checkpoints/pi05_vision_insert_USB_dagger_vdrop_head/r1/4999`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de politica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05_vision_insert_USB_dagger_vdrop_head (r1) | pi0.5 vision-only, DAgger | no disponible | no disponible | perdida final 0,0003; evaluacion pendiente | other | Hugging Face (yrpark) |
| yrpark/pi05-vision-insert_USB | pi0.5 vision-only, base | no disponible | no disponible | no disponible | other | Hugging Face (yrpark) |
| Modelos DAgger tactiles de tactile_base (misma receta) | pi0.5 con tacto | no disponible | no disponible | no disponible | other | Hugging Face / tactile_base |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de robotica especifico de la tarea `insert_USB` en simulacion; no generaliza a otras tareas sin reentrenamiento.
- Evaluacion en simulador pendiente: no hay evidencia publicada de exito en la tarea.
- No incluye `train_state/`, por lo que no permite reanudar el entrenamiento desde el checkpoint.
- Licencia "other": es necesario revisar los terminos del autor y de la base pi0.5/openpi antes de uso comercial.
- Sesgos conocidos: no documentados; al entrenarse con 91 episodios simulados, puede sobreajustar a las condiciones de la simulacion.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero la politica puede generar acciones no validas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no documentadas; no es un modelo de lenguaje.
- El dropout de camara solo se aplica en entrenamiento; en inferencia se usan todas las camaras, lo que puede introducir una discrepancia entre entrenamiento y despliegue.
- Dependencia de la version del codigo (`tactile_base b9d783e`) y del detector de contacto `insert_USB.npz` para reproducir el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-insert_USB-dagger_vdrop_head-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-insert_USB
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentacion DAgger referenciada: `docs/dagger.md` (dentro de tactile_base)
- Conjunto de datos de demostraciones: `openvitac/insert_USB_gelsight` (OpenViTac)
- Conjunto de datos DAgger: `openvitac/insert_USB_dagger_gelsight` (OpenViTac)
- Log de entrenamiento: `train_log.txt` (incluido en el repositorio del modelo)
