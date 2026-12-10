# Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es una versión modificada de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen. Esta variante, publicada por Tyne-kor, aplica la herramienta Heretic 2.1.0 con el modificador ARA (Arbitrary-Rank Ablation) para reducir drásticamente la tasa de rechazos del modelo original, y posteriormente empaqueta los pesos en un único fichero optimizado para el motor de inferencia Basalt, con los expertos enrutados cuantizados en NVFP4.

El modelo conserva la torre de visión y el drafter MTP del original, lo que lo mantiene como un modelo image-text-to-text con capacidades multimodales. La modificación afecta únicamente a las proyecciones de salida de atención (`self_attn.o_proj` / `linear_attn.out_proj`) y a la `down_proj` del experto compartido; los 256 expertos enrutados permanecen intactos. Según la evaluación del autor, los rechazos sobre 100 prompts dañinos de Heretic caen de 88 a 5 (aproximadamente un 94% menos), con una divergencia KL de 0,0619 sobre prompts inofensivos.

Es relevante ahora porque demuestra un flujo completo de modificación de comportamiento (abliteración) sobre un MoE multimodal de gran tamaño, con empaquetado para un motor de inferencia alternativo (Basalt) que permite ejecutar el modelo en una sola máquina de escritorio con 16 GB de VRAM y 128 GB de RAM, manteniendo un contexto declarado de 524.288 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención híbrida (atención completa y atención lineal), torre de visión y drafter MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 524.288 tokens (configurado en Basalt); soporte de prompts largos verificado con 10.544 tokens |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (redondeo de Model Optimizer); proyecciones densas en Q6_K / Q8_0; tabla n-gram en Q8_0; KV cache en int8 |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único, 45.371.279.078 bytes / 42,3 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que combina capas de atención completa con capas de atención lineal (referidas en la model card como `linear_attn`). Incluye 256 expertos enrutados más un experto compartido, una torre de visión para entrada image-text-to-text y un drafter MTP (multi-token prediction) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La modificación de este derivado se realizó con Heretic 2.1.0, modificador ARA (Arbitrary-Rank Ablation) con rango LoRA 50, 100 ensayos de Optuna (30 de arranque), semilla 20261205, sobre los pesos BF16 originales en dos máquinas NVIDIA GB10 con paralelismo de expertos. Se eligió el ensayo 78 de la frontera de Pareto (rechazos frente a divergencia KL), con `start_layer_index` 17, `end_layer_index` 40, `preserve_good_behavior_weight` 0,1930, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 0,2563 y `neighbor_count` 11. Los cambios se aplicaron a `self_attn.o_proj` / `linear_attn.out_proj` y a la `down_proj` del experto compartido en cada capa; los 256 expertos enrutados no se modificaron. El LoRA se fusionó en los pesos BF16 y después se convirtió con el conversor propio de Basalt (soporte Qwen4-35B-A3B desde el PR #1263, commit `4dbca9c`), empaquetando expertos enrutados en NVFP4 y proyecciones densas en Q6_K / Q8_0.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 524.288 tokens.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Razonamiento multi-paso y soporte de agentes; probado con el cliente de agentes Mixdog contra la API compatible con OpenAI del servidor Basalt.
- Tool calling / function calling: la model card confirma que las llamadas a herramientas devuelven el formato correcto.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del modelo.
- Decodificación especulativa mediante el drafter MTP incluido.
- Modo de razonamiento con etiquetas think (el recuento de rechazos se mide con el bloque de pensamiento cerrado).
- Comportamiento con rechazos fuertemente reducidos (aproximadamente 94% menos sobre el conjunto de evaluación de Heretic).

## Casos de uso

- Asistentes de agentes autónomos: el modelo soporta tool calling y razonamiento multi-paso, y se ha validado con el cliente Mixdog contra la API compatible con OpenAI de Basalt, por lo que encaja en pipelines de agentes que necesiten contexto largo y llamadas a funciones.
- Análisis de documentos extensos con imágenes: con 524.288 tokens de contexto y torre de visión, puede procesar informes, contratos o expedientes que combinen texto largo e imágenes en una sola pasada.
- Generación de código en producción: el soporte de tool calling y la integración con la API OpenAI permiten conectarlo a pipelines de CI/CD para revisión, generación y parcheo de código.
- Investigación sobre alineación y seguridad: al ser una versión abliterada con métricas explícitas de rechazo y divergencia KL, sirve para estudiar el efecto de la ablación de direcciones de rechazo sobre un MoE multimodal.
- Despliegue en hardware de escritorio: el empaquetado NVFP4 permite ejecutarlo en una RTX 5060 Ti de 16 GB con 128 GB de RAM, manteniendo 13,7 GB en tarjeta y 7,4 GB de expertos en RAM, adecuado para prototipos locales y entornos sin clúster.
- Atención al cliente automatizada multi-turno: la ventana de contexto larga y el soporte de inglés y coreano permiten gestionar conversaciones extensas con historial completo, aunque la cobertura lingüística fuera de esos idiomas no está garantizada.
- Procesamiento de imágenes en coreano e inglés: la combinación de visión y contexto largo permite tareas de extracción y descripción de contenido visual en ambos idiomas.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de Heretic (frases de rechazo, pensamiento cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL frente al original en 100 prompts inofensivos | 0 (por definición) | 0,0619 |

No se han publicado otros resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutaron más evaluaciones y que las pruebas se limitaron a uso real con el cliente Mixdog. En la máquina de referencia (Intel Core i9-14900K, 128 GB DDR4, RTX 5060 Ti 16 GB) una respuesta corta se generó a unos 87 tokens/s con contexto de 262.144 tokens.

## Requisitos de hardware

- VRAM estimada: 13,7 GB en tarjeta con la configuración de referencia (expertos no residentes en RAM); el fichero completo ocupa 42,3 GiB.
- RAM: 7,4 GB de expertos en RAM en la configuración probada; se recomiendan 128 GB DDR4 para el conjunto del sistema.
- GPU recomendadas: RTX 5060 Ti 16 GB (probada), arquitecturas Blackwell (el build usado compila con `-DCMAKE_CUDA_ARCHITECTURES=120`); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti de 16 GB con descarga parcial de expertos a RAM.
- Opciones de despliegue: motor Basalt 0.7.1 o superior (0.7.0 requiere `"prefill": "512"`; 0.6.2 no soporta Qwen4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 87 tokens/s en respuesta corta con contexto de 262.144 tokens en el hardware de referencia; no se aportan más medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Basalt | 35B totales / 3B activos | 524.288 tokens | Apache 2.0 | Hugging Face (formato `.basalt`) | Rechazos reducidos; requiere motor Basalt |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin modificar; rechazos 88/100 |
| Otras variantes Heretic de Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación facilitada.

## Limitaciones y advertencias

- La reducción de rechazos implica que el modelo puede generar contenido dañino, sesgado o inseguro; no es adecuado para despliegues públicos sin filtros externos.
- El recuento de rechazos se midió con la comprobación de frases de Heretic sobre prompts en inglés; no hay validación equivalente en coreano ni en otros idiomas.
- La divergencia KL de 0,0619 sobre prompts inofensivos indica un cambio de distribución respecto al original; puede haber degradación sutil en tareas benignas no evaluadas.
- Solo se declaran inglés y coreano como idiomas soportados; el rendimiento en castellano no está verificado.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), por lo que no hay evidencia de rendimiento en tareas académicas.
- El formato `.basalt` requiere un motor Basalt con soporte Qwen4; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI.
- La versión 0.7.0 de Basalt pierde el final de prompts de más de unos 2.000 tokens con este pack (basalt#1540); se recomienda 0.7.1 o superior.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El modelo se probó en una única configuración de hardware (RTX 5060 Ti 16 GB, Windows); el rendimiento en otros entornos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic: https://github.com/p-e-w/heretic
- Basalt: https://github.com/jesdga95/basalt
- PR de soporte Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/pull/1263
- Commit del build usado: https://github.com/jesdga95/basalt/commit/4dbca9c
- Issue basalt#1540: https://github.com/jesdga95/basalt/issues/1540
- Cliente de agentes Mixdog: https://github.com/tribgames/mixdog
