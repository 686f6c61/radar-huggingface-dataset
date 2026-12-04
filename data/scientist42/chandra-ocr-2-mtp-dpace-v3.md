# Scientist42/chandra-ocr-2-mtp-dpace-v3

## Resumen

Chandra-OCR-2 Native MTP D-PACE v3 es un conjunto de pesos sustitutorios para los 15 tensores nativos `mtp.*` del modelo de OCR `datalab-to/chandra-ocr-2`, desarrollado por el usuario Scientist42. No se trata de un modelo completo, sino de un drafter de decodificación especulativa (multi-token prediction, MTP) afinado para acelerar la inferencia del modelo base sin modificar sus pesos principales. El repositorio ocupa 0,2 GB y contiene únicamente los tensores MTP en BF16 (230 MiB).

El problema que resuelve es el coste de decodificación en tareas de OCR de alta concurrencia: al predecir varios tokens por paso y verificarlos contra el modelo congelado mediante rechazo exacto, incrementa la longitud media de aceptación (`E[tau]`) de 2,9355 a 3,8854 tokens por paso con `K=4` (y a 4,2580 con `K=5`) en cinco dominios OCR no vistos. El autor lo presenta como una mejora "sin pérdida" (0,00 % de deriva), ya que la verificación la realiza el modelo profesor original.

Es relevante porque no añade VRAM extra de servicio (0 B adicionales) y se integra directamente con vLLM y SGLang, incluyendo RadixAttention y prefix caching, lo que lo hace atractivo para despliegues de OCR por lotes en GPUs de consumo como la RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTP (multi-token prediction) como drafter de decodificacion especulativa sobre el transformer multimodal de chandra-ocr-2 |
| Parametros totales | no disponible (el repositorio solo contiene los 15 tensores `mtp.*`, 230 MiB en BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (valor de `--max-model-len` en el ejemplo de despliegue) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16) |
| Idiomas soportados | en, de, multilingual |
| Licencia | ai-pubs-open-rail-m-modified (AI Pubs Open RAIL-M Modified, de Datalab) |
| Formato de pesos | safetensors (`model-mtp-dpace-v3.safetensors`) con script de repack en Python |

## Arquitectura y entrenamiento

El modelo base `datalab-to/chandra-ocr-2` es un modelo de OCR multimodal; este repositorio sustituye exclusivamente sus 15 tensores nativos `mtp.*` por una versión afinada. El entrenamiento emplea autodestilación on-policy D-PACE con `K=5`, muestreo programado (`p_ss` de 0,30 a 0,80) y ponderación por dependencia visual, sobre 1.200 imágenes OCR públicas reales (1.200/1.200, sin datos sintéticos de respaldo). La verificación de objetivos la realiza el profesor congelado `datalab-to/chandra-ocr-2` mediante rechazo exacto, lo que garantiza que la salida final sea idéntica a la del modelo base.

La fusión de pesos se realiza en FP32 con tolerancia TF32 (`max_abs_diff = 1,717e-05`), reemplazando los tensores en su sitio (241.200.904 bytes). El entrenamiento y la auditoría se hicieron con el toolkit `rooflab` (script `kits/training/train_chandra2_mtp_dpace_v3.py`). La innovación principal es que el drafter no requiere VRAM adicional de servicio y se combina con RadixAttention y prefix caching de vLLM para maximizar el throughput en lotes.

## Capacidades

- Aceleración de decodificación especulativa para OCR: predice varios tokens por paso y los verifica con el modelo base.
- OCR multilingüe en inglés, alemán y otros idiomas (multilingual), incluyendo documentos, tablas HTML, fórmulas LaTeX y formularios manuscritos.
- Integración con vLLM (`--speculative-config '{"method":"mtp","num_speculative_tokens":4}'`) y SGLang.
- Compatibilidad con RadixAttention y prefix caching para cargas de alta concurrencia.
- Sin pérdida matemática: la verificación por rechazo exacto mantiene la salida del modelo base.
- No añade tool calling, agentes ni capacidades de razonamiento propias: hereda las del modelo base.
- No soporta visión ni audio por sí mismo; es un componente de aceleración, no un modelo independiente.

## Casos de uso

- Digitalización masiva de documentos: procesar lotes de PDFs e imágenes escaneadas con vLLM en modo `C=16`, alcanzando 55,09 páginas/min en una RTX 3090 con 322 J/página, útil para pipelines de ingesta documental.
- Extracción de tablas a HTML: el dominio `tables_html` muestra `E[tau]` de 4,70 con `K=5`, lo que acelera la conversión de tablas escaneadas a estructuras HTML en sistemas de contabilidad o auditoría.
- Reconocimiento de fórmulas matemáticas: el dominio `math_latex` alcanza 4,42 tokens/step con `K=5`, adecuado para digitalizar artículos científicos y apuntes con LaTeX.
- Procesamiento de formularios manuscritos: `handwriting_forms` con 3,98 tokens/step permite automatizar la lectura de formularios en entornos administrativos o sanitarios.
- OCR de documentación en alemán: `de_docs` con 3,88 tokens/step sirve para digitalizar expedientes y contratos en alemán en flujos de back office.
- Indexación de papers académicos: `en_papers` con 4,30 tokens/step acelera la extracción de texto de publicaciones para motores de búsqueda o RAG.
- Despliegue en GPUs de consumo: al no requerir VRAM extra de servicio, permite servir OCR en una única RTX 3090 con prefix caching y concurrencia moderada.

