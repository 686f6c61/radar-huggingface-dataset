# Nolondil/Qwen3.5-4B-Abliterix-MTP-GGUF

## Resumen

Qwen3.5-4B-Abliterix-MTP-GGUF es una cuantización GGUF en Q4_0 de `wangzhang/Qwen3.5-4B-abliterated`, un derivado "abliterado" del modelo Qwen3.5-4B de 4B parámetros de Alibaba, que reduce los mecanismos de rechazo del modelo base para obtener respuestas más permisivas. El autor, Nolondil, ha reconstruido el checkpoint incorporando la cabeza de predicción multi-token (MTP) de 15 tensores BF16 extraída del Qwen3.5-4B oficial, que el checkpoint abliterado no incluía.

La relevancia de esta ficha reside en que consolida en un único archivo de 2,62 GB tanto los pesos cuantizados como la cabeza MTP, lo que habilita decodificación especulativa en dispositivos móviles sin necesidad de un archivo draft separado de 0,81 GB. Está orientado a inferencia en CPU móvil (PocketPal AI) y en `llama.cpp` de escritorio.

La arquitectura es híbrida con atención lineal y estado recurrente (SSM), sin parámetros activos indicados como MoE. El contexto, los idiomas y los datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y estado recurrente (tensores `attn_qkv`, `attn_gate`, `ssm_beta`, `ssm_alpha`) |
| Parámetros totales | ~4B (según nombre del modelo base; alcance no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (vocabulario de 248.320 tokens según la model card) |
| Tipos de cuantización | Q4_0 (cuantización i1/importance matrix); `blk.32.nextn.eh_proj.weight` en Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamaño del archivo | 2.624.235.680 bytes (~2,44 GiB) |
| Bloque_count | 33 (32 capas troncales + bloque MTP en `blk.32`) |
| nextn_predict_layers | 1 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, una arquitectura híbrida que combina capas de atención lineal con capas de estado recurrente (SSM), tal como evidencian los tensores `attn_qkv`, `attn_gate`, `ssm_beta` y `ssm_alpha`. Sobre ese modelo se aplicó el método Abliterix de `wangzhang/Qwen3.5-4B-abliterated`, que elimina selectivamente las direcciones de rechazo en los pesos; la divergencia KL reportada frente al modelo base es de 0,0065.

Nolondil ha reconstruido el checkpoint abliterado (que no contenía la cabeza MTP) insertando los 15 tensores `mtp.*` BF16 del Qwen3.5-4B oficial antes de la conversión a GGUF. El resultado tiene `qwen35.nextn_predict_layers = 1` y `qwen35.block_count = 33`, manteniendo el tensor `blk.32.nextn.eh_proj.weight` en Q8_0. Esta incrustación añade unos 86 MB frente a los 0,81 GB que ocuparía un archivo draft separado.

La cuantización se realizó con `llama.cpp` build `b12292` (commit `af6b5243d6871923dfecbe06814bd566d9dc383b`) y la matriz de importancia de `mradermacher/Qwen3.5-4B-abliterated-i1-GGUF`. Se eligió Q4_0 porque `llama.cpp` puede reempaquetarlo para los kernels CPU ARM dotprod e i8mm de dispositivos móviles. No hay información sobre volumen de tokens, composición del dataset ni RLHF/DPO.

## Capacidades

- Generación de texto conversacional en formato chat (tag `conversational`).
- Decodificación especulativa mediante la cabeza MTP incrustada (`--spec-type draft-mtp`).
- Inferencia en CPU móvil (PocketPal AI v1.25.1) y en `llama.cpp` de escritorio.
- Compatible con endpoints (`endpoints_compatible`).
- Comportamiento "abliterado": respuestas más permisivas al haberse reducido los mecanismos de rechazo.
- Razonamiento y código: no disponible de forma explícita en la información proporcionada.
- Multilingüismo: no disponible.
- Tool calling y agentes: no disponible.
- Visión y audio: descartados (checkpoint text-only según la model card).

## Casos de uso

- Asistente conversacional en dispositivo móvil: cargar el GGUF de 2,44 GiB en PocketPal AI y activar Speculative Decoding sin archivo draft separado, con el head MTP ya embebido.
- Decodificación especulativa en `llama.cpp` de escritorio: invocar `llama-cli -m ... --spec-type draft-mtp` para acelerar la generación con la cabeza MTP incrustada.
- Evaluación de recortes de seguridad: comparar el comportamiento del checkpoint abliterado frente al Qwen3.5-4B oficial en pruebas de rechazo y seguimiento de instrucciones.
- Prototipado offline en smartphones Android con kernels ARM dotprod/i8mm, aprovechando que Q4_0 es repackable por `llama.cpp`.
- Agentes ligeros conversacionales en entornos con restricciones de memoria (menos de 3 GiB de RAM para el modelo en disco).
- Inferencia sobre endpoints compatibles, dado el tag `endpoints_compatible`.
- Punto de partida para derivar cuantizaciones intermedias (Q5_K_M, Q6_K, Q8_0) usando la matriz de importancia ya referenciada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~2,6-3,2 GiB para inferencia en Q4_0 (archivo de 2,44 GiB más overhead de contexto y KV cache).
- GPU recomendadas: no disponibles; el modelo está optimizado para CPU ARM (dotprod/i8mm), no para GPU.
- Compatible con GPU de consumo (RTX 4090, etc.): sí, pero la cuantización y compatibilidad están pensadas para CPU móvil.
- Opciones de despliegue: `llama.cpp` (builds ≥ b12292, verificado en b13725), `llama.rn` 0.13.0-rc.11, PocketPal AI 1.25.1. Otras (vLLM, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Abliterix-MTP-GGUF (este) | ~4B | no disponible | Apache 2.0 | GGUF Q4_0 | Con MTP embebido, abliterado |
| wangzhang/Qwen3.5-4B-abliterated | ~4B | no disponible | Apache 2.0 (heredada) | safetensors | Sin cabeza MTP |
| Qwen/Qwen3.5-4B | ~4B | no disponible | Apache 2.0 | safetensors | Modelo oficial con MTP |
| mradermacher/Qwen3.5-4B-abliterated-i1-GGUF | ~4B | no disponible | Apache 2.0 (heredada) | GGUF i1 | Solo cuantización; fuente de la matriz de importancia |

## Limitaciones y advertencias

- La cuantización Q4_0 introduce pérdida de calidad en razonamiento y código frente a BF16/F16.
- El modelo está "abliterado": reduce los rechazos de contenido, lo cual puede derivar en respuestas más permisivas que las del Qwen3.5-4B oficial y aumenta el riesgo de contenido sensible; requiere auditoría en producción.
- Riesgo de alucinación propio de un modelo de 4B; no se han publicado evaluaciones de fidelidad.
- El recuento de parámetros (4B) procede del nombre del modelo y no está verificado por el autor del repositorio.
- Idiomas y longitud de contexto no disponibles en la información proporcionada.
- Compatibilidad con otras herramientas (vLLM, Ollama, TGI) no confirmada; puede requerir transformación del GGUF para motores no-`llama.cpp`.
- Licencia Apache 2.0 permite uso comercial, pero las obligaciones derivadas de modelos base y del método de abliteración deben revisarse caso por caso.
- Ha sido optimizado para CPU móvil; el rendimiento en GPU de escritorio no está caracterizado.
- La cabeza MTP incrustada añade ~86 MB; su uso en `llama.cpp` requiere el parámetro `--spec-type draft-mtp` para activar la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Nolondil/Qwen3.5-4B-Abliterix-MTP-GGUF
- Modelo base abliterado: https://huggingface.co/wangzhang/Qwen3.5-4B-abliterated
- Modelo oficial: https://huggingface.co/Qwen/Qwen3.5-4B
- Matriz de importancia: https://huggingface.co/mradermacher/Qwen3.5-4B-abliterated-i1-GGUF
- Repositorio de conversión: https://github.com/ggml-org/llama.cpp
