# yrpark/openvtla-insert_USB-dagger_vdrop-r1

## Resumen

openvtla_insert_USB_dagger_vdrop (r1) es un fine-tune mediante DAgger del modelo de política robótica `yrpark/openvtla-insert_USB`, desarrollado por el usuario yrpark en el ecosistema OpenViTac y publicado sobre la infraestructura de openpi. Resuelve una tarea concreta de manipulación: la inserción de un conector USB en simulación, incorporando información táctil (sensores GelSight) además de la visión. No es un modelo de lenguaje conversacional, sino una política visuotáctil que asigna acciones a observaciones.

La relevancia técnica del checkpoint está en su estrategia de entrenamiento: parte del paso 19999 del modelo base (conservando sus estadísticas de normalización) y se ajusta con datos de DAgger, mezclados 50:50 con las demostraciones originales. Incorpora un mecanismo de *contact-gated camera dropout* que obliga a la política a decidir acciones a partir del tacto en los fotogramas de contacto, lo que busca robustez ante oclusiones o fallos de cámara.

El modelo se entrena con pérdida de flow matching (imitación conductual), usando LoRA sobre los componentes gemma_2b y gemma_300m, con un horizonte de 50 pasos y 18 tokens táctiles. El repositorio ocupa 6,4 GB e incluye únicamente el checkpoint final (paso 4999); la evaluación en simulador está pendiente según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuotáctil basada en openpi pi0.5 (transformer con flow matching); LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | Checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de una política de imitación construida sobre el stack openpi (pi0.5), con adaptadores LoRA en los módulos gemma_2b_lora y gemma_300m_lora. La salida se genera mediante flow matching como pérdida de comportamiento clonado (BC), con un horizonte de predicción de 50 pasos y 18 tokens táctiles obtenidos por agrupación cls_pool2 de los sensores GelSight. La entrada combina cámaras e información de contacto táctil.

El entrenamiento parte del checkpoint `yrpark/openvtla-insert_USB` en el paso 19999 y se ajusta durante 5000 pasos con batch de 64, semilla 42, tasa de aprendizaje 2,5e-05 con decaimiento coseno hasta 2,5e-06 y warmup de 200 pasos. Los datos combinan las demostraciones `openvitac/insert_USB_gelsight` con las trayectorias DAgger `openvitac/insert_USB_dagger_gelsight` (91 episodios, 14 956 fotogramas), muestreadas 50:50. La innovación destacable es el *contact-gated camera dropout*: en fotogramas de contacto se elimina cada cámara completa con probabilidad 0,3, forzando que la acción sea decidible desde el tacto; en inferencia se usan todas las cámaras. El entrenamiento se realizó en una NVIDIA B200.

## Capacidades

- Generación de acciones de manipulación robótica para la tarea de inserción de USB en simulación.
- Fusión de percepción visual (cámaras) y táctil (sensores GelSight) para decidir acciones.
- Robustez ante caída de cámara en condiciones de contacto gracias al entrenamiento con dropout de cámara.
- Ejecución de políticas multi-paso con horizonte de 50 acciones.
- Aprendizaje por imitación con datos de DAgger para corregir errores de distribución.
- No soporta tool calling, agentes conversacionales ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Investigación en manipulación visuotáctil: servir como referencia reproducible para experimentos de inserción con sensores GelSight en simulación, usando el checkpoint directamente con `serve_policy.py`.
- Benchmarking de DAgger en robótica: comparar el efecto del ajuste con datos de corrección frente al modelo base `openvtla-insert_USB` en la misma tarea.
- Estudio de robustez ante oclusiones: evaluar el efecto del *contact-gated camera dropout* midiendo el rendimiento con cámaras desactivadas en inferencia.
- Desarrollo de políticas táctiles: reutilizar el pipeline de 18 tokens táctiles (cls_pool2) como base para otras tareas que requieran contacto físico.
- Integración en entornos openpi: desplegar la política en simuladores compatibles mediante el comando de servicio documentado para pruebas de extremo a extremo.
- Base para nuevos fine-tunes: partir de este checkpoint (paso 4999) para adaptar la política a variantes de la tarea de inserción con datos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente; solo se reporta una pérdida final de entrenamiento de 0,0004–0,0005 en los últimos pasos registrados (hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 6,4 GB y el entrenamiento se realizó en una NVIDIA B200.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento); para inferencia se requiere una GPU con memoria suficiente para el checkpoint completo, sin cifra publicada.
- Cabe en GPU de consumo: no confirmado; no hay datos publicados sobre cuantización ni requisitos mínimos.
- Opciones de despliegue: script `scripts/serve_policy.py` de tactile_base con `policy:checkpoint`; compatible con el ecosistema openpi.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_insert_USB_dagger_vdrop (r1) | Política visuotáctil (openpi pi0.5 + LoRA) | Inserción USB en simulación | Horizonte 50 | other | Hugging Face (yrpark) |
| yrpark/openvtla-insert_USB | Política visuotáctil (modelo base) | Inserción USB en simulación | no disponible | other | Hugging Face (yrpark) |
| Políticas openpi pi0.5 estándar | Política visión-lenguaje-acción | Manipulación general | no disponible | no disponible | Repositorio openpi |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Específico de una única tarea (inserción de USB) y de un entorno de simulación; no generaliza a otras tareas sin reentrenamiento.
- Evaluación en simulador pendiente: no hay evidencia publicada de éxito en la tarea.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni conversación.
- Licencia "other": es necesario revisar los términos exactos antes de cualquier uso comercial.
- Depende del código tactile_base (commit df43501) y de la configuración `openvtla_insert_USB_dagger_vdrop`; la compatibilidad con otras versiones no está garantizada.
- El checkpoint no incluye `train_state/`, por lo que no permite reanudar el entrenamiento directamente.
- Riesgo de sobreajuste a las condiciones de simulación y a los sensores GelSight empleados; el rendimiento en hardware real no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_vdrop-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger (referenciada en la model card): `docs/dagger.md` dentro de tactile_base