## Benchmarks y rendimiento

Longitud media de aceptación (`E[tau]`) en cinco dominios OCR no vistos:

| Dominio | Stock `mtp.*` (`K=4`) | MTP v3 (`K=4`) | Delta (`K=4`) | MTP v3 (`K=5`) |
|---|---:|---:|---:|---:|
| `de_docs` | 2,7140 | 3,5902 | +0,8762 | 3,8784 |
| `en_papers` | 2,9104 | 3,9331 | +1,0227 | 4,3041 |
| `handwriting_forms` | 2,8082 | 3,6764 | +0,8682 | 3,9812 |
| `math_latex` | 2,9257 | 4,0070 | +1,0813 | 4,4241 |
| `tables_html` | 3,3191 | 4,2203 | +0,9012 | 4,7021 |
| **Media (5/5)** | **2,9355** | **3,8854** | **+0,9499** | **4,2580** |

Escalado en vivo con vLLM 0.34.0 sobre RTX 3090 FE (24 GiB, sm_86, límite 300 W):

| Concurrencia | Páginas/min | Decode agregado (t/s) | TTFT p50 | ITL p50 | Latencia por página | Energía (J/página) |
|---:|---:|---:|---:|---:|---:|---:|
| C=1 | 7,38 | 144,5 | 769 ms | 6,39 ms | 8,39 s | 2.418 J |
| C=4 | 20,34 | 397,4 | 176 ms | 7,23 ms | 8,71 s | 878 J |
| C=8 | 38,15 | 720,0 | 379 ms | 8,07 ms | 10,23 s | 464 J |
| C=12 | 51,20 | 1.001,0 | 389 ms | 9,36 ms | 11,79 s | 346 J |
| C=16 | 55,09 | 1.075,6 | 680 ms | 12,10 ms | 15,27 s | 322 J |

Tasas de aceptación por posición en C=16: Pos1 93,0 %, Pos2 78,6 %, Pos3 68,0 %, Pos4 53,0 %. Nota de transparencia del autor: el barrido C=16 cicló 6 páginas OCR multidominio distintas con `--enable-prefix-caching`; el throughput de 1.075,6 tok/s corresponde a salida generada real, mientras que el prefix caching acelera el TTFT en páginas repetidas.

## Requisitos de hardware

- VRAM: 0 B adicionales de servicio respecto al modelo base; los pesos MTP sustituyen in situ los 15 tensores originales (241.200.904 bytes).
- GPU recomendada para las cifras publicadas: RTX 3090 FE (24 GiB GDDR6X, sm_86), con límite de potencia de 300 W.
- Cabe en GPU de consumo: sí, al menos en RTX 3090; no se han publicado pruebas en GPUs con menos VRAM.
- Opciones de despliegue: vLLM (0.34.0 en las pruebas) con `--speculative-config '{"method":"mtp","num_speculative_tokens":4}'`, `--enable-prefix-caching` y `--gpu-memory-utilization 0.88`; también se menciona SGLang.
- Flujo de instalación: descargar el modelo base, descargar este repositorio, ejecutar `repack_chandra2_mtp_v3.py` y servir el directorio repackado.
- Latencia y throughput: 7,38 páginas/min en C=1 hasta 55,09 páginas/min en C=16; decode agregado de 144,5 a 1.075,6 tok/s; energía por página de 2.418 J a 322 J.

## Comparativa con modelos similares

| Modelo | Tipo | VRAM extra | `E[tau]` media (`K=4`) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `Scientist42/chandra-ocr-2-mtp-dpace-v3` | Drafter MTP | 0 B | 3,8854 (K=4) / 4,2580 (K=5) | ai-pubs-open-rail-m-modified | Hugging Face |
| `Scientist42/chandra-ocr-2-mmflash-dpace-v3` | Drafter alternativo | no disponible | no disponible | no disponible | Hugging Face |
| `datalab-to/chandra-ocr-2` (stock) | Modelo OCR base | no aplica | 2,9355 (K=4) | AI Pubs Open RAIL-M Modified | Hugging Face |

El autor indica que la variante `mmflash` es preferible para latencia mínima por página en C=1..4, mientras que MTP v3 gana en concurrencia alta (C=8..16) y energía por página. No se han publicado comparaciones con otros modelos OCR en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base `datalab-to/chandra-ocr-2` y el script de repack para funcionar.
- Licencia AI Pubs Open RAIL-M Modified: es necesario verificar el cumplimiento de los términos upstream antes de un despliegue comercial.
- Las métricas de rendimiento se obtuvieron en una única RTX 3090 FE con vLLM 0.34.0; no hay datos en otras GPUs ni con otros backends.
- El barrido C=16 usó prefix caching con 6 páginas repetidas, por lo que el throughput agregado no refleja un escenario de páginas únicas.
- El autor no documenta sesgos, tasas de alucinación ni comportamiento en idiomas distintos de inglés y alemán.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-11-30; no hay validación independiente de los resultados.
- La etiqueta `license: other` en Hugging Face puede complicar la detección automática de licencia en pipelines de compliance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mtp-dpace-v3
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Variante mmflash: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v3
- Toolkit rooflab: https://github.com/scientist42-lab/rooflab
- Apoyo al autor: https://ko-fi.com/scientist42
