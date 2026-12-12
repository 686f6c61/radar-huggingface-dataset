# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantización del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo, sino de una redistribución de pesos del modelo base (14.770.033.664 parámetros) reempaquetados en formatos de coma flotante por bloques (block floating point, BFP) que el hardware Tensix procesa de forma nativa mediante la pila tt-metal y la librería ttnn.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar un modelo de 14B en aceleradores Tensix (por ejemplo, tarjetas Grayskull o Wormhole) con una pérdida de calidad medible y muy contenida: el formato BFP8 presenta una KL media de 0,00248 frente al modelo en BF16, mientras que el BFP4 sube a 0,10044. Por otro, el repositorio incluye tanto pesos "grid" legibles desde transformers como versiones "packed" en tiles Tensix listas para cargar con tensix-runner.

El modelo hereda las capacidades del Qwen2.5-14B-Instruct original (generación de texto, razonamiento, código, matemáticas, tool calling y contexto largo), pero el autor solo declara inglés como idioma en la model card y la licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta contexto largo, pero la card de esta cuantizacion no lo especifica) |
| Tipos de cuantizacion | BFP8 (attention y MLP en bfloat8_b, resto bf16) y BFP4 (MLP gate/up en bfloat4_b, attention y MLP down en bfloat8_b, resto bf16); versiones packed en tiles Tensix |
| Idiomas soportados | Ingles (declarado en la model card); el modelo base es multilingue, pero esta cuantizacion solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp8/, bfp4-packed/, bfp8-packed/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct: un transformer decoder-only denso con atención de múltiples cabezas con sesgo QKV, normalización RMSNorm, activación SwiGLU en el MLP y RoPE para codificación posicional. No hay innovaciones arquitectónicas propias de esta publicación; el trabajo de Xylolabs se centra exclusivamente en la cuantización y el empaquetado de pesos.

El proceso de cuantización emplea block floating point, un esquema en el que bloques de valores comparten un exponente y almacenan mantisas de 4 u 8 bits (bfloat4_b y bfloat8_b en ttnn). Según la model card, el BFP8 ocupa 17,154 GB empaquetado con una KL media de 0,00248 respecto a BF16 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano); el BFP4 ocupa 13,756 GB con una KL de 0,10044. Las carpetas "packed" contienen los mismos valores almacenados como bytes de tiles Tensix y requieren tensix-runner e4361257 o posterior; la verificación tensor a tensor indica que son idénticas a las carpetas grid salvo el signo del cero (-0.0 se carga como +0.0). No se detalla en la información disponible el dataset de calibración ni si hubo etapas de RLHF o DPO adicionales (el modelo base sí las tuvo, pero no se documentan aquí).

## Capacidades

