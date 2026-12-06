# yrpark/openvtla-insert_USB-dagger_hcut_wcut-r1

## Resumen

`openvtla-insert_USB-dagger_hcut_wcut-r1` es un modelo de política robótica (visión-lenguaje-acción, VLA) desarrollado por el usuario de Hugging Face `yrpark`. Se trata de un ajuste fino mediante DAgger (Dataset Aggregation) del modelo `yrpark/openvtla-insert_USB`, que a su vez parte del marco OpenPi con arquitectura pi0.5. El modelo resuelve una tarea concreta de manipulación: la inserción de un conector USB en simulación, incorporando información táctil (sensores GelSight) además de las cámaras.

La innovación principal es la integración de señales táctiles en un modelo VLA y una estrategia de recorte de cámara durante el contacto: cuando el efector final está en contacto con el objeto (pinza no abierta y detector de contacto táctil activo), las cámaras `base_0_rgb` y `left_wrist_0_rgb` se eliminan de la entrada, tanto en entrenamiento como en inferencia. Este ajuste DAgger parte del paso 19999 del modelo base y se entrena durante 5000 pasos adicionales con una mezcla 50:50 de demostraciones originales y datos DAgger.

El modelo es de nicho, orientado a investigación en manipulación robótica con realimentación táctil, y no a un uso general de lenguaje. El repositorio ocupa 6,4 GB e incluye el checkpoint final en formato OpenPi (no safetensors estándar), pensado para servirse con el repositorio de código `tactile_base`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (OpenPi), con adaptadores LoRA sobre `gemma_2b_lora` y `gemma_300m_lora`; fusión de visión, tacto y acciones |
| Parametros totales | no disponible (repo de 6,4 GB; incluye pesos base y LoRA) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (ver limitaciones) |
| Formato de pesos | checkpoint OpenPi (`params/` y `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 del ecosistema OpenPi, un transformer visión-lenguaje-acción que combina un codificador visual con un modelo de lenguaje (Gemma 2B y Gemma 300M) y una cabeza de acciones entrenada con flow matching. Se añade una rama táctil con 18 tokens táctiles obtenidos mediante `cls_pool2` a partir de las lecturas de sensores GelSight. El ajuste se realiza con LoRA sobre los módulos Gemma, lo que reduce el coste de entrenamiento.

El entrenamiento parte del paso 19999 del modelo `openvtla-insert_USB` y aplica DAgger durante 5000 pasos con batch 64, semilla 42, learning rate 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos. Los datos combinan demostraciones de `openvitac/insert_USB_gelsight` y datos DAgger de `openvitac/insert_USB_dagger_gelsight` (91 episodios, 14 956 frames), muestreados 50:50. La pérdida final de entrenamiento se sitúa en 0,0010-0,0011 en los últimos pasos registrados. El entrenamiento se ejecutó en una NVIDIA B200 en aproximadamente tres horas (2026-12-06, 08:19 a 11:15 KST). La evaluación en simulador está pendiente según la model card.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones (horizonte 50) para la tarea de inserción de USB en simulación.
- Percepción multimodal: combina imágenes de cámaras (`base_0_rgb`, `left_wrist_0_rgb`) con señales táctiles de sensores GelSight.
- Recorte dinámico de cámara en contacto: elimina entradas visuales cuando el detector de contacto táctil se activa y la pinza no está abierta.
- Aprendizaje por imitación con flow matching (behavior cloning).
- Mejora mediante DAgger: incorpora correcciones humanas sobre las trayectorias del modelo base.
- No se documentan capacidades de lenguaje general, tool calling, agentes multi-paso ni multilingüismo.

## Casos de uso

- Investigación en manipulación táctil: servir como punto de partida para estudiar cómo la realimentación táctil mejora tareas de inserción precisa frente a políticas puramente visuales.
- Benchmark de DAgger en robótica: comparar el rendimiento de esta política ajustada con DAgger frente al modelo base `openvtla-insert_USB` en el mismo entorno simulado.
- Desarrollo de pipelines de recorte sensorial: reutilizar la lógica de recorte de cámara en contacto para otras tareas donde la oclusión visual degrada la política.
- Tareas de ensamblaje fino en simulación: inserción de conectores, donde la tolerancia es estrecha y el tacto aporta información que la visión no captura.
- Base para ajuste con nuevos sensores: el uso de LoRA y la estructura de `tactile_base` permite adaptar la política a otros sensores táctiles o configuraciones de pinza.
- Evaluación de robustez ante oclusión: estudiar el comportamiento del modelo cuando las cámaras se retiran durante el contacto, como caso de estudio de percepción bajo incertidumbre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente y solo reporta la pérdida final de entrenamiento (0,0010-0,0011).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 6,4 GB, pero incluye pesos base y LoRA, por lo que el consumo real depende del checkpoint cargado.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200; para inferencia se requiere una GPU compatible con el stack OpenPi (JAX/PyTorch según configuración).
- Cabe en GPU de consumo: no confirmado; el tamaño del repo sugiere que podría requerir más de 8-12 GB de VRAM, pero no hay dato oficial.
- Opciones de despliegue: servidor propio de OpenPi mediante `scripts/serve_policy.py` del repositorio `tactile_base`; no se documenta soporte para vLLM, llama.cpp u Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-insert_USB-dagger_hcut_wcut-r1 | no disponible | no disponible | Inserción USB con tacto (sim) | other | Hugging Face |
| yrpark/openvtla-insert_USB (base) | no disponible | no disponible | Inserción USB con tacto (sim) | other | Hugging Face |
| Políticas VLA generales (p. ej. OpenPi pi0.5) | no disponible | no disponible | Manipulación general | según variante | Repositorios OpenPi |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para la tarea `insert_USB` en simulación; no es un modelo de lenguaje general ni un asistente.
- Evaluación pendiente: la model card indica que la evaluación en simulador aún no se ha realizado, por lo que no hay evidencia publicada de su rendimiento real.
- Licencia `other`: no se especifican los términos exactos; es necesario consultar el repositorio para uso comercial o redistribución.
- Dependencia del código: requiere el repositorio `tactile_base` (commit 0b372d3) y la configuración `openvtla_insert_USB_dagger_hcut_wcut` para servirse correctamente.
- Sensores específicos: asume sensores GelSight y un detector de contacto concreto (`insert_USB.npz`); no es portable directamente a otros hardware sin reentrenamiento.
- Riesgo de sobreajuste a la simulación: al entrenarse en simulación, la transferencia a un robot real no está validada.
- No se documentan sesgos de lenguaje ni capacidades multilingües porque el modelo no opera como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_hcut_wcut-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
