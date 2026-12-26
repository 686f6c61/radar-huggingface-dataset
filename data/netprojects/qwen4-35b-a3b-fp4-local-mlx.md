# netprojects/Qwen4-35B-A3B-FP4-Local-MLX

## Resumen

Qwen4-35B-A3B-FP4-Local-MLX es una conversión a formato MLX del checkpoint cuantizado FP4-Local de Qwen4-35B-A3B que publica el usuario netprojects, pensada para ejecutar en Macs con Apple Silicon. El modelo original es un mixture-of-experts de Qwen (equipo Qwen, Alibaba) para texto e imagen con 35.000 millones de parámetros totales y 3.000 millones activos por token, una tabla de embeddings de n-gramas, una cabeza de predicción multi-token (MTP) y una ventana de contexto de hasta 1.048.576 tokens. NVIDIA produjo la versión FP4-Local mediante destilación con conciencia de cuantización para sus GPU Blackwell, y esta build la adapta a MLX.

El interés práctico está en que mantiene bit a bit los pesos de lenguaje de NVIDIA en 4 bits (NVFP4) y 8 bits (MXFP8), reordenándolos al layout de MLX en lugar de recuantizar, con la torre de visión en BF16. El resultado es un paquete de 34,9 GB con soporte de texto, imagen, tool calling y la cabeza MTP, que permite inferencia multimodal con decodificación especulativa integrada en equipos con memoria unificada de gama alta.

Relevancia actual: ofrece a desarrolladores en Apple Silicon un modelo MoE multimodal de contexto extremo (~1M tokens) con pesos de precisión mixta, licencia Apache-2.0 y un servidor compatible con OpenAI incluido en `mlx-vlm`, sin depender de GPU CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts transformer multimodal (texto e imagen), con tabla de embeddings de n-gramas y cabeza de predicción multi-token (MTP) |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados y tabla de n-gramas; MXFP8 (8 bits) en atención, expertos compartidos y cabeza de salida; torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en layout MLX (tamaño de repo 34,9 GB) |

## Arquitectura y entrenamiento

Es un MoE multimodal: cada token activa 3.000 millones de parámetros de un total de 35.000 millones. Incorpora una tabla de embeddings de n-gramas de gran tamaño y una cabeza MTP que permite decodificación especulativa usando el propio modelo como draft. La parte de lenguaje procede de `Qwen/Qwen4-35B-A3B` (revisión `849378c8`), de la que NVIDIA derivó el checkpoint `nvidia/Qwen4-35B-A3B-FP4-Local` (revisión `fffdb878884da620f04712f9f7c787ef8c5cd546`).

NVIDIA entrenó ese checkpoint con destilación con conciencia de cuantización para igualar al modelo original en 4 bits. La build MLX no recuantiza: reorganiza los tensores de NVIDIA para el layout que lee MLX y conserva los tensores empaquetados de 4 y 8 bits byte a byte (verificado). El único cambio numérico es que la escala única de la tabla de n-gramas se multiplica en las dos matrices BF16 que leen esa tabla. La torre de visión se almacena en BF16, desempaquetada desde los pesos de NVIDIA. No se dispone de datos sobre volúmenes de tokens de entrenamiento ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento activado por defecto (se puede desactivar con `--no-enable-thinking`).
- Comprensión de imagen (pipeline `image-text-to-text`), con soporte de preguntas sobre imágenes.
- Tool calling / function calling funcional (verificado en las comprobaciones del autor).
- Decodificación especulativa mediante la cabeza MTP integrada, usando el mismo repositorio como modelo draft.
- Contexto muy largo de hasta 1.048.576 tokens, múltiplo de GQA y apto para tareas de lectura extensa y agentes.
- Capacidad matemática básica verificada: 49 de 50 problemas GSM8K con el pensamiento desactivado.
- Servidor compatible con OpenAI a través de `mlx-vlm.server`.
- Multilingüismo: no disponible (los idiomas no están listados en la información).

## Casos de uso

- Atención al cliente automatizada en local: con hasta 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial de tickets o documentación extensa cargada como contexto sin necesidad de recorte.
- Análisis de documentos con imágenes: recibir capturas, facturas o diagramas y responder preguntas sobre ellos mediante el pipeline image-text-to-text en un flujo de escritorio en Apple Silicon.
- Generación de código en producción: soporta tool calling y puede integrarse en agentes o pipelines de edición de código; la cabeza MTP reduce la latencia en generación larga (82 tok/s escribiendo código frente a 62 sin MTP en el equipo de prueba).
- Agentes multi-paso con herramientas: la combinación de contexto de 1M tokens y function calling permite mantener estado de tareas largas (búsquedas, ediciones, lectura de ficheros) dentro de una misma sesión.
- Razonamiento con modo de pensamiento para problemas de matemáticas y lógica: útil cuando se necesita una cadena de razonamiento explícita antes de la respuesta final, desactivable para respuestas directas.
- Prototipado de servidores compatibles con OpenAI en local: el comando `mlx_vlm.server` expone una API OpenAI-like en el puerto indicado, útil para sustituir endpoints de API durante desarrollo o para pruebas offline.
- Investigación académica con modelos de precisión mixta: los pesos NVFP4/MXFP8 permiten estudiar el impacto de la cuantización format-aware sobre tareas de razonamiento y visión frente al checkpoint BF16 original.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el checkpoint base; la build MLX no los ha reejecutado. Se presentan como referencia del modelo de origen.

