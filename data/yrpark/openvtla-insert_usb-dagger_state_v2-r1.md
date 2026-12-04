# yrpark/openvtla-insert_USB-dagger_state_v2-r1

## Resumen

openvtla_insert_USB_dagger_state_v2 (r1) es un modelo de política robótica (vision-language-action con fusión táctil) desarrollado por el usuario yrpark, publicado en Hugging Face bajo el identificador `yrpark/openvtla-insert_USB-dagger_state_v2-r1`. Se trata de un ajuste fino mediante DAgger del modelo base `yrpark/openvtla-insert_USB`, orientado a la tarea concreta de inserción de un conector USB en simulación. El modelo parte de la familia OpenViTac y de la arquitectura pi0.5 (openpi), incorporando una cabeza de evento táctil que clasifica el estado de contacto actual.

La innovación principal es la integración de un token de estado de contacto: la cabeza de evento clasifica el estado de contacto a partir de la entrada táctil (AnyTouch2, últimas 4 tramas) y su distribución de clases entra en el experto de acción como un token de prefijo (embedding aprendido, inicializado a cero). Durante el entrenamiento se usa el estado real con probabilidad 0,5 en las tramas etiquetadas, mientras que en inferencia siempre se usa la predicción.

El modelo se distribuye como checkpoint de openpi (formato de pesos propio, no safetensors ni GGUF) y su evaluación en simulador está pendiente según la model card. Es relevante para investigación en manipulación robótica con retroalimentación táctil y para quienes trabajen con el ecosistema tactile_base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi) con fusión táctil OpenViTac; LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no de lenguaje general) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/`, `assets/` con norm stats) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura pi0.5 del ecosistema openpi, con adaptación táctil OpenViTac. Se aplica un ajuste fino con LoRA sobre los módulos gemma_2b_lora y gemma_300m_lora, con un horizonte de 50 pasos y 18 tokens táctiles (cls_pool2). El entrenamiento combina una pérdida de flow matching (behavior cloning) con 0,1 veces la entropía cruzada softmax de la cabeza de evento/estado de contacto táctil (etiqueta `event_v2_phase`, 4 clases, pesos de clase (0,53, 1,42, 0,84, 1,21)).

Los datos provienen de demos `openvitac/insert_USB_gelsight` más DAgger `openvitac/insert_USB_dagger_gelsight` (91 episodios / 14.956 tramas), muestreadas 50:50. El entrenamiento se realizó durante 5.000 pasos, batch 64, semilla 42, LR 2,5e-05 con decaimiento coseno a 2,5e-06 (warmup 200), sobre 1 GPU NVIDIA B200 entre el 2026-12-02 00:44 y las 03:42 KST. La pérdida final de entrenamiento quedó en 0,0195-0,0199 (últimos 5 pasos registrados, hasta el paso 4950). El modelo parte del paso 19999 de `yrpark/openvtla-insert_USB` y conserva sus estadísticas de normalización.

## Capacidades

- Generación de acciones robóticas para la tarea de inserción de conector USB en simulación.
- Fusión de percepción visual y táctil (AnyTouch2, últimas 4 tramas) para estimar el estado de contacto.
- Clasificación del estado de contacto actual mediante cabeza de evento (4 clases).
- Integración del estado de contacto predicho como token de prefijo en el experto de acción.
- Ajuste por DAgger para corregir desviaciones respecto a la política base.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento.

## Casos de uso

- Investigación en manipulación robótica táctil: el modelo sirve como referencia para estudiar cómo la incorporación del estado de contacto como token mejora tareas de inserción precisa.
- Benchmark de DAgger en simulación: permite comparar el ajuste fino con DAgger frente al modelo base `openvtla-insert_USB` en la misma tarea.
- Desarrollo de pipelines de política con openpi: se puede servir con `scripts/serve_policy.py` dentro de un checkout de tactile_base para experimentar con la política.
- Estudio de fusión viso-táctil: útil para analizar el efecto de la cabeza de evento y del token de estado de contacto en el experto de acción.
- Reproducción de experimentos: el log de entrenamiento y la configuración permiten reproducir el ajuste con el mismo seed y hardware.
- Base para futuros ajustes: al conservar las norm stats del modelo base, puede servir de punto de partida para nuevas tareas de inserción con retroalimentación táctil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente ("Simulator evaluation: pending").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: el entrenamiento se realizó en 1 GPU NVIDIA B200; no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de políticas de openpi mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_insert_USB_dagger_state_v2 --policy.dir checkpoints/openvtla_insert_USB_dagger_state_v2/r1/4999` dentro de un checkout de tactile_base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_insert_USB_dagger_state_v2 (r1) | no disponible | no disponible | Inserción USB con fusión táctil | other | Hugging Face |
| yrpark/openvtla-insert_USB | no disponible | no disponible | Inserción USB (modelo base) | other | Hugging Face |
| Otros modelos de la familia openpi/pi0.5 | no disponible | no disponible | Políticas robóticas generales | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado únicamente para la tarea de inserción de conector USB en simulación, no es un modelo de propósito general.
- Evaluación en simulador pendiente: no hay evidencia publicada de rendimiento en la tarea.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso comercial.
- Dependencia del ecosistema tactile_base y openpi: requiere un checkout del repositorio y la configuración adecuada para servir la política.
- Riesgo de sobreajuste a la distribución de demos y DAgger (91 episodios / 14.956 tramas), con posible degradación fuera de esa distribución.
- El uso del estado de contacto predicho en inferencia (frente al estado real en entrenamiento) puede introducir errores en cascada si la cabeza de evento falla.
- No se documentan sesgos, idiomas ni capacidades de lenguaje general; no debe evaluarse como modelo de texto.
- El checkpoint no incluye `train_state/`, por lo que no está pensado para reanudar entrenamiento directamente.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-insert_USB-dagger_state_v2-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-insert_USB
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger: `docs/dagger.md` (dentro del repositorio tactile_base)
