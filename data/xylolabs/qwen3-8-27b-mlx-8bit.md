# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen

Qwen3.8-27B-MLX-8bit es una conversión a formato MLX del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs. Se trata de una cuantización a 8 bits (aproximadamente 8 bits por peso) pensada para ejecutarse con la librería `mlx-lm` sobre hardware Apple Silicon, aprovechando la memoria unificada de los chips de la serie M. El resultado ocupa 28,58 GB en disco y conserva una fidelidad muy alta respecto a los pesos BF16 originales, con una divergencia KL media de 0,000384 sobre WikiText-2 y un 99,186 % de coincidencia top-1.

La conversión es solo de texto: se han eliminado la torre de visión y la capa MTP (multi-token prediction) del modelo base. Por tanto, no hereda capacidades multimodales ni decodificación especulativa nativa del original. El modelo conserva el modo de razonamiento (thinking) activado por defecto, con etiquetas think, y puede desactivarse mediante la configuración de la plantilla de chat.

Por su tamaño (27B de parámetros declarados, no verificado) y su ventana de contexto de hasta 256K tokens en configuraciones de 64 GB o más, se posiciona como una opción para despliegue local en estaciones de trabajo Mac, sin necesidad de GPUs dedicadas ni de infraestructura en la nube. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; sin torre de visión ni capa MTP en esta conversión) |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens (según configuración de memoria; 80K con 48 GB, 147K con 4-bit y 36 GB) |
| Tipos de cuantizacion | 8-bit MLX (esta variante); el autor publica también 6-bit, 4-bit, 3-bit y GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.8-27B más allá de la etiqueta `qwen3_5` y de la mención a una torre de visión y una capa MTP que han sido excluidas en esta conversión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovación técnica relevante de esta ficha es el proceso de cuantización realizado por Xylolabs: conversión de pesos BF16 a MLX con cuantización de 8 bits, evaluada mediante divergencia KL y coincidencia top-1 frente a los pesos BF16 de referencia en tres conjuntos (WikiText-2, chat y held-out). El resultado es una pérdida de fidelidad muy baja (KL de 0,000384 en WikiText-2, top-1 del 99,186 %), lo que indica que la cuantización a 8 bits es prácticamente indistinguible del modelo original en la práctica. La capa MTP eliminada implica que no se aprovecha la decodificación especulativa nativa del modelo base.

## Capacidades

- Generación de texto conversacional y de propósito general, en modo texto únicamente.
- Razonamiento con modo thinking activado por defecto (etiquetas think), desactivable mediante `--chat-template-config '{"enable_thinking": false}'`.
- Conversación multi-turno mediante `mlx_lm.chat`.
- Procesamiento de contextos largos de hasta 256K tokens en configuraciones de memoria suficientes.
- No incluye capacidades de visión (torre eliminada).
- No incluye decodificación especulativa MTP (capa eliminada).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: con `mlx_lm.chat` y 28,6 GB de pesos, un Mac Studio con 64 GB o más puede mantener conversaciones multi-turno con contexto de hasta 256K tokens sin conexión a internet.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Generación de texto en pipelines offline: integrable mediante la CLI de `mlx-lm` o su API de Python para tareas de redacción, reescritura o clasificación por lotes en entornos sin GPU dedicada.
- Prototipado e investigación en Apple Silicon: sirve como banco de pruebas para evaluar el comportamiento de un modelo de 27B cuantizado a 8 bits con pérdida mínima de calidad, comparando contra las variantes 6-bit, 4-bit y 3-bit del mismo autor.
- Desarrollo de aplicaciones de escritorio para macOS: al ejecutarse sobre MLX, puede embeberse en apps nativas que aprovechen la memoria unificada y la GPU integrada del chip M.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten elegir el equilibrio entre tamaño y fidelidad para un presupuesto de memoria concreto (por ejemplo, 4-bit con 15,1 GB para 36 GB de RAM).

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización frente a los pesos BF16 del modelo base, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| MLX 6-bit | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % |
| GGUF Q4_K_M (ref.) | 16,564 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 28,58 GB de pesos en 8 bits; se necesita memoria unificada adicional para el contexto y el estado de inferencia.
- Hardware recomendado según el autor:
  - Mac Studio M5 Max, 40 núcleos GPU, 48 GB: 8-bit con contexto de 80K.
  - Mac Studio M5 Max, 40 núcleos GPU, 64 GB: 8-bit con contexto de 256K.
  - Mac Studio M5 Ultra, 96 GB: 8-bit con contexto de 256K.
  - Mac Studio M5 Max, 128 GB: 8-bit con contexto de 256K.
  - Mac Studio M5 Ultra, 256 GB y 512 GB: 8-bit con contexto de 256K.
  - Mac Studio M5 Max, 32 núcleos GPU, 36 GB: se recomienda la variante 4-bit (15,1 GB) con contexto de 147K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está orientado a Apple Silicon. Para CUDA habría que usar otras conversiones (por ejemplo, GGUF del mismo autor).
- Cabe en GPU de consumo: no en el sentido tradicional; requiere Apple Silicon con memoria unificada de al menos 36 GB (variante 4-bit) o 48-64 GB (variante 8-bit).
- Opciones de despliegue: `mlx-lm` versión 0.32.2 (CLI `mlx_lm.generate` y `mlx_lm.chat`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B (no verificado) | Hasta 256K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (311 descargas) |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B (no verificado) | 147K en 36 GB | MLX 4-bit | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B (no verificado) | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B (no verificado) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base publicadas por el mismo autor, ya que no se dispone de datos de benchmarks de tareas que permitan contrastar con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- Solo texto: la torre de visión ha sido eliminada, por lo que no puede procesar imágenes.
- Sin capa MTP: no se beneficia de la decodificación especulativa del modelo base, lo que puede reducir el throughput frente al original.
- El modo thinking está activado por defecto; en aplicaciones que requieran respuestas directas hay que desactivarlo explícitamente con la configuración de plantilla de chat.
- El recuento de 27B parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe concreto.
- Riesgo de alucinación y sesgos: no documentados en la model card; aplican los del modelo base Qwen3.8-27B, no descritos en la información disponible.
- Dependencia de hardware Apple Silicon: el formato MLX no es portable a GPUs NVIDIA/AMD sin reconversión.
- El contexto máximo depende de la memoria disponible; con 48 GB el contexto se limita a 80K tokens, no a 256K.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el archivo NOTICE del autor.
- No se han publicado benchmarks de tareas estándar, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