| Pesos | GPQA Diamond | IFBench | MMMU-Pro | SciCode | AA-LCR | Terminal-Bench 2.1 |
|---|---|---|---|---|---|---|
| Original (BF16) | 86,53 | 51,90 | 73,66 | 45,58 | 82,41 | 83,71 |
| NVIDIA FP4-Local | 85,77 | 53,21 | 72,68 | 45,97 | 82,81 | 84,27 |

Rendimiento de la build MLX medido por el autor el 23 de diciembre de 2026 en un MacBook Pro M5 Max con mlx-vlm 0.8.6:

| Tokens por segundo | Sin MTP | Con MTP |
|---|---|---|
| Escritura de código | 62 | 82 |
| Escritura de prosa | 61 | 72 |

Prefill: un prompt de 7.634 tokens se lee a 1.930 tokens por segundo. Memoria pico reportada: 37 GB. Comprobación adicional: 49/50 en GSM8K con el pensamiento desactivado.

## Requisitos de hardware

- Memoria unificada recomendada: al menos 48 GB para cargar 34,9 GB de pesos más el margen de KV cache y activaciones; el autor reporta 37 GB de pico en pruebas de inferencia.
- GPU/plataforma: Apple Silicon (M-series). Las pruebas de rendimiento se hicieron en un MacBook Pro con chip M5 Max.
- En GPU NVIDIA: no aplica a esta build MLX; NVIDIA publica su propio checkpoint `nvidia/Qwen4-35B-A3B-FP4-Local` para Blackwell, y el autor enumera `netprojects/Qwen4-35B-A3B-FP4-Local-GGUF` (en preparación/enlazado) para llama.cpp.
- Cabe en GPU de consumo: no aplica; esta build está orientada a Apple Silicon con memoria unificada, no a tarjetas gráficas consumer como RTX 4090.
- Despliegue: `mlx-vlm` (CLI `python -m mlx_vlm.generate`, con `--image` y `--draft-model`), y servidor compatible con OpenAI `python -m mlx_vlm.server`.
- Latencia/throughput: 62 tok/s en código y 61 tok/s en prosa sin MTP; 82 tok/s y 72 tok/s respectivamente con MTP. Prefill de 1.930 tok/s.
- Ajustes sugeridos por NVIDIA: temperatura 1.0, top_p 0.95 y top_k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16, original) | 35B totales / 3B activos | 1.048.576 | GPQA Diamond 86,53; MMMU-Pro 73,66 | Apache-2.0 | Hugging Face en `Qwen/` |
| NVIDIA Qwen4-35B-A3B-FP4-Local | 35B / 3B | 1.048.576 | GPQA Diamond 85,77; IFBench 53,21 | Apache-2.0 | Hugging Face en `nvidia/`; orientado a GPU Blackwell |
| Esta build MLX | 35B / 3B en precisión mixta NVFP4/MXFP8 | 1.048.576 | Sin datos propios; 49/50 en GSM8K con pensamiento desactivado | Apache-2.0 | Hugging Face en `netprojects/`, formato MLX |
| Qwen4-35B-A3B-FP4-Local-GGUF | 35B / 3B | 1.048.576 | No disponible | Apache-2.0 | Enlazado desde esta model card para llama.cpp |

## Limitaciones y advertencias

- Los pesos NVFP4/MXFP8 son específicos de Apple Silicon: no son ejecutables por vLLM, TGI ni llama.cpp (para este último el autor remite a la build GGUF).
- Requiere `mlx-vlm >= 0.8.6`; versiones anteriores pueden no reconocer el layout o la cabeza MTP.
- La memoria pico reportada de 37 GB implica que en equipos de 32 GB unificados el modelo no cabrá o requerirá recortes; se recomienda 48 GB o más.
- Los benchmarks GPQA, IFBench, MMMU-Pro, SciCode, AA-LCR y Terminal-Bench 2.1 provienen de NVIDIA y corresponden al checkpoint base; la build MLX solo verificó byte-identidad de tensores y un subconjunto funcional (texto, pensamiento, tool call, imagen, MTP y 49/50 en GSM8K).
- El recuento de parámetros está sin verificar por Hugging Face; no debe usarse para inferir el tamaño del repo ni el uso de VRAM.
- Idiomas soportados no disponibles: el comportamiento multilingüe no está documentado.
- Riesgo de alucinación no cuantificado en la información; el modo de pensamiento activado por defecto puede aumentar la latencia en respuestas simples.
- La cuantización a 4 bits en expertos y a 8 bits en atención/head introduce degradación numérica respecto al BF16, con pérdidas de 0,1 a 1,0 punto en algunos benchmarks del modelo original.
- La cabeza MTP debe invocarse explícitamente con `--draft-model` apuntando al mismo repositorio; sin ese parámetro no hay decodificación especulativa.
- Licencia Apache-2.0, pero el autor avisa de que no está afiliado a NVIDIA, Alibaba Group ni al equipo Qwen; el README y el NOTICE documentan los cambios respecto al checkpoint de NVIDIA.

## Enlaces

- Repositorio de la build MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-MLX
- Checkpoint base de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Qwen4-35B-A3B-FP4-Local-GGUF
- Sitio del autor: https://netprojects.com
- Paper, blog y demo: no disponibles en la información proporcionada.
