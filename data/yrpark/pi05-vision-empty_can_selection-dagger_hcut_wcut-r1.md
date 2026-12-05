# yrpark/pi05-vision-empty_can_selection-dagger_hcut_wcut-r1

## Resumen

`pi05_vision_empty_can_selection_dagger_hcut_wcut` (r1) es un ajuste fino mediante DAgger del modelo `yrpark/pi05-vision-empty_can_selection`, construido sobre la arquitectura pi0.5 de Physical Intelligence y adaptado al entorno de simulacion OpenViTac para la tarea `empty_can_selection`. Lo desarrolla el usuario de Hugging Face yrpark dentro del marco de trabajo `tactile_base`, y su proposito es servir como control vision-only frente a los modelos tactiles entrenados con los mismos datos y configuracion, aislando asi la contribucion de la modalidad tactil en el rendimiento de la politica.

El modelo es un transformer vision-language-action (VLA) que combina un backbone Gemma 2B con un adaptador Gemma 300M mediante LoRA, y que recibe como entrada imagenes de camara, propriocepcion e instrucciones en lenguaje natural. Su rasgo mas distintivo es el "contact camera cut": cuando el detector de contacto determina que el gripper esta en contacto con el objeto, las camaras `base_0_rgb` y `left_wrist_0_rgb` se eliminan de la entrada tanto en entrenamiento como en inferencia, de modo que en fase de contacto la politica opera unicamente con propriocepcion y lenguaje. El modelo nunca ve senal tactil: el detector de contacto se usa solo como puerta de conmutacion.

