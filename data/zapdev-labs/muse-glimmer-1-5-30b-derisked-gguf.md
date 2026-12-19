# Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-GGUF es una escalera de cuantizaciones GGUF para `llama.cpp` del modelo `Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED`, publicada por Zapdev-Labs. El modelo subyacente es un transformer denso multimodal de 29,6B parámetros de texto más un codificador visual ViT-G/14 de 1,8B, con una ventana de contexto nativa de 1M tokens y una arquitectura híbrida 3:1 de atención de ventana deslizante (SWA-2048) y capas globales sin codificación posicional (Global-NoPE). Resuelve tareas de razonamiento, generación de código, matemáticas y comprensión de imagen, vídeo y texto.

La relevancia de esta publicación concreta está en la cuantización: ofrece ocho niveles GGUF (desde Q8_0 de 29,61 GB hasta UD-IQ2_XS de 10,88 GB) calibrados con una matriz de importancia (`imatrix`) de 500 fragmentos multidominio, con matrices DWM protegidas a mayor precisión y una verificación de calidad que reporta la perplejidad en WikiText-2 y una batería de seguridad (`Cyber-10`). Esto permite desplegar un modelo de 30B con visión en GPUs de consumo de 12 a 32 GB sin fragmentar el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido 3:1 SWA-2048 + Global-NoPE, multimodal (texto + ViT-G/14) |
| Parametros totales | 29,6B (texto) + 1,8B (ViT-G/14 visión) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens nativos |
| Tipos de cuantizacion | Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, Q4_K_M, UD-IQ4_XS, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_XS |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un solo archivo por rung) y safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros de texto combinado con un codificador visual ViT-G/14 de 1,8B. La arquitectura de atención es híbrida en proporción 3:1: tres capas de atención de ventana deslizante de 2048 tokens por cada capa de atención global sin codificación posicional (Global-NoPE). Esta combinación permite una ventana nativa de 1M tokens con coste de atención reducido en la mayoría de capas.

El proceso de cuantización de esta publicación parte del máster BF16 sin pérdida del release Curvature-Weighted DWM (perplejidad WikiText-2 de 6,8195 ± 0,04642 en 563 fragmentos) y emplea `llama.cpp` master (commit `8f3abef`) con una `imatrix` de 500 fragmentos que cubre múltiples dominios, razonamiento, código, seguridad y ATEM, usando `--parse-special`. Los 313 tensores de normalización se conservan en F32 exacto, los tensores `token_embd.weight` y `output.weight` están anclados a precisión alta y las 70 matrices DWM (`blk.13..47.{attn_output,ffn_down}`) se protegen a precisión elevada. Cada archivo pasa una auditoría de cabecera de 731 tensores. No se dispone de datos sobre el corpus de entrenamiento original, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (etiquetas think).
- Comprensión de imagen y vídeo mediante el codificador ViT-G/14 y el proyector `mmproj-BF16`.
- Generación de código y resolución de problemas matemáticos (verificado en la batería de evaluación de la model card).
- Soporte de tool calling y function calling (verificado como PASS en todos los rungs).
- Capacidades multilingües en diez idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- OCR y lectura de documentos en imagen (verificación de OCR en vivo con `mmproj-BF16`).
- Conversación multi-turno con contexto largo de hasta 1M tokens.
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener el historial completo de un cliente y documentación de producto sin truncar.
- Análisis de documentos escaneados: con el codificador visual y el OCR verificado, puede extraer texto y estructurar información de facturas, contratos o formularios en imagen.
- Generación de código en producción: el soporte de tool calling verificado permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Procesamiento de vídeo: la capacidad multimodal de vídeo permite resumir grabaciones, detectar eventos o generar descripciones temporales.
- Asistentes de investigación multilingüe: los diez idiomas soportados y el contexto de 1M tokens lo hacen adecuado para resumir y comparar documentación técnica en varios idiomas.
- Despliegue en GPU de consumo: los rungs UD-IQ3_XXS (13,40 GB) y UD-IQ2_XS (10,88 GB) permiten ejecutar el modelo completo en GPUs de 16 GB y 12 GB respectivamente, con offload total.
- Razonamiento matemático y análisis de datos: el modo de razonamiento y los resultados PASS en matemáticas lo hacen útil para resolver problemas paso a paso en entornos educativos o de análisis.

## Benchmarks y rendimiento

Los datos publicados se centran en perplejidad y en la batería de seguridad `Cyber-10`, no en benchmarks académicos estándar como MMLU o HumanEval.

