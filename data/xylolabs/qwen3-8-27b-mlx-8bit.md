# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen
Xylolabs/Qwen3.8-27B-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs el 26 de noviembre de 2026. Se distribuye exclusivamente con pesos MLX y safetensors para su uso con `mlx-lm` (versión 0.32.2 o superior) y `oMLX`, e incluye un drafter MTP en 8 bits separado (`model-mtp.safetensors`, 500 MB) para decodificación especulativa.

El repositorio ocupa 29,080 GB, lo que lo convierte en la variante de mayor precisión de la familia MLX publicada por el autor (frente a 6-bit, 4-bit y 3-bit). La model card reporta una divergencia KL de 0,000384 sobre WikiText-2 y una coincidencia top-1 del 99,186 % frente a los pesos BF16 de referencia, lo que sitúa esta cuantización muy cerca del modelo original en calidad.

Es relevante para desarrolladores que ejecutan modelos en Apple Silicon con `mlx-lm` u `oMLX` y necesitan preservar al máximo la fidelidad del modelo base sin recurrir a BF16 completo. La ficha se limita a los datos publicados por el autor; la arquitectura, el contexto y los idiomas del modelo base no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es Qwen/Qwen3.8-27B; la model card no especifica arquitectura) |
| Parametros totales | No disponible (la model card indica que el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (pesos MLX); incluye drafter MTP en 8 bits de 500 MB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`model.safetensors`, `model-mtp.safetensors`) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura del modelo base Qwen/Qwen3.8-27B ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo que sí documenta el autor es el proceso de conversión: los pesos originales de `Qwen/Qwen3.8-27B` se convirtieron a MLX y se cuantizaron a 8 bits, con un `NOTICE` que detalla la transformación y la licencia Apache 2.0 aplicada.

