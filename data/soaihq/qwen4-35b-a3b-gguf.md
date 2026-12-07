# SoAIHQ/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). Se distribuye aquí como una cuantización GGUF producida por SoAIHQ para su uso con llama.cpp y la plataforma SoAI. El modelo combina un transformer híbrido con atención lineal y dispersa, 256 expertos enrutados más uno compartido, y una ventana de contexto nativa de 1.048.576 tokens (1024K). Admite entrada de imágenes, razonamiento configurable mediante el parámetro `reasoning_effort` y tool calling nativo compatible con la API de OpenAI.

La relevancia de esta ficha radica en que se trata de una cuantización práctica de un modelo de contexto extremadamente largo y arquitectura MoE eficiente: 35B parámetros en el modelo principal con solo 3B activos por token, lo que reduce el coste computacional de inferencia pese al tamaño total. El repositorio incluye además 20B parámetros adicionales de embeddings n-gram, lo que eleva el recuento total a 55.518.065.792 parámetros según los safetensors del modelo base.

El paquete GGUF ofrece dos niveles de cuantización (Q4_K_M y Q8_0) más un proyector multimodal BF16 para entrada de imágenes. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. No se han publicado datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y dispersa; MoE con 256 expertos enrutados y 1 compartido (8 enrutados + 1 compartido activos); 40 capas |
| Parametros totales | 55.518.065.792 (35B en el modelo principal + 20B en embeddings n-gram; el sidecar MTP de 2B para decodificación especulativa no está incluido) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens (1024K) |
| Tipos de cuantizacion | Q4_K_M (38,0 GB), Q8_0 (72,0 GB, en dos partes); proyector multimodal mmproj en BF16 (902,8 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida que combina atención lineal con atención dispersa en 40 capas, junto con una capa MoE de 256 expertos enrutados y un experto compartido. En cada token se activan 8 expertos enrutados más el compartido, lo que resulta en 3B parámetros activos sobre un total de 35B en el modelo principal. Adicionalmente, el modelo incorpora 20B parámetros de embeddings n-gram, lo que explica el recuento total de 55,5B parámetros en safetensors. Existe un sidecar MTP (multi-token prediction) de 2B parámetros para decodificación especulativa que no se incluye en esta distribución GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card menciona que el razonamiento es configurable mediante `reasoning_effort` con cuatro niveles (`xhigh`, `high`, `low`, `off`), lo que sugiere un entrenamiento orientado a modos de razonamiento adaptativos. La cuantización incluye calibración con imatrix, y SoAI reporta métricas de fidelidad de cuantización frente a BF16 sobre 336 contextos de 512 tokens de C4 English validation.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`); modo thinking activado por defecto.
- Entrada de imágenes (image-text-to-text) mediante el proyector mmproj en BF16.
- Tool calling y function calling nativos, devueltos como `tool_calls` compatibles con la API de OpenAI en llama-server.
- Soporte para agentes y razonamiento multi-paso, con preservación de `reasoning_content` y resultados de herramientas en el historial de conversación.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Sin soporte de audio según la tabla "At a glance" de la model card.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de conversaciones extensas o historiales de cliente sin truncamiento.
- Análisis de documentos extensos: con 1024K de contexto, puede procesar libros completos, expedientes legales o informes técnicos en una sola pasada, incluyendo documentos con imágenes gracias al proyector multimodal.
- Generación de código en producción: el soporte de tool calling y la API compatible con OpenAI permiten integrarlo en pipelines de CI/CD para revisión de código, generación de tests o corrección automática.
- Agentes autónomos: la capacidad de razonamiento multi-paso y el modo thinking configurable lo hacen adecuado para orquestación de tareas con múltiples herramientas y planificación.
- Asistente de investigación con visión: la entrada de imágenes permite analizar gráficos, diagramas y capturas junto con texto, útil en revisión de papers o análisis de datos visuales.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (38 GB) y Q8_0 (72 GB) permiten ejecución con llama.cpp en GPU, CPU o reparto entre ambos, facilitando entornos sin infraestructura cloud.
- Procesamiento de reasoning de alta exigencia: el nivel `xhigh` de `reasoning_effort` permite tareas complejas de matemáticas o lógica, mientras que `off` ofrece respuestas directas de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente incluye métricas de fidelidad de cuantización frente a BF16:

| Build | Mean KLD | PPL change | Same top token |
|---|---:|---:|---:|
| SoAI Q8_0 | 0,011440 | +0,07% | 95,3% |
| SoAI Q4_K_M | 0,026748 | +0,28% | 92,5% |
| Unsloth UD-Q8_K_XL | 0,012978 | +0,11% | 94,9% |
| Unsloth UD-Q4_K_XL | 0,029779 | +0,27% | 92,1% |

Medición realizada sobre 336 contextos de 512 tokens de C4 English validation con una NVIDIA RTX A4000, 24 capas en GPU, MoE en CPU, 10 hilos y sin offload de operadores.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 38 GB para los pesos más memoria adicional para el contexto (crece con la longitud configurada); Q8_0 requiere aproximadamente 72 GB más contexto. El proyector mmproj añade 902,8 MB si se usa entrada de imágenes.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para Q8_0; para Q4_K_M son viables GPU de 48 GB o configuraciones con reparto de capas entre GPU y CPU.
- En GPU de consumo: Q4_K_M no cabe íntegramente en una RTX 4090 (24 GB), pero llama.cpp permite repartir capas entre GPU y CPU; el modelo puede ejecutarse parcialmente en GPU con el resto en RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI y UI de chat integrada), SoAI. El modelo base puede desplegarse con otros runners compatibles, pero esta distribución es específicamente GGUF.
- Latencia y throughput: no disponible. La model card no proporciona cifras de rendimiento en producción.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B (este, GGUF SoAI) | 55,5B / 3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, safetensors) | 55,5B / 3B | 1.048.576 | Apache 2.0 | safetensors |
| Unsloth UD-Q4_K_XL / UD-Q8_K_XL (misma base) | 55,5B / 3B | 1.048.576 | Apache 2.0 | GGUF |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada. La comparación con las builds de Unsloth se limita a métricas de fidelidad de cuantización (ver sección de benchmarks).

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Idiomas soportados no especificados: no se puede garantizar calidad fuera de los idiomas con los que fue entrenado (no disponibles en la ficha).
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la licencia del modelo base en su repositorio original.
- El sidecar MTP de 2B para decodificación especulativa no está incluido en esta distribución GGUF, por lo que no se puede aprovechar esa optimización de latencia.
- El modelo requiere memoria proporcional a la longitud de contexto configurada; contextos de 1024K exigen recursos considerables y pueden no ser viables en hardware de consumo.
- Los parámetros de muestreo recomendados difieren entre modo thinking y no-thinking; usar los valores incorrectos puede degradar la calidad de salida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SoAIHQ/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio de SoAI: https://soai.to
