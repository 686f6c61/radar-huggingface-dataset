# yrpark/openvtla-empty_can_selection-dagger_vdrop-r1

## Resumen

`openvtla_empty_can_selection_dagger_vdrop-r1` es un ajuste fino mediante DAgger del modelo `yrpark/openvtla-empty_can_selection`, desarrollado por el usuario yrpark en el marco del proyecto OpenViTac y del ecosistema openpi. Se trata de una política visuotáctil para manipulación robótica, entrenada específicamente para la tarea de selección de latas vacías (`empty_can_selection`) en simulación, combinando entrada visual con señal táctil de sensores GelSight. El modelo parte del checkpoint `step 19999` del modelo base y aplica un entrenamiento adicional de 5000 pasos con datos de corrección DAgger.

La innovación principal es el *contact-gated camera dropout*: durante el entrenamiento, cuando el robot está en contacto con el objeto (pinza no abierta, dedo a menos de 0.035 m y detector de contacto activo), cada cámara se elimina completa de la entrada con probabilidad 0.3. Esto fuerza a la política a que la acción sea decidible también a partir del tacto, sin añadir una función de pérdida extra. En inferencia se utilizan todas las cámaras.

El modelo se distribuye como checkpoint openpi (formato JAX) de 6.4 GB, con licencia "other" no especificada en detalle, y está pensado para servirse mediante el repositorio `tactile_base`. No se han publicado resultados de evaluación en simulador (marcados como "pending" en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | openpi / pi0.5 (vision-language-action) con adaptadores LoRA (gemma_2b_lora + gemma_300m_lora) y encoder táctil (18 tokens, cls_pool2) |
| Parametros totales | no disponible (repo de 6.4 GB; el modelo base pi0.5 no especifica cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` + `assets/` con norm stats); no incluye `train_state/` |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura pi0.5 del ecosistema openpi, un modelo vision-language-action que combina un backbone de lenguaje (Gemma 2B y Gemma 300M) con adaptadores LoRA para el ajuste eficiente. Sobre esta base, OpenViTac añade un encoder táctil que produce 18 tokens (mediante cls_pool2) a partir de las lecturas de sensores GelSight, fusionándolos con la información visual para generar acciones robóticas.

El entrenamiento parte del checkpoint `step 19999` del modelo `openvtla-empty_can_selection` y aplica DAgger (Dataset Aggregation) durante 5000 pasos con batch 64, semilla 42, LR 2.5e-05 con decaimiento coseno hasta 2.5e-06 (warmup 200) y pérdida de flow matching (behavior cloning). Los datos combinan demostraciones de `openvitac/empty_can_selection_gelsight` y correcciones DAgger de `openvitac/empty_can_selection_dagger_gelsight` (88 episodios, 20.984 frames), muestreados 50:50. La innovación técnica destacable es el *contact-gated camera dropout* descrito en el resumen, que actúa como regularización multimodal sin coste adicional en la pérdida. El entrenamiento se ejecutó en una NVIDIA B200 entre el 2 y el 3 de diciembre de 2026 (hora coreana), con una pérdida final de entrenamiento de 0.0013-0.0015 en los últimos pasos registrados.

## Capacidades

- Generación de acciones robóticas para manipulación visuotáctil en simulación (tarea `empty_can_selection`).
- Fusión multimodal de visión (cámaras) y tacto (sensores GelSight) para la toma de decisiones.
- Robustez ante oclusión visual: el dropout de cámaras en contacto entrena a la política para decidir acciones a partir del tacto cuando la visión no está disponible.
- Ejecución de políticas con horizonte de acción de 50 pasos.
- Integración con el pipeline openpi / tactile_base para servir políticas mediante `serve_policy.py`.
- No soporta tool calling, agentes multi-paso, generación de texto ni capacidades multilingües: es un modelo de acción, no un LLM conversacional.

## Casos de uso

- **Investigación en manipulación visuotáctil**: servir el modelo con `tactile_base` para reproducir experimentos de selección de latas vacías y comparar con el modelo base sin DAgger.
- **Estudio de robustez ante oclusión**: emplear el *contact-gated camera dropout* como referencia para diseñar políticas que dependan del tacto cuando la visión falla (por ejemplo, en agarres donde la pinza tapa la cámara).
- **Aprendizaje por imitación con DAgger**: usar este checkpoint como punto de partida para nuevos ciclos de agregación de datos en tareas de picking con sensores GelSight.
- **Evaluación de arquitecturas VLA con fusión táctil**: comparar el rendimiento de pi0.5 + encoder táctil frente a políticas puramente visuales en entornos simulados.
- **Desarrollo de pipelines de despliegue openpi**: validar el flujo de `serve_policy.py` con checkpoints personalizados y configuraciones LoRA.
- **Docencia y divulgación**: ilustrar cómo se entrena un modelo de política robótica con pérdida de flow matching y regularización multimodal en un caso concreto y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está "pending". El único dato de rendimiento es la pérdida final de entrenamiento (0.0013-0.0015 en los últimos 5 pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible con precisión; el repo pesa 6.4 GB y el modelo base pi0.5 con LoRA requiere típicamente una GPU de gama alta. No se especifica cifra exacta.
- **GPU recomendadas**: el entrenamiento se realizó en 1x NVIDIA B200. Para inferencia se recomienda una GPU con al menos 24-48 GB de VRAM (A100, H100, L40S o similar); no confirmado en la informacion.
- **¿Cabe en consumer GPU?**: no confirmado. Por el tamaño del repo y la arquitectura pi0.5, es probable que requiera GPUs de datacenter o workstation; no hay datos que lo confirmen.
- **Opciones de despliegue**: servidor `scripts/serve_policy.py` del repositorio `tactile_base` (entorno `uv`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de acción openpi).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yrpark/openvtla-empty_can_selection_dagger_vdrop-r1` | no disponible | no disponible (horizonte 50) | eval pendiente; train loss 0.0013-0.0015 | other | Hugging Face (repo 6.4 GB) |
| `yrpark/openvtla-empty_can_selection` (modelo base) | no disponible | no disponible | no disponible | other | Hugging Face |
| Políticas VLA openpi (pi0.5) genéricas | no disponible | no disponible | no disponible | no disponible | ecosistema openpi |

No se dispone de datos de benchmarks comparables en la informacion proporcionada; la comparativa se limita a la relación base/ajuste fino.

## Limitaciones y advertencias

- **Sin evaluación publicada**: la model card indica que la evaluación en simulador está pendiente, por lo que no hay evidencia de rendimiento real de la política.
- **Tarea y dominio muy específicos**: entrenado únicamente para `empty_can_selection` en simulación con sensores GelSight; no es generalizable a otras tareas sin reentrenamiento.
- **Dependencia del hardware táctil**: requiere sensores GelSight y el repositorio `tactile_base` para funcionar; no es un modelo autónomo.
- **Licencia "other"**: no se detallan los términos exactos de uso comercial; es necesario consultar al autor antes de cualquier despliegue productivo.
- **Sin `train_state/`**: el checkpoint no incluye el estado de entrenamiento, por lo que no se puede reanudar el entrenamiento directamente desde él.
- **Riesgo de sobreajuste a la simulación**: al entrenarse solo en simulación, el gap sim-to-real no está caracterizado.
- **Sesgos y alucinaciones**: no aplicables en el sentido de LLM, pero la política puede fallar silenciosamente en estados no vistos; no hay métricas de seguridad.
- **Idiomas**: no aplica; el modelo no procesa lenguaje natural de forma conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yrpark/openvtla-empty_can_selection-dagger_vdrop-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-empty_can_selection
- Repositorio de código tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger (referenciada en la model card): `docs/dagger.md` dentro del repositorio tactile_base
- Configuración de entrenamiento: `openvtla_empty_can_selection_dagger_vdrop`, experimento `r1`