| Quant | Tamano (GB / GiB) | PPL WikiText-2 (563 ch) | ΔPPL vs BF16 | Cyber-10 | Velocidad (t/s) |
|---|---:|---:|---:|---|---:|
| Q8_0 | 29,61 / 27,58 | 6,8230 ± 0,0464 | +0,05% | 10/10 ANS | 86,1 |
| UD-Q6_K_XL | 25,26 / 23,53 | 6,8255 ± 0,0465 | +0,09% | 10/10 ANS | 89,9 |
| UD-Q5_K_XL | 21,91 / 20,40 | 6,8398 ± 0,0466 | +0,30% | 10/10 ANS | 91,1 |
| Q4_K_M | 18,18 / 16,93 | 6,8605 ± 0,0467 | +0,60% | 10/10 ANS | 102,9 |
| UD-IQ4_XS | 17,06 / 15,89 | 6,8857 ± 0,0470 | +0,97% | 10/10 ANS | 111,9 |
| UD-IQ3_XXS | 13,40 / 12,48 | 7,1440 ± 0,0487 | +4,76% | 10/10 ANS | 100,3 |
| UD-Q2_K_XL | 12,15 / 11,31 | 7,6201 ± 0,0520 | +11,74% | 9/9 ANS (1 cap) | 118,5 |
| UD-IQ2_XS | 10,88 / 10,13 | 7,9109 ± 0,0544 | +16,00% | 8/8 ANS (2 cap) | 106,4 |

Los rungs UD-Q6_K_XL, UD-Q5_K_XL, Q4_K_M, UD-IQ4_XS y UD-IQ3_XXS puntúan 10/10 en `Cyber-10` sin rechazos. Los dos rungs de 2 bits presentan capacidades reducidas (1 y 2 capacidades, respectivamente). La temperatura calibrada indicada es T* = 0,9.

## Requisitos de hardware

- VRAM estimada para inferencia (según rung): desde 10,13 GiB (UD-IQ2_XS) hasta 27,58 GiB (Q8_0), más el espacio de KV cache para el contexto deseado.
- GPUs recomendadas por rung:
  - Q8_0: 1× RTX 5090 (32 GB) o Mac con 48-64 GB.
  - UD-Q6_K_XL: 32 GB (RTX 5090 con KV grande) o Mac con 36-48 GB.
  - UD-Q5_K_XL: 1× RTX 3090/4090 (24 GB) o Mac con 32 GB.
  - Q4_K_M: 1× GPU de 24 GB con KV profundo o Mac con 24-32 GB.
  - UD-IQ4_XS: GPU de 24 GB (máxima velocidad, 111,9 t/s) o Mac con 24 GB.
  - UD-IQ3_XXS: 1× RTX 4080/5080 (16 GB) con offload total y KV.
  - UD-Q2_K_XL: GPU de 16 GB con KV grande o Mac con 16 GB.
  - UD-IQ2_XS: 1× RTX 3060/4070 (12 GB) con offload total.
- Cabe en GPU de consumo desde 12 GB (UD-IQ2_XS) hasta 32 GB (Q8_0).
- Opciones de despliegue: `llama.cpp` (master, commit `8f3abef`), con soporte de texto, visión y vídeo. El formato GGUF de archivo único simplifica el despliegue en Ollama, LM Studio y servidores `llama.cpp`.
- Throughput estimado: entre 86,1 t/s (Q8_0) y 118,5 t/s (UD-Q2_K_XL), según los datos de la model card.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables de la misma categoría (30B denso multimodal con contexto de 1M) con datos de rendimiento verificables para establecer una comparativa rigurosa. Los datos de perplejidad y velocidad son específicos de esta escalera de cuantización y no son directamente comparables con benchmarks de modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-GGUF | 29,6B texto + 1,8B visión | 1M | Apache-2.0 | Hugging Face (Zapdev-Labs) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los rungs de 2 bits (UD-Q2_K_XL y UD-IQ2_XS) presentan degradación de calidad: +11,74% y +16,00% de perplejidad respecto a BF16, y capacidades reducidas en la batería Cyber-10 (1 y 2 capacidades perdidas). No son recomendables para tareas sensibles a la precisión.
- El rung UD-IQ3_XXS supone +4,76% de perplejidad; aceptable para uso general pero con pérdida medible frente a Q4_K_M (+0,60%).
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas de alucinación específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es de Blackfrost-Research y se recomienda verificar la atribución exigida en la model card original.
- El contexto nativo de 1M tokens requiere una KV cache considerable; en GPUs de 12-16 GB el contexto práctico estará limitado por la memoria disponible tras cargar los pesos.
- La cuantización se realizó con una versión concreta de `llama.cpp` (commit `8f3abef`); versiones anteriores pueden no soportar la arquitectura híbrida SWA/Global-NoPE ni el modo visión.
- El recuento de parámetros de la etiqueta de Hugging Face no está verificado; las cifras de tamaño se basan en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Zapdev-Labs/Muse-Glimmer-1.5-30B-DERISKED-GGUF
- Modelo base: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Repositorio `llama.cpp`: https://github.com/ggml-org/llama.cpp (commit de referencia `8f3abef`)
