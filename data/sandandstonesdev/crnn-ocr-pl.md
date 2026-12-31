# sandandstonesdev/crnn-ocr-pl

## Resumen

crnn-ocr-pl es un reconocedor OCR de líneas de texto en polaco desarrollado por sandandstonesdev, orientado específicamente a impresos históricos del siglo XIX procedentes de colecciones digitalizadas como Polona. Se trata de una red convolucional recurrente (CRNN) con decodificación CTC, entrenada exclusivamente con datos sintéticos generados a partir de un corpus de n-gramas en dominio público renderizado con fuentes OFL y un pipeline de degradación controlado.

El modelo no funciona como OCR de página completa: está diseñado para integrarse en un pipeline en el que un detector de líneas y un módulo de dewarping preceden a la fase de reconocimiento. Con 7,27 millones de parámetros declarados en el Hub (3,64 M según la propia model card, discrepancia no resuelta por el autor) y un repositorio de unos 0,1 GB, es un modelo muy ligero que puede ejecutarse en GPU de consumo.

Su relevancia actual radica en el nicho que cubre: transcripción a gran escala de impresos polacos históricos con licencia MIT y pesos en safetensors. No obstante, la brecha entre su rendimiento en datos sintéticos (CER 0.0002) y en escaneos reales (CER 0.4578) es enorme, por lo que su uso en producción exige verificación humana o ajuste fino adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 7.273.646 según metadatos del Hub; 3,64 M según la model card (discrepancia no aclarada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de imagen a texto, no de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Polaco (pl) |
| Licencia | MIT |
| Formato de pesos | safetensors (`crnn/best.safetensors`, sha256 `0b2d0f16…`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN estándar: capas convolucionales para extracción de características visuales de la línea de texto, capas recurrentes para modelar la secuencia y una capa de salida CTC. Las imágenes de entrada son líneas en escala de grises con altura fija de 32 píxeles, ya detectadas y dewarped previamente. El alfabeto consta de 87 clases incluyendo el token blank (charset_sha `fda03835…`). La decodificación por defecto es greedy; el beam search CTC (k=10) está soportado pero no fue medido en la versión v14 y, en versiones anteriores, degradaba el rendimiento sobre escaneos reales fuera de distribución.

El entrenamiento se realizó de forma determinista (seed 21450) sobre el dataset sintético `sandandstonesdev/pl-lines-synth` v1.4a, generado mediante paseos de Markov sobre n-gramas extraídos de textos polacos en dominio público, renderizados con fuentes OFL y sometidos a un pipeline de degradación. El entorno de entrenamiento fue local: una NVIDIA GeForce GTX 1650 Ti con PyTorch 2.7.1+cu128 y CUDA. La model card declara explícitamente una laguna de trazabilidad (LUKA PROVENANCE): los ficheros run.json no registran el modelo de GPU ni las versiones de entorno, que se infieren del log de consola y de los metadatos del checkpoint. No hay indicios de RLHF, DPO ni ajuste por preferencias: es un modelo puramente supervisado con pérdida CTC.

## Capacidades

- Reconocimiento de texto impreso polaco línea a línea sobre imágenes previamente dewarped (altura 32, escala de grises).
- Decodificación CTC greedy (recomendada para escaneos reales) y beam search CTC (k=10).
- Integración en pipelines de digitalización de colecciones bibliotecarias como paso posterior a detección y dewarping de líneas.
- Salida orientada a transcripción fiel de época: no normaliza letras al alfabeto del modelo, lo que permite conservar grafías originales.
- Soporte multilingüe: no disponible; solo polaco.
- Tool calling / function calling: no disponible; no es un modelo generativo de propósito general.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Visión general: tampoco es un VLM; solo funciona sobre líneas de texto preprocesadas.

## Casos de uso

- Digitalización masiva de impresos polacos del siglo XIX: el modelo se insertaría como última etapa de un pipeline `detector de líneas → dewarping → CRNN`, transcribiendo cada línea recortada con decodificación greedy. Su ligereza permite procesar lotes grandes en una sola GPU de consumo.
- Integración en plataformas bibliotecarias como Polona: aplicable a transcripciones asistidas con verificación humana posterior, dado el alto CER sobre escaneos reales (0.4578 sobre B2), que actúa como filtro de candidatos más que como salida final.
- Generación de corpus de entrenamiento: las predicciones sobre escaneos degradados pueden usarse como pseudoetiquetas para iterar el ajuste fino con datos reales, cerrando la brecha de dominio.
- Evaluación comparativa frente a Tesseract: sirve como baseline reproducible (seed 21450, checkpoint con sha256) en estudios sobre OCR histórico polaco con licencia MIT.
- Investigación en reconocimiento con CTC: su pequeño tamaño (millones de parámetros, no miles de millones) lo hace útil para experimentar con arquitecturas CRNN y pipelines de datos sintéticos sin grandes presupuestos de cómputo.
- Procesamiento en entornos con GPU modesta: al entrenarse en una GTX 1650 Ti, puede desplegarse en estaciones de trabajo modestas para proyectos de digitalización local sin depender de la nube.
- Detección de artefactos de OCR: el estudio explícito de su "artefacto digital" (sustituciones letra→dígito) permite utilizarlo como caso de estudio en métricas de robustez.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente; `verified: false`):

| Benchmark | CER | Descripción |
|---|---|---|
| B1 — conjunto de validación (n=4541) | 0.0002 [0.0001, 0.0003] | Líneas sintéticas, decodificación greedy |
| B2 — Polona, escaneos históricos con GT final (n=99) | 0.4578 [0.3970, 0.5154] | Escaneos reales de impresos anteriores a 1929; resultado principal |
| B4 — referencia Tesseract (val, lang=pol, psm=7, n=4541) | 0.0197 [0.0183, 0.0210] | Punto de comparación sobre datos sintéticos |
| B5 — delta_cer (restorer Identity, n=500) | 0.0000 [0.0000, 0.0000] | Control de cero; CER de líneas degradadas: 0.3446 |

Notas del autor sobre B2: bootstrap iid per par [−0.1603, −0.0431] (sin cero, criterio de publicación cumplido) y bootstrap per página [−0.3871, +0.1027] (contiene cero; solo unas 5 páginas en el conjunto, potencia estadística limitada). Frente a la versión previa v1.0.3 (matching 99/99 par), mejora de −10,43 pp (0.5621 → 0.4578); 47 pares mejoraron, 47 empeoraron y 5 sin cambio. Cuatro pares de B2 fueron rechazados por el charset (é, », « ×2).

Artefacto digital conocido: las predicciones v14 sobre B2 contienen 402 dígitos donde el GT no tiene ninguno; 399 sustituciones letra→dígito (o→9 ×21, i→4 ×17, z→2 ×15, a→9 ×14, e→9 ×13). Coste del artefacto: +10,77 pp de CER. Los números contrafactuales no entran en la tabla principal.

## Requisitos de hardware

- VRAM: no se publican cifras. Con ~7,27 M de parámetros en FP32, los pesos ocupan aproximadamente 29 MB; en FP16, unos 15 MB. No requiere cuantización para caber en cualquier GPU.
- GPU recomendadas: el propio autor entrenó en una NVIDIA GeForce GTX 1650 Ti con 4 GB de VRAM, lo que indica que cabe en gamas muy bajas. Una RTX 4090, A100 o H100 serían sobredimensionadas salvo por el paralelismo de lotes.
- GPU de consumo: sí, en cualquier GPU con ≥4 GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El formato safetensors sugiere carga directa con PyTorch o un runtime propio del pipeline OCR.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / alcance | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| crnn-ocr-pl (v14) | CRNN + CTC | 3,64 M (card) / 7,27 M (Hub) | Línea de texto, polaco | CER 0.4578 en escaneos Polona; 0.0002 en sintético | MIT | Hugging Face |
| Tesseract (pol, psm=7) | Motor clásico (LSTM/híbrido) | No disponible | Página completa, multilingüe | CER 0.0197 en conjunto sintético de validación | Apache 2.0 | Disponible y muy extendido |
| Otros OCR históricos polacos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa de Tesseract frente a crnn-ocr-pl no es concluyente: el autor mide Tesseract solo en el conjunto sintético (0.0197 frente a 0.0002 del CRNN) y no sobre B2, por lo que no hay dato de Tesseract en escaneos reales para contraste.

## Limitaciones y advertencias

- Brecha de dominio severa: entrenamiento exclusivamente sintético. CER 0.0002 en validación frente a 0.4578 en escaneos reales de Polona. No ha visto escaneos reales durante el entrenamiento.
- Artefacto digital: tendencia sistemática a sustituir letras por dígitos (o→9, i→4, z→2), con un coste medido de +10,77 pp de CER en B2. Debe mitigarse con postproceso o ajuste fino.
- Fuera de alcance: segmentación y layout de páginas completas, escritura manuscrita, documentos contemporáneos, capturas de pantalla y cualquier idioma distinto del polaco.
- Caracteres fuera del alfabeto de entrenamiento (87 clases con blank) son rechazados en preprocesado; grafías de época como «, » o é no se normalizan.
- El beam search CTC no fue medido en v14 y en generaciones previas degradaba el rendimiento sobre escaneos fuera de distribución; se recomienda greedy.
- Licencia MIT: permite uso comercial, pero no exime de la verificación humana ante el alto CER en datos reales.
- Trazabilidad incompleta: el autor declara explícitamente que los ficheros run.json no almacenan entorno de ejecución; las declaraciones de GPU y CUDA se infieren de logs y metadatos.
- Discrepancia de tamaño: el Hub declara 7.273.646 parámetros y la model card 3,64 M; falta aclaración del autor.
- Potencia estadística de B2 limitada: solo ~5 páginas; el bootstrap por página incluye cero en el intervalo.
- Sin métricas de latencia o throughput publicadas, lo que complica dimensionar despliegues.

## Enlaces

- Hugging Face: https://huggingface.co/sandandstonesdev/crnn-ocr-pl
- Dataset de entrenamiento: https://huggingface.co/datasets/sandandstonesdev/pl-lines-synth
- Model card y evidencia de benchmark (RESULT.md citado en el repo): no disponible como enlace directo en la información proporcionada
- Paper: no disponible
- Demo: no disponible
