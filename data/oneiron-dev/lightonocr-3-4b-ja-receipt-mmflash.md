# oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash

## Resumen

LightOnOCR-3-4B-ja-receipt-MMFlash es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por Oneiron (`oneiron-dev`) para acelerar la inferencia del modelo OCR `oneiron-dev/LightOnOCR-3-4B-ja-receipt`, especializado en recibos e facturas japonesas. No es un modelo OCR autónomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, reduciendo el coste de decodificación sin alterar la precisión del resultado final.

Técnicamente se trata de un `DFlashDraftModel` de cinco capas con 58 tensores canónicos en BF16, empaquetado en un único `model.safetensors` de 1.074.860.544 bytes. Está entrenado *on-policy* dentro de vLLM sobre el modelo base `FSCCS/Qwen3.5-4B-MMFlash` y afinado para el modelo objetivo de Oneiron, con soporte para decodificación bajo esquema JSON estricto (`xgrammar`) y sin caché del procesador multimodal.

Su relevancia radica en las ganancias de velocidad medidas en una RTX 4090: entre 3,70x y 4,92x en régimen de concurrencia 1, y hasta 1,58x en lote 16, manteniendo la precisión estadísticamente equivalente al modelo sin borrador según pruebas de McNemar. Para pipelines de digitalización de recibos y facturas cualificadas japonesas (適格請求書) en producción, esto se traduce en reducciones de latencia de decodificación de hasta 10,64x.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlashDraftModel (borrador de decodificación especulativa, 5 capas) sobre base Qwen3.5 |
| Parámetros totales | 537.427.200 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos canónicos); el borrador puede cargarse con `"quantization": "fp8"`; el objetivo admite BF16, FP8 online y W4A16-g128 Marlin |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.074.860.544 bytes, sha256 prefijo `3d0f7bba02e4be80`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de cinco capas con 58 tensores canónicos en BF16. Se entrena *on-policy* dentro de vLLM contra el modelo objetivo `oneiron-dev/LightOnOCR-3-4B-ja-receipt` y su variante cuantizada `LightOnOCR-3-4B-ja-receipt-W4A16`, de modo que el borrador aprende a proponer tokens alineados con la distribución real del objetivo en las condiciones de servicio (esquema JSON estricto con `xgrammar`, sin caché del procesador multimodal, `--mm-processor-cache-gb 0`).

La innovación principal es la combinación de decodificación especulativa con el esquema `MMFlash` sobre un modelo multimodal Qwen3.5, permitiendo acelerar tanto la lectura de recibos retail japoneses en modo `2-View` como de facturas cualificadas en modo `1-View`. El borrador alcanza longitudes medias aceptadas (`tau`) de aproximadamente 9,3 a 9,6 tokens por paso, lo que explica las ganancias de throughput. Los datasets citados en la model card son `llm-jp/jawildtext` y `raihan-js/invoice-check-jp`.

## Capacidades

- Aceleración de decodificación especulativa para el modelo objetivo `LightOnOCR-3-4B-ja-receipt` y su variante W4A16.
- Extracción OCR estructurada de recibos retail japoneses en modo `2-View` (`JaWildText`).
- Extracción OCR estructurada de facturas cualificadas japonesas (適格請求書) en modo `1-View` (`BizDocVQA`).
- Decodificación bajo esquema JSON estricto mediante `xgrammar`.
- Compatibilidad con vLLM (backend `FLASH_ATTN` y `TRITON_ATTN`) y con `--async-scheduling`.
- Soporte de concurrencia en lote (`c = 1`, `c = 16`, `c = 24`).
- Idiomas: japonés e inglés.
- No es un modelo de propósito general: no genera texto libre, no razona de forma autónoma ni soporta tool calling fuera del pipeline OCR.

## Casos de uso

