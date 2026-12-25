# Scientist42/chandra-ocr-2-mmflash-dpace-v4

## Resumen

Chandra-OCR-2 MMFlash D-PACE v4 es un drafter especulativo multimodal de bloques (block-diffusion) para OCR de documentos, desarrollado por Scientist42 sobre el modelo docente `datalab-to/chandra-ocr-2` y la arquitectura base `FSCCS/Qwen3.5-4B-MMFlash` (familia Qwen3.5). No es un modelo OCR independiente: es un modelo auxiliar de 5 capas (58 tensores `DFlashDraftModel`) que acelera la decodificación especulativa sin pérdida (`TVD = 0`) del modelo objetivo en `llama.cpp`, proponiendo bloques completos de `B=16` tokens en un único forward pass paralelo sobre el vocabulario completo del objetivo.

Su relevancia radica en que mejora la tasa de aceptación del drafter en dominios OCR no vistos durante el entrenamiento (documentos en alemán, manuscritos, formularios, tablas HTML y matemáticas LaTeX) sin añadir VRAM respecto a versiones anteriores. El artefacto se distribuye en BF16 (`~1.03 GiB`) y en dos cuantizaciones GGUF (`Q4_0` de `299 MiB` y `Q8_0` de `556 MiB`), verificado en una RTX 3090 de 24 GB con hasta 8192 tokens de salida y contexto configurado de hasta 32768 (`-c 32768`, y hasta `196608` en modo multi-slot).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter multimodal DFlash de 5 capas con atención global completa (no SWA) y block-diffusion paralelo sobre vocabulario del objetivo; 58 tensores `DFlashDraftModel` |
| Parametros totales | No disponible de forma explícita; el checkpoint BF16 ocupa ~1,03 GiB |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32768 en el ejemplo de `llama-server`; soporta hasta 196608 en configuración multi-slot (`-np 16 -c 196608 --kv-unified`) |
| Tipos de cuantizacion | BF16, GGUF `Q4_0` (299 MiB) y GGUF `Q8_0` (556 MiB) |
| Idiomas soportados | Alemán (`de`) e inglés (`en`) según los tags |
| Licencia | `other` (el docente usa AI Pubs Open RAIL-M modificada; la base usa Apache 2.0) |
| Formato de pesos | `safetensors` (BF16) y GGUF (`Q4_0`, `Q8_0`) |

## Arquitectura y entrenamiento

El drafter es un modelo multimodal de difusión por bloques de 5 capas que sustituye el enfoque clásico de drafters autorregresivos secuenciales de 1 capa: en lugar de generar tokens uno a uno, propone un bloque completo de `B = 16` tokens (o `B = 8`) en una sola pasada paralela, siempre sobre el vocabulario completo del modelo objetivo. Se entrena mediante destilación on-policy en dos etapas sobre `2,400` rollouts reales de `chandra-ocr-2`, con `0` datos sintéticos de respaldo y excluyendo estrictamente `OmniDocBench` y `olmOCR-bench` del conjunto de entrenamiento. El conjunto de datos proviene de fuentes públicas: `fhswf/german_handwriting`, `lukbl/LaTeX-OCR-dataset`, `HuggingFaceM4/DocumentVQA`, `naver-clova-ix/cord-v2`, `naver-clova-ix/synthdog-en` y `HuggingFaceM4/the_cauldron`.

Entre las innovaciones técnicas destacan: un calendario dual de bloques (`75%` con `B=16`, `25%` con `B=8`), ponderación KL de dependencia visual MMFlash (`KL(p_vis || p_blind)`), ponderación de supervivencia D-PACE de AngelSpec (`ρ = 0.5`) y una LoRA residual de inicialización en cero (`r=32`, `B=0`) fusionada estáticamente en IEEE FP32 con `allow_tf32=False`. Al ser decodificación especulativa con verificación exacta por rechazo sobre pesos objetivo inalterados, la distribución de salida del objetivo se preserva con `0%` de pérdida de calidad (`TVD = 0`). La ecuación de speedup que guía el diseño es `S(K) = E[τ(K)] / (1 + (T_draft(B) + T_overhead) / T_verify(B))` con `B = K + 1`.

## Capacidades

