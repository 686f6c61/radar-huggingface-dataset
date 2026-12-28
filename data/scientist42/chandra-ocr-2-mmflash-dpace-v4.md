# Scientist42/chandra-ocr-2-mmflash-dpace-v4

## Resumen

Chandra-OCR-2 MMFlash DPace v4 es un modelo *drafter* multimodal de difusión por bloques, desarrollado por el usuario Scientist42 sobre el modelo OCR `datalab-to/chandra-ocr-2`. No es un modelo OCR completo, sino un componente auxiliar diseñado para *speculative decoding* sin pérdidas: propone bloques de hasta 15 tokens en una única pasada paralela que el modelo objetivo verifica en un solo lote, con garantía matemática de salida idéntica (`TVD = 0`) a la del modelo objetivo.

El modelo deriva de `FSCCS/Qwen3.5-4B-MMFlash` (familia Qwen3) con 5 capas y 58 tensores canónicos de tipo `DFlashDraftModel`. Se entrenó mediante destilación *on-policy* en dos etapas sobre 2.400 rollouts reales de `chandra-ocr-2` (excluyendo OmniDocBench y olmOCR-bench), y está disponible en BF16 safetensors y GGUF Q4_0/Q8_0 para `llama.cpp`.

Su relevancia radica en que combina aceleración de inferencia OCR con decodificación especulativa *lossless*: acelera la generación de transcripciones sin alterar el resultado del modelo verificado, y añade cobertura específica para documentos en alemán, letra manuscrita, formularios y tablas HTML/LaTeX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal *block-diffusion drafter* (5 capas, `DFlashDraftModel`), derivada de Qwen3 |
| Parámetros totales | 537.427.200 (~537 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (la configuración de ejemplo de `llama-server` usa `-c 32768`) |
| Tipos de cuantización | BF16 safetensors, GGUF Q4_0 (299 MiB), GGUF Q8_0 (556 MiB) |
| Idiomas soportados | Alemán y inglés (según tags de la model card); otros idiomas no disponibles |
| Licencia | `other` (licencia personalizada; condiciones no detalladas) |
| Formato de pesos | `safetensors` (BF16, ~1,03 GiB) y GGUF (Q4_0, Q8_0) |

## Arquitectura y entrenamiento

La arquitectura es un *drafter* de difusión por bloques de 5 capas con 58 tensores canónicos, pensado para integrarse con el modelo objetivo `chandra-ocr-2` en esquema de decodificación especulativa. En cada ronda de verificación, el modelo propone K = 15 posiciones enmascaradas y las predice simultáneamente en una única pasada forward paralela, frente a las 15 pasadas seriales que exigiría un drafter autorregresivo. Esto reduce las lecturas de pesos desde VRAM a una sola por bloque.

El entrenamiento se realizó en dos etapas de destilación *on-policy* con 2.400 rollouts greedy reales generados por `chandra-ocr-2` congelado, procedentes de datasets públicos de OCR (incluyendo `fhswf/german_handwriting` y `lukbl/LaTeX-OCR-dataset`). No se emplearon datos sintéticos de respaldo y se excluyó deliberadamente OmniDocBench y olmOCR-bench para evitar contaminación en la evaluación. La versión v4 duplica las rollouts de v3 (1.200 → 2.400) y mejora la longitud media de bloque aceptado de 5,98 a 6,19 tokens por ronda. La decodificación resultante es *lossless*: la verificación con muestreo exacto por rechazo garantiza salida idéntica a la del modelo objetivo.

## Capacidades

- Propuesta de tokens OCR en bloques paralelos de hasta 15 tokens para *speculative decoding* sin pérdidas.
- Aceleración de transcripción de documentos con el modelo objetivo `chandra-ocr-2`.
- Cobertura específica de documentos en alemán, letra manuscrita, formularios, tablas HTML, expresiones matemáticas LaTeX y artículos en inglés.
- Integración con `llama.cpp` vía `--spec-type draft-dflash`.
- Compatible con `transformers`, TGI y endpoints de Hugging Face (`endpoints_compatible`).
- Modelo conversacional (`conversational`) con entrada imagen-texto (`image-text-to-text`).
- Modo GGUF de mayor precisión (Q8_0) con aceptación superior en ráfagas concurrentes.
- No soporta *tool calling* ni razonamiento agente por sí mismo: es un componente auxiliar del pipeline OCR.

## Casos de uso

- Digitalización masiva de archivos alemanes: el drafter eleva la longitud media de bloque aceptado en `+0,35` tokens/ronda sobre documentos alemanes, acelerando pipelines de digitalización de legado con el modelo objetivo.
- Reconocimiento de letra manuscrita y formularios: la mejora de `+0,35` en la longitud aceptada sobre *handwriting_forms* reduce el número de rondas de verificación por página.
- Extracción de tablas HTML a escala: la aceptación media de 8,60 tokens/ronda en `tables_html` acelera la conversión de páginas escaneadas a tablas estructuradas.
- Transcripción de matemáticas y artículos científicos: con 6,49 tokens/ronda aceptados en LaTeX y 6,64 en artículos ingleses, acelera flujos de ingestión de literatura científica.
- Servicios de OCR concurrentes: en ráfagas de 16 páginas simultáneas alcanza 784,75 tok/s con Q4_0 y 777,50 tok/s con Q8_0 (39,9 % de aceptación) en una RTX 3090.
- Colas de procesamiento continuo: con 32 clientes en cola sostiene 16,50 páginas/minuto sin purgas de KV cache.
- Integración en CI/CD o backends de `llama-server`: el drafter se declara con `--spec-type draft-dflash` y `--spec-draft-n-max 15`, encajando directamente en despliegues existentes basados en llama.cpp.

## Benchmarks y rendimiento

La model card no publica benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Reporta métricas propias de aceptación de longitudes de bloque (tokens/ronda) en cinco dominios OCR no vistos y rendimiento real en GGUF sobre una RTX 3090:

| Dominio OCR no visto | v3 (B=16) | v4 (B=16) | Delta B=16 |
|---|---:|---:|---:|
| Documentos alemanes | 3,7833 | 4,1333 | +0,3500 |
| Manuscrito y formularios | 4,7478 | 5,0957 | +0,3479 |
| Tablas HTML | 8,4250 | 8,6000 | +0,1750 |
| Matemáticas LaTeX | 6,3750 | 6,4875 | +0,1125 |
| Artículos en inglés | 6,5769 | 6,6442 | +0,0673 |
| Media macro (5 dominios) | 5,9816 | 6,1921 | +0,2105 |

| Carga de trabajo (RTX 3090, 24 GB) | v3-Q4_0 | v4-Q4_0 | v4-Q8_0 |
|---|---:|---:|---:|
| Página única hasta 8K tokens | 645,07 tok/s | 626,28 tok/s | 631,50 tok/s |
| Ráfaga concurrente de 16 páginas | 769,21 tok/s | 784,75 tok/s | 777,50 tok/s |
| Cola continua de 32 clientes | 915,81 tok/s | 861,04 tok/s | n/d |

En la carga de página única, v3 mantiene una ventaja del 2–3 %; v4 gana en ráfagas concurrentes y en aceptación con Q8_0 (39,92 % frente a 39,20 %).

## Requisitos de hardware

- VRAM del drafter: ~299 MiB en Q4_0, ~556 MiB en Q8_0 y ~1,03 GiB en BF16; el resto del presupuesto corresponde al modelo objetivo y al proyector multimodal.
- Verificado en una única RTX 3090 de 24 GB con `VmSwap = 0 kB`, ejecutando objetivo `chandra-ocr-2` Q8_0, mmproj F16 y drafter en paralelo.
- Recomendado para GPU con al menos 24 GB para el conjunto objetivo + drafter; GPUs de mayor capacidad (A100, H100, L40S) permiten mayor concurrencia con la misma configuración.
- Compatible con GPUs de consumo en cuantizaciones bajas del objetivo, aunque no se detalla en la información disponible qué GPUs concretas soportarían el pipeline completo.
- Opciones de despliegue: `llama.cpp`/`llama-server` (fórmula oficial con `--spec-type draft-dflash`), `transformers` y TGI.
- Throughput reportado en RTX 3090: 626–631 tok/s en página única, 777–785 tok/s en ráfaga de 16 páginas y 16,5 páginas/minuto con 32 clientes en cola.
- Latencia individual no reportada; el documento indica temporización completa de hasta 8.192 tokens por página con coincidencia SHA 5/5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chandra-OCR-2 MMFlash DPace v4 | 537 M | n/d | 6,19 tokens/ronda aceptados (media 5 dominios) | other | Hugging Face |
| Chandra-OCR-2 MMFlash DPace v3 | n/d | n/d | 5,98 tokens/ronda aceptados (media 5 dominios) | other | Hugging Face |
| `datalab-to/chandra-ocr-2` (objetivo) | n/d | n/d | n/d | n/d | Hugging Face |
| `FSCCS/Qwen3.5-4B-MMFlash` (base) | n/d (familia ~4B) | n/d | n/d | n/d | Hugging Face |

No hay datos públicos disponibles para comparar v4 con otros *drafters* de difusión por bloques.

## Limitaciones y advertencias

- El modelo no es un OCR autónomo: requiere `chandra-ocr-2` como verificador; su calidad final depende del objetivo.
- En página única y flujos de HTML/matemáticas en inglés v3 supera a v4 en 2–3 % de throughput; la model card recomienda mantener v3 para esos casos.
- Cobertura de idiomas declarada limitada a alemán e inglés; otros idiomas no están validados.
- La licencia `other` no detalla términos de uso comercial; hay que revisarla antes de producción.
- El entrenamiento excluye OmniDocBench y olmOCR-bench; no hay benchmarks académicos externos publicados.
- Riesgo de alucinación: la decodificación *lossless* garantiza salida idéntica al objetivo, por lo que el riesgo del drafter es nulo en salida, pero el objetivo sí puede alucinar contenido OCR.
- La cuantización Q4_0 reduce la aceptación en algunos dominios frente a Q8_0.
- La ventana de contexto efectiva depende del modelo objetivo y de la configuración de `llama-server` (`-c 32768` en el ejemplo).
- No se reportan sesgos demográficos o de idioma específicos del drafter en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v4
- Versión previa: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace-v3
- Modelo objetivo: `datalab-to/chandra-ocr-2`
- Modelo base: `FSCCS/Qwen3.5-4B-MMFlash`
- Datasets referenciados en el entrenamiento: `fhswf/german_handwriting`, `lukbl/LaTeX-OCR-dataset`
- Otros enlaces (papers, blogs, demos) no disponibles en la información proporcionada.
