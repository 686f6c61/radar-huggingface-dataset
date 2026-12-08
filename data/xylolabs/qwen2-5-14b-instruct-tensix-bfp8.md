# Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tensix-BFP8 es una versión cuantizada del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, adaptada específicamente para su ejecución en aceleradores Tensix de Tenstorrent (NPUs). La conversión la ha realizado Xylolabs mediante su herramienta tensix-bfp-gptq, que aplica cuantización en bloque de coma flotante (block floating point, BFP) con formatos bfloat8_b y bfloat4_b, nativos de la pila tt-metal/ttnn de Tenstorrent. El modelo conserva la arquitectura transformer densa del original, con 14.770 millones de parámetros, y mantiene la licencia Apache 2.0.

El interés de esta ficha reside en que no se trata de una cuantización convencional (GPTQ, AWQ o GGUF) pensada para GPUs, sino de un empaquetado de pesos orientado a hardware alternativo. Se ofrecen dos variantes: BFP8 (atención y MLP en bfloat8_b, resto en bf16, 17,15 GB empaquetados, divergencia KL media de 0,00248 frente a BF16) y BFP4 (MLP gate/up en bfloat4_b, atención y MLP down en bfloat8_b, 13,76 GB, KL de 0,10044). La variante BFP8 es prácticamente indistinguible del modelo original en términos de distribución de salida.

La relevancia actual es doble: por un lado, permite desplegar un modelo de 14B en NPUs Tenstorrent con un consumo de memoria notablemente reducido; por otro, sirve como referencia de cómo se traslada un modelo de la comunidad a un backend no-CUDA manteniendo la fidelidad numérica verificable. La model card incluye scripts de empaquetado y verificación, además de instrucciones para tt-transformers sobre tt-metal v0.81.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), base Qwen2.5 |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta 32.768 tokens nativos, ampliables; dato no confirmado en esta ficha) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atencion y MLP, resto bf16); BFP4 (bfloat4_b en MLP gate/up, bfloat8_b en atencion y MLP down, resto bf16) |
| Idiomas soportados | en (segun model card; el modelo base es multilingue, pero la ficha declara solo ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn; incluye quant4.json, model.safetensors.index.json, pack_tensix.py, verify_grid.py) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B-Instruct original: un transformer decoder-only denso con atención por ventana deslizante combinada con atención completa, normalización RMSNorm, embeddings rotatorios (RoPE) y sesgos QKV. El modelo base fue entrenado por el equipo Qwen con un corpus multilingue de gran escala (del orden de billones de tokens, con mezcla de ingles, chino y otros idiomas), seguido de ajuste supervisado y optimización por preferencias (DPO) para alineamiento tipo instruct. No se dispone en la información proporcionada de cifras exactas de tokens de entrenamiento ni de la composición detallada del dataset.

La contribución específica de esta versión es la cuantización BFP para Tensix. Xylolabs aplica un esquema de bloque de coma flotante compartida: cada bloque de valores comparte un exponente y almacena mantisas de 4 u 8 bits (bfloat4_b, bfloat8_b), formatos que las NPUs Tensix procesan de forma nativa. La variante BFP8 mantiene atención y MLP en bfloat8_b y el resto en bf16, con una divergencia KL media de 0,00248 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). La variante BFP4 reduce gate y up del MLP a bfloat4_b, con KL de 0,10044, un compromiso más agresivo. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip numérico contra el tensor original.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada de Qwen2.5-14B-Instruct.
- Razonamiento multi-paso y resolución de problemas.
- Generación y explicación de código en múltiples lenguajes.
- Matemáticas y cálculo simbólico a nivel de modelo de 14B.
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5-Instruct).
- Soporte de agentes y razonamiento multi-paso con formato de chat.
- Capacidades multilingües en el modelo base; la model card declara solo inglés para esta variante.
- No incluye visión ni audio; es un modelo exclusivamente de texto.
- No se documenta un modo "thinking" explícito en la información disponible.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el caso principal. Permite ejecutar un modelo de 14B en hardware Tensix con pesos empaquetados en bfloat8_b, reduciendo el espacio en DRAM y aprovechando los formatos nativos de ttnn.
- Inferencia de texto en entornos sin GPU: para organizaciones que ya operan aceleradores Tenstorrent (por ejemplo, tarjetas Grayskull o Wormhole), esta variante evita la conversión manual y ofrece pesos listos para tt-metal v0.81.1.
- Asistentes conversacionales autoalojados: con la variante BFP8 (KL 0,00248 frente a BF16) la calidad es prácticamente idéntica al original, lo que la hace apta para chatbots de atención al cliente en inglés con contexto multi-turno.
- Generación de código en pipelines internos: el modelo base soporta instrucciones de programación; la variante BFP8 puede integrarse en flujos de revisión o autocompletado donde el hardware disponible sea Tensix.
- Experimentación académica con cuantización BFP: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y medir la fidelidad numérica, útil para investigar formatos de bloque en aceleradores no convencionales.
- Evaluación comparativa de backends: sirve para contrastar latencia y throughput de tt-transformers frente a implementaciones CUDA con el mismo modelo base, aislando el efecto del hardware.
- Prototipado de agentes con tool calling: el modelo base admite function calling; en BFP8 la degradación es mínima, por lo que puede usarse en pruebas de agentes sobre NPU.

