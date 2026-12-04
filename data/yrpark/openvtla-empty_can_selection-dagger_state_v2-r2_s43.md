# yrpark/openvtla-empty_can_selection-dagger_state_v2-r2_s43

## Resumen

openvtla_empty_can_selection_dagger_state_v2 (r2_s43) es un ajuste fino por DAgger del modelo base OpenVTLA `yrpark/openvtla-empty_can_selection`, desarrollado por el usuario de Hugging Face yrpark. Se trata de una política robótica visuotáctil construida sobre pi0.5 (la variante de política VLA de Physical Intelligence) combinada con el encoder táctil AnyTouch2, orientada a la manipulación de latas mediante un sensor GelSight Mini en simulación. El modelo pertenece a la familia OpenViTac y su tarea concreta es `empty_can_selection`: seleccionar y sostener la lata vacía frente a la lata pesada.

La innovación principal es el uso de un token de estado de contacto: una cabeza de evento clasifica el estado táctil actual (sin lata, sosteniendo la lata vacía, sosteniendo la lata pesada) a partir de los últimos 4 fotogramas táctiles, y su distribución de probabilidad entra en el experto de acción como un token de prefijo con embedding aprendido e inicialización a cero. Esto permite al modelo condicionar la acción sobre el estado de contacto inferido, algo relevante para tareas de agarre donde la retroalimentación táctil es crítica.

El modelo es un artefacto de investigación muy específico: checkpoint de openpi de 6,4 GB, entrenado con LoRA sobre Gemma 2B y Gemma 300M, con 5.000 pasos en una NVIDIA B200. No hay evaluación en simulador publicada (queda pendiente) ni resultados de benchmarks, y la licencia es "other" sin idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA) + encoder táctil AnyTouch2, con cabeza de evento de estado de contacto; ajuste fino con LoRA sobre gemma_2b_lora y gemma_300m_lora |
| Parametros totales | no disponible (repo de 6,4 GB; base pi0.5 + AnyTouch2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no conversacional) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `yrpark/openvtla-empty_can_selection` en el paso 19999, conservando sus estadísticas de normalización. Sobre esa base se aplica un ajuste fino DAgger con LoRA (adaptadores de bajo rango sobre gemma_2b_lora y gemma_300m_lora) durante 5.000 pasos, con batch de 64, semilla 43, learning rate 2,5e-5 con decaimiento coseno hasta 2,5e-6 y warmup de 200 pasos. El horizonte de acción es de 50 y se emplean 18 tokens táctiles con `cls_pool2`.

Los datos combinan demos scripted del dataset `openvitac/empty_can_selection_gelsight` y datos DAgger de `openvitac/empty_can_selection_dagger_gelsight` (rondas r1 y r2, 88 episodios y 20.984 fotogramas), muestreados 50:50. Las etiquetas provienen de `tactile/event_v2_state.npy` con tres clases (sin lata, lata vacía, lata pesada); los fotogramas de demo no etiquetados se marcan con -1. La pérdida combina flow matching (BC) con 0,1 × entropía cruzada softmax de la cabeza de estado de contacto, ponderada por frecuencia de clase inversa a la raíz cuadrada. Durante el entrenamiento se usa el estado ground-truth con probabilidad 0,5 en fotogramas etiquetados (`tactile_state_teacher`) y en inferencia siempre la predicción. No hay enmascaramiento de visión. El entrenamiento se ejecutó en una NVIDIA B200 entre las 12:44 y las 15:43 KST del 2026-12-01, con pérdida final de entrenamiento de 0,0054-0,0065 en los últimos pasos registrados.

## Capacidades

- Generación de acciones robóticas para manipulación visuotáctil en simulación (política VLA, no modelo de lenguaje conversacional).
- Clasificación del estado de contacto actual a partir de entrada táctil (AnyTouch2, últimos 4 fotogramas): sin lata, lata vacía, lata pesada.
- Condicionamiento de la acción sobre la distribución de estado de contacto mediante token de prefijo.
- Ajuste por DAgger para corregir errores de la política base en la tarea `empty_can_selection`.
- Uso de 18 tokens táctiles (cls_pool2) y horizonte de acción de 50 pasos.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo thinking.

