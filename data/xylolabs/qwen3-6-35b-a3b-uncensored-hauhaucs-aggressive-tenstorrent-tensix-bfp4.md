# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen
Este repositorio contiene una cuantización BFP4 (block floating point de 4 bits) del modelo Qwen3.6-35B-A3B en su variante "uncensored" afinada por HauhauCS, adaptada específicamente para ejecutarse sobre aceleradores Tenstorrent Tensix mediante la pila tt-metal/ttnn. El modelo original es un transformer MoE de Qwen con 34.660.610.688 parámetros totales y 3B activos por token, diseñado para cargas de generación de texto, razonamiento y código agéntico. Esta release elimina el vision tower y la capa MTP del modelo base, por lo que es estrictamente text-only.

La relevancia de esta ficha radica en que es un ejemplo de cuantización hardware-specific: no busca GGUF para llama.cpp ni safetensors estándar para GPU, sino un empaquetado de tensores que encaja en la memoria DRAM de los NPU Tensix con formatos bfloat4_b y bfloat8_b. El proceso parte del GGUF Q8_K_P de HauhauCS, se dequantiza a bf16 y se recuantiza con GPTQ y búsqueda de exponente por bloque, generando un checkpoint de 20,991 GB.

El modelo conserva la licencia Apache 2.0 del base y del fine-tune, pero elimina los mecanismos de rechazo del Qwen original, lo que lo hace inadecuado para despliegues sin salvaguardas externas. Su adopción está limitada a entornos con hardware Tenstorrent y a pipelines que toleren la pérdida de precisión asociada a BFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas híbridas: atención estándar y Gated DeltaNet (linear attention) |
| Parámetros totales | 34.660.610.688 |
| Parámetros activos | 3B (MoE, 40 capas con expertos enrutados y shared expert) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b) para proyecciones de atención, Gated DeltaNet y expertos; bf16 para LM head, embeddings, norms y shared expert gate |
| Idiomas soportados | no disponible (evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con cuantización block floating point, más quant4.json y model.safetensors.index.json |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos. La arquitectura combina capas de atención estándar con capas Gated DeltaNet, un mecanismo de atención lineal que reduce el coste computacional en secuencias largas. El checkpoint cuantizado conserva 10 capas con atención q/k/v/o, 30 capas con proyecciones Gated DeltaNet (q, k, v, z, a, b, output) y 40 capas con expertos enrutados (gate, up, down) más shared expert.

El proceso de cuantización parte del GGUF Q8_K_P publicado por HauhauCS (revisión f12a584f, sha256 d5efc2a1...), se dequantiza a bf16 y se recuantiza con GPTQ y búsqueda de exponente por bloque. No existe release BF16 de este modelo; el checkpoint dequantizado es la referencia. El fine-tune de HauhauCS eliminó los rechazos del modelo base y no incluye tuning de refusal. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades
- Generación de texto conversacional multi-turno, con plantilla de chat aplicada mediante `apply_chat_template`.
- Razonamiento y generación de código, heredados del modelo base Qwen3.6-35B-A3B.
- Soporte de tool calling y function calling: no confirmado en la información disponible, aunque el modelo base está orientado a cargas agénticas.
- Capacidades de agente y razonamiento multi-paso: el modelo base se presenta como "agentic coding power", pero no se detalla en esta release.
- Capacidades multilingües: no confirmadas; la evaluación KL cubre inglés y coreano, pero no se documenta el conjunto de idiomas soportados.
- Sin visión: el vision tower del modelo base no está incluido.
- Sin capa MTP (multi-token prediction): el GGUF de origen no la contiene.
- Modo "uncensored": no aplica rechazo a las peticiones, según la model card del fine-tune.

## Casos de uso
- Despliegue en aceleradores Tenstorrent: el formato BFP4 y los scripts `pack_tensix.py` y `verify_grid.py` permiten cargar el modelo en NPU Tensix con `ttnn.as_tensor`, verificando la equivalencia numérica matriz a matriz. Es el caso de uso principal de esta release.
- Investigación en cuantización hardware-specific: sirve para estudiar el impacto de BFP4 con exponente por bloque frente a Q4_K_M en términos de KL y top-1, con métricas publicadas sobre WikiText-2 y Wikipedia coreana.
- Generación de texto sin restricciones en entornos controlados: el modelo no rechaza peticiones, por lo que puede usarse en investigación creativa o generación de contenido que el base rechazaría, siempre con salvaguardas externas.
- Evaluación comparativa de precisión: con 20,991 GB de peso, permite medir latencia y throughput en Tensix frente a alternativas GGUF en GPU, usando el checkpoint dequantizado como referencia.
- Fine-tuning posterior sobre el checkpoint cuantizado: al conservar nombres y layout de tensores del base, puede integrarse en pipelines de transformers con `AutoModelForCausalLM` y `device_map="auto"`.
- Prototipado de asistentes conversacionales: la plantilla de chat y el pipeline text-generation permiten montar un endpoint compatible con la API de transformers para pruebas de diálogo multi-turno.

## Benchmarks y rendimiento

| Cuantización | Tamaño (GB) | KL medio a la referencia | Top-1 (%) |
|---|---:|---:|---:|
| hletrd BFP4 | 20,991 | 0,04970 | 89,90 |

La evaluación cubre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test, Wikipedia coreana). El Q4_K_M de referencia se generó con llama.cpp v0.9.0 (cd959bae) sin importance matrix. Frente al Q4_K_M de HauhauCS, el KL de este modelo es 1,84 veces mayor. La verificación de respuestas ("answer check") está pendiente sobre estos pesos. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware
- VRAM/DRAM estimada: 20,991 GB para los pesos BFP4; el checkpoint dequantizado de referencia ocupa 69,3 GB en el repositorio.
- Hardware objetivo: NPU Tenstorrent Tensix con soporte tt-metal y ttnn; no está pensado para GPU convencional, aunque puede cargarse en GPU con `device_map="auto"` en bf16.
- GPU recomendadas: no disponibles para esta release; el modelo base de 35B requeriría GPUs de 80 GB (A100, H100) en bf16 o varias RTX 4090 en cuantización.
- Consumer GPU: no cabe en una RTX 4090 de 24 GB en bf16; en BFP4 el peso es de ~21 GB, pero el formato no es estándar para CUDA.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`, ttnn para Tensix, scripts `pack_tensix.py` y `verify_grid.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs Qwen3.6-35B-A3B Uncensored BFP4 (este) | 34,66B totales / 3B activos | no disponible | BFP4 + bf16 | Apache 2.0 | Tenstorrent Tensix |
| HauhauCS Qwen3.6-35B-A3B Uncensored Aggressive | 34,66B totales / 3B activos | no disponible | GGUF Q8_K_P | Apache 2.0 | CPU/GPU vía llama.cpp |
| Qwen Qwen3.6-35B-A3B | 34,66B totales / 3B activos | no disponible | bf16 | Apache 2.0 | GPU |

