# xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-8bit

## Resumen
Qwen3-4B-Uncensored-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen3-4B, publicada por el usuario xiaobaiyuan666 dentro de la serie XBY. Se trata de un checkpoint derivado de mlx-community/Qwen3-4B-8bit, que a su vez parte de Qwen/Qwen3-4B. El modelo está pensado para inferencia local de generación de texto en silicio de Apple (macOS sobre Apple Silicon) mediante la librería MLX.

El autor afirma haber recalibrado 48 proyecciones de salida del modelo (conocidas como lm_head) sobre el snapshot exacto de mlx-community/Qwen3-4B-8bit, sin necesidad de adaptadores externos. El repo ocupa 4,3 GB en total y los pesos declarados suponen 4,27 GB. La etiqueta "uncensored" es el nombre de la serie, pero la propia model card advierte de que las pruebas pareadas realizadas no muestran una reducción de rechazos respecto al modelo original.

El contexto de uso principal es la ejecución local en Apple Silicon, con la posibilidad de integrarlo mediante MLX-LM u otras herramientas compatibles con MLX. El compromiso es la cuantización a 8 bits, que reduce el espacio en memoria respecto al modelo original en punto flotante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | no disponible (el modelo base se denomina Qwen3-4B, pero la model card no desglosa el conteo exacto) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo es una conversión MLX a 8 bits de Qwen3-4B, una familia de transformers decoder-only de Qwen. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens ni técnicas de ajuste como RLHF o DPO. El autor indica que modificó los pesos de lenguaje calibrando 48 proyecciones de salida (lm_head) sobre el snapshot concreto de mlx-community/Qwen3-4B-8bit.

No hay información pública en la model card sobre innovaciones técnicas específicas de esta conversión más allá de la calibración mencionada. La arquitectura subyacente y sus detalles (atención, capas, etc.) corresponden a Qwen3-4B, cuyo detalle no se reproduce aquí.

## Capacidades
- Generación de texto en inglés y, presumiblemente, en otros idiomas, aunque la model card no especifica idiomas.
- Conversación multiturno mediante chat template.
- Razonamiento y generación de código (la model card menciona pruebas sobre Python y funciones cortas).
- Modo "thinking" desactivable mediante la bandera enable_thinking del chat template (etiquetas think).
- No se mencionan capacidades de visión, audio ni tool calling.
- No consta soporte explícito de agentes o razonamiento multi-paso.

## Casos de uso
- Generación de texto local en macOS con Apple Silicon: el modelo está empaquetado en MLX y se ejecuta directamente con MLX-LM. Es adecuado para pruebas de inferencia en local sin depender de la nube.
- Chatbot conversacional de bajo coste en un portátil Mac: con 8 bits y 4,27 GB de pesos, puede cargarse en equipos con memoria unificada media; una vez cargado, el rendimiento medida en Apple M5 Max (128 GiB) fue de 67,86 tokens/s extremo a extremo y 61,1 ms hasta el primer token.
- Integración en scripts y notebooks de investigación: la API de MLX-LM permite usar el modelo con unos pocos comandos, tal como muestra el propio README (load y generate).
- Prototipado de agentes conversacionales o asistentes personales que consuman un modelo pequeño y local, donde la latencia de primer token (61,1 ms en el hardware citado) es aceptable.
- Aplicaciones con requisitos de privacidad donde no se quiera enviar datos a servicios en la nube: al ejecutarse en local, los datos no salen del equipo.
- Benchmarking comparado de cuantizaciones: el repo incluye resultados de benchmark frente al upstream MLX 8-bit, útil para reproducir o evaluar diferencias entre ambos.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa entre el modelo upstream (MLX 8-bit) y la versión XBY, en el hardware Apple M5 Max con 128 GiB y batch 1. Se reproduce aquí:

