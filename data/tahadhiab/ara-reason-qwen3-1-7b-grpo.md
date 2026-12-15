# tahadhiab/ara-reason-qwen3-1.7b-grpo

## Resumen

`ara-reason-qwen3-1.7b-grpo` es un ajuste fino del modelo base `unsloth/Qwen3-1.7B` orientado al razonamiento matemático en árabe. Lo desarrolla el usuario tahadhiab y se distribuye como adaptador LoRA (librería `peft`) junto con pesos fusionados y cuantizaciones GGUF. El entrenamiento emplea Group Relative Policy Optimization (GRPO) sobre el conjunto `IFM/Arabic-gsm8k_verified`, con 7.473 ejemplos de entrenamiento y 1.306 de test, y el autor declara una verificación de ausencia de fuga train/test mediante SHA-256.

El modelo aborda un problema concreto: los modelos pequeños multilingües rinden de forma pobre en problemas aritméticos de varios pasos planteados en árabe y, además, no respetan un formato de salida estructurado. Según los datos declarados por el autor, el ajuste con GRPO eleva la precisión en el test de GSM8K árabe del 37,83 % al 53,06 % (+15,24 puntos porcentuales) y la conformidad de formato del 19,91 % al 70,29 %. Es relevante ahora porque demuestra que el RL con recompensas verificables aplicado a un modelo de 1,7 B parámetros puede mejorar de forma medible el razonamiento en un idioma de recursos medios sin aumentar el tamaño del modelo.

