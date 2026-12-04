# Scientist42/chandra-ocr-2-mtp-dpace-v2

## Resumen

Chandra-OCR-2 MTP D-PACE v2 es una cabeza especulativa de decodificación Multi-Token Prediction (MTP) publicada por el usuario Scientist42 para acelerar el modelo OCR `datalab-to/chandra-ocr-2` de Datalab. No es un modelo completo, sino un conjunto de 15 tensores canónicos `mtp.*` (241.200.904 bytes) que se acoplan al modelo base congelado sin modificar sus pesos, de modo que la distribución de salida se mantiene idéntica a la decodificación estándar (rechazo por muestreo exacto, pérdida nula).

La propuesta técnica se apoya en tres piezas: un adaptador Zero-Init Residual LoRA (r=16, B=0) fusionado en los tensores MTP nativos, un objetivo de entrenamiento con ponderación por dependencia visual (KL entre predicción con imagen y predicción ciega, beta=2.0), rollout EAGLE-3 con pesos por paso (85 % del gradiente en K=2..5) y una pérdida de alineación de estados ocultos (SmoothL1 + coseno) anclada al paso 0 del modelo original.

Es relevante para quienes ya sirven chandra-ocr-2 en vLLM, SGLang o llama.cpp: el artefacto añade 0 bytes de VRAM adicional y mejora la longitud media de aceptación especulativa de 2,8984 a 2,9949 (K=4) en cinco dominios OCR no vistos durante el entrenamiento, sin regresiones reportadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza especulativa MTP (Multi-Token Prediction) sobre transformer multimodal OCR; 15 tensores `mtp.*` canónicos |
| Parametros totales | 241.200.904 bytes de tensores MTP (aprox. 241 MB en BF16/FP32 según empaquetado); el modelo base no se incluye |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `datalab-to/chandra-ocr-2`) |
| Tipos de cuantizacion | Pesos MTP en safetensors; conversión a GGUF para llama.cpp (`--mtp`); cuantizaciones del modelo base no especificadas |
| Idiomas soportados | No disponible |
| Licencia | AI Pubs Open RAIL-M (Modified), heredada del modelo base |
| Formato de pesos | safetensors (`model-mtp-dpace-v2.safetensors`), GGUF vía script de conversión |

## Arquitectura y entrenamiento

La cabeza MTP se construye sobre los tensores `mtp.*` nativos de chandra-ocr-2, que permanecen congelados (drift del objetivo del 0,00 %). El ajuste se realiza mediante un adaptador Zero-Init Residual LoRA con rango 16 e inicialización B=0, que se fusiona de vuelta en los 15 tensores canónicos; la verificación de fusión en FP32 reporta una diferencia absoluta máxima de 1,526e-05, por debajo del umbral de 1e-4. El resultado es un artefacto drop-in compatible con vLLM, SGLang y llama.cpp sin consumo extra de VRAM.

El objetivo de entrenamiento combina cuatro componentes: ponderación de tokens por dependencia visual (KL entre la distribución con imagen y la distribución ciega, beta=2.0), rollout EAGLE-3 con pesos por paso K=1..5 (85 % del gradiente concentrado en K=2..5), pérdida de alineación de características sobre estados ocultos (SmoothL1 + coseno) y un ancla KL al paso 0 del modelo stock. Los datos son exclusivamente OCR público: `fhswf/german_handwriting`, `naver-clova-ix/cord-v2`, `HuggingFaceM4/DocumentVQA`, `lukbl/LaTeX-OCR-dataset` y plantillas OCR sintéticas; OmniDocBench y olmOCR-bench se excluyeron explícitamente. El entrenamiento se realizó con el toolkit rooflab (`kits/training/train_chandra2_mtp_dpace_v2.py`).

## Capacidades

- Decodificación especulativa sin pérdida sobre chandra-ocr-2: la salida es idénticamente distribuida a la decodificación estándar gracias al rechazo por muestreo exacto.
- Aceleración de OCR en cinco dominios: formularios manuscritos, artículos en inglés, documentos en alemán, LaTeX matemático y tablas HTML.
- Integración drop-in en vLLM, SGLang y llama.cpp (este último mediante GGUF con flag `--mtp`).
- Cero VRAM adicional respecto al modelo stock, lo que permite desplegarlo en GPUs con memoria ajustada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No incorpora capacidades nuevas de generación, razonamiento o tool calling: hereda las del modelo base y solo acelera su inferencia.

## Casos de uso

