# Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen2.5-14B-Instruct-1M, publicada por Xylolabs y optimizada específicamente para su despliegue en aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos del modelo base de Alibaba Qwen a formatos de bloque de coma flotante (block floating-point, BFP) que el hardware Tensix puede ejecutar de forma nativa: bfloat8_b y bfloat4_b.

El modelo base Qwen2.5-14B-Instruct-1M es un transformer denso de 14.000 millones de parámetros con una ventana de contexto extendida de hasta 1 millón de tokens, pensado para tareas de comprensión y generación de texto de contexto largo. La contribución de este repositorio es doble: por un lado, ofrece los pesos ya cuantizados en dos variantes (BFP8 y BFP4) con métricas de degradación medidas en términos de divergencia KL frente a BF16; por otro, incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) para llevar los pesos a la memoria de la NPU.

Es relevante para desarrolladores e investigadores que trabajen con hardware Tenstorrent y necesiten ejecutar un modelo de 14B con contexto muy largo sin depender de GPUs. El repositorio ocupa 56 GB e incluye ambas variantes de cuantización, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), pesos cuantizados en block floating-point para Tensix |
| Parametros totales | 14.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 1.000.000 de tokens (modelo base) |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP, resto bf16) y BFP4 (bfloat4_b en gate/up del MLP, bfloat8_b en atención y down del MLP, resto bf16) |
| Idiomas soportados | en (según model card); el modelo base Qwen2.5 soporta multilingüe, pero esta ficha declara solo inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tensores en block floating-point (bfloat8_b, bfloat4_b), más ficheros de índice y metadatos de cuantización (`quant4.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen2.5-14B-Instruct-1M: un transformer decoder-only denso con atención causal estándar, normalización RMSNorm, activación SwiGLU en el MLP y embeddings rotatorios (RoPE). El contexto de 1M tokens se consigue mediante técnicas de extensión de contexto descritas en el informe técnico Qwen2.5-1M (arXiv:2501.15383), que incluyen ajuste fino con datos de contexto largo y posiblemente mecanismos de atención eficiente. No se detalla en la información disponible la composición exacta del dataset de entrenamiento ni el número de tokens.

La innovación de este repositorio no está en el entrenamiento sino en la cuantización para hardware Tensix. Los pesos se convierten a formatos block floating-point (bfloat8_b y bfloat4_b), que agrupan bloques de valores compartiendo un exponente común y permiten aritmética de bajo coste en la NPU. La model card reporta la divergencia KL frente a BF16 sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano): 0,00197 para BFP8 y 0,07850 para BFP4. El tamaño empaquetado es de 17,154 GB para BFP8 y 13,756 GB para BFP4. No se menciona RLHF/DPO específico de esta conversión; se hereda el ajuste de instrucciones del modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés, con calidad cercana al modelo base en la variante BFP8 (KL de 0,002).
- Comprensión de contexto largo: ventana de hasta 1M tokens heredada del modelo base, adecuada para documentos extensos, libros o bases de código completas.
- Generación de código y matemáticas: capacidades propias de Qwen2.5-14B-Instruct, aunque la model card no las detalla explícitamente.
- Instrucciones multi-turno: el tokenizador y la plantilla de chat (`apply_chat_template`) se conservan del modelo base.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: la model card declara solo inglés, aunque el modelo base Qwen2.5 es multilingüe; la evaluación KL incluye coreano.
- Capacidad especial: ejecución nativa en NPU Tenstorrent Tensix mediante ttnn, con empaquetado de matrices a `bfloat8_b`/`bfloat4_b`.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal. Un equipo con una NPU Tensix puede cargar la variante BFP8 (17,154 GB) y ejecutar inferencia de un modelo de 14B sin GPU, usando `ttnn.as_tensor` con `ttnn.bfloat8_b` y `TILE_LAYOUT`.
- Procesamiento de documentos largos: gracias al contexto de 1M tokens, se puede resumir o extraer información de contratos, informes o libros completos en una sola pasada, siempre que el hardware soporte la memoria KV necesaria.
- Análisis de repositorios de código: ingestión de bases de código extensas para responder preguntas sobre arquitectura o dependencias, aprovechando la ventana extendida.
- Evaluación de cuantización en producción: la variante BFP4 (13,756 GB, KL 0,0785) sirve para medir el compromiso entre ahorro de memoria y degradación de calidad en tareas reales antes de adoptar BFP4 de forma general.
- Investigación en hardware alternativo: comparar latencia y throughput de un 14B en Tensix frente a GPU, usando los scripts `pack_tensix.py` y `verify_grid.py` para validar la integridad de los pesos empaquetados.
- Generación de texto asistida por instrucciones en entornos con restricciones de memoria: la variante BFP8 reduce el peso a 17,154 GB frente a los ~28 GB en BF16, lo que facilita su alojamiento en DRAM de la NPU.
- Fine-tuning o adaptación posterior: al estar en safetensors y licencia Apache 2.0, se puede partir de estos pesos para experimentos de ajuste, aunque la cuantización BFP complica el entrenamiento directo.

## Benchmarks y rendimiento

La model card solo reporta divergencia KL frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 | bfloat4_b en gate/up del MLP; bfloat8_b en atención y down del MLP; resto bf16 | 13,756 | 0,07850 |
| Xylolabs BFP8 | bfloat8_b en atención y MLP; resto bf16 | 17,154 | 0,00197 |

La KL se mide sobre 16.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 requiere 17,154 GB empaquetados; BFP4 requiere 13,756 GB. A esto hay que sumar la memoria para KV cache, que con contexto de 1M tokens puede ser muy elevada y no está cuantificada en la información disponible.
- GPU: no es el objetivo del repositorio; está pensado para NPU Tenstorrent Tensix. La carga en `transformers` con `dtype="bfloat16"` y `device_map="auto"` es posible, pero los tensores BFP no son estándar y pueden requerir conversión.
- Consumer GPU: no se documenta soporte; los formatos bfloat8_b/bfloat4_b son específicos de Tensix y no se ejecutan de forma nativa en GPU convencionales.
- Opciones de despliegue: ttnn (tt-metal) para Tensix; `transformers` para inspección o conversión; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación en dispositivo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix | 14B | 1M | BFP8 / BFP4 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen2.5-14B-Instruct-1M (base) | 14B | 1M | BF16 | Apache 2.0 | GPU/CPU |
| Versiones GGUF de Qwen2.5-14B-Instruct-1M | 14B | 1M | Q4_K_M, Q8_0, etc. | Apache 2.0 | CPU/GPU consumer |

La comparativa se limita al modelo base y a cuantizaciones estándar; no se dispone de datos de rendimiento de tareas para comparar directamente. La diferencia clave es el hardware objetivo y el formato block floating-point, no la arquitectura ni el tamaño.

## Limitaciones y advertencias

- La model card declara solo inglés como idioma soportado, aunque el modelo base es multilingüe; el uso en otros idiomas no está garantizado por el autor de la conversión.
- La variante BFP4 presenta una KL de 0,0785 frente a BF16, sustancialmente mayor que BFP8 (0,002); puede degradar la calidad en tareas sensibles.
- Los formatos bfloat8_b y bfloat4_b son específicos de Tensix; no son directamente ejecutables en GPU o CPU sin conversión, lo que limita la portabilidad.
- El contexto de 1M tokens implica un coste de memoria KV muy alto; no se documenta en la información disponible cómo gestionarlo en la NPU.
- Riesgo de alucinación inherente al modelo base Qwen2.5-14B-Instruct, no evaluado en esta conversión.
- No se documentan sesgos específicos de esta cuantización; se heredan los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero los scripts y cambios se documentan en `NOTICE`; conviene revisarlo antes de redistribuir.
- El repositorio ocupa 56 GB e incluye ambas variantes; la descarga selectiva por carpeta (`--include "bfp8/*"`) es necesaria para no bajar todo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Paper Qwen2.5-1M: https://arxiv.org/abs/2501.15383
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tenstorrent-Tensix/blob/main/LICENSE