## Benchmarks y rendimiento

| Metrica | BFP8 | BFP4 |
|---|---|---|
| Tamano empaquetado (GB) | 17,154 | 13,756 |
| KL media a BF16 | 0,00248 | 0,10044 |
| Posiciones evaluadas | 16.104 (WikiText-2 test + Wikipedia coreano) | 16.104 (WikiText-2 test + Wikipedia coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparación completa, pero los datos de tareas no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 ocupa 17,15 GB empaquetados; BFP4, 13,76 GB. En GPUs convencionales, cargar la variante BFP8 en bf16 requiere aproximadamente 28-30 GB de VRAM (14,77B parámetros × 2 bytes, más overhead), por lo que no cabe en GPUs de consumo de 24 GB sin cuantización adicional.
- Hardware objetivo: NPUs Tenstorrent Tensix (tt-metal v0.81.1, tt-transformers con `--use_hf_rope`). No está pensado para CUDA.
- GPU recomendadas (si se usa la variante en transformers): A100 40/80 GB, H100, o GPUs de 32 GB o más. En RTX 4090 (24 GB) no cabe en bf16 sin cuantización adicional.
- Despliegue: tt-transformers sobre tt-metal v0.81.1; también es cargable con transformers y `device_map="auto"` en GPUs, aunque el empaquetado BFP está optimizado para ttnn.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona un demo de rendimiento batch-1, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8 | 14,77B | no disponible | Apache 2.0 | Tenstorrent Tensix | Cuantización BFP8/BFP4, KL 0,00248/0,10044 |
| Qwen/Qwen2.5-14B-Instruct | 14,77B | 32.768 (ampliable) | Apache 2.0 | GPU/CPU | Modelo base en bf16/fp16 |
| Qwen2.5-14B-Instruct-GGUF (varias) | 14,77B | 32.768 | Apache 2.0 | CPU/GPU consumer | Cuantizaciones Q4-Q8 para llama.cpp |
| Qwen2.5-14B-Instruct-AWQ / GPTQ | 14,77B | 32.768 | Apache 2.0 | GPU | Cuantización de 4 bits para vLLM/TGI |

## Limitaciones y advertencias

- La model card declara únicamente inglés como idioma soportado, aunque el modelo base es multilingüe; el rendimiento en otros idiomas no está verificado para esta variante.
- La variante BFP4 presenta una divergencia KL de 0,10044, notablemente superior a BFP8; puede degradar la calidad en tareas sensibles (código, matemáticas, razonamiento largo).
- Riesgo de alucinación inherente al modelo base Qwen2.5-14B-Instruct; la cuantización no lo elimina y puede amplificarlo en BFP4.
- Sesgos heredados del corpus de entrenamiento del modelo base; no se documentan evaluaciones de sesgo específicas para esta variante.
- Dependencia estricta de tt-metal v0.81.1 y de la bandera `--use_hf_rope`; versiones distintas pueden no cargar los pesos correctamente.
- El empaquetado BFP es específico de Tensix; usarlo en GPUs requiere cargar los tensores y reinterpretarlos, con posible pérdida de la ventaja de memoria.
- Aunque la licencia es Apache 2.0, conviene revisar `NOTICE` para conocer los cambios respecto al modelo base antes de un uso comercial.
- No se han publicado benchmarks de tareas en la información disponible; la evaluación de calidad se limita a la divergencia KL.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal (v0.81.1): https://github.com/tenstorrent/tt-metal
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tensix-BFP8/blob/main/BENCHMARKS.md
