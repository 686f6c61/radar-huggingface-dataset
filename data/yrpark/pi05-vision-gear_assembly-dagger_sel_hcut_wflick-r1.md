# yrpark/pi05-vision-gear_assembly-dagger_sel_hcut_wflick-r1

## Resumen

`pi05-vision-gear_assembly-dagger_sel_hcut_wflick-r1` es un fine-tune de robótica basado en el modelo pi0.5 (familia openpi), desarrollado por el usuario yrpark. Se trata de una política visomotora entrenada para la tarea de ensamblaje de engranajes (`gear_assembly`) en simulación, partiendo del checkpoint `yrpark/pi05-vision-gear_assembly` (paso 19999) y aplicando un ajuste con DAgger sobre datos de demostración más datos de agregación de conjuntos de datos. El modelo es "vision-only": no consume tokens táctiles, y se concibe como control frente a las variantes táctiles del mismo autor sobre idénticos datos y ajustes.

La innovación principal es el uso de una compuerta de contacto calculada en línea: cuando el detector táctil `gear_assembly.npz` indica contacto (pinza no abierta), la cámara base `base_0_rgb` se elimina de la entrada tanto en entrenamiento como en inferencia. Además, en entrenamiento se aplica un dropout de la cámara de muñeca izquierda (`left_wrist_0_rgb`) con probabilidad 0,5 en fotogramas de contacto, de modo que la acción debe ser decidible también sin esa vista. En inferencia esa cámara se mantiene.

El resultado es un checkpoint de 6,3 GB en formato openpi (directorio `params/` más `assets/` con estadísticas de normalización), entrenado con pérdida de flow matching durante 5.000 pasos con LoRA sobre los módulos gemma_2b_lora y gemma_300m_lora. No se han publicado resultados de evaluación en simulador (marcados como pendientes), por lo que el rendimiento real de la política no está validado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi), vision-language-action con flow matching; adaptadores LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado por instrucciones de lenguaje; idioma concreto no especificado) |
| Licencia | other (ver repositorio para terminos) |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización; sin `train_state/`) |

## Arquitectura y entrenamiento

El modelo parte de pi0.5, una política visomotora de la familia openpi que combina un backbone de lenguaje (Gemma 2B y Gemma 300M) con entradas visuales y propioceptivas para predecir acciones mediante flow matching. En este fine-tune se aplican adaptadores LoRA (`gemma_2b_lora` y `gemma_300m_lora`) sobre el checkpoint base, manteniendo sus estadísticas de normalización. La entrada es vision-only: cámaras `base_0_rgb` y `left_wrist_0_rgb`, más propiocepción e instrucción de lenguaje; no se usan tokens táctiles.

El entrenamiento combina demostraciones (`openvitac/gear_assembly_gelsight`) y datos DAgger (`openvitac/gear_assembly_dagger_sel_gelsight`, 15 episodios y 4.551 fotogramas) muestreados 50:50. Se ejecutaron 5.000 pasos con batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos, sobre 1 GPU NVIDIA B200 (unas 2 horas y 42 minutos). La pérdida final de entrenamiento se sitúa en 0,0066-0,0074 en los últimos pasos registrados (hasta el paso 4950). La innovación destacable es la compuerta de contacto en línea que elimina la cámara base durante el contacto y el dropout condicionado de la cámara de muñeca en entrenamiento.

## Capacidades

- Predicción de acciones robóticas para ensamblaje de engranajes en simulación a partir de observaciones visuales y propioceptivas.
- Condicionamiento por instrucción de lenguaje (política VLA), con idioma concreto no especificado.
- Control visomotor sin entrada táctil, usando el detector de contacto solo como compuerta.
- Robustez parcial a la ausencia de la cámara de muñeca izquierda en fotogramas de contacto (entrenada con dropout del 50 %).
- Ejecución de políticas multi-paso con horizonte de acción de 50.
- No soporta tool calling, function calling ni razonamiento multi-step general: es una política de control, no un modelo conversacional.

## Casos de uso

- Ensamblaje de engranajes en simulación: la política genera acciones de pinza y brazo para completar la tarea a partir de imágenes y propiocepción, adecuada por su entrenamiento específico en `gear_assembly`.
- Control frente a variantes táctiles: sirve como línea base vision-only para comparar el aporte de la modalidad táctil en los mismos datos y ajustes.
- Investigación en DAgger: permite estudiar cómo el ajuste con datos de agregación mejora la política base en tareas de contacto.
- Estudio de compuertas de contacto: útil para analizar el efecto de eliminar la cámara base cuando el detector táctil indica contacto.
- Evaluación de robustez a dropout de sensores: el dropout condicionado de la cámara de muñeca permite medir la dependencia de cada vista.
- Reproducción de experimentos openpi: el checkpoint y el comando de servicio permiten desplegar la política en un checkout de `tactile_base` para replicar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La evaluación en simulador figura como pendiente en la model card; solo se reporta la pérdida final de entrenamiento (0,0066-0,0074).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 6,3 GB, lo que da una cota inferior del espacio en disco de los pesos.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1 GPU NVIDIA B200.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint sugiere que podría requerir GPUs de gama alta, pero no hay datos de cuantización ni de VRAM mínima.
- Opciones de despliegue: servidor openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config ... --policy.dir ...` en un checkout de `tactile_base`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-vision-gear_assembly-dagger_sel_hcut_wflick-r1 | no disponible | no disponible (horizonte 50) | sin evaluación publicada | other | Hugging Face (yrpark) |
| yrpark/pi05-vision-gear_assembly (base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Variantes táctiles del mismo autor (mismos datos) | no disponible | no disponible | no disponible | other | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación en simulador publicada: el rendimiento real de la política no está validado.
- Entrenada específicamente para `gear_assembly` en simulación; no se espera generalización a otras tareas sin reentrenamiento.
- Es vision-only: no aprovecha información táctil, lo que puede limitar el rendimiento en fases de contacto frente a las variantes táctiles.
- La compuerta de contacto depende de un detector externo (`gear_assembly.npz`); fallos del detector afectan a las entradas del modelo.
- Licencia "other": es necesario revisar los términos del repositorio antes de uso comercial.
- Idiomas soportados no especificados; el condicionamiento por lenguaje puede estar limitado al idioma de los datos de entrenamiento.
- Riesgo de alucinación no aplicable en el sentido conversacional, pero sí de acciones erróneas fuera de la distribución de entrenamiento.
- El checkpoint no incluye `train_state/`, por lo que no está pensado para reanudar entrenamiento directamente.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-vision-gear_assembly-dagger_sel_hcut_wflick-r1
- Modelo base: https://huggingface.co/yrpark/pi05-vision-gear_assembly
- Repositorio de código: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger: `docs/dagger.md` en el repositorio `tactile_base`
