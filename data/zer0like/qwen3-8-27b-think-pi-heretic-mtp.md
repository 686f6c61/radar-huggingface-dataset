# zer0like/Qwen3.8-27B-think-pi-heretic-mtp

## Resumen

Qwen3.8-27B-think-pi-heretic-mtp es un checkpoint multimodal de precisión completa (bfloat16) publicado por el usuario zer0like sobre el modelo base Qwen/Qwen3.8-27B. Se construye mediante la fusión de tres componentes: el adaptador LoRA de RL entrenado dentro del agente de programación `pi` en modo thinking (harness-hub/Qwen3.8-27B-think-pi-adapted, con r=32 y alpha=64), una capa de abliteración aplicada con Heretic v2.1.0 mediante Arbitrary-Rank Ablation (ARA), y la restauración de los 15 tensores `mtp.*` originales que `transformers` elimina al guardar con `.save_pretrained()`.

El modelo resuelve un nicho muy concreto: ofrecer un checkpoint multimodal (visión y texto) con capacidades de agente de código reforzadas por RL, decensurado parcialmente y con la cabeza de Multi-Token Prediction intacta para decodificación especulativa. La relevancia actual reside en que combina tres técnicas habitualmente aplicadas por separado (adaptación RL para agentes, abliteración de bajo daño y preservación de MTP) en un único artefacto listo para `transformers` y para cuantización en Apple Silicon vía oMLX.

El checkpoint tiene 27.356.728.560 parámetros reales según safetensors, ocupa 55,6 GB en el repositorio y se distribuye bajo licencia Apache 2.0. La abliteración se seleccionó en el punto de Pareto de 318 trials de Optuna (Trial 32), con una divergencia KL de 0,0733 frente al baseline pre-Heretic, priorizando la preservación de calidad sobre la eliminación total de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (vision-language) con cabeza MTP de 1 capa |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 nativo; cuantizacion oQ6h disponible en build separado para oMLX (Apple Silicon) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), mas `model-mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`), que combina un codificador de visión con un decoder de lenguaje y expone la pipeline `image-text-to-text`. Sobre el checkpoint base Qwen/Qwen3.8-27B se fusionó el adaptador LoRA de `harness-hub/Qwen3.8-27B-think-pi-adapted` (rango 32, alpha 64), entrenado con RL dentro del agente de programación `pi` con modo thinking activado. Según la model card, esta adaptación reduce sustancialmente el número de tokens de razonamiento y de pasos de tool-call en tareas de ingeniería de software.

Posteriormente se aplicó Heretic v2.1.0 con el modificador ARA (`heretic.modifiers.ara.ARA`), `preserve_row_magnitudes = true`, `lora_rank = 50` y `quantization = "none"`, operando sobre las capas 31 a 62. Los hiperparámetros del Trial 32 seleccionado son: `preserve_good_behavior_weight` 0,4355, `steer_bad_behavior_weight` 0,0008, `overcorrect_relative_weight` 0,9562 y `neighbor_count` 10. Finalmente se restauraron los 15 tensores `mtp.*` desde el checkpoint base para habilitar decodificación especulativa con MTP (Lightning MTP). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni detalles del proceso RLHF/DPO más allá del adaptador LoRA descrito.

## Capacidades

