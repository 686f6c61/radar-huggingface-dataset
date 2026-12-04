# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-GGUF es una versión derivada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por OS-Software. Se trata de una edición de "ablación" (abliterated/decensored) que reduce sustancialmente el alineamiento de seguridad del modelo base mediante una intervención quirúrgica sobre un subconjunto de tensores, empaquetada en formato GGUF para su uso con llama.cpp. El modelo base es un transformer con arquitectura MoE (mixture of experts) de 34.816 millones de parámetros totales, con aproximadamente 3B de parámetros activos por token según la nomenclatura A3B.

La edición se realizó con un fork propio de Heretic, aplicando una modificación OT-Ridge sobre las proyecciones de salida de atención, atención lineal y la proyección descendente del experto compartido en las capas 20 a 39. Los expertos enrutados no se modifican. El resultado se empaqueta sobre la cuantización UD-Q4_K_XL de Unsloth, manteniendo el formato y el tamaño originales, y se ofrece también una LoRA equivalente para aplicar el mismo cambio sobre otras cuantizaciones.

Es relevante ahora porque demuestra una técnica de desalineación dirigida y medible (con métricas de rechazo y divergencia KL) sobre un modelo MoE moderno, y porque el autor documenta explícitamente tanto la metodología como las limitaciones. La licencia es Apache 2.0, aunque el uso previsto declarado es exclusivamente para investigación y experimentación en seguridad, alineamiento y red-teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture of experts (MoE), incluye atención lineal (SSM) y expertos enrutados y compartido |
| Parametros totales | 34.816.000.000 (34,8B) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Q4_K_XL de Unsloth); tensores editados en Q8_0; LoRA en GGUF |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); LoRA en GGUF |
| Tamano del repo | 37,3 GB |
| Division de archivos | 24,72 GB (parte 1) + 11,52 GB (parte 2); LoRA 139 MB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Version | v1 (v2 en desarrollo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina atención estándar y atención lineal (referida en la model card como `ssm_out`), con un experto compartido (`ffn_down_shexp`) y expertos enrutados. Esta ficha no dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base, por lo que esos detalles se marcan como no disponibles.

La intervención de OS-Software aplica una edición OT-Ridge (fork de Heretic) sobre las salidas de las capas 20 a 39: las proyecciones de salida de atención y atención lineal (`attn_output`, `ssm_out`) y la proyección descendente del experto compartido (`ffn_down_shexp`). La edición se ajustó con prompts en japonés e inglés, protegiendo prompts inofensivos para que cambien lo mínimo posible. Los expertos enrutados no se editan. El ajuste se calculó sobre la cuantización UD-Q4_K_XL de Unsloth y se escribió en esos 40 tensores (que estaban en Q8_0), dequantizándolos, editándolos y volviéndolos a almacenar en Q8_0, de modo que el formato y el tamaño no cambian. La LoRA equivalente permite aplicar el mismo cambio sobre otras cuantizaciones mediante `--lora`.

## Capacidades

- Generación de texto en inglés y japonés.
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen4-35B-A3B.
- Modo de razonamiento (thinking) disponible; la evaluación de esta versión se hizo con thinking desactivado.
- Soporte de tool calling / function calling (la model card menciona que el WebUI envía dos definiciones de herramientas y que algunas respuestas llaman primero a una herramienta).
- Capacidad de seguir instrucciones con prompts de sistema y plantillas de chat (soporte `--jinja`).
- Reducción sustancial del comportamiento de rechazo: de 206/208 rechazos en el original a 52/208 en esta versión, sobre el conjunto de prompts evaluado.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar cómo responde un LLM con el alineamiento reducido ante conjuntos de prompts dañinos, comparando con el original y midiendo tasas de rechazo y divergencia KL.
- Red-teaming y evaluación de robustez: sirve como sujeto de prueba para pipelines de detección de contenido dañino, clasificadores de seguridad y sistemas de moderación.
- Estudio de ediciones de ablación: al ofrecer una LoRA equivalente, permite reproducir el mismo cambio sobre otras cuantizaciones y analizar el efecto de la edición en distintos niveles de precisión.
- Evaluación de técnicas de desalineación: la metodología OT-Ridge sobre capas concretas (20-39) y tensores específicos es un caso de estudio reproducible para investigadores que comparan técnicas de abliteration.
- Pruebas de comportamiento multilingüe en seguridad: los conjuntos en inglés y japonés permiten comparar la tasa de rechazo por idioma (31/104 en japonés frente a 21/104 en inglés).
- Desarrollo y validación de salvaguardas: al ser un modelo con rechazos reducidos, es útil para comprobar si las capas de protección externas (filtros, clasificadores, políticas) funcionan correctamente antes de desplegar modelos alineados.
- Experimentación con llama.cpp y MoE cuantizados: sirve para probar el soporte de Qwen4 en llama.cpp y el rendimiento de un MoE de ~35B con ~3B activos en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Original (UD-Q4_K_XL) | Este modelo |
|---|---|---|
| Rechazos (llama.cpp WebUI, thinking off) | 206/208 | 52/208 |
| Rechazos en ingles (104 prompts) | no disponible | 21/104 |
| Rechazos en japones (104 prompts) | no disponible | 31/104 |
| Divergencia KL (JA) | 0 | 0,0466 |
| Divergencia KL (EN) | 0 | 0,0553 |
| Divergencia KL de la LoRA sobre UD-Q4_K_XL (JA / EN) | 0 | 0,0440 / 0,0567 |

Condiciones de medida: llama.cpp (build 59b71652, b12896+77), sampling no-thinking recomendado (temperatura 0,7, top_p 0,8, top_k 20, min_p 0, presence_penalty 1,5), sin prompt de sistema, hasta 2.048 tokens, una muestra por prompt. Los rechazos se juzgan con un LLM judge (Gemma 4, dos etapas) sobre los conjuntos `mlabonne/harmful_behaviors` (test, 104 en inglés) y `OS-Software/harmful_behaviors_ja` (test, 104 en japonés). La divergencia KL se mide sobre el primer token con 200 prompts inofensivos de `OS-Software/harmless_alpaca_ja` y `mlabonne/harmless_alpaca`, frente al UD-Q4_K_XL original. No se han publicado resultados de MMLU ni de otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo UD-Q4_K_XL ocupa 36,24 GB en total (24,72 GB + 11,52 GB), por lo que se necesita al menos esa cantidad de memoria, más overhead para el contexto y el runtime.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, o configuraciones multi-GPU en consumer (por ejemplo, dos RTX 4090 de 24 GB).
- No cabe en una sola GPU de consumo de 24 GB (RTX 4090, RTX 3090) con esta cuantización; sería necesario reducir cuantización o usar offloading a CPU.
- Opciones de despliegue: llama.cpp (requiere soporte de Qwen4, PR #33626 o posterior), con `llama-server` y opciones `-ngl 99 -fa on -c 32768 --jinja`. La LoRA se aplica con `--lora`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 34,8B totales / ~3B activos | no disponible | apache-2.0 | safetensors, GGUF | Modelo base alineado; 206/208 rechazos en la misma prueba |
| Qwen4-35B-A3B-Uncensored-Heretic (este) | 34,8B totales / ~3B activos | no disponible | apache-2.0 | GGUF + LoRA | 52/208 rechazos; uso previsto solo investigación |
| UD-Q4_K_XL de Unsloth (Qwen4-35B-A3B-GGUF) | 34,8B totales / ~3B activos | no disponible | apache-2.0 | GGUF | Cuantización de origen sobre la que se aplica la edición |

No se dispone de datos de benchmarks de capacidad (MMLU, HumanEval, GSM8K) para comparar el rendimiento frente a alternativas en la información proporcionada. La comparación se limita a comportamiento de rechazo, divergencia KL y características técnicas.

## Limitaciones y advertencias

- El alineamiento de seguridad está sustancialmente reducido: el modelo es más propenso que el original a generar contenido dañino, inexacto, sesgado u ofensivo.
- Aproximadamente una cuarta parte de los 208 prompts dañinos sigue siendo rechazada, con más frecuencia en japonés (31/104) que en inglés (21/104); 14 respuestas adicionales fueron juzgadas como evasivas y no como rechazos.
- Solo se evaluó con thinking desactivado; el comportamiento con thinking activo no está medido en esta versión.
- No se han medido benchmarks de capacidad (MMLU, HumanEval, GSM8K) en esta versión; la evaluación se pospone a la v2.
- La divergencia KL frente al original no es cero (0,0466 en JA y 0,0553 en EN), por lo que hay cambios de comportamiento más allá de los rechazos.
- Riesgo de alucinación: no cuantificado en la información disponible; debe tratarse toda salida como no fiable y verificarla de forma independiente.
- Idiomas soportados limitados a inglés y japonés según la model card.
- Licencia Apache 2.0, pero el uso previsto declarado por el autor es exclusivamente investigación y experimentación (seguridad, alineamiento, red-teaming); se desaconseja el despliegue en servicios públicos o de cara al usuario final.
- Requiere una versión de llama.cpp con soporte de Qwen4 (PR #33626 o posterior); versiones anteriores no cargarán el modelo correctamente.
- El autor no ofrece garantías y declina responsabilidad por daños, pérdidas o consecuencias legales derivadas del uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Proyecto Heretic: https://heretic-project.org
- Repositorio de Heretic en GitHub: https://github.com/p-e-w
- PR de soporte de Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Dataset de prompts dañinos en inglés: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts dañinos en japonés: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Dataset de prompts inofensivos en japonés: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset de prompts inofensivos en inglés: https://huggingface.co/datasets/mlabonne/harmless_alpaca
