# rapid-mlx/Qwen4-35B-A3B-4bit-MTP

## Resumen

Qwen4-35B-A3B-4bit-MTP es una conversión a 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario rapid-mlx. No se trata de un modelo entrenado desde cero, sino de un checkpoint cuantizado que conserva la cabeza nativa de predicción multi-token (MTP) del modelo original, lo que permite al runtime Rapid-MLX aplicar decodificación especulativa sin pérdida de calidad en la salida. El objetivo es acelerar la inferencia en hardware Apple Silicon manteniendo la fidelidad del decodificado estándar.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El checkpoint cuantizado ocupa 31,8 GB en el repositorio y declara 55.518.000.128 parámetros totales en sus safetensors, un dato que no coincide con el nominal del nombre y que conviene tratar con cautela. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es doble: por un lado ofrece una vía práctica de ejecutar un MoE de gran tamaño en equipos con memoria unificada de Apple; por otro, demuestra un patrón de cuantización que preserva la cabeza MTP para decodificación especulativa, con una mejora medida de 48 a 59,8 tokens por segundo en un M3 Ultra. El repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP de una capa |
| Parametros totales | 55.518.000.128 (safetensors); nombre comercial 35B |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, grupo 64; puertas del router a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), cabeza MTP en model-mtp.safetensors (0,5 GB) |

## Arquitectura y entrenamiento

El backbone es el checkpoint mlx-community/Qwen4-35B-A3B-4bit-text (revisión a273992c), sin modificaciones. Sobre él se añade una cabeza MTP de una sola capa, tomada de mlx-community/Qwen4-35B-A3B-oQ4e-mtp (revisión 1818a053) y recuantizada al mismo esquema afín de 4 bits con grupo 64 del backbone, con las puertas del router en 8 bits y las ganancias RMSNorm almacenadas en la misma convención. Esta cabeza permite al runtime proponer tokens candidatos que luego se verifican contra el modelo completo.

No hay información sobre el entrenamiento del modelo base en la documentación proporcionada: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. La innovación destacable de este checkpoint es la preservación de la cabeza MTP para decodificación especulativa sin pérdida: cada token propuesto se verifica contra el modelo completo, de modo que la salida coincide con el decodificado ordinario con los mismos parámetros de muestreo.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Decodificación especulativa sin pérdida mediante la cabeza MTP nativa, con verificación token a token.
- Razonamiento y generación de código: capacidades heredadas del modelo base, no documentadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está relleno).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en MLX permite ejecutar un MoE de gran tamaño en equipos con memoria unificada, usando `rapid-mlx serve qwen4-35b-mtp` como punto de entrada.
- Aceleración de servidores de generación de texto: la cabeza MTP eleva el throughput de decodificado de 48 a 59,8 tok/s en un M3 Ultra, útil para reducir latencia en aplicaciones interactivas.
- Prototipado de asistentes conversacionales: el pipeline conversational y la ventana de contexto del modelo base (no confirmada) permiten construir diálogos multi-turno en local antes de escalar a infraestructura de servidor.
- Evaluación de decodificación especulativa: sirve como referencia para medir tasas de aceptación de borradores (62% en la prueba publicada) y comparar estrategias de aceleración sin pérdida.
- Generación de código en estaciones de trabajo: si el modelo base conserva sus capacidades de código, puede integrarse en editores y pipelines locales sin depender de la nube.
- Investigación sobre cuantización: el patrón de recuantización de la cabeza MTP al esquema afín del backbone es un caso de estudio reproducible para quien quiera preservar cabezas auxiliares al cuantizar.
- Despliegue de bajo coste en hardware de consumo: al ocupar 31,8 GB en disco, encaja en equipos con 64 GB o más de memoria unificada, evitando GPUs dedicadas.

## Benchmarks y rendimiento

| Métrica | Sin MTP | Con MTP (1 token borrador) |
|---|---|---|
| Decodificado (M3 Ultra, greedy, 512 tokens, una petición) | 48 tok/s | 59,8 tok/s |
| Aceptación de borradores | no aplica | 62% (506/816) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 31,8 GB; se recomienda al menos 48-64 GB de memoria unificada para dejar margen al runtime y al contexto.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra es la referencia medida); no hay datos para A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple.
- ¿Cabe en GPU de consumo? No aplica a GPUs NVIDIA/AMD por el formato MLX; en Apple, cabe en equipos con memoria unificada suficiente (M3 Ultra y configuraciones similares).
- Opciones de despliegue: Rapid-MLX (requiere una versión con soporte de MTP para Qwen4); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 59,8 tok/s en decodificado con MTP en M3 Ultra, greedy, 512 tokens y una sola petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| rapid-mlx/Qwen4-35B-A3B-4bit-MTP | 35B nominales (55,5B en safetensors), 3B activos | no disponible | MLX safetensors 4 bits | Apache-2.0 | Con cabeza MTP para decodificación especulativa |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar |
| mlx-community/Qwen4-35B-A3B-4bit-text | 35B nominales, 3B activos | no disponible | MLX safetensors 4 bits | Apache-2.0 | Backbone de este checkpoint, sin cabeza MTP |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 35B nominales, 3B activos | no disponible | MLX safetensors oQ4e | Apache-2.0 | Fuente de la cabeza MTP recuantizada |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la velocidad de decodificado indicada.

## Limitaciones y advertencias

- El dato de parámetros totales de los safetensors (55,5B) no coincide con el nominal del nombre (35B); conviene verificar la configuración antes de dimensionar hardware.
- No hay información sobre sesgos, alucinación ni calidad multilingüe del modelo base en la documentación proporcionada.
- La longitud de contexto no está documentada; no se debe asumir una ventana concreta sin consultar el modelo base.
- Requiere una versión de Rapid-MLX con soporte de MTP para Qwen4; otras herramientas (llama.cpp, vLLM, Ollama) no están soportadas según la model card.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA de forma directa.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base, que deben revisarse por separado.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación independiente.
- La tasa de aceptación de borradores (62%) se midió en una única ejecución y configuración; el rendimiento puede variar con otros prompts y parámetros de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapid-mlx/Qwen4-35B-A3B-4bit-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Backbone cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Fuente de la cabeza MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime Rapid-MLX: https://github.com/raullenchai/Rapid-MLX