La model card menciona el uso de decodificación especulativa mediante un drafter MTP (multi-token prediction) en 8 bits, distribuido como archivo independiente `model-mtp.safetensors` con 29 tensores `language_model.mtp.*` añadidos el 20 de diciembre de 2026. Esta capacidad solo está activada en `oMLX >= 0.8.6rc1` mediante `mtp_enabled = true`; en `mlx-lm` estándar no aplica. El modelo "piensa" por defecto (etiquetas think), comportamiento que puede desactivarse con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`.

## Capacidades
- Generación de texto conversacional y de propósito general mediante `mlx-lm` y `oMLX`.
- Modo de razonamiento activado por defecto (etiquetas think), desactivable a través de la configuración de la plantilla de chat.
- Decodificación especulativa con drafter MTP en 8 bits (solo en `oMLX >= 0.8.6rc1`).
- Integración con flujos de agentes: la model card propone un prompt listo para pegar en un agente de programación que ejecute el quickstart.
- Cuantización de 8 bits con alta fidelidad frente a BF16 (99,294 % de coincidencia top-1 en chat, 99,078 % en held-out).
- Capacidades adicionales (tool calling, visión, audio, multilingüismo específico): no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en Apple Silicon con máxima fidelidad: desarrolladores que necesitan la distribución de referencia del modelo Qwen3.8-27B en 8 bits para tareas sensibles a la precisión (análisis, generación técnica), usando `mlx_lm.generate` o `mlx_lm.chat`.
- Servidor local con `oMLX`: despliegue mediante `omlx serve --model-dir ./models` para experimentar con decodificación especulativa MTP y reducir la latencia percibida en `oMLX >= 0.8.6rc1`.
- Asistentes conversacionales con razonamiento explícito: el modo think por defecto permite obtener cadenas de razonamiento antes de la respuesta, útil en tareas de análisis y depuración, con opción de desactivarlo para consultas directas.
- Evaluación comparativa de cuantizaciones: el autor publica tablas de KL y top-1 frente a BF16 (WikiText-2, chat, held-out) que facilitan la selección de la variante (8-bit, 6-bit, 4-bit, 3-bit o GGUF Q4_K_M) según el presupuesto de memoria.
- Integración en pipelines de agentes de código: el prompt de quickstart de la model card permite que un agente de programación instale `mlx-lm==0.32.2` y ejecute el modelo sin intervención manual, útil para entornos de desarrollo automatizados en macOS.
- Prototipado de investigación sobre cuantización: el repositorio incluye `BENCHMARKS.md` y gráficas de KL y top-1, lo que lo convierte en una referencia práctica para estudiar el impacto de la cuantización 8-bit frente a BF16.
- Ejecución de modelos de 27B en estaciones de trabajo con memoria unificada, evitando la descarga y ejecución de pesos BF16 completos (mayor tamaño) a costa de una pérdida mínima de calidad.

## Benchmarks y rendimiento
La model card reporta métricas de fidelidad respecto a los pesos BF16 del modelo base, promediando WikiText-2, chat y held-out:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Xylolabs MLX 8-bit** | 29.080 GB | 0.000384 | 99.186 % | 0.001776 | 99.294 % | 0.000244 | 99.078 % |
| Xylolabs MLX 6-bit | 22.356806 GB | 0.001938 | 97.304 % | 0.005256 | 97.806 % | 0.003460 | 97.755 % |
| Xylolabs Q4_K_M (GGUF ref) | 16.564259 GB | 0.007451 | 96.123 % | 0.011824 | 97.096 % | 0.018714 | 95.804 % |
| Xylolabs MLX 4-bit | 15.633467 GB | 0.024419 | 92.245 % | 0.033833 | 93.768 % | 0.044713 | 92.137 % |
| Xylolabs MLX 3-bit | 13.901351 GB | 0.071032 | 88.755 % | 0.134871 | 88.892 % | 0.124342 | 88.147 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 29,080 GB; en Apple Silicon la memoria unificada debe alojar los pesos más la caché KV, por lo que se recomienda al menos ~32 GB de memoria unificada para esta variante.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente (la model card indica MLX, orientado a Apple Silicon; no se especifican modelos concretos). No es compatible con GPU CUDA en el formato MLX.
- ¿Cabe en consumer GPU?: no en GPU de consumidor con CUDA; en Apple Silicon de gama alta (32 GB o superiores) sí cabe.
- Opciones de despliegue: `mlx-lm` (0.32.2) mediante `mlx_lm.generate` y `mlx_lm.chat`; `oMLX >= 0.8.6rc1` mediante `omlx serve` con `mtp_enabled = true` para decodificación especulativa MTP.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | Coincidencia top-1 (media) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **Xylolabs MLX 8-bit (este)** | 29.080 GB | 8-bit MLX | ~99.2 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 6-bit | 22.356806 GB | 6-bit MLX | ~97.6 % | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | 15.633467 GB | 4-bit MLX | ~92.7 % | Apache 2.0 | Hugging Face |
| Xylolabs Q4_K_M (GGUF) | 16.564259 GB | Q4_K_M | ~96.3 % | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (BF16) | No disponible | BF16 | 100 % (referencia) | Apache 2.0 | Hugging Face |

La tabla compara las variantes publicadas por el mismo autor y el modelo base de referencia; no se han identificado en la información disponible modelos comparables de otros autores. Nota: los valores de top-1 son aproximaciones de la media de las tres columnas reportadas.

## Limitaciones y advertencias
- Los parámetros totales, la arquitectura y la longitud de contexto del modelo base no están especificados; la model card advierte explícitamente que el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- El formato MLX solo es ejecutable en Apple Silicon (mlx-lm, oMLX); no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI en CUDA.
- Requiere `mlx-lm==0.32.2` o superior para el quickstart; el drafter MTP solo funciona en `oMLX >= 0.8.6rc1`.
- El modelo piensa por defecto (etiquetas think); es necesario desactivar `enable_thinking` para respuestas directas, lo que puede sorprender en integraciones existentes.
- No se especifican sesgos conocidos ni riesgos de alucinación; al ser una conversión cuantizada del modelo base, hereda los del modelo Qwen3.8-27B no documentados aquí.
- La licencia Apache 2.0 permite uso comercial; el `NOTICE` del repositorio documenta la conversión y cuantización.
- La cuantización 8-bit introduce una pequeña degradación de calidad (0,000384 de KL en WikiText-2), inferior a las variantes 6-bit, 4-bit y 3-bit, pero no idéntica a BF16.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-8bit/
- mlx-lm (GitHub): https://github.com/ml-explore/mlx-lm
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio de conversión Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
