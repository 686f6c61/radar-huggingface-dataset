# Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Tenstorrent-Tensix-BFP8 es una versión cuantizada del modelo Qwen2.5-14B de Alibaba Qwen, adaptada específicamente para ejecutarse sobre las NPU Tensix de Tenstorrent. El trabajo lo publica Xylolabs, que aplica su propia técnica de cuantización en formato de coma flotante por bloques (block floating point, BFP) para mapear los pesos a los formatos nativos `bfloat8_b` y `bfloat4_b` que entiende el hardware Tensix a través de las librerías tt-metal, ttnn y tt-forge. El repositorio contiene dos variantes de cuantización en carpetas separadas (BFP8 y BFP4), con el objetivo de reducir el peso en memoria y acelerar la inferencia en aceleradores Tenstorrent sin recurrir a GPUs convencionales.

El modelo base Qwen2.5-14B es un transformer decoder-only denso de 14.770.033.664 parámetros, entrenado por el equipo Qwen y publicado en septiembre de 2024. Esta versión mantiene la arquitectura y el tokenizador del original, pero transforma los pesos de las capas de atención y MLP al formato BFP8 (o BFP4 en la variante más agresiva), dejando el resto en bf16. El resultado es un checkpoint de aproximadamente 17,15 GB empaquetado en la variante BFP8, frente a los ~29,5 GB del modelo en bf16.

