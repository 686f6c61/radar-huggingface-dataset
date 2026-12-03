# yrpark/openvtla-gear_assembly-dagger_sel_tacattn-r1

## Resumen

`openvtla-gear_assembly-dagger_sel_tacattn-r1` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el usuario yrpark. Se trata de un fine-tune con DAgger del modelo base `yrpark/openvtla-gear_assembly`, que a su vez es una adaptación de OpenViTac sobre la arquitectura pi0.5 de openpi. El modelo está especializado en una única tarea de simulación: el ensamblaje de engranajes (gear assembly) con un sensor táctil GelSight.

La innovación principal de este checkpoint es una pérdida auxiliar de "atención táctil mínima" (tactile attention floor). En los fotogramas en los que el robot está en contacto con el objeto, se aplica una hinge loss que fuerza que los tokens de acción presten una fracción mínima de atención a los tokens táctiles. Por encima de ese umbral no hay penalización, de modo que la política no se ve obligada a modificar su comportamiento, y la inferencia permanece inalterada. El entrenamiento se realizó con LoRA sobre los módulos gemma_2b_lora y gemma_300m_lora durante 5.000 pasos en una NVIDIA B200.

El modelo es relevante como ejemplo de investigación en integración de modalidad táctil dentro de políticas VLA, pero su alcance es muy acotado: una tarea concreta en simulación, con evaluación en simulador aún pendiente y sin métricas publicadas. No es un modelo de propósito general ni está pensado para despliegue en producción fuera del entorno de simulación para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi0.5 (openpi) con extensión táctil OpenViTac; fine-tune con LoRA (gemma_2b_lora + gemma_300m_lora) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de política robótica, no de texto general) |
| Licencia | other |
| Formato de pesos | checkpoint openpi (`params/` para inferencia, `assets/` con norm stats); `train_state/` no incluido |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `yrpark/openvtla-gear_assembly` en el paso 19999 y conserva sus estadísticas de normalización. Sobre esa base se aplica un fine-tune con DAgger combinando dos fuentes de datos muestreadas 50:50: las demos `openvitac/gear_assembly_gelsight` y el conjunto DAgger `openvitac/gear_assembly_dagger_sel_gelsight` (15 episodios, 4.551 fotogramas). La función de pérdida combina flow matching (behavior cloning) con una hinge loss de atención táctil condicionada por contacto, con peso 1.0 y umbral 0.04 sobre la fracción de atención media (promediada sobre capas, cabezas y queries de acción).

El detector de contacto `src/openpi/tactile/contact_probes/gear_assembly.npz` determina cuándo se activa la pérdida: en fotogramas con el gripper no abierto y contacto táctil detectado. El entrenamiento se ejecutó durante 5.000 pasos con batch 64, semilla 42, learning rate 2.5e-05 con decaimiento coseno hasta 2.5e-06 y warmup de 200 pasos, usando 18 tokens táctiles (cls_pool2). Se empleó una única NVIDIA B200 durante aproximadamente 3 horas (2026-12-03). La pérdida final de entrenamiento se sitúa en 0.0005-0.0006 en los últimos pasos registrados.

## Capacidades

- Generación de acciones robóticas para la tarea de ensamblaje de engranajes en simulación.
- Procesamiento conjunto de entrada visual (cámaras) y táctil (sensor GelSight), con 18 tokens táctiles.
- Política de flow matching con horizonte de acción de 50 pasos.
- Aprendizaje por imitación (behavior cloning) reforzado con DAgger para corregir desviaciones de la política.
- Atención modulada por contacto táctil durante el entrenamiento (no altera la inferencia).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, thinking mode, visión general ni audio.

## Casos de uso

- Investigación en integración táctil para VLA: sirve como referencia reproducible de cómo una pérdida auxiliar de atención puede aumentar el uso de la señal táctil sin modificar la arquitectura de inferencia.
- Ensamblaje de engranajes en simulación: el modelo está entrenado específicamente para esta tarea en el entorno OpenViTac y puede servirse con `scripts/serve_policy.py` en un checkout de tactile_base.
- Estudio de DAgger en manipulación: el checkpoint permite comparar el efecto del fine-tune con DAgger frente al modelo base `openvtla-gear_assembly` en el mismo entorno.
- Ablación de atención táctil: al ser una variante con `tacattn`, facilita experimentos controlados sobre el peso y el umbral de la hinge loss.
- Base para nuevos fine-tunes: el checkpoint final (paso 4999) puede servir como punto de partida para otras tareas de ensamblaje con sensores táctiles.
- Reproducción de pipelines openpi: útil para validar el flujo de entrenamiento y servicio de openpi con LoRA y datos táctiles en hardware de un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación en simulador está pendiente ("Simulator evaluation: pending") y solo reporta la pérdida final de entrenamiento (0.0005-0.0006 en los últimos 5 pasos registrados, hasta el paso 4950).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 6.4 GB, pero no se especifica el consumo en ejecución).
- GPU de entrenamiento documentada: 1x NVIDIA B200 (aproximadamente 3 horas para 5.000 pasos).
- GPU recomendadas para inferencia: no disponible; el entrenamiento se realizó en B200, pero no se documentan requisitos mínimos.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: servicio mediante `uv run scripts/serve_policy.py policy:checkpoint --policy.config openvtla_gear_assembly_dagger_sel_tacattn --policy.dir checkpoints/openvtla_gear_assembly_dagger_sel_tacattn/r1/4999` dentro de un checkout de tactile_base (commit df43501). No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openvtla-gear_assembly-dagger_sel_tacattn-r1 | VLA con extensión táctil (pi0.5 + OpenViTac) | Ensamblaje de engranajes (sim) | Horizonte 50 | other | Hugging Face (yrpark) |
| yrpark/openvtla-gear_assembly | VLA con extensión táctil (pi0.5 + OpenViTac) | Ensamblaje de engranajes (sim) | Horizonte 50 | other | Hugging Face (yrpark) |
| openpi (pi0.5) | VLA base | Manipulación general | no disponible | no disponible | openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: entrenado exclusivamente para ensamblaje de engranajes en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Evaluación pendiente: no hay resultados en simulador ni en hardware real, por lo que se desconoce su rendimiento efectivo.
- Licencia "other": no se detallan los términos; es necesario consultar las condiciones del autor antes de cualquier uso comercial.
- Sin información sobre sesgos, alucinación o robustez: al ser una política de control, los riesgos se refieren a fallos de manipulación, no a generación de texto.
- Idiomas no aplicables: no es un modelo de lenguaje general.
- Dependencia del entorno: requiere el repositorio tactile_base (commit df43501), el detector de contacto y las estadísticas de normalización incluidas en `assets/`.
- El checkpoint no incluye `train_state/`, lo que impide reanudar el entrenamiento desde este artefacto.
- La atención táctil forzada solo actúa en entrenamiento; no hay garantía de que la política use el tacto en inferencia más allá de lo aprendido.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/openvtla-gear_assembly-dagger_sel_tacattn-r1
- Modelo base: https://huggingface.co/yrpark/openvtla-gear_assembly
- Repositorio tactile_base: https://github.com/YuriPark0123/tactile_base
- Documentación DAgger (referenciada en la model card): `docs/dagger.md` dentro de tactile_base
- Dataset de demos: `openvitac/gear_assembly_gelsight`
- Dataset DAgger: `openvitac/gear_assembly_dagger_sel_gelsight`