- Digitalización masiva de recibos retail japoneses: el borrador acelera el pipeline OCR de `LightOnOCR-3-4B-ja-receipt` de 0,4951 a 1,8337 rec/s en BF16 con `c = 1` (3,70x), lo que permite procesar lotes de tickets con la misma precisión (49,6% vs 49,8% ACR, McNemar p = 1,0).
- Procesamiento de facturas cualificadas (適格請求書) para contabilidad: en modo `1-View` sobre `BizDocVQA` alcanza 2,0415 rec/s en BF16 (3,84x) y 2,6192 rec/s con objetivo W4A16 (4,92x), manteniendo 100,0% de paridad exacta en los cuatro campos en BF16.
- Servicio de extracción de campos fiscales en tiempo real: con objetivo FP8 online y `TRITON_ATTN` llega a 2,1432 rec/s en `c = 1` y 4,2957 rec/s en `c = 16`, adecuado para APIs de digitalización con latencia interactiva.
- Despliegue en GPU de consumo: el borrador y el objetivo cuantizado W4A16 caben en una RTX 4090 (pico de VRAM medido en 22.598 MiB para la configuración BF16 completa), lo que permite montar un servicio OCR local sin infraestructura de datacenter.
- Procesamiento por lotes nocturno: en `c = 24` el objetivo W4A16 con borrador alcanza 3,9979 rec/s en recibos y 4,6833 rec/s en facturas, útil para rellenar colas de documentos acumulados.
- Validación de campos fiscales con Mod-9: en facturas cualificadas con objetivo W4A16 se obtiene 99,12% de paridad en `t_number` con 99,09% de validez NTA Mod-9 sobre 109/110 facturas, lo que permite integrar el resultado en flujos de verificación tributaria.
- Aceleración de pipelines existentes sin reentrenamiento: al ser un borrador enchufable en vLLM, se puede añadir a un despliegue ya operativo de `LightOnOCR-3-4B-ja-receipt` para reducir latencia de decodificación hasta 10,64x con el objetivo W4A16.

## Benchmarks y rendimiento

Certificación `JO-168-lo4b-w4a16-mmflash-v3b-heldout-cert`, una RTX 4090, esquema JSON estricto (`xgrammar`), `--no-enable-prefix-caching` y `--mm-processor-cache-gb 0` simétricos, decodificación greedy (`temperature = 0`).

### Recibos japoneses silvestres (`JaWildText TEST`, n = 500, `2-View`)

| Configuración | Parse OK | `c = 1` rec/s | vs BF16 | Decode ms (`ms/step`) | `c = 16` rec/s | `c = 24` rec/s | `tau` (`c = 1` / `c = 16`) | TEST ACR | Paridad 4 campos | VRAM pico MiB |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 sin borrador | 500/500 | 0,4951 | 1,00x | 1765,96 (9,83) | 2,8460 | — | 1,00 / 1,00 | 49,8% | control | 22598 |
| BF16 + borrador (`k = 15`, `FLASH_ATTN`) | 500/500 | 1,8337 | 3,70x | 283,73 (15,07) | 3,8471 | 3,8580 | 9,5327 / 9,6441 | 49,6% | 98,8% | no disponible |
| FP8 online + borrador (`TRITON_ATTN`) | no disponible | 2,1432 | 4,33x | 222,02 (11,89) | 4,2957 | 4,3092 | 9,5161 / no disponible | 50,0% | 89,8% | no disponible |
| W4A16-g128 Marlin + borrador (`FLASH_ATTN`) | no disponible | 2,3296 | 4,71x | 165,9 (8,81) | 3,9875 | 3,9979 | 9,4637 / 9,5775 | 49,2% | 89,0% | no disponible |

### Facturas cualificadas japonesas (`BizDocVQA`, n = 114, `1-View`)

| Configuración | `c = 1` rec/s | vs BF16 | `c = 16` rec/s | `tau` (`c = 1` / `c = 16`) | ACR | Paridad 4 campos |
|---|---:|---:|---:|---:|---:|---:|
| BF16 + borrador | 2,0415 | 3,84x | 4,4964 | 9,5621 / no disponible | 74,56% (85/114) | 100,0% |
| FP8 online + borrador | 2,3600 | 4,44x | 5,0298 | no disponible | 75,44% (86/114) | 99,12% |
| W4A16-g128 Marlin + borrador | 2,6192 | 4,92x | 4,6833 | 9,3062 / 9,6491 | 78,07% (89/114) | 96,49% |