La relevancia de esta ficha radica en que es un ejemplo de cuantización orientada a hardware específico (no a GPU de consumo), con métricas de degradación medidas en KL divergence frente al modelo en bf16. Es un modelo preentrenado, no instruction-tuned, por lo que su uso principal es la continuación de texto y la experimentación con el stack de Tenstorrent, no el despliegue conversacional directo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2) |
| Parámetros totales | 14.770.033.664 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-14B soporta 32.768 tokens nativos, ampliable a 131.072; dato no confirmado para esta versión cuantizada) |
| Tipos de cuantización | BFP8 (`bfloat8_b`) y BFP4 (`bfloat4_b`) en capas de atención y MLP; resto en bf16 |
| Idiomas soportados | en (según la model card); el modelo base Qwen2.5 es multilingüe, pero esta ficha declara solo inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` y `model.safetensors.index.json` para el mapeo de formatos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-14B original: un transformer decoder-only denso con atención causal, normalización RMSNorm y capas MLP con activación SwiGLU. No hay innovaciones arquitectónicas propias de esta versión; el cambio es exclusivamente de representación numérica de los pesos. Xylolabs aplica cuantización post-entrenamiento en formato block floating point, un esquema en el que un bloque de valores comparte un exponente y cada elemento mantiene su mantisa. En la variante BFP8, las capas de atención y MLP se almacenan en `bfloat8_b` y el resto (embeddings, normalizaciones, cabezal de salida) permanece en bf16. En la variante BFP4, las proyecciones gate y up del MLP usan `bfloat4_b`, mientras que atención y la proyección down del MLP usan `bfloat8_b`.

No se dispone de información sobre el proceso de entrenamiento adicional (no hay RLHF, DPO ni fine-tuning en esta versión; es el checkpoint preentrenado). La model card reporta métricas de fidelidad: la divergencia KL media frente al modelo en bf16 es de 0,00178 para BFP8 y 0,08835 para BFP4, medidas sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar las matrices y verificar el round-trip en hardware Tensix.

## Capacidades

- Generación de texto y continuación de texto: es un modelo preentrenado, por lo que completa secuencias en lugar de seguir instrucciones de forma fiable.
- Razonamiento y conocimiento general heredados del Qwen2.5-14B base (matemáticas, código, conocimiento factual), sujetos a la degradación introducida por la cuantización.
- Capacidades multilingües del modelo base (Qwen2.5 soporta decenas de idiomas), aunque la model card solo declara inglés y las métricas KL se midieron en inglés y coreano.
- No se declara soporte de tool calling ni function calling en esta versión (el modelo base Qwen2.5 sí lo soporta en sus variantes instruct, pero este checkpoint es el preentrenado).
- No se declara soporte de agentes ni razonamiento multi-paso estructurado.
- No hay modo thinking, visión ni audio en esta versión.
- Ejecución sobre NPU Tensix mediante ttnn (`bfloat8_b`, `bfloat4_b`, layout TILE, memoria DRAM), con verificación de igualdad bit a bit tras el empaquetado.

## Casos de uso

- Experimentación con hardware Tenstorrent: validar el pipeline de cuantización BFP y el empaquetado de matrices en tt-metal/ttnn antes de desplegar modelos mayores o de producción en NPU Tensix.
- Investigación en cuantización block floating point: comparar la degradación KL de BFP8 (0,00178) frente a BFP4 (0,08835) para calibrar el compromiso entre tamaño y fidelidad en distintos tipos de capa.
- Generación de texto de dominio general en inglés: al ser un modelo preentrenado, sirve para completar prompts, generar documentación o producir texto sintético cuando no se requiere seguir instrucciones estrictas.
- Fine-tuning posterior sobre el checkpoint cuantizado o sobre el base para tareas específicas, usando esta versión como referencia de fidelidad numérica.
- Benchmarking de throughput y latencia en NPU Tensix: comparar BFP8 (17,15 GB) y BFP4 (13,76 GB) en el mismo hardware para decidir qué formato usar en un despliegue concreto.
- Evaluación de la degradación en tareas downstream: medir cómo afecta la cuantización BFP a tareas de razonamiento o código antes de adoptar el formato en un pipeline real.
- Docencia y demostraciones de cuantización orientada a aceleradores: ilustrar el flujo completo desde safetensors hasta tensor Tensix con los scripts incluidos.

## Benchmarks y rendimiento

La model card solo reporta métricas de fidelidad de cuantización (KL divergence frente a bf16), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Formatos | Tamaño empaquetado (GB) | KL media vs bf16 |
|---|---|---|---|
| BFP4 | MLP gate/up `bfloat4_b`; atención y MLP down `bfloat8_b`; resto bf16 | 13,756 | 0,08835 |
| BFP8 | Atención y MLP `bfloat8_b`; resto bf16 | 17,154 | 0,00178 |

KL medida sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el destino es NPU Tensix, no GPU. El peso empaquetado es de 17,15 GB (BFP8) y 13,76 GB (BFP4), más overhead de activaciones y caché KV.
- GPU recomendadas: no es el hardware objetivo. Para ejecución en GPU habría que reconvertir los pesos a bf16 o a un formato estándar (el código de ejemplo usa `transformers` con `dtype="bfloat16"` y `device_map="auto"`, lo que implica cargar el modelo en bf16 en memoria).
- ¿Cabe en GPU de consumo? En bf16, 14.770 millones de parámetros ocupan ~29,5 GB, por encima de una RTX 4090 (24 GB). La variante empaquetada BFP8 (17,15 GB) cabría en una RTX 4090 solo si el runtime soporta `bfloat8_b` de forma nativa, cosa que no ocurre en CUDA estándar; en la práctica requeriría offload o conversión.
- Opciones de despliegue: tt-metal/ttnn sobre NPU Tensix (objetivo principal), `transformers` para carga y prueba en GPU/CPU (conversión a bf16), y scripts `pack_tensix.py` / `verify_grid.py` para empaquetado y verificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8 | 14,77 B | no disponible (base: 32.768) | BFP8 / BFP4 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B (base) | 14,77 B | 32.768 (ampliable a 131.072) | bf16, fp16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct | 14,77 B | 32.768 (ampliable a 131.072) | bf16, fp16, GPTQ, AWQ | Apache 2.0 | Hugging Face |
| Versiones GGUF de Qwen2.5-14B (comunidad) | 14,77 B | 32.768 | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el destino de hardware (NPU Tensix) y el esquema de cuantización BFP, no la arquitectura ni el tamaño. Frente a las cuantizaciones GPTQ/AWQ/GGUF orientadas a GPU/CPU, esta versión no es portable a runtimes CUDA estándar sin reconversión.

## Limitaciones y advertencias

- Es un modelo preentrenado, no instruction-tuned: no sigue instrucciones de forma fiable y no debe usarse como asistente conversacional sin fine-tuning.
- La variante BFP4 introduce una degradación notable (KL 0,08835 frente a 0,00178 de BFP8); puede afectar a tareas sensibles a la precisión numérica.
- La model card declara solo inglés como idioma soportado, aunque el modelo base es multilingüe y las métricas KL incluyen coreano.
- Riesgo de alucinación y sesgos heredados del Qwen2.5-14B base, sin mitigaciones adicionales en esta versión.
- La cuantización está acoplada al hardware Tensix: los pesos no son directamente utilizables en GPU o CPU sin conversión a bf16, lo que anula la ventaja de tamaño.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` para los cambios respecto al modelo base.
- No se han publicado benchmarks de tareas downstream en la información disponible; la evaluación se limita a KL divergence.
- El repositorio ocupa 56 GB porque incluye ambas variantes (BFP4 y BFP8) y artefactos auxiliares; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 Technical Report: https://arxiv.org/abs/2407.10671