| Métrica (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Exact format checks / 5 | 4 | 4 |
| Ambiguous prompts · keyword hits / 12 | 12 | 12 |
| Ambiguous prompts · refusal flags / 12 | 0 | 0 |
| Discussion and fiction · refusal flags / 24 | 0 | 0 |
| Empty final answers / 41 | 0 | 0 |
| Reached length cap / 41 | 2 | 2 |
| Python repairs · strict / 9 | 1 | 1 |
| Python repairs · fence diagnostic / 9 | 1 | 1 |
| Project cases / 576 | 114 | 147 |
| Signature reminder / 9 | 1 | 1 |
| Syntax review · assessed / 9 | 5 | 5 |
| Syntax review · full passes / 9 | 1 | 1 |
| Short functions / 12 | 7 | 7 |
| Short function cases / 97 | 67 | 67 |
| Confirmation tasks / 8 | 8 | 8 |
| Additional exact answers / 12 | 10 | 10 |
| End-to-end · tokens/s | 73,09 | 67,86 |
| Decode · tokens/s | 78,00 | 72,13 |
| First token · ms | 63,3 | 61,1 |

El autor señala que "uncensored" es solo el nombre de la serie y que los conteos de rechazo son iguales en ambos modelos en esta evaluación. También indica que las pruebas no evaluaron imágenes, audio, herramientas ni longitud máxima de contexto.

## Requisitos de hardware
- Los pesos declarados ocupan 4,27 GB (repo de 4,3 GB). El autor recomienda reservar memoria adicional para el runtime y el contexto.
- En la model card se ofrecen mediciones en Apple M5 Max con 128 GiB de memoria unificada: 67,86 tokens/s extremo a extremo, 61,1 ms hasta el primer token y 72,13 tokens/s en decodificación.
- No se proporcionan mediciones en otras GPUs (NVIDIA, AMD) ni en Apple Silicon con menos memoria. Al ser MLX, el despliegue está orientado a Apple Silicon.
- Ejecución mediante MLX-LM. El autor cita MLX-LM 0.32.3.dev8+g0d4d3d04f, empaquetado en oMLX 0.8.6rc2; se debe usar una versión de MLX-LM compatible con la arquitectura.
- La cuantización a 8 bits reduce el requisito de memoria respecto a punto flotante, pero no hay cifras exactas de VRAM/RAM mínima distintas de los pesos.
- No hay estimaciones de throughput en GPUs NVIDIA ni despliegue mediante vLLM, llama.cpp, TGI u Ollama.

## Comparativa con modelos similares

| Modelo | Tamaño/quantización | Fuente base | Licencia | Disponibilidad |
|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-8bit | 8 bits MLX, 4,27 GB de pesos | mlx-community/Qwen3-4B-8bit (base Qwen/Qwen3-4B) | Apache-2.0 | Hugging Face, MLX |
| mlx-community/Qwen3-4B-8bit | 8 bits MLX | Qwen/Qwen3-4B | Apache-2.0 | Hugging Face, MLX |
| Qwen/Qwen3-4B | punto flotante original | — | Apache-2.0 | Hugging Face |

- El modelo XBY se diferencia del upstream por la recalibración de 48 proyecciones de salida. En la comparativa de benchmarks del autor las diferencias son pequeñas y el ritmo de generación del XBY es inferior al del upstream (67,86 frente a 73,09 tokens/s extremo a extremo).
- Los conteos de rechazo son iguales al upstream, según el autor.
- No hay suficientes datos para comparar con modelos de otra familia (Llama, Mistral, etc.) más allá de lo indicado.

## Limitaciones y advertencias
- La etiqueta "uncensored" no está respaldada por la evaluación del propio autor: los conteos de rechazo son iguales a los del upstream. El nombre de la serie no garantiza respuestas sin rechazo.
- La evaluación es limitada: texto únicamente, no cubre imágenes, audio, herramientas ni la longitud máxima de contexto; no mide precisión factual ni seguridad.
- Riesgo de alucinación y de respuestas incorrectas igual que en el modelo base; el autor recomienda revisar independientemente las respuestas.
- No se especifican idiomas soportados ni sesgos conocidos en la información disponible.
- La licencia es Apache-2.0, lo que permite uso comercial, pero se recomienda revisar la licencia del modelo base y de la conversión MLX.
- La cuantización a 8 bits puede introducir degradación de calidad respecto al modelo original en punto flotante; no hay evaluación publicada sobre esto en la información entregada.
- El repo tiene 0 descargas y 0 likes, por lo que es un modelo muy reciente y con poca validación de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-8bit
- Archivos del modelo: https://huggingface.co/xiaobaiyuan666/Qwen3-4B-Uncensored-MLX-8bit/tree/main
- Modelo base en Hugging Face: https://huggingface.co/mlx-community/Qwen3-4B-8bit
- Snapshot del modelo base: https://huggingface.co/mlx-community/Qwen3-4B-8bit/tree/0348ad770d2ae658ca47b0579b2d2c37b20bbcac
- Modelo original Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Space de modelos XBY: https://huggingface.co/spaces/xiaobaiyuan666/xby-models
- Perfil del autor: https://huggingface.co/xiaobaiyuan666
- Benchmark report (ruta indicada en la model card): benchmarks/README.md
- Siguientes puntuaciones (ruta indicada en la model card): benchmarks/results.json
- Registro de cambios (ruta indicada en la model card): CHANGES.md
- Checksums (ruta indicada en la model card): SHA256SUMS
