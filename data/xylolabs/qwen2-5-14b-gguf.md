# Xylolabs/Qwen2.5-14B-GGUF

## Resumen

Xylolabs/Qwen2.5-14B-GGUF es una cuantización en formato GGUF del modelo base Qwen2.5-14B, publicada por Xylolabs para su ejecución con llama.cpp. El modelo original, desarrollado por Alibaba Qwen, es un transformer denso de 14.770.033.664 parámetros (aproximadamente 14,7 mil millones) con licencia Apache 2.0. Esta versión concreta incluye un único archivo cuantizado Q4_K_M de 8,988 GB, pensado para inferencia local en GPUs de consumo y estaciones de trabajo.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 14B con una ventana de contexto de hasta 128K tokens en hardware relativamente asequible, manteniendo una fidelidad respecto al BF16 original medida mediante divergencia KL y top-1 accuracy. El repositorio tiene 846 descargas y 0 likes en el momento de la consulta, y el autor declara compatibilidad con endpoints y uso conversacional.

Se trata de un modelo base (no instruct), por lo que su comportamiento natural es la continuación de texto, no el seguimiento de instrucciones. Esto condiciona fuertemente sus casos de uso: es adecuado para fine-tuning, generación de texto y evaluación de cuantizaciones, pero no para asistentes conversacionales directos sin un ajuste posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B) |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K tokens (según tabla de hardware del autor) |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del repositorio | 9,0 GB |
| Archivo principal | Qwen2.5-14B-Q4_K_M.gguf (8,988 GB) |
| Modelo base | Qwen/Qwen2.5-14B |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original de Alibaba: un transformer denso decoder-only con atención por ventana completa y los componentes habituales de la familia Qwen2.5 (RMSNorm, SwiGLU, RoPE). El modelo base fue entrenado por Qwen con un corpus multilingüe de gran escala, aunque la model card de esta cuantización no detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Al tratarse de la variante base, no se aplicaron ajustes de alineación conversacional.

La contribución de Xylolabs se limita a la conversión a GGUF y a la cuantización Q4_K_M, sin cambios arquitectónicos. El autor reporta métricas de fidelidad frente al BF16 original: divergencia KL de 0,055209 en WikiText-2 con top-1 del 91,363%, y divergencia KL de 0,016457 en un conjunto held-out con top-1 del 94,147%. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto autoregresiva por continuación de prefijo (modelo base, no instruct).
- Razonamiento y conocimiento general heredados del Qwen2.5-14B original.
- Generación de código y matemáticas en modo continuación, sin instrucciones explícitas.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos del repositorio.
- Soporte de contexto largo de hasta 128K tokens en configuraciones de hardware con memoria suficiente.
- Ejecución compatible con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte nativo de tool calling, function calling, agentes ni modo thinking en esta model card.
- No se documenta soporte de visión ni audio.

## Casos de uso

- Fine-tuning sobre dominio específico: al ser un modelo base en GGUF, sirve como punto de partida para adaptaciones con LoRA o QLoRA en tareas de clasificación, resumen o generación especializada, aprovechando su tamaño de 14B y su licencia permisiva.
- Generación de texto a gran escala en local: el archivo Q4_K_M de 8,988 GB cabe en una RTX 4090 o RTX 3090 de 24 GB, permitiendo continuaciones de texto con contexto de 32K sin depender de la nube.
- Evaluación de cuantizaciones: investigadores pueden reproducir las métricas de KL y top-1 reportadas por el autor y compararlas con otras cuantizaciones del mismo modelo base.
- Procesamiento de documentos largos: con 128K tokens de contexto en GPUs de 48 GB o superiores (RTX 6000 Ada, H100, H200), el modelo puede continuar o resumir textos extensos en una sola pasada.
- Prototipado de pipelines de NLP: integración en scripts de llama.cpp mediante `llama-completion` para tareas de continuación de prefijo en inglés y coreano.
- Despliegue en estaciones de trabajo Apple Silicon: la tabla del autor indica que un Mac Studio M5 Max con 128 GB unificados puede ejecutar el modelo con contexto de 128K, útil para desarrollo offline.
- Base para investigación en eficiencia de inferencia: el tamaño compacto del GGUF y las métricas de fidelidad publicadas facilitan estudios sobre el impacto de la cuantización en la calidad.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al BF16 original, no benchmarks de tareas (MMLU, HumanEval, GSM8K).

| Métrica | Q4_K_M | Referencia |
|---|---|---|
| Tamaño del archivo | 8,988 GB | BF16 original |
| WikiText-2 KL | 0,055209 | BF16 |
| WikiText-2 top-1 | 91,363% | BF16 |
| Held-out KL | 0,016457 | BF16 |
| Held-out top-1 | 94,147% | BF16 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB para los pesos en Q4_K_M, más memoria para KV cache según contexto.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con contexto de 32K; RTX 5090 (32 GB) con contexto de 64K.
- GPU de estación de trabajo: RTX 6000 Ada o 2 x 24 GB con contexto de 128K; RTX PRO 6000 Blackwell (96 GB) con 128K.
- GPU de centro de datos: H100 (80 GB), H200 (141 GB) y B200 (192 GB) soportan 128K de contexto; B300 (288 GB) también.
- Apple Silicon: Mac Studio M5 Max (128 GB unificados) y M5 Ultra (256 GB y 512 GB unificados) con 128K de contexto; DGX Spark (128 GB unificados) con 128K.
- Opciones de despliegue: llama.cpp (build recomendado `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior); compatible con endpoints según tags del Hub.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-GGUF (Q4_K_M) | 14,77B | Hasta 128K | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B (original) | 14,77B | 128K (según release original) | Safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 128K (según release original) | Safetensors | Apache 2.0 | Hugging Face |

La comparación con otros modelos de 14B cuantizados en GGUF (por ejemplo, variantes de Llama 3.1 8B o Mistral) no está disponible en la información proporcionada. La diferencia clave frente al original es el formato GGUF y la cuantización Q4_K_M, que reduce el tamaño a 8,988 GB a costa de una pérdida medible de fidelidad (top-1 del 91,363% en WikiText-2).

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable sin fine-tuning o prompting de continuación.
- Idiomas declarados solo inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos base, sin filtros de alineación.
- Sesgos potenciales heredados del corpus de entrenamiento original de Qwen2.5-14B, no auditados en esta cuantización.
- La cuantización Q4_K_M introduce pérdida de precisión medible (KL de 0,055209 en WikiText-2), relevante en tareas sensibles a la fidelidad.
- Solo se publica un archivo Q4_K_M; no hay opciones Q5, Q6, Q8 ni FP16 en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base original y las obligaciones de atribución.
- El contexto de 128K depende del hardware; en GPUs de 24 GB el autor limita a 32K.
- El repositorio tiene muy poca tracción (846 descargas, 0 likes) y fue creado en 2026-11-15, por lo que la comunidad de validación es reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen2.5-14B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md (relativo al repo de Hugging Face)
- Gráfica de KL media: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1 accuracy: https://huggingface.co/Xylolabs/Qwen2.5-14B-GGUF/resolve/main/accuracy-top1-dark.png