Se trata de un artefacto de investigacion muy especifico (6,3 GB, checkpoint final en el paso 4999, sin evaluacion en simulador publicada) orientado a reproducir experimentos de manipulacion robotica en simulacion, no a un uso generalista. Su relevancia es acotada al ambito de la robotica de manipulacion y a la comparacion de politicas con y sin tacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VLA pi0.5 (Gemma 2B + Gemma 300M con LoRA), flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/`, `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/pi05-vision-empty_can_selection` en el paso 19999, conservando sus estadisticas de normalizacion, y se ajusta con DAgger sobre una mezcla 50:50 de demostraciones (`openvitac/empty_can_selection_gelsight`) y datos DAgger (`openvitac/empty_can_selection_dagger_gelsight`), con un total de 88 episodios y 20.984 fotogramas. La funcion de perdida es flow matching (behavior cloning), con 5.000 pasos de entrenamiento, batch de 64, semilla 42, learning rate de 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos. Se aplica LoRA sobre `gemma_2b_lora` y `gemma_300m_lora`, con horizonte de 50.

El entrenamiento se ejecuto en una unica NVIDIA B200 entre el 6 de diciembre de 2026 a las 00:03 y las 02:45 (hora coreana), es decir, aproximadamente 2 horas y 42 minutos, con el codigo `tactile_base` en el commit 0b372d3. La perdida final de entrenamiento se situo entre 0,0096 y 0,0102 en los ultimos cinco pasos registrados (hasta el paso 4950). La innovacion tecnica principal es el enmascaramiento de camaras por contacto: el detector `src/openpi/tactile/contact_probes/empty_can_selection.npz` se evalua en linea durante la inferencia y, cuando dispara con el gripper no abierto, elimina las camaras de la entrada.

## Capacidades

- Generacion de acciones de manipulacion robotica (politica visuomotora) para la tarea `empty_can_selection` en simulacion.
- Percepcion visual a partir de camaras `base_0_rgb` y `left_wrist_0_rgb`, suprimidas dinamicamente en fase de contacto.
- Uso de propriocepcion como entrada en todo momento, incluida la fase de contacto.
- Condicionamiento por instrucciones en lenguaje natural.
- Control vision-only disenado como referencia frente a modelos con tacto.
- Aprendizaje por imitacion con flow matching y refinamiento DAgger.
- No soporta tool calling, function calling ni razonamiento multi-paso general; no es un modelo de proposito general.
- Capacidades multilingues: no disponible.

## Casos de uso

- Comparacion controlada de politicas con y sin tacto: sirve como linea base vision-only para medir, con los mismos datos y ajustes, cuanto aporta la senal tactil en `empty_can_selection`.
- Reproduccion de experimentos de DAgger en robotica: el checkpoint y el log de entrenamiento permiten replicar el ajuste sobre `openvitac/empty_can_selection_dagger_gelsight` y verificar la perdida reportada.
- Investigacion sobre enmascaramiento sensorial: el "contact camera cut" permite estudiar como degrada o estabiliza la politica la perdida de vision en contacto, con la puerta de contacto evaluada en linea.
- Desarrollo de pipelines de evaluacion en simulacion OpenViTac: el modelo se integra con `scripts/serve_policy.py` de `tactile_base` para servir la politica y ejecutar rollouts.
- Estudio de eficiencia de ajuste con LoRA: el uso de LoRA sobre Gemma 2B y 300M con 5k pasos y una B200 documenta el coste de adaptar un VLA a una tarea concreta.
- Base para futuros ajustes: al conservar las norm stats del checkpoint original, puede reutilizarse como punto de partida para nuevas variantes de la tarea o de la configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la evaluacion en simulador esta pendiente ("Simulator evaluation: pending"). El unico dato cuantitativo es la perdida final de entrenamiento (0,0096-0,0102 en los ultimos cinco pasos registrados).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,3 GB, lo que da una cota inferior orientativa del peso de los parametros, pero no se especifica el consumo real en GPU.
- GPU de entrenamiento documentada: 1x NVIDIA B200 (aproximadamente 2 h 42 min para 5k pasos, batch 64).
- GPU recomendadas para inferencia: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: servidor de politicas de `tactile_base` mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config pi05_vision_empty_can_selection_dagger_hcut_wcut --policy.dir checkpoints/pi05_vision_empty_can_selection_dagger_hcut_wcut/r1/4999`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/pi05-vision-empty_can_selection_dagger_hcut_wcut` (r1) | no disponible (Gemma 2B + 300M con LoRA) | no disponible | sin evaluacion publicada; perdida final 0,0096-0,0102 | other | Hugging Face, 0 descargas |
| `yrpark/pi05-vision-empty_can_selection` (modelo base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Modelos tactiles de `tactile_base` sobre `empty_can_selection` | no disponible | no disponible | no disponible | other | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada; la comparativa se limita a la relacion de derivacion y a la configuracion compartida.

## Limitaciones y advertencias

- Modelo altamente especifico: entrenado unicamente para la tarea `empty_can_selection` en simulacion OpenViTac; no es util fuera de ese entorno.
- Sin evaluacion en simulador publicada: el rendimiento real de la politica no esta validado; solo se reporta la perdida de entrenamiento.
- Licencia "other": no se detallan los terminos; es imprescindible revisar las condiciones del autor antes de cualquier uso, incluido el comercial.
- El modelo nunca recibe senal tactil; en fase de contacto opera solo con propriocepcion y lenguaje, lo que puede limitar la precision en esa fase.
- Dependencia del detector de contacto `empty_can_selection.npz`: un fallo o falso positivo del detector altera directamente las entradas de la politica en inferencia.
- Conjunto de datos pequeno (88 episodios, 20.984 fotogramas): riesgo de sobreajuste y de baja generalizacion a variaciones no vistas.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto libre, pero la politica puede producir acciones no validas fuera de la distribucion de entrenamiento.
- Idiomas soportados: no disponible; no se especifica el idioma de las instrucciones.
- Restricciones de contexto: no disponible; el horizonte de accion es de 50 pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/pi05-vision-empty_can_selection-dagger_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-empty_can_selection
- Repositorio de codigo `tactile_base`: https://github.com/YuriPark0123/tactile_base
- Dataset de demostraciones: `openvitac/empty_can_selection_gelsight` (referenciado en la model card)
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight` (referenciado en la model card)
- Documentacion DAgger: `docs/dagger.md` dentro de `tactile_base`