- Generación de texto conversacional y de formato largo, heredada del Qwen2.5-14B-Instruct.
- Razonamiento multi-paso y matemáticas, con soporte para cadenas de razonamiento.
- Generación de código en múltiples lenguajes, incluida la resolución de problemas de programación.
- Tool calling y function calling, con plantilla de chat compatible con `apply_chat_template`.
- Capacidades de agente: el modelo base está entrenado para seguir instrucciones estructuradas y encadenar llamadas a herramientas.
- Multilingüismo en el modelo base (chino, inglés y otros), aunque esta cuantización solo declara inglés en la model card.
- Ejecución en hardware Tensix mediante ttnn, tt-metal v0.81.1 y tt-transformers, con configuraciones de precisión mixta (bfp8 para pesos y KV cache, hifi2/hifi4 para operaciones sensibles).
- Carga estándar desde transformers con `dtype="bfloat16"` y `device_map="auto"` para las carpetas grid.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: desplegar un modelo de 14B en NPU Tensix (Grayskull, Wormhole) usando tt-transformers y tt-metal v0.81.1, aprovechando el formato bfloat8_b nativo para reducir el uso de memoria DRAM a unos 17 GB por réplica.
- Servicio de chat multi-turno en inglés: el modelo mantiene conversaciones con plantilla de chat y contexto amplio, adecuado para asistentes internos donde el hardware disponible es Tensix en lugar de GPU.
- Generación de código en pipelines de desarrollo: integración con herramientas de autocompletado y revisión de código, usando tool calling para consultar APIs o ejecutar pruebas.
- Prototipado de agentes con herramientas: el modelo puede encadenar llamadas a funciones en flujos de automatización (por ejemplo, consulta de bases de datos y generación de informes) gracias a su soporte de function calling.
- Evaluación de precisión de cuantización: las carpetas bfp4 y bfp8 permiten comparar la degradación (KL 0,10044 frente a 0,00248) en un mismo hardware, útil para decidir el compromiso memoria/calidad en producción.
- Investigación en hardware alternativo: servir como banco de pruebas para medir throughput y latencia de un 14B denso en Tensix frente a GPU, con pesos packed listos para tensix-runner.
- Fine-tuning o destilación sobre el modelo cuantizado: aunque la cuantización está pensada para inferencia, las carpetas grid pueden cargarse en transformers para experimentos de evaluación o adaptación con PEFT.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Solo se documenta la fidelidad de la cuantización respecto a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Posiciones evaluadas |
|---|---|---|---|
| BFP4 | 13,756 | 0,10044 | 16.104 |
| BFP4 packed | 13,764 | 0,10044 | 16.104 |
| BFP8 | 17,154 | 0,00248 | 16.104 |
| BFP8 packed | 17,161 | 0,00248 | 16.104 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 ocupa 17,154 GB empaquetado y BFP4 13,756 GB; el repo completo pesa 82,2 GB porque incluye las cuatro carpetas.
- Hardware objetivo: NPU Tensix de Tenstorrent (Grayskull, Wormhole), con tt-metal v0.81.1 y tt-transformers; las carpetas packed requieren tensix-runner e4361257 o posterior.
- GPU consumer: no es el objetivo de esta publicación; las carpetas grid pueden cargarse en transformers con `device_map="auto"` en bf16, lo que requiere aproximadamente 28-30 GB de VRAM (no confirmado en la card), por lo que no cabe en GPUs de 24 GB sin cuantización adicional.
- GPU de datacenter: A100 40/80 GB, H100, L40S para la versión grid en bf16; no hay datos de latencia o throughput publicados para GPU.
- Opciones de despliegue: tt-transformers sobre tt-metal (recomendado), tensix-runner para pesos packed, y transformers estándar para las carpetas grid.
- Latencia y throughput: no disponibles en la información proporcionada; la card solo menciona un test de rendimiento `simple_text_demo.py -k "performance and batch-1"` sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 | 14,77B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 tokens (modelo base) | bf16, GPTQ, AWQ y otras | Apache 2.0 | Hugging Face |
| Qwen2.5-14B-Instruct-GGUF (varias comunidades) | 14,77B | 32.768 tokens | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,03B | 131.072 tokens | bf16, GGUF, AWQ | Llama 3.1 Community License | Hugging Face |

La comparación directa más justa es con el Qwen2.5-14B-Instruct original: esta publicación no cambia el modelo, solo su representación para Tensix. Frente a las cuantizaciones GGUF/AWQ, la diferencia clave es el hardware objetivo (NPU Tensix frente a GPU/CPU) y el esquema de cuantización (block floating point frente a entero de 4/8 bits con escalas por grupo).

## Limitaciones y advertencias

- Solo se declara inglés en la model card; aunque el modelo base es multilingüe, el rendimiento en otros idiomas no está validado para esta cuantización.
- El BFP4 introduce una degradación medible (KL 0,10044 frente a 0,00248 del BFP8); no se recomienda para tareas sensibles a la precisión sin evaluar el impacto.
- Riesgo de alucinación inherente al modelo base Qwen2.5-14B-Instruct; la cuantización puede amplificarlo ligeramente en el formato BFP4.
- Dependencia de hardware y software muy específicos: tt-metal v0.81.1, tt-transformers con `--use_hf_rope` y tensix-runner para las carpetas packed; no es un artefacto portable a GPU sin usar las carpetas grid.
- El repositorio completo pesa 82,2 GB; descargar solo la carpeta necesaria con `--include`.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base Qwen.
- No hay datos publicados de latencia, throughput ni benchmarks de tareas; la evaluación de calidad en producción queda a cargo del usuario.
- La fecha de creación del repositorio (2026-11-11) y las actualizaciones posteriores indican un proyecto reciente con pocas descargas (149) y sin likes, por lo que la comunidad de validación es aún pequeña.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Paper de referencia citado en los tags (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