- Aceleración de decodificación especulativa sin pérdida para OCR multimodal de documentos, con verificación exacta del objetivo (`TVD = 0`).
- Propuesta paralela de bloques de 16 tokens (una pasada forward sobre vocabulario completo) frente a drafters autorregresivos secuenciales.
- Soporte de OCR en documentos en alemán e inglés, incluyendo manuscritos, formularios, tablas HTML y matemáticas LaTeX.
- Integración con `llama.cpp` mediante `--spec-type draft-dflash` y gestión de caché KV cuantizada (`-ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0`).
- Compatibilidad declarada con servidores `llama-server` y con el formato `transformers`/`safetensors` para `vLLM`/`SGLang` (aunque solo los benchmarks en vivo se verificaron sobre GGUF).
- Funcionamiento en modo multi-cliente (`-np 16`, colas de 32 clientes) con `0` purgas de KV.
- Etiquetas `dflash`, `mmflash`, `d-pace`, `speculative-decoding`, `lossless` que indican la metodología y compatibilidad del drafter.

## Casos de uso

- OCR de documentos germanos y manuscritos en producción: el drafter eleva `E[τ]` en `de_docs` en `+0.3500` y en `handwriting_forms` en `+0.3479` a `B=16`, lo que acelera pipelines de digitalización de archivos alemanes o formularios manuscritos sin modificar el modelo objetivo.
- Procesamiento masivo de tablas HTML y fórmulas LaTeX: con `B=16` el drafter mejora `tables_html` en `+0.1750` y `math_latex` en `+0.1125`, útil en pipelines que extraen estructura de documentos técnicos o académicos.
- Servidores OCR multi-cliente: en configuración `-np 16 -c 196608 --kv-unified` con 32 clientes en cola, el drafter mantiene `16.50 pg/min` y `0` purgas de KV, adecuado para servicios de OCR con concurrencia alta y contexto largo compartido.
- Aceleración de cargas en ráfaga (burst): en modo `-np 16 bt96` con 16 páginas en paralelo alcanza `784.75 tok/s` con `Q4_0` y `777.50 tok/s` con `Q8_0`, útil para lotes de digitalización con muchas páginas simultáneas.
- Despliegue en estación de trabajo con Raspberry-class? No: en una RTX 3090 de 24 GB individual se procesan 5 páginas de 8K con `626–631 tok/s` (`Q4_0`/`Q8_0`), realista para pequeños clusters de una sola GPU.
- Investigación de decodificación especulativa: sirve como referencia reproducible (SHA-256 por artefacto, `rooflab` como marco de auditoría) para estudiar drafters de difusión por bloques frente a drafters AR secuenciales.

## Benchmarks y rendimiento

Evaluación out-of-distribution en 5 dominios OCR no vistos (5/5 dominios mejorados a `B=16`):

| Dominio OCR no visto | v3 (`B=16`) | v4 (`B=16`, 2 etapas) | Delta `B=16` | v3 (`B=8`) | v4 (`B=8`) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `de_docs` | 3,7833 | **4,1333** | **+0,3500** | 3,9194 | 3,9113 |
| `en_papers` | 6,5769 | **6,6442** | **+0,0673** | 5,0865 | **5,1442** |
| `handwriting_forms` | 4,7478 | **5,0957** | **+0,3479** | 4,4034 | **4,6429** |
| `math_latex` | 6,3750 | **6,4875** | **+0,1125** | 4,9441 | **5,0994** |
| `tables_html` | 8,4250 | **8,6000** | **+0,1750** | 6,0403 | **6,1210** |
| **Media macro (5 dominios)** | 5,9816 | **6,1921** | **+0,2105** | 4,8787 | **4,9838 (+0,1050)** |

Rendimiento en vivo sobre RTX 3090 24 GB, `max_tokens = 8192`, EOS real, `VmSwap = 0 kB`, 5/5 hash SHA-256 bit-exactos:

| Carga (RTX 3090 24 GB) | `v3-Q4_0` | `v4-Q4_0` | `v4-Q8_0` | Notas |
| :--- | ---: | ---: | ---: | :--- |
| `-np 1` 5 páginas 8K OCR (5/5 SHA exacto) | **645,07 tok/s** | 626,28 tok/s (-2,9%) | 631,50 tok/s (-2,1%) | v3 ligeramente mejor en HTML/math de una sola página |
| `-np 16 bt96` burst de 16 páginas | 769,21 tok/s (39,49% acc) | **784,75 tok/s** (39,20% acc) | **777,50 tok/s** (**39,92% acc**) | v4 gana en throughput burst y `Q8_0` en abandono |
| `-np 16 -c 196608 --kv-unified` cola 32 clientes | **915,81 tok/s** (16,47 pg/min) | 861,04 tok/s (16,50 pg/min) | n/a | 0 purgas KV; v4 fuerte en DE/manuscritos |

## Requisitos de hardware

