# Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo base Qwen3-8B-Base de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix. La cuantización emplea formatos de coma flotante por bloques (block floating point, BFP), concretamente bfloat8_b para las capas de atención y MLP, manteniendo el resto de los pesos en bf16. El objetivo es reducir el peso del modelo de 16,38 GB en BF16 a 9,87 GB en BFP8 sin degradar de forma apreciable la calidad de salida.

El modelo conserva la arquitectura transformer decoder-only de Qwen3-8B-Base, con 8.190.735.360 parámetros totales y una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante YaRN según la documentación de Qwen3). Al ser una versión base, no está alineada con instrucciones: continúa texto y no responde a comandos conversacionales, aunque mantiene la plantilla de chat del tokenizador original.

La relevancia de esta ficha radica en que es una de las pocas publicaciones que empaqueta pesos en el formato nativo de Tenstorrent (ttnn.bfloat8_b y bfloat4_b), con scripts de verificación y compatibilidad con tt-metal v0.81.1 y tt-transformers. Esto permite desplegar un modelo de 8B en hardware Tensix con una pérdida de fidelidad medida (KL media de 0,00161 frente a BF16 en BFP8, y 0,04163 en BFP4), lo que la convierte en una opción práctica para inferencia en aceleradores Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantización block floating point para Tensix |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (131.072 con YaRN, según Qwen3) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (el modelo base Qwen3 soporta multilingüe, pero la model card no lo detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas `bfp8/` y `bfp4/`), con `quant4.json` e índice de safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B-Base: un transformer decoder-only con atención por causalidad completa, normalización RMSNorm, activación SwiGLU en el MLP y embeddings rotatorios (RoPE). El modelo original fue entrenado por el equipo Qwen con un corpus multilingüe de gran escala (el informe técnico arXiv:2505.09388 detalla la composición, aunque esta ficha no reproduce cifras concretas de tokens por no estar en la información proporcionada). No se aplicó RLHF ni DPO, ya que se trata de la variante base, no instruct.

La innovación de esta publicación es la cuantización BFP para Tensix: en lugar de un esquema de cuantización entera como GPTQ o AWQ, se usa el formato de bloque flotante nativo de los NPU Tensix (`ttnn.bfloat8_b` y `ttnn.bfloat4_b`), que agrupa valores en bloques con un exponente compartido. Los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar la ida y vuelta de los pesos en el dispositivo. La pérdida de fidelidad se mide como divergencia KL media frente a BF16 sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00161 para BFP8 y 0,04163 para BFP4, comparable a Q4_K_M de llama.cpp (0,04034).

## Capacidades

- Generación de texto autoregresiva y continuación de texto (modelo base, no instruct).
- Razonamiento y conocimiento general heredados de Qwen3-8B-Base.
- Generación de código y matemáticas a nivel de modelo base (sin alineación instruct).
- Capacidades multilingües del modelo original (no detalladas en la model card).
- No soporta tool calling ni function calling de forma nativa (es base, no instruct).
- No soporta agentes ni razonamiento multi-paso guiado (requiere fine-tuning instruct).
- No incluye visión, audio ni modo thinking (la variante base no expone etiquetas think).
- Compatible con la plantilla de chat del tokenizador original, pero sin alineación conversacional.

## Casos de uso

- Investigación en cuantización BFP: usar el modelo para estudiar el impacto de bfloat8_b y bfloat4_b en la calidad de un transformer de 8B, comparando KL frente a BF16 y Q4_K_M en dominios inglés y coreano.
- Despliegue en hardware Tenstorrent: ejecutar inferencia en NPU Tensix con tt-metal v0.81.1 y tt-transformers, aprovechando el formato nativo para reducir el uso de DRAM (9,87 GB en BFP8 frente a 16,38 GB en BF16).
- Fine-tuning posterior sobre el modelo base: partir de los pesos BFP8 o BFP4 para adaptar a tareas específicas (clasificación, extracción, resumen) y luego reempaquetar con los scripts incluidos.
- Generación de texto en pipelines de investigación: usar el modelo como generador de continuaciones para evaluación de prompts, sin esperar respuestas instruct.
- Benchmarking de fidelidad de cuantización: reproducir las métricas de KL publicadas y extenderlas a otros corpus o idiomas para validar la robustez del esquema BFP.
- Prototipado en entornos con restricciones de memoria: emplear la carpeta `bfp4/` (6,397 GB empaquetados) para pruebas en dispositivos Tensix con DRAM limitada, aceptando la mayor pérdida de fidelidad (KL 0,04163).
- Educación y divulgación: mostrar cómo se empaquetan pesos en formatos block floating point y cómo se verifica la ida y vuelta con `verify_grid.py`.

## Benchmarks y rendimiento

| Metrica | BFP8 | BFP4 | BF16 | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 9,870 | 6,397 | 16,38 | 5,028 |
| KL media frente a BF16 | 0,00161 | 0,04163 | 0 | 0,04034 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La única métrica de calidad publicada es la divergencia KL sobre 8.184 posiciones de inglés y coreano.

## Requisitos de hardware

- VRAM/DRAM estimada: 9,87 GB para BFP8 y 6,397 GB para BFP4 en formato empaquetado; en BF16 serían 16,38 GB.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (por ejemplo, tarjetas Grayskull, Wormhole o Blackhole, según disponibilidad de tt-metal v0.81.1).
- GPU consumer: no es el objetivo principal; el formato BFP no es nativo de CUDA, aunque los pesos pueden cargarse en transformers con `dtype="bfloat16"` para inspección o conversión.
- Opciones de despliegue: tt-metal v0.81.1 con tt-transformers (`simple_text_demo.py`), y carga en transformers para verificación en CPU/GPU.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del modelo Tensix concreto y de la configuración de optimizaciones (`precision_cfg`, `fidelity_cfg`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8 | 8,19B | 32.768 (131.072 con YaRN) | BFP8 / BFP4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base (BF16) | 8,19B | 32.768 (131.072 con YaRN) | BF16 | Apache 2.0 | Hugging Face |
| Qwen3-8B-Base en Q4_K_M (llama.cpp) | 8,19B | 32.768 | Q4_K_M | Apache 2.0 | Hugging Face / GGUF |
| Qwen3-8B (instruct) | 8,19B | 32.768 | BF16 / GGUF | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se han proporcionado datos de benchmarks frente a otros modelos de 8B (Llama 3.1 8B, Mistral 7B, Gemma 2 9B). El punto diferencial es el formato BFP nativo para Tensix y la métrica KL publicada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene conversaciones alineadas; requiere fine-tuning o prompting de continuación.
- Riesgo de alucinación inherente al modelo base, sin mitigación por RLHF.
- La cuantización BFP4 introduce una pérdida de fidelidad notable (KL 0,04163), similar a Q4_K_M; no recomendada para tareas sensibles a la precisión.
- La métrica KL se calculó solo sobre inglés y coreano; el comportamiento en otros idiomas no está validado.
- Dependencia de hardware Tenstorrent y de tt-metal v0.81.1; no es un formato portable a CUDA sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- No se detallan sesgos específicos del modelo base en la model card; se remite a la documentación de Qwen3.
- El repositorio tiene 30,3 GB por incluir ambas carpetas (bfp4 y bfp8); la descarga selectiva con `--include` es necesaria para evitar descargar todo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