La comparativa se limita a la familia Qwen3.6-35B-A3B porque no se dispone de datos de benchmarks de capacidad ni de especificaciones de contexto en la información proporcionada. La diferencia principal entre las tres variantes es el formato de pesos y el hardware objetivo, no la arquitectura.

## Limitaciones y advertencias
- Modelo uncensored: el fine-tune de HauhauCS eliminó los rechazos del base y no tiene tuning de refusal; requiere salvaguardas externas en producción.
- Sin visión: el vision tower no está incluido; cargar con `AutoModelForCausalLM`, no con pipeline image-text-to-text pese al tag.
- Sin capa MTP: no se puede usar decodificación especulativa basada en MTP.
- Precisión BFP4: KL medio de 0,04970 frente a la referencia, 1,84 veces el de Q4_K_M de HauhauCS; la verificación de respuestas está pendiente.
- Naturaleza hardware-specific: los pesos están empaquetados para Tensix; fuera de ese hardware el rendimiento y la compatibilidad no están garantizados.
- Idiomas no documentados: no se especifica la cobertura multilingüe; la evaluación solo cubre inglés y coreano.
- Contexto no documentado: no se indica la longitud máxima de secuencia soportada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin rechazos puede incumplir políticas de plataforma o normativa aplicable.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base fine-tune: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo base original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Documentación Tenstorrent: https://docs.tenstorrent.com
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/NOTICE