El contexto, la arquitectura interna y el número exacto de parámetros activos no están documentados en la información disponible; el modelo hereda la arquitectura de Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3-1.7B (detalle interno no disponible) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~1,0 GB) y Q8_0; pesos LoRA y fusionados en safetensors |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT y pesos fusionados), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3-1.7B` y se ajusta mediante Group Relative Policy Optimization (GRPO), un método de aprendizaje por refuerzo que estima la ventaja relativa de cada respuesta dentro de un grupo de muestras generadas para la misma pregunta, sin necesidad de un modelo crítico separado. El conjunto de entrenamiento es `IFM/Arabic-gsm8k_verified`, con 7.473 ejemplos de train y 1.306 de test; el autor indica que la ausencia de solapamiento entre particiones se verificó con hashes SHA-256.

La recompensa implícita en el entrenamiento combina la corrección de la respuesta numérica final con el cumplimiento de un formato estructurado que separa el razonamiento (etiquetas think) de la respuesta final (etiquetas answer). Los artefactos publicados incluyen el adaptador LoRA, los pesos fusionados, dos cuantizaciones GGUF y los ficheros de procedencia de la evaluación (`eval_results/eval_baseline.jsonl`, `eval_results/eval_grpo.jsonl`, `docs/eval_manifest.json`). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá del GSM8K árabe ni si hubo fases previas de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos en árabe, con descomposición explícita del problema antes de dar la respuesta.
- Salida estructurada con etiquetas think para el razonamiento y etiquetas answer para el resultado numérico final, lo que facilita el parseo automático.
- Resolución de problemas aritméticos de tipo GSM8K (porcentajes, proporciones, operaciones encadenadas, problemas verbales).
- Capacidad multilingüe limitada: el modelo está entrenado y etiquetado para árabe; el autor reporta una tasa de fuga de inglés del 100 % en la evaluación, es decir, el razonamiento intermedio aparece en inglés en la práctica totalidad de los casos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento configurable más allá del formato de etiquetas think.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags) y con el pipeline conversacional.

## Casos de uso

- Tutoría matemática en árabe: el modelo genera una cadena de razonamiento paso a paso antes de la respuesta final, lo que permite mostrar al estudiante el desarrollo del problema y no solo el resultado. Es adecuado porque el ajuste con GRPO premia explícitamente el formato de razonamiento separado de la respuesta.
- Evaluación automática de ejercicios escolares: al emitir la respuesta numérica dentro de etiquetas answer, un pipeline puede extraer el valor con una expresión regular y compararlo con la solución de referencia sin necesidad de un juez LLM.
- Despliegue en dispositivos con recursos limitados: la cuantización Q4_K_M ocupa aproximadamente 1,0 GB, lo que permite ejecutar el modelo en CPU o en GPU de gama de entrada mediante llama.cpp u Ollama, algo relevante para aplicaciones educativas offline en regiones con conectividad limitada.
- Generación de datasets sintéticos de problemas matemáticos en árabe: el modelo puede producir soluciones razonadas que sirvan como datos de entrenamiento o de aumento para otros modelos, siempre que se filtre por corrección.
- Integración en asistentes conversacionales en árabe para consultas cuantitativas sencillas (cálculo de descuentos, repartos, porcentajes) dentro de un flujo con formato de salida controlado.
- Investigación en RL con recompensas verificables: el repositorio publica curvas de recompensa, manifiesto de evaluación y predicciones por instancia, lo que lo convierte en un caso reproducible para estudiar el efecto de GRPO en modelos pequeños y en idiomas de recursos medios.
- Base para ajustes posteriores en dominios matemáticos específicos en árabe, aprovechando que el adaptador LoRA es ligero y la licencia MIT permite reutilización.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo sobre `IFM/Arabic-gsm8k_verified` (split `main_test`, N = 1.306). La métrica principal está marcada como no verificada en el model-index.

| Metrica | Baseline (Qwen3-1.7B) | GRPO (step 1000) | Delta |
|---|---|---|---|
| Accuracy (IC bootstrap 95 %) | 37,83 % [35,07 %, 40,51 %] | 53,06 % [50,54 %, 55,59 %] | +15,24 pp |
| Conformidad de formato (etiquetas think y answer) | 19,91 % | 70,29 % | +50,38 pp |
| Puntuación media de consistencia en árabe | 0,0007 | 0,0037 | +0,0030 |
| Tasa de fuga de inglés (`[A-Za-z]{3,}`) | 100,00 % | 100,00 % | +0,00 pp |
| Tasa de fuga de CJK | 0,23 % | 0,08 % | -0,15 pp |
| Longitud media del bloque think (caracteres) | 231,5 | 637,0 | +405,5 |

No se han publicado resultados de benchmarks en la información disponible para otras tareas (MMLU, HumanEval, GSM8K en inglés u otros idiomas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño de las cuantizaciones publicadas, la variante Q4_K_M ocupa aproximadamente 1,0 GB en disco y la Q8_0 es de mayor tamaño; los pesos fusionados en safetensors requieren más memoria que las versiones GGUF.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño de las cuantizaciones, el modelo es ejecutable en GPU de consumo, aunque no hay datos oficiales de latencia ni throughput.
- Cabe en GPU de consumo: sí, en principio, en cualquier GPU con al menos unos pocos GB de VRAM libre usando la cuantización Q4_K_M; no se dispone de mediciones oficiales.
- Opciones de despliegue: llama.cpp (`llama-cli -hf tahadhiab/ara-reason-qwen3-1.7b-grpo:Q4_K_M`), Ollama, y Transformers con PEFT para cargar el adaptador LoRA sobre el modelo base. El tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural, el propio autor reporta el rendimiento del modelo base `Qwen3-1.7B` sin ajustar (37,83 % de accuracy y 19,91 % de conformidad de formato en el mismo test), frente al 53,06 % y 70,29 % del modelo ajustado.

| Modelo | Parametros | Contexto | Accuracy Arabic GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ara-reason-qwen3-1.7b-grpo | No disponible (base Qwen3-1.7B) | No disponible | 53,06 % (declarado por el autor) | MIT | Hugging Face (adaptador PEFT, safetensors, GGUF) |
| Qwen3-1.7B (base) | No disponible en la información | No disponible | 37,83 % (declarado por el autor) | No disponible en la información | Hugging Face vía `unsloth/Qwen3-1.7B` |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La métrica principal de accuracy está marcada como `verified: false` en el model-index: los resultados son declarados por el autor y no han sido reproducidos de forma independiente.
- La evaluación se limita a un único conjunto (GSM8K árabe verificado); no hay evidencia de generalización a otros dominios matemáticos, a matemáticas de mayor dificultad ni a otros idiomas.
- El razonamiento intermedio se genera en inglés en el 100 % de los casos según la métrica de fuga de inglés del autor, pese a que el modelo está etiquetado solo para árabe. Esto puede ser problemático si se espera una cadena de razonamiento íntegramente en árabe.
- La puntuación media de consistencia en árabe es muy baja (0,0037 tras el ajuste), lo que sugiere que la calidad lingüística del texto generado en árabe no está garantizada.
- El modelo está orientado a problemas aritméticos de tipo GSM8K; no hay información sobre su comportamiento en código, tool calling, agentes o tareas de conocimiento general.
- Riesgo de alucinación en problemas verbales complejos: el autor documenta casos de fallo cualitativos (2 failure cases) además de las 8 mejoras mostradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 6,4 GB; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia MIT permite uso comercial, pero el modelo base `unsloth/Qwen3-1.7B` tiene su propia licencia que debe verificarse antes de un despliegue comercial.
- La longitud de contexto no está documentada, por lo que no se recomienda asumir ventanas largas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Dataset de entrenamiento y evaluación: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
- Curvas de recompensa de entrenamiento (referenciadas en la model card): `docs/assets/reward_curves.png`
- Comparativa baseline vs GRPO (referenciada en la model card): `docs/assets/baseline_vs_grpo.png`
- Procedencia de la evaluación: `eval_results/eval_baseline.jsonl`, `eval_results/eval_grpo.jsonl`, `docs/eval_manifest.json`
