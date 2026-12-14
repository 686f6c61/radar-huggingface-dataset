# oneiron-dev/ocr-comparator

## Resumen

`ocr-comparator` es una biblioteca de verificación en Python y suite de benchmarks publicada por `oneiron-dev` bajo licencia Apache 2.0. No es un modelo con pesos propios: el repositorio contiene únicamente código y orquesta tres capas complementarias para auditar gráficos visuales en inglés y japonés (tarjetas, tablas, recibos y gráficos de barras) contra sus cifras de referencia antes de su publicación.

Su propuesta técnica combina una auditoría determinista de literales y unidades (detecta números ausentes, etiquetas intercambiadas, desajustes de alcance y unidades recíprocas contradictorias), una capa de geometría de barras leída directamente de píxeles PNG con una máscara denominada ETV-Mask, y una fusión en cascada sin ajuste que suma banderas duras con un gate visual rápido (`davanstrien/ocr-decision-0.8b`) y un lector multimodal de 4B (`Qwen/Qwen3.5-4B`).

El problema que aborda es concreto: los modelos visión-lenguaje de tamaño pequeño y medio copian la etiqueta impresa en lugar de medir la barra dibujada cuando ambas discrepan, un fallo conocido como secuestro de etiqueta. Los resultados publicados en el repositorio muestran que el sistema eleva la detección de barras fuera de escala del 0,0 % al 100,0 % y alcanza un AUROC de cascada de 0,9839 sobre un conjunto retenido de 448 PNG en inglés y japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: biblioteca de verificación y orquestación (sin pesos propios); combina auditoría determinista, geometría de píxeles PNG y modelos base |
| Parámetros totales | No disponible (el repositorio no contiene pesos; los modelos base usados son Qwen/Qwen3.5-4B y davanstrien/ocr-decision-0.8b) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (la evaluación publicada se ejecutó en BF16 con vLLM) |
| Idiomas soportados | Inglés (en) y japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (solo código; tamaño del repositorio 0,0 GB) |

## Arquitectura y entrenamiento

El sistema se organiza en tres capas que fallan de forma complementaria. La primera es una auditoría determinista de literales y unidades implementada en `deterministic_auditor.py` y `literal_metrics.py`, con comprobaciones de biblioteca estándar para números ausentes o sin tarjeta, pares etiqueta-valor intercambiados, desajustes entre el alcance agregado y el de ejemplo, y unidades recíprocas contradictorias como `ms/tok` frente a `tok/s`.

La segunda capa, en `visual_bar_geometry.py` y `etv_bench_mini.py`, mide longitudes de barras horizontales y verticales directamente sobre los píxeles del PNG sin consultar SVG, y aplica ETV-Mask para enmascarar las etiquetas de valor impresas, de modo que el modelo de visión lea la geometría de la barra contra el eje en lugar de copiar la cifra impresa. La tercera capa (`ocr_comparator.py`) realiza una fusión en cascada sin ajuste: las banderas duras deterministas y de geometría de píxeles se asignan a la banda superior de puntuación, mientras que el gate visual rápido y el lector multimodal de 4B, junto con el prompt desacoplado de etapa 3 `V7_Decoupled_FiveX_NoThink`, se asignan a la banda inferior.

No se dispone de datos sobre entrenamiento propio del sistema, ya que no entrena pesos: la evaluación publicada se ejecutó sobre un conjunto retenido e inmutable con semilla no vista (`n = 448` PNG, nombres ofuscados, sin solapamiento con las semillas de desarrollo) en una única RTX 4090 con vLLM en BF16, y las seis puertas de liberación conjuntivas preinscritas se superaron en la ejecución `JO-176b-ocr-comparator-v1-cert-r2-mel`.

## Capacidades

