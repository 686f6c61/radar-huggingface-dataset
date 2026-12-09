# punyajain/epidebug-mm-v2

## Resumen

epidebug-mm-v2 es un modelo multimodal de pequeño tamaño (23.067.209 parámetros, unos 23 millones) publicado por el usuario punyajain en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje generativo al uso, sino un "seed" de razonamiento diseñado para diagnóstico de fallos (failure diagnosis): combina un encoder de texto congelado basado en MiniLM, un MLP tabular y una CNN diminuta, con varias cabezas de razonamiento especializadas. Su propósito es clasificar y razonar sobre fallos en escenarios con distractores, viñetas de física y datos del dataset AI4I (mantenimiento predictivo industrial).

El modelo se presenta explícitamente como un punto de partida ("CPU reasoning seed") y no como un razonador de frontera; el propio autor indica que la vía de escalado es aplicar LoRA sobre un LM mayor en GPU. Está pensado para ejecutarse en CPU, lo que lo hace útil para prototipado rápido y pipelines ligeros de diagnóstico.

Por su tamaño y naturaleza (0,2 GB de repo, arquitectura híbrida encoder+MLP+CNN con cabezas específicas), es relevante para quienes investigan evaluación de razonamiento en dominios acotados y para construir baselines de diagnóstico de fallos antes de escalar a modelos mayores. La información pública disponible es muy limitada: la model card remite a documentación local no accesible y no incluye métricas ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: encoder de texto congelado (MiniLM) + MLP tabular + CNN diminuta, con múltiples cabezas de razonamiento (categoría de fallo, ranking de hipótesis, par de razonamiento, rationale débil, follow-ups) |
| Parametros totales | 23.067.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje multimodal y multitarea: un encoder de texto MiniLM congelado procesa la entrada textual, un MLP maneja características tabulares y una CNN muy pequeña procesa la parte visual. Sobre estas representaciones se montan varias cabezas de razonamiento que producen: categoría de fallo, un ranking de hipótesis (descrito como "shuffled" en la model card), un par de razonamiento, un rationale débil y follow-ups. Al mantener el encoder congelado, el entrenamiento se concentra en las cabezas y en los componentes añadidos, lo que explica el reducido número de parámetros y su viabilidad en CPU.

Según la model card, el entrenamiento se realizó sobre "distractores endurecidos" (hardened distractors), viñetas de física ampliadas y datos cosechados de AI4I. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la propia estructura multitarea con encoder congelado. La model card remite a un fichero local (`/workspace/epidebug-train/TRAINING_DONE.md`) para métricas y comandos de reanudación, que no está disponible públicamente.

## Capacidades

- Clasificación de categorías de fallo a partir de entradas multimodales (texto, tabular y visual).
- Ranking de hipótesis de diagnóstico, aunque la model card lo describe como "shuffled", lo que sugiere que el orden de las hipótesis puede no ser fiable.
- Generación de pares de razonamiento (reasoning-pair) que relacionan evidencia y conclusión.
- Producción de rationales débiles (weak rationale) que justifican parcialmente el diagnóstico.
- Generación de follow-ups, es decir, preguntas o pasos de investigación adicionales.
- Procesamiento de datos tabulares junto con texto e imagen en un mismo pipeline.
- Ejecución en CPU sin necesidad de GPU, gracias a su tamaño reducido y encoder congelado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo ni modos de pensamiento extendido.

## Casos de uso

- Diagnóstico de fallos en mantenimiento predictivo industrial: el modelo puede clasificar la categoría de fallo a partir de lecturas de sensores tabulares (estilo AI4I) y notas textuales, sirviendo como baseline ligero antes de desplegar un modelo mayor.
- Prototipado rápido de pipelines de razonamiento: al ejecutarse en CPU y pesar 0,2 GB, permite iterar sobre la lógica de diagnóstico y el formato de las cabezas de salida sin infraestructura GPU.
- Generación de preguntas de seguimiento en asistentes de soporte técnico: la cabeza de follow-ups puede proponer comprobaciones adicionales cuando la evidencia es insuficiente, integrándose en un flujo de triaje.
- Evaluación de robustez frente a distractores: útil como banco de pruebas para medir cómo se comporta un razonador pequeño cuando se introducen hipótesis señuelo, dado que fue entrenado con distractores endurecidos.
- Enseñanza e investigación sobre arquitecturas multitarea: sirve para estudiar el efecto de congelar el encoder y añadir cabezas especializadas en tareas de razonamiento acotadas.
- Clasificación multimodal de bajo coste en entornos embebidos o sin GPU: por su tamaño, puede desplegarse en contenedores pequeños para prefiltrar casos antes de enviarlos a un modelo de mayor capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un fichero local de métricas (`TRAINING_DONE.md`) que no es accesible públicamente, y no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de tareas específicas de diagnóstico de fallos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; el repo pesa 0,2 GB y el modelo tiene 23 millones de parámetros, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente si se desea acelerar.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI; al ser un modelo con cabezas personalizadas y safetensors, requeriría cargarlo con la implementación propia del autor (no publicada en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (diagnóstico de fallos multimodal con cabezas de razonamiento y encoder congelado) con datos verificables de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El propio autor lo describe como "no un razonador de frontera"; su capacidad de razonamiento general es muy limitada.
- El ranking de hipótesis se describe como "shuffled", lo que indica que el orden producido puede no ser fiable y no debería usarse directamente para decisiones.
- Los rationales son "débiles", por lo que no constituyen justificaciones robustas ni auditables.
- No hay información pública sobre sesgos, composición del dataset ni evaluación de alucinación.
- No se documentan idiomas soportados; se desconoce si funciona en castellano u otros idiomas distintos del inglés.
- La documentación de entrenamiento y métricas remite a rutas locales no accesibles, lo que impide reproducir o verificar resultados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de métricas y de implementación publicada hace arriesgado su uso en producción sin una evaluación propia.
- El número de descargas (34) y de likes (0) sugiere una adopción muy baja y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/punyajain/epidebug-mm-v2
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