- VRAM del drafter: `~1,03 GiB` en BF16 (`model.safetensors`); `299 MiB` en GGUF `Q4_0`; `556 MiB` en GGUF `Q8_0`. Se suma a la VRAM del modelo objetivo `chandra-ocr-2` cargado en la misma GPU.
- GPU de referencia: los benchmarks vivos se validaron en una RTX 3090 de 24 GB, cabiendo drafter + objetivo + `mmproj` con `-ngl 99 -ngld 99` y caché KV cuantizada (`-ctk q8_0 -ctv q8_0 -ctkd q8_0 -ctvd q8_0`).
- Cabe en GPU de consumo alta gama: sí, en una RTX 3090 (24 GB) es operativo tanto a `-np 1` como a `-np 16`; no se han publicado medidas en GPUs de menos VRAM (RTX 4090, 4080, etc.).
- Opciones de despliegue: en `llama.cpp`/`llama-server` con `--spec-type draft-dflash --spec-draft-n-max 15`; el BF16 `safetensors` se ofrece para `transformers`, `vLLM` y `SGLang` (aunque no hay cifras de throughput en vivo para estos dos últimos).
- Latencia y throughput estimados: `626–631 tok/s` en 5 páginas de 8K a `-np 1`; `~780 tok/s` en burst de 16 páginas; `~861 tok/s` (`16,50 pg/min`) en cola de 32 clientes con contexto `196608`.
- Ventana de contexto recomendada: 32768 tokens en el ejemplo oficial; para peticiones individuales por encima de 16384 tokens se recomienda usar ventana KV limitada solo para el drafter.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento OCR OOD (media macro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Scientist42/chandra-ocr-2-mmflash-dpace-v4` | Drafter block-diffusion 5 capas | Hasta 196608 multi-slot | 6,1921 (`B=16`); 4,9838 (`B=8`) | other | Hugging Face (este modelo) |
| `Scientist42/chandra-ocr-2-mmflash-dpace-v3` | Drafter block-diffusion (versión previa) | No disponible | 5,9816 (`B=16`); 4,8787 (`B=8`) | other | Hugging Face (enlazado desde la model card) |
| `datalab-to/chandra-ocr-2` | Modelo objetivo OCR (docente) | No disponible | No aplica (es el objetivo) | AI Pubs Open RAIL-M (Modified) | Hugging Face |
| `FSCCS/Qwen3.5-4B-MMFlash` | Base multimodal Qwen3.5 de 4B | No disponible | No aplica (es la base) | Apache 2.0 | Hugging Face |

Los únicos puntos de comparación directa publicados son v3 frente a v4; no hay cifras públicas de alternativas como drafters autorregresivos secuenciales comparables en la información disponible.

## Limitaciones y advertencias

- No es un modelo OCR autónomo: necesita el modelo objetivo `chandra-ocr-2` y su `mmproj`; usarlo solo no produce transcripciones.
- Verificación en vivo solo en GGUF: los números sobre RTX 3090 se obtuvieron con un fork de `llama.cpp` del autor (con inyección de visión M-RoPE 1D Wave-121); no hay cifras publicadas de `vLLM`/`SGLang` en vivo para el BF16.
- Contexto largo (>16K por petición): las 5 capas del drafter usan atención global completa (no SWA), por lo que a partir de 16384 tokens por petición el coste del drafter crece; se recomienda ventana KV limitada al drafter.
- Dominio limitado: los tags indican `de` y `en`; los benchmarks cubren solo OCR de documentos en esos idiomas.
- Regresión en `-np 1`: v4 es hasta un 2,9% más lento que v3 en el caso de una página 8K en streaming individual; para cargas HTML/math de una sola página en inglés, la model card recomienda v3.
- Licencia `other` combinada: el docente usa AI Pubs Open RAIL-M (modificada) con restricciones de uso de IA; la base es Apache 2.0. El conjunto es de cumplimiento no estándar, con implicaciones para uso comercial.
- Riesgo de alucinación y sesgos: no hay estudios publicados en la información disponible sobre sesgos culturales o de idioma del drafter; la verificación exacta del objetivo preserva la distribución del objetivo, por lo que la calidad final depende de la del docente.
- Disponibilidad temprana: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, su creado y actualizado son del mismo minuto; el ecosistema y la comunidad aún no han validado la reproducibilidad de forma independiente.
- Dependencia de un fork de `llama.cpp`: el soporte de `--spec-type draft-dflash` y la inyección de visión M-RoPE 1D no forman parte necesariamente de `llama.cpp` upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v4
- Versión previa (v3): https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v3
- Marco de auditoría `rooflab`: https://github.com/scientist42-lab/rooflab
- Modelo objetivo (docente): https://huggingface.co/datalab-to/chandra-ocr-2
- Modelo base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