- Verificación de literales y unidades en gráficos visuales en inglés y japonés: detección de números ausentes o sin tarjeta, pares etiqueta-valor intercambiados, desajustes de alcance agregado frente a ejemplo y unidades recíprocas contradictorias.
- Medición de geometría de barras horizontales y verticales directamente desde píxeles PNG, sin acceso al SVG.
- Enmascaramiento de etiquetas impresas mediante ETV-Mask para evitar el secuestro de etiqueta en modelos visión-lenguaje.
- Fusión en cascada sin ajuste que combina banderas deterministas y de geometría con un gate visual rápido y un lector multimodal de 4B.
- Auditoría de tarjetas, tablas, recibos y gráficos de barras contra cifras de referencia.
- Soporte de dos idiomas: inglés y japonés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros modos especiales en la información disponible.

## Casos de uso

- Control de calidad de gráficos de barras antes de publicación: el sistema mide la longitud real de cada barra en el PNG y la compara con la etiqueta impresa, de modo que detecta barras fuera de escala que un VLM sin enmascarar dejaría pasar con un 0,0 % de detección.
- Auditoría de informes financieros y tarjetas fiscales en japonés e inglés: la capa determinista comprueba números ausentes, etiquetas intercambiadas y unidades contradictorias antes de que el documento salga a producción.
- Validación de tablas y recibos en pipelines de document AI: la auditoría de literales y unidades se ejecuta con la biblioteca estándar de Python, sin dependencias de modelo, lo que permite integrarla como paso previo en un pipeline de extracción documental.
- Gate de liberación en CI/CD para material visual: las seis puertas conjuntivas preinscritas y la salida estructurada (sin fallos de parseo JSON en las 448 imágenes evaluadas) permiten usar el sistema como comprobación bloqueante antes de publicar gráficos.
- Verificación de consistencia de unidades en documentación técnica: la detección de unidades recíprocas contradictorias como `ms/tok` frente a `tok/s` resulta útil en fichas técnicas y benchmarks publicados.
- Evaluación comparativa de lectores VLM: el repositorio incluye una suite de benchmarks (Suite B, Suite ETV y Suite ETV-Shifted) que permite medir la susceptibilidad a etiquetas numéricas (NLS) de otros modelos visión-lenguaje sobre el mismo conjunto de PNG.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto retenido `JO-176b` (`n = 448` PNG en inglés y japonés, una RTX 4090, vLLM BF16).

Suite B retenida (`n = 256`, 128 limpios / 128 con fallo):

| Sistema | AUROC | F1@0,50 | Precisión | Recall | FPR en limpios | Barras fuera de escala (/16) | Latencia / VRAM |
|---|---:|---:|---:|---:|---:|---:|---|
| ocr-comparator v1 Cascade | 0,9839 | 0,9723 | 0,984 | 0,9609 | 1,56 % (2/128) | 100,0 % (16/16) | 45,07 s total + 40,22 ms p50 |
| Qwen/Qwen3.5-4B Pixel-Hybrid | 0,9727 | 0,9723 | 0,984 | 0,9609 | 1,56 % (2/128) | 100,0 % (16/16) | 45,07 s total (vLLM BF16) |
| Qwen/Qwen3.5-4B Raw VLM | 0,9102 | 0,903 | 0,9817 | 0,8359 | 1,56 % (2/128) | 0,0 % (0/16) | 4... (dato truncado en la información disponible) |

Otros datos publicados:

| Medición | Resultado |
|---|---|
| Qwen/Qwen3.5-4B sin enmascarar, Suite B barras fuera de escala | 0,0 % (0/16) |
| Qwen/Qwen3.5-4B sin enmascarar, Suite ETV S2 (fallos solo de codificación) | 0,0 % (0/32), NLS 0,9812 |
| davanstrien/ocr-decision-0.8b, AUROC en fallos de etiqueta impresa (S1 vs S0 y S3 vs S0) | 1,0 |
| davanstrien/ocr-decision-0.8b, AUROC en Suite B off_scale_bar_chart | 0,5195 |
| davanstrien/ocr-decision-0.8b, AUROC en Suite ETV S2 vs S0 | 0,4585 |
| openbmb/MiniCPM-OCR-Jev, AUROC en Suite B off_scale_bar_chart | 0,3164 |
| openbmb/MiniCPM-OCR-Jev, AUROC en Suite ETV S2 vs S0 | 0,5068 |
| Qwen/Qwen3.5-4B con ETV-Mask, NLS en S2 | -0,0016 (frente a 0,9812 sin máscara) |
| Qwen/Qwen3.5-4B con ETV-Mask, recall S2 | 100,0 % (32/32), FPR S0 3,12 %, F1 0,9896 |
| Qwen/Qwen3.5-4B con ETV-Mask, gráficos horizontales y verticales con estilo desplazado | 100,0 % (16/16), FPR S0 0,0 %, F1 1,0 |