## Casos de uso

- Investigación en manipulación visuotáctil: servir el checkpoint con `scripts/serve_policy.py` para reproducir la tarea `empty_can_selection` en simulación y estudiar el efecto del token de estado de contacto.
- Estudio de DAgger en políticas VLA: comparar este ajuste (r2_s43) con el checkpoint base y otras rondas para medir la mejora en la selección de la lata correcta.
- Ablación del token de contacto: evaluar el impacto de la cabeza de evento y del teacher forcing al 0,5 durante el entrenamiento.
- Base para ajustes finos en tareas táctiles relacionadas: reutilizar el checkpoint como inicialización en otros datasets de OpenViTac con GelSight Mini.
- Desarrollo de pipelines de inferencia táctil: integrar el modelo en `tactile_base` para probar latencias y flujos de servicio con openpi.
- Docencia y divulgación: ejemplo concreto de combinación de VLA (pi0.5) con encoder táctil (AnyTouch2) y de entrenamiento con LoRA en una sola GPU B200.
- Reproducibilidad: el log completo (`train_log.txt`) y la configuración permiten replicar el entrenamiento con la semilla 43.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluación en simulador está pendiente. El único dato de rendimiento es la pérdida final de entrenamiento (0,0054-0,0065 en los últimos 5 pasos registrados, hasta el paso 4950, incluyendo el término 0,1 × CE).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el repo ocupa 6,4 GB y el checkpoint de inferencia (`params/`) se sirve con openpi, por lo que se requiere una GPU con memoria suficiente para pi0.5 + AnyTouch2 (no cuantificado en la información).
- GPU de entrenamiento documentada: 1x NVIDIA B200 (aproximadamente 3 horas).
- GPU recomendadas para inferencia: no disponible; por el tamaño del modelo, se espera que requiera GPU de datacenter (A100/H100/B200) o GPUs consumer de gama alta con suficiente VRAM, aunque no se confirma.
- ¿Cabe en GPU consumer? no disponible.
- Opciones de despliegue: `tactile_base` con `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_empty_can_selection_dagger_state_v2 --policy.dir checkpoints/openvtla_empty_can_selection_dagger_state_v2/r2_s43/4999` (openpi). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla_empty_can_selection_dagger_state_v2 (r2_s43) | no disponible (base pi0.5 + AnyTouch2) | no disponible | Selección de lata vacía (visuotáctil, simulación) | other | Hugging Face (0 descargas) |
| yrpark/openvtla-empty_can_selection (base) | no disponible | no disponible | Misma tarea, sin ajuste DAgger | other | Hugging Face |
| pi0.5 (Physical Intelligence) | no disponible en la información | no disponible | Política VLA general | no disponible | no disponible |

No se dispone de datos de benchmarks ni de parámetros comparables para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación en simulador publicada: el rendimiento real de la política es desconocido.
- Entrenado exclusivamente en simulación con GelSight Mini; la transferencia a hardware real no está validada.
- Tarea muy restringida (`empty_can_selection`) y dependiente de etiquetas de estado de contacto específicas; no es un modelo general.
- La cabeza de estado de contacto se apoya en predicciones en inferencia (sin ground-truth), lo que puede propagar errores de clasificación a la acción.
- Licencia "other": es necesario revisar los términos del autor antes de cualquier uso comercial; no se especifican restricciones concretas.
- Idiomas no declarados; no aplica como modelo de lenguaje.
- Riesgo de sobreajuste a los 88 episodios y 20.984 fotogramas del dataset, con solo 5.000 pasos de ajuste LoRA.
- Sin datos de sesgos, alucinación o robustez; no se documentan métricas de seguridad.
- El checkpoint no incluye `train_state/`, solo `params/` y `assets/`.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_state_v2-r2_s43
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Código tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger (referenciada en la model card): `docs/dagger.md` del repositorio tactile_base
- Dataset de demos: `openvitac/empty_can_selection_gelsight`
- Dataset DAgger: `openvitac/empty_can_selection_dagger_gelsight`
- Commit de código: tactile_base c91979b