- Digitalización masiva de formularios manuscritos: la cabeza eleva la longitud de aceptación de 2,7761 a 2,9158 en `handwriting_forms`, reduciendo pasos de decodificación en pipelines de captura de datos.
- Procesamiento de artículos académicos en inglés: con `en_papers` pasando de 2,8690 a 2,9993, acelera la extracción de texto y referencias en repositorios documentales.
- Gestión documental en alemán: mejora de 2,7126 a 2,8021 en `de_docs`, útil para archivos administrativos y expedientes empresariales.
- Conversión de fórmulas matemáticas a LaTeX: el dominio `math_latex` sube de 2,9853 a 3,0695, adecuado para entornos educativos y publicaciones científicas.
- Extracción de tablas a HTML: `tables_html` mejora de 3,1491 a 3,1878, aplicable a informes financieros y datos estructurados.
- Despliegue en GPUs de consumo: los scripts `vllm_launch_rtx3090.sh` y `sglang_launch_rtx3090.sh` permiten servir el modelo en RTX 3090 sin coste adicional de VRAM.
- Servicio OCR de bajo consumo energético: al reducir pasos de decodificación, disminuye el tiempo de GPU por página, lo que abarata el coste operativo en clústeres.

## Benchmarks y rendimiento

Resultados de longitud media de aceptación especulativa E[tau] a K=4 en cinco dominios OCR no vistos durante el entrenamiento:

| Dominio OCR no visto | Stock chandra-ocr-2 (K=4) | MTP v2 (K=4) | Delta | Gate |
|---|---:|---:|---:|---:|
| `handwriting_forms` | 2,7761 | 2,9158 | +0,1397 | PASS |
| `en_papers` | 2,8690 | 2,9993 | +0,1303 | PASS |
| `de_docs` | 2,7126 | 2,8021 | +0,0895 | PASS |
| `math_latex` | 2,9853 | 3,0695 | +0,0842 | PASS |
| `tables_html` | 3,1491 | 3,1878 | +0,0387 | PASS |
| Media (5 dominios) | 2,8984 | 2,9949 | +0,0965 | PASS_EXPORT_APPROVED |

La evolución por época fue monotónica: +0,0123, +0,0528, +0,0775, +0,0918 y +0,0965, sin regresiones. No se han publicado resultados de benchmarks de calidad OCR (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM adicional respecto al modelo base: 0 bytes (la cabeza se fusiona en los tensores MTP existentes).
- GPU recomendadas: RTX 3090 (scripts de lanzamiento incluidos para vLLM y SGLang) y A100 para máximo throughput en páginas completas.
- Cabe en GPU de consumo: sí, al menos en RTX 3090, siempre que el modelo base quepa en memoria.
- Opciones de despliegue: vLLM, SGLang y llama.cpp (GGUF con `--mtp`); el repositorio incluye scripts `repack_chandra2_mtp_v2.py`, `vllm_launch_rtx3090.sh`, `sglang_launch_rtx3090.sh` y `convert_llamacpp_gguf.sh`.
- Latencia y throughput: no disponibles de forma absoluta; la mejora relativa se refleja en la longitud de aceptación (2,8984 a 2,9949 de media).
- Variante alternativa: `Scientist42/chandra-ocr-2-mmflash-dpace` alcanza E[tau]=5,00 con B=16 a cambio de unos 1,0 GiB de VRAM extra.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | E[tau] K=4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Scientist42/chandra-ocr-2-mtp-dpace-v2 | Cabeza MTP especulativa | 241 MB de tensores MTP | No disponible | 2,9949 (media 5 dominios) | Open RAIL-M modificada | Hugging Face |
| datalab-to/chandra-ocr-2 (stock) | Modelo OCR multimodal | No disponible | No disponible | 2,8984 (media 5 dominios) | Open RAIL-M modificada | Hugging Face |
| Scientist42/chandra-ocr-2-mmflash-dpace | Cabeza especulativa con VRAM extra | No disponible | No disponible | 5,00 (B=16) | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar y repackear el modelo base `datalab-to/chandra-ocr-2` antes de servir.
- Solo acelera la decodificación; no mejora la calidad OCR intrínseca del modelo base.
- Los benchmarks reportados miden longitud de aceptación especulativa, no exactitud de transcripción.
- Sesgos conocidos: no disponibles; hereda los del modelo base y de los datasets OCR públicos empleados.
- Riesgo de alucinación: equivalente al del modelo base, ya que la distribución de salida se preserva por rechazo exacto.
- Limitaciones de idioma: no se especifican; los dominios entrenados cubren inglés, alemán, LaTeX y tablas, pero no hay lista formal de idiomas.
- Licencia Open RAIL-M modificada con restricciones de uso; es obligatorio verificar el cumplimiento de los términos upstream antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- El autor recomienda la variante mmflash-dpace si se dispone de ~1,0 GiB extra de VRAM para máximo throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scientist42/chandra-ocr-2-mtp-dpace-v2
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Variante mmflash: https://huggingface.co/Scientist42/chandra-ocr-2-mmflash-dpace
- Toolkit rooflab: https://github.com/scientist42-lab/rooflab
- Apoyo al autor: https://ko-fi.com/scientist42
