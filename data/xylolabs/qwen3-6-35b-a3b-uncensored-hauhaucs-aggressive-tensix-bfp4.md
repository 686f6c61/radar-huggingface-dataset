# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 es una cuantización en bloque de coma flotante (`bfloat4_b`, BFP4) del modelo HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive, que a su vez deriva de Qwen/Qwen3.6-35B-A3B. La ficha está publicada por Xylolabs, mientras que la model card atribuye la cuantización a `hletrd` y la orienta a aceleradores Tenstorrent Tensix (tt-metal, ttnn).

El modelo original es un transformer de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, con atención, Gated DeltaNet, expertos enrutados y expertos compartidos. Esta variante conserva únicamente la parte de texto (sin torre de visión ni capa MTP) y cuantiza a BFP4 las proyecciones de atención, Gated DeltaNet y expertos, manteniendo en `bf16` las puertas de expertos compartidos, `lm_head`, embeddings y normas.

Su relevancia es doble: por un lado, permite ejecutar un MoE de 35B en hardware Tenstorrent con un tamaño de pesos de 20,991 GB; por otro, la variante "Uncensored" elimina las capas de rechazo del modelo base, lo que interesa a quienes necesitan respuestas sin filtros editoriales, con las advertencias legales y de seguridad correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (atención + Gated DeltaNet + expertos enrutados y compartidos); etiqueta `qwen3_5_moe` |
| Parametros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block-floating-point) para atención, Gated DeltaNet, expertos enrutados y compartidos; `bf16` para puertas de expertos compartidos, `lm_head`, embeddings y normas |
| Idiomas soportados | No disponibles (la evaluación de precisión usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`), con mapa de cuantización en `quant4.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con atención y Gated DeltaNet (mecanismo de estado lineal con compuertas), combinado con expertos enrutados y expertos compartidos. El modelo base Qwen3.6-35B-A3B es de 35B parámetros totales con 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. Esta variante de Xylolabs elimina la torre de visión y la capa MTP (multi-token prediction) del modelo original, por lo que es estrictamente de texto.

La cuantización se realizó a partir del checkpoint de referencia `Q8_K_P` (`f12a584f`) del modelo HauhauCS, descomprimiendo y recuantizando en `bfloat4_b` las proyecciones de atención, Gated DeltaNet, expertos enrutados y expertos compartidos. Las puertas de expertos compartidos, `lm_head`, embeddings y normas se mantienen en `bf16` para preservar la precisión de las capas más sensibles. El mapa por proyección está documentado en `quant4.json`. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el proceso de ajuste (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional y de uso general en inglés y coreano (idiomas evaluados; el resto no está documentado).
- Razonamiento multi-paso y soporte de conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidad de mezcla de expertos con 3B parámetros activos, lo que reduce el coste computacional por token.
- Modo "uncensored": el modelo base HauhauCS Aggressive elimina rechazos editoriales, por lo que responde a peticiones que el modelo Qwen original rechazaría.
- No incluye visión ni audio: la torre de visión y la capa MTP han sido eliminadas en esta variante.
- No se documenta soporte explícito de tool calling ni de agentes en la información disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: el formato BFP4 y las etiquetas tt-metal/ttnn indican que el modelo está pensado para ejecutarse en NPUs Tensix (Blackhole, Wormhole), aprovechando el formato de bloque de coma flotante para reducir el ancho de banda de memoria.
- Investigación sobre cuantización BFP4: el modelo sirve como caso de estudio de cuantización block-floating-point en un MoE de 35B, con métricas de divergencia KL y top-1 frente al checkpoint `Q8_K_P` de referencia.
- Evaluación de modelos sin filtros editoriales: útil en investigación de seguridad, análisis de sesgos y estudios de alineación, donde se necesita comparar el comportamiento de un modelo sin capas de rechazo frente a su versión alineada.
- Generación de texto en inglés y coreano: la evaluación de precisión se realizó sobre 8.188 tokens en ambos idiomas, por lo que el modelo es adecuado para tareas de generación en esos idiomas.
- Despliegue en entornos con memoria limitada: con 20,991 GB de pesos en BFP4, el modelo cabe en aceleradores con menos memoria que un checkpoint en `bf16`, siempre que el runtime soporte `bfloat4_b`.
- Prototipado con `transformers`: la model card incluye un ejemplo de carga con `AutoModelForCausalLM.from_pretrained(..., dtype="bfloat16", device_map="auto")`, útil para validar el modelo en GPU antes de portarlo a Tensix.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al checkpoint `Q8_K_P` de referencia, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano de pesos | 20,991 GB |
| Divergencia KL media | 0,04970 |
| Acuerdo top-1 | 89,90% |
| Corpus de evaluacion | 8.188 tokens de texto en ingles y coreano |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB solo para pesos en BFP4; hay que sumar la caché KV y los buffers de activación, que dependen de la longitud de contexto (no documentada).
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño de pesos, cabría en GPUs con 24 GB o más (RTX 4090, A6000, L40S, A100 40/80 GB, H100) siempre que el runtime soporte `bfloat4_b`.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con margen ajustado; en GPUs de 16 GB no cabría en BFP4 sin cuantización adicional.
- Opciones de despliegue: `transformers` (ejemplo incluido en la model card); el destino principal es Tenstorrent Tensix mediante tt-metal/ttnn. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4 | 35B totales / 3B activos | No disponible | BFP4 (`bfloat4_b`) | Apache 2.0 | Hugging Face (1.136 descargas) |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos | No disponible | `Q8_K_P` (referencia) | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | Original (bf16/fp16) | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el nivel de cuantización y el público objetivo: la versión de Xylolabs está optimizada para Tensix y elimina visión y MTP, la de HauhauCS es la referencia sin filtros en `Q8_K_P`, y la de Qwen es el modelo original alineado.

## Limitaciones y advertencias

- La variante "Uncensored" elimina las capas de rechazo del modelo Qwen original; puede generar contenido dañino, ilegal o inseguro y no es apta para producción orientada al público sin filtros adicionales.
- La cuantización BFP4 introduce pérdida de precisión: 0,04970 de divergencia KL media y 89,90% de acuerdo top-1 frente a la referencia `Q8_K_P`, lo que puede degradar tareas sensibles a la precisión.
- No incluye torre de visión ni capa MTP: no admite entrada de imágenes ni decodificación especulativa multi-token.
- Idiomas soportados no documentados; la evaluación solo cubre inglés y coreano.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- El soporte de `bfloat4_b` depende del runtime; fuera de Tenstorrent Tensix puede requerir de-cuantización a `bf16`, anulando la ventaja de tamaño.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y no está verificado.
- La model card atribuye la cuantización a `hletrd` y declara que el proyecto no está afiliado a Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar que el modelo HauhauCS mantiene la misma licencia y que el uso comercial cumple sus términos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base (HauhauCS): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de referencia citado en la model card: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix
- `BENCHMARKS.md`: ./BENCHMARKS.md (relativo al repositorio)
- `quant4.json`: ./quant4.json (mapa de cuantización por proyección)