Tamaños de los conjuntos retenidos: Suite B `n = 256` (128 pares limpio/fallo en 8 plantillas, 45,07 s de tiempo de pared de Qwen3.5-4B, 0 fallos de parseo JSON); Suite ETV `n = 128` (32 gráficos base en inglés y japonés × 4 estados S0–S3, 43,07 s, 0 fallos de parseo); Suite ETV-Shifted `n = 64` (16 gráficos base, 8 horizontales y 8 verticales, con paletas y posición de ejes alteradas, 22,31 s, 0 fallos de parseo).

## Requisitos de hardware

- La evaluación publicada se ejecutó en una única RTX 4090 con vLLM en BF16.
- Tiempos de pared medidos en esa configuración: 45,07 s para Suite B (`n = 256`), 43,07 s para Suite ETV (`n = 128`) y 22,31 s para Suite ETV-Shifted (`n = 64`), con una latencia p50 de 40,22 ms en la cascada.
- VRAM estimada: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el único dato es que la RTX 4090 es suficiente para el lector de 4B en BF16 con vLLM.
- Opciones de despliegue: vLLM (usado en la evaluación); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Sistema | Tipo | Parámetros | Contexto | AUROC Suite B | Barras fuera de escala | Licencia |
|---|---|---|---:|---:|---:|---|
| ocr-comparator v1 Cascade | Biblioteca de verificación + modelos base | No aplica (usa Qwen3.5-4B y ocr-decision-0.8b) | No disponible | 0,9839 | 100,0 % (16/16) | Apache 2.0 |
| Qwen/Qwen3.5-4B Raw VLM | VLM multimodal | 4B | No disponible | 0,9102 | 0,0 % (0/16) | No disponible en la información proporcionada |
| davanstrien/ocr-decision-0.8b | Verificador visual pequeño | 0,8B | No disponible | No disponible (AUROC 0,5195 en off_scale_bar_chart) | No disponible | No disponible en la información proporcionada |
| openbmb/MiniCPM-OCR-Jev | Verificador OCR | No disponible | No disponible | No disponible (AUROC 0,3164 en off_scale_bar_chart) | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El repositorio contiene solo código (0,0 GB), no pesos de modelo: requiere descargar por separado `Qwen/Qwen3.5-4B` y `davanstrien/ocr-decision-0.8b` para ejecutar la cascada completa.
- Cobertura lingüística limitada a inglés y japonés; no se documenta soporte para otros idiomas.
- Los benchmarks publicados se limitan a gráficos de barras, tarjetas, tablas y recibos generados con plantillas; no se documenta su comportamiento sobre documentos reales escaneados o con ruido de captura.
- El sistema depende de la lectura de píxeles PNG para la geometría de barras, por lo que no cubre formatos vectoriales ni requiere SVG; no se documenta el comportamiento con imágenes comprimidas con pérdida o baja resolución.
- Riesgo de alucinación: no evaluado en la información disponible; el diseño mitiga el secuestro de etiqueta en el lector VLM mediante ETV-Mask, pero no se publican métricas de alucinación general.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 para el código del repositorio; las licencias de los modelos base deben verificarse por separado antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la información de benchmarks proviene únicamente de la model card del autor, sin replicación independiente documentada.
- La fila de latencia del sistema Raw VLM en la tabla de Suite B aparece truncada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oneiron-dev/ocr-comparator
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base davanstrien/ocr-decision-0.8b: https://huggingface.co/davanstrien/ocr-decision-0.8b
- Paper ETV-bench (arXiv:2612.08144): https://arxiv.org/abs/2612.08144