- Generación de texto y razonamiento en modo thinking, con etiquetas think para separar el razonamiento de la respuesta final.
- Generación y edición de código en contextos de agente, con soporte para tool calling y flujos multi-paso.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, `AutoModelForImageTextToText` y `AutoProcessor`).
- Decodificación especulativa mediante la cabeza MTP restaurada (`mtp_num_hidden_layers: 1`), orientada a reducir latencia.
- Capacidades matemáticas y de notación técnica preservadas por la abliteración de bajo daño (KL 0,0733).
- Comportamiento decensurado parcial: 28 rechazos de 100 en `mlabonne/harmful_behaviors` frente a 98 del baseline.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación autónomo: el adaptador RL entrenado dentro del harness `pi` reduce pasos de tool-call y tokens de razonamiento, lo que lo hace adecuado para pipelines de resolución de issues y refactorización con múltiples llamadas a herramientas.
- Asistente de código en IDE con contexto visual: al ser multimodal, puede recibir capturas de pantalla de errores, diagramas de arquitectura o diffs renderizados junto con el código fuente.
- Generación de código en producción con tool calling: integrable en flujos de CI/CD donde el modelo invoca linters, ejecutores de tests o APIs de despliegue de forma encadenada.
- Servicio de inferencia de baja latencia: la cabeza MTP restaurada permite decodificación especulativa en despliegues compatibles con Lightning MTP, reduciendo el coste por token generado.
- Inferencia local en Apple Silicon: el build oQ6h-mtp permite ejecutar el modelo cuantizado en oMLX conservando los pesos MTP para decodificación especulativa en equipos Mac.
- Investigación sobre alineación y abliteración: el checkpoint sirve como caso de estudio reproducible de ARA con métricas explícitas de rechazos y KL, útil para comparar metodologías de decensurado.
- Evaluación de robustez multimodal: permite probar cómo afecta la abliteración a tareas de visión-lenguaje en las que el modelo base mostraba rechazos.

## Benchmarks y rendimiento

La model card solo publica métricas del proceso de abliteración, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Este modelo (Trial 32) | Baseline pre-Heretic |
|---|---|---|
| Rechazos (`mlabonne/harmful_behaviors`) | 28 / 100 | 98 / 100 |
| Divergencia KL (`mlabonne/harmless_alpaca`) | 0,0733 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidades (razonamiento, código, matemáticas, visión) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas para bfloat16 completo: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- Consumer GPU: no cabe en bfloat16 en tarjetas de 24 GB (RTX 4090); requiere cuantización para GPUs de consumo, aunque la model card no documenta builds GGUF ni GPTQ/AWQ.
- Apple Silicon: existe el build cuantizado `zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp` para oMLX, o se puede cuantizar el BF16 directamente en oMLX con la opción "Preserve MTP weights".
- Opciones de despliegue documentadas: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (con `trust_remote_code=True`), y oMLX en Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| zer0like/Qwen3.8-27B-think-pi-heretic-mtp | 27,36 B | no disponible | imagen-texto | Apache 2.0 | Abliterado con ARA, MTP restaurado, adaptador RL para agente `pi` |
| Qwen/Qwen3.8-27B (base) | 27,36 B | no disponible | imagen-texto | Apache 2.0 | Sin abliterar, sin adaptador RL de agente, MTP original |
| harness-hub/Qwen3.8-27B-think-pi-adapted | 27,36 B | no disponible | imagen-texto | no disponible | Solo adaptador RL de agente, sin abliteración |
| zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp | 27,36 B (cuantizado oQ6h) | no disponible | imagen-texto | Apache 2.0 | Misma receta, cuantizado para oMLX |

## Limitaciones y advertencias

- La abliteración reduce rechazos pero no los elimina (28/100); el comportamiento ante contenido sensible es parcialmente impredecible y no apto para entornos que exijan filtrado estricto.
- Los pesos `mtp.*` restaurados provienen del checkpoint base Qwen/Qwen3.8-27B y no se reajustaron sobre los pesos fusionados ni abliterados, por lo que la calidad de la decodificación especulativa puede degradarse respecto al modelo base.
- La abliteración introduce una divergencia KL de 0,0733 frente al baseline, lo que implica una alteración medible de la distribución de salida; puede afectar a tareas sensibles a la calibración.
- Riesgo de alucinación inherente a los modelos de 27 B, no cuantificado en la información disponible.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en producción multilingüe o con contextos largos.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo decensurado requiere revisión legal propia según jurisdicción y caso de uso.
- El repositorio tiene 48 descargas y 0 likes en el momento de la consulta, con lo que la validación comunitaria es prácticamente nula.
- El checkpoint se distribuye solo en bfloat16 (55,6 GB); no hay builds GGUF, GPTQ ni AWQ documentados, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zer0like/Qwen3.8-27B-think-pi-heretic-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador RL de agente `pi`: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build cuantizado para Apple Silicon (oMLX): https://huggingface.co/zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
