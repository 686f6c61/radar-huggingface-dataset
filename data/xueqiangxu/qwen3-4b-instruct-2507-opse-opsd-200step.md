# XueqiangXu/Qwen3-4B-Instruct-2507-OPSE-OPSD-200step

## Resumen

Qwen3-4B-Instruct-2507-OPSE-OPSD-200step es un ajuste fino del modelo Qwen3-4B-Instruct-2507 (4.411.424.256 parámetros, arquitectura Qwen3 basada en transformer) desarrollado por XueqiangXu mediante una única ronda del método OPSE (on-policy self-distillation con la pérdida OPSD) del repositorio `GasolSun36/OPSE`. En el experimento se entrenó un sintetizador con 30 pasos de GRPO para redactar problemas y pistas, se seleccionaron los 1.600 pares con menor divergencia temprana y se destiló el modelo base durante 200 pasos de optimizador en bf16 con tasa de aprendizaje 1e-6.

La relevancia es más metodológica que de producto: el autor publica múltiples revisiones intermedias (ramas `step_50` a `step_190`, una repetición de los primeros 50 pasos `rerun_step_*` y dos continuaciones de 150 pasos adicionales `newbank_step_*` y `origbank_step_*`), lo que convierte al repositorio en un artefacto útil para estudiar dinámicas de auto-destilación on-policy y reproducibilidad de checkpoints intermedios. El repositorio ocupa 411,1 GB en el Hub, lo que refleja la acumulación de estas numerosas ramas de pesos completos, no el tamaño de un único checkpoint. La licencia Apache-2.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (modelo base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; los pesos se publican en bf16 (entrenamiento en bf16, aprendizaje 1e-6) y existen cuantizaciones derivadas estándar en formato GGUF/AWQ no listadas por el autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507, un transformer denso de unos 4.411 millones de parámetros en el que se sustituye el ajuste habitual por una ronda de auto-destilación on-policy con la pérdida OPSD del proyecto OPSE. El procedimiento reportado en la model card es: un sintetizador entrenado 30 pasos con GRPO genera problemas y pistas; se retienen los 1.600 pares con menor divergencia temprana; y el modelo base se destila durante 200 pasos de optimizador en bf16 con tasa de aprendizaje 1e-6. La rama `main` contiene el paso 200.

Las innovaciones técnicas documentadas son experimentales y de trazabilidad. Las ramas `step_50` a `step_190` provienen de la ejecución original de 200 pasos, que no guardó checkpoints antes del paso 50; para cubrir esa fase se volvieron a entrenar los primeros 50 pasos con los mismos datos y ajustes (`rerun_step_10` a `rerun_step_50`), con una similitud coseno de 0,964 entre las actualizaciones de pesos de ambos pasos 50. Además, dos continuaciones de 150 pasos parten de `rerun_step_50` con el profesor congelado: una con banco de problemas ampliado con recompensa extraps (2.550 problemas, ramas `newbank_step_60` a `newbank_step_200`) y otra de control con el banco original OPSE `syn_hN_i4` de 2.623 problemas (ramas `origbank_step_60` a `origbank_step_200`). No se detalla la composición del dataset de entrenamiento original ni si se aplicó RLHF adicional.

## Capacidades

- Generación de texto y conversación multidireccional (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base Qwen3-4B-Instruct-2507 en razonamiento, código y matemáticas, si bien la model card no las reespecifica ni cuantifica.
- Modo de razonamiento con etiquetas think en la familia Qwen3 (según la documentación del modelo base, no descrito en esta ficha por el autor).
- Soporte de tool calling y function calling: propio del modelo base, no verificado específicamente tras el ajuste OPSE.
- Capacidad de agente y razonamiento multi-paso: esperable por el modelo base, no validada en la model card.
- Multilingüismo: el campo de idiomas está vacío en los metadatos y no se documenta cobertura lingüística.
- Capacidades especiales declaradas: ninguna adicional (no hay visión, audio ni ventana de contexto extendida mencionada).
- Trazabilidad experimental: el repositorio permite seleccionar cualquier checkpoint intermedio mediante `from_pretrained(..., revision="step_50")`, útil para análisis de curriculum y convergencia.

## Casos de uso

- Investigación en auto-destilación on-policy: el repositorio ofrece checkpoints cada 10 pasos en tres ejecuciones independientes, lo que permite estudiar cómo evoluciona la divergencia con el profesor congelado y comparar el efecto del banco de problemas (newbank frente a origbank).
- Estudio de reproducibilidad en ajuste fino: comparar `step_50` frente a `rerun_step_50` (similitud coseno 0,964 en las actualizaciones) para medir la varianza del proceso de entrenamiento con la misma semilla de datos y ajustes.
- Prototipado de asistentes conversacionales de bajo coste: con 4,4.000 millones de parámetros, el modelo base encaja en una GPU de consumo de 24 GB en cuantización de 8 bits o inferior, lo que permite levantar demos locales antes de decidir un modelo mayor.
- Evaluación de pipelines de generación aumentada por recuperación: si se confirma la ventana de contexto del modelo base, un modelo de 4B puede servir como generador económico para resúmenes largos y preguntas sobre documentos, cargando el checkpoint preciso que mejor rendimiento ofrezca en la tarea.
- Generación de problemas sintéticos y pistas: el procedimiento descrito reutiliza un sintetizador entrenado con GRPO; el mismo esquema puede aplicarse para criar bancos de problemas verificables de matemáticas o razonamiento con un presupuesto de cómputo reducido.
- Comparación de métodos de alineación: usar este checkpoint como línea base 'OPSE/OPSD' frente a DPO, RLHF o destilación offline clásica sobre el mismo Qwen3-4B-Instruct-2507, manteniendo constante el modelo base.
- Despliegue con TGI y endpoints compatibles: los tags `text-generation-inference` y `endpoints_compatible` indican que el checkpoint se puede servir directamente en un endpoint de inferencia sin transformaciones de pesos personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8,8 GB en bf16 (los 4.411 millones de parámetros a 2 bytes por parámetro), aproximadamente 4,4 GB en cuantización de 8 bits y entre 2,5 y 3 GB en cuantización de 4 bits, sin contar la caché KV ni activaciones.
- GPU recomendadas: A100 de 40 o 80 GB, H100 o L40S para inferencia en bf16 con lotes grandes y ventanas de contexto amplias; una L4 o A10G de 24 GB basta para bf16 con lotes pequeños.
- GPU de consumo: cabe en tarjetas de 16 GB en 8 bits (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090 de 24 GB) y con holgura en 4 bits; en bf16 también cabe en una RTX 4090 si el contexto y el lote se mantienen moderados.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp y Ollama son compatibles con pesos Qwen3 en safetensors o vía conversión a GGUF, aunque el autor no los menciona.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio completo ocupa 411,1 GB por la acumulación de ramas, pero descargar solo `main` requiere aproximadamente 9 GB en bf16, más los archivos de tokenizador y configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XueqiangXu/Qwen3-4B-Instruct-2507-OPSE-OPSD-200step | 4.411.424.256 | no disponible | no disponible | Apache-2.0 | Hub, 175 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4,4 mil millones (aprox.) | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hub oficial |
| Otros ajustes OPSE sobre Qwen3-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable documentado en la información disponible es el propio modelo base Qwen3-4B-Instruct-2507, del que este ajuste deriva y respecto al cual no se han publicado métricas comparativas. Alternativas de la misma categoría (Llama-3.2-3B-Instruct, Gemma-3-4B, Phi-4-mini) no aparecen en la información recogida y por tanto se marcan como no disponibles.

## Limitaciones y advertencias

- No hay ninguna evaluación publicada: se desconoce si la destilación OPSE mejora o degrada el rendimiento frente al modelo base en tareas estándar; la carga `main` debe tratarse como experimental.
- La model card es un informe de procedimiento (semillas, pasos, similitudes coseno) sin descripción de datos, sin análisis de errores ni métricas de alucinación.
- Los campos de idiomas están vacíos en los metadatos; no se puede asumir cobertura multilingüe más allá de la del modelo base.
- La ventana de contexto no se documenta en este repositorio; cualquier uso con contexto largo requiere consultar la ficha de Qwen3-4B-Instruct-2507.
- El repositorio alcanza 411,1 GB por la acumulación de 75 ramas con pesos completos; descargar el repositorio completo es inviable en la mayoría de entornos y conviene fijar `revision` al hacer `from_pretrained`.
- Las ramas `rerun_step_*` y `step_*` no son equivalentes (similitud coseno 0,964 en el paso 50), por lo que los experimentos comparativos deben indicar explícitamente qué ejecución se usa.
- Licencia Apache-2.0: uso comercial permitido con conservación de avisos de atribución y licencia; no se declaran restricciones adicionales específicas de este ajuste.
- Riesgo habitual de alucinación del modelo base, sin mitigaciones documentadas en el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XueqiangXu/Qwen3-4B-Instruct-2507-OPSE-OPSD-200step
- Repositorio OPSE: https://github.com/GasolSun36/OPSE
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