Notas de significación estadística: en recibos BF16, McNemar p = 1,0 (1 victoria / 2 derrotas); en recibos FP8, p = 1,0; en recibos W4A16, p = 0,64761; en facturas BF16, 0 victorias / 0 derrotas; en facturas FP8, p = 1,0; en facturas W4A16, 4 victorias / 0 derrotas, p = 0,125.

## Requisitos de hardware

- VRAM estimada: la configuración completa BF16 (objetivo + borrador) mide un pico de 22.598 MiB en la certificación; las variantes FP8 online y W4A16 reducen el consumo del objetivo, aunque la model card no publica cifras de VRAM para esas configuraciones.
- GPU recomendadas: RTX 4090 (única GPU usada en la certificación). No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 con la configuración BF16 certificada; presumiblemente también en GPU con 24 GB o más usando objetivo cuantizado, aunque no está verificado en la model card.
- Opciones de despliegue: vLLM con backend `FLASH_ATTN` o `TRITON_ATTN`, `--async-scheduling`, `--no-enable-prefix-caching` y `--mm-processor-cache-gb 0`; el borrador se carga con `"quantization": "fp8"`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: `c = 1` entre 1,83 y 2,62 rec/s según objetivo; `c = 16` entre 3,85 y 5,03 rec/s; `c = 24` hasta 4,31 rec/s en recibos y 4,68 rec/s en facturas. Decodificación por paso entre 8,81 y 15,07 ms. TTFT de referencia 253,6 ms en BF16 sin borrador.

## Comparativa con modelos similares

No se dispone de información sobre otros borradores de decodificación especulativa comparables en la documentación proporcionada. La comparación más directa es contra el propio modelo objetivo sin borrador:

| Configuración | `c = 1` rec/s (recibos) | `c = 1` rec/s (facturas) | `c = 16` rec/s (recibos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `LightOnOCR-3-4B-ja-receipt` BF16 sin borrador | 0,4951 | 0,5319 | 2,8460 | no disponible | Hugging Face |
| `LightOnOCR-3-4B-ja-receipt` BF16 + este borrador | 1,8337 | 2,0415 | 3,8471 | Apache-2.0 (borrador) | Hugging Face |
| `LightOnOCR-3-4B-ja-receipt-W4A16` + este borrador | 2,3296 | 2,6192 | 3,9875 | Apache-2.0 (borrador) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo `oneiron-dev/LightOnOCR-3-4B-ja-receipt` o su variante W4A16 y un servidor vLLM compatible; no funciona como OCR por sí solo.
- Especializado exclusivamente en recibos y facturas japonesas; no cubre otros dominios documentales ni otros idiomas más allá de ja/en.
- Precisión absoluta moderada: ACR de 49,2-50,0% en recibos silvestres y 74,56-78,07% en facturas cualificadas; la paridad de cuatro campos baja al 89,0% en algunas configuraciones (recibos W4A16 y FP8 online).
- Dependencia de configuración: las ganancias se certificaron con `xgrammar`, `--no-enable-prefix-caching`, `--mm-processor-cache-gb 0` y `temperature = 0`; otros ajustes pueden alterar el rendimiento.
- Solo se ha validado en una RTX 4090; el comportamiento en A100, H100 u otras GPU no está documentado.
- Riesgo de alucinación en campos extraídos no verificado de forma independiente; se recomienda validación posterior (por ejemplo, comprobación Mod-9 en `t_number`, con 99,09% de validez reportada en la mejor configuración).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `FSCCS/Qwen3.5-4B-MMFlash` y el objetivo pueden tener condiciones propias que conviene revisar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-MMFlash
- Modelo objetivo: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt
- Modelo objetivo cuantizado: https://huggingface.co/oneiron-dev/LightOnOCR-3-4B-ja-receipt-W4A16
- Modelo base: https://huggingface.co/FSCCS/Qwen3.5-4B-MMFlash
- Sitio del autor: https://oneiron.dev
- Dataset citado: https://huggingface.co/datasets/llm-jp/jawildtext
- Dataset citado: https://huggingface.co/datasets/raihan-js/invoice-check-jp
