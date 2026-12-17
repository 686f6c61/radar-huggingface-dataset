# tgeng7/VoidInput-Qwen3-0.6B-LiteRT

## Resumen

VoidInput-Qwen3-0.6B-LiteRT es una exportación a formato LiteRT (`.tflite`) del modelo Qwen3-0.6B de Alibaba, realizada por el usuario tgeng7 y orientada a la inferencia en dispositivo (on-device) sobre Android, específicamente en el Pixel 11 con Google Tensor G6. El modelo está adaptado para VoidInput (忘筌), un sistema de decisión de logprob directo para entrada de texto en chino (IME), con soporte para auditoría de sorpresa en una sola pasada y puntuación de prefijos KV compartidos sin copias.

La arquitectura subyacente es un transformer de 28 capas (Qwen3-0.6B) con 0,6 mil millones de parámetros, exportado con cuantización `dynamic_wi8_afp32` (pesos int8, cómputo dinámico int8×fp32). El paquete se divide en tres ficheros: el transformer principal (~583 MB), un embedder externo de tokens (~152 MB) y un fichero auxiliar con RoPE exacto y máscara causal (~93 KB), sumando aproximadamente 747 MB.

Su relevancia radica en que demuestra una vía práctica para desplegar un modelo de lenguaje de 0,6B en hardware móvil con un contexto de caché de 1280 tokens, manteniendo paridad de ranking con PyTorch FP32 en tareas de desambiguación de homófonos chinos y búsqueda por haz fonética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B, 28 capas) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1280 tokens de caché KV (prefill de 128 tokens por pasada) |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (int8 pesos, cómputo dinámico int8×fp32) |
| Idiomas soportados | No disponibles (el modelo base Qwen3-0.6B soporta multilingüe; la ficha no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT (`.tflite`) |

## Arquitectura y entrenamiento

El modelo es una exportación del Qwen3-0.6B de Alibaba, un transformer de 28 capas con 0,6 mil millones de parámetros. La exportación a LiteRT se realizó con la extensión `Qwen3System1Extension` de VoidInput, que permite que la función `prefill_128` devuelva logits completos por token (`[1, 128, 151936]`) junto con slices KV divididos (`kv_slice_k_*` / `kv_slice_v_*`). Esto habilita la auditoría de sorpresa de Stage-1 en una sola pasada (`AuditSpans`) y la puntuación de prefijos KV compartidos sin copias.

El paquete separa el embedder de tokens en un fichero externo (`embedder_quantized.tflite`, ~152 MB) con funciones `decode_embedder` y `prefill_embedder_128`. El fichero auxiliar (`auxiliary.tflite`, 93 KB) contiene RoPE exacto (`prefill_rope_128` / `decode_rope`), máscara causal dividida y helpers de actualización de caché. La cuantización `dynamic_wi8_afp32` usa pesos int8 con cómputo dinámico int8×fp32, logrando ~747 MB totales. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3-0.6B.
- Decisión de logprob directo para entrada de texto en chino (IME), con desambiguación de homófonos.
- Auditoría de sorpresa en una sola pasada mediante `AuditSpans`.
- Puntuación de prefijos KV compartidos sin copias (zero-copy).
- Búsqueda por haz fonética (verificada con el poema《悯农》).
- Prefill de 128 tokens por pasada con logits completos por token.
- Decodificación con caché KV de hasta 1280 tokens.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el modelo base Qwen3-0.6B es multilingüe, pero la ficha no lo detalla).
- Capacidades especiales: modo thinking no disponible; visión no disponible; audio no disponible.

## Casos de uso

- Entrada de texto en chino en Android (IME): el modelo actúa como motor de decisión de logprob directo para VoidInput, desambiguando homófonos y seleccionando candidatos en tiempo real gracias a su caché KV de 1280 tokens y prefill de 128 tokens por pasada.
- Desambiguación de homófonos chinos: la paridad de ranking verificada con PyTorch FP32 permite usar el modelo para seleccionar el carácter correcto en contextos ambiguos, integrándose en pipelines de teclado predictivo.
- Búsqueda por haz fonética: el modelo soporta búsqueda por haz sobre secuencias fonéticas (verificado con《悯农》), útil para reconocimiento de voz a texto o corrección fonética.
- Auditoría de sorpresa en una sola pasada: `AuditSpans` permite puntuar la sorpresa de cada token en una única pasada, útil para detección de anomalías en texto o evaluación de calidad de generación.
- Puntuación de prefijos KV compartidos: la capacidad zero-copy permite reutilizar prefijos KV entre consultas, adecuada para sistemas de autocompletado con contexto compartido.
- Inferencia on-device en Pixel 11 (Tensor G6): el paquete `.tflite` está estructurado para compilación AOT en Tensor G6, permitiendo ejecutar el modelo localmente sin conexión en dispositivos móviles.
- Prototipado de IME en chino: el tokenizador BPE byte-level de Qwen3 y el config incluidos facilitan la integración en prototipos de entrada de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la paridad de ranking del 100% con PyTorch FP32 `Qwen/Qwen3-0.6B` en desambiguación de homófonos chinos y búsqueda por haz fonética del poema《悯农》.

## Requisitos de hardware

- VRAM estimada para inferencia: ~747 MB totales en formato `dynamic_wi8_afp32` (583 MB transformer + 152 MB embedder + 93 KB auxiliar).
- GPU recomendadas: Google Tensor G6 (Pixel 11) para compilación AOT; no se especifican otras GPU.
- Cabe en consumer GPU: sí, por tamaño (~747 MB), aunque el formato `.tflite` está orientado a LiteRT en Android, no a GPU de escritorio.
- Opciones de despliegue: LiteRT (`.tflite`) en Android; compilación AOT offline para Tensor G6 mediante `litert_plugin_compiler.tar.gz` del Google Tensor SDK Beta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoidInput-Qwen3-0.6B-LiteRT | 0,6B | 1280 tokens (caché KV) | LiteRT (`.tflite`) | Apache-2.0 | Hugging Face (tgeng7) |
| Qwen/Qwen3-0.6B | 0,6B | No disponible en la ficha | Safetensors (PyTorch) | Apache-2.0 | Hugging Face (Qwen) |
| Alternativas de 0,6B en LiteRT | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base Qwen/Qwen3-0.6B es la referencia directa; la exportación LiteRT añade el formato `.tflite`, la separación de embedder y la extensión `Qwen3System1Extension` para decisión de logprob y auditoría de sorpresa. No se dispone de información sobre otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente al modelo base Qwen3-0.6B; no se reportan evaluaciones específicas.
- Limitaciones de contexto: caché KV limitada a 1280 tokens y prefill de 128 tokens por pasada; contextos más largos requieren múltiples pasadas.
- Limitaciones de idioma: la ficha no detalla los idiomas soportados; el modelo está optimizado para chino (IME) aunque el base Qwen3-0.6B es multilingüe.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución; derivado de Qwen/Qwen3-0.6B.
- Caveat de producción: el `.tflite` está sin compilar (uncompiled) y requiere `litert_plugin_compiler.tar.gz` del Google Tensor SDK Beta para compilación AOT en Tensor G6; el estado es "ready for on-device LiteRT testing".
- El paquete está orientado a Android/Pixel 11 con Tensor G6; no se garantiza funcionamiento en otros dispositivos o plataformas.
- No se reportan datos de entrenamiento, dataset ni proceso de alineación (RLHF/DPO) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tgeng7/VoidInput-Qwen3-0.6B-LiteRT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
