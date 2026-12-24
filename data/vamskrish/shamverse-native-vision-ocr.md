# vamskrish/shamverse-native-vision-ocr

## Resumen

ShamVerse Native Vision/OCR es un repositorio de investigación publicado por Vamshi Krishna Adam (investigador independiente) bajo el paraguas del proyecto ShamVerse. No es un modelo de OCR listo para producción, sino un protocolo de investigación y auditoría de evaluación sobre reconocimiento de texto nativo y localización de regiones en páginas (*page grounding*). El autor lo presenta como una *research preview* de diciembre de 2026, entrenada desde cero (*from-scratch*) y sin pesos preentrenados de terceros.

El repositorio agrupa tres piezas distintas: un *smoke test* procedural en CPU con 54.240 parámetros y 12 actualizaciones de optimizador, la pista **ShamVerse Lucent** (reconocedor de líneas CTC CNN/Transformer de 392.417 parámetros, entrenado sobre líneas derivadas de glifos manuscritos de EMNIST Balanced) y el piloto **ShamVerse Lucent Document** (segmentador U-Net de layout de 386.968 parámetros más reconocedor CTC de 650.128 parámetros, total 1.037.096 parámetros, entrenado sobre páginas reales de ADIP-DocLayNet-English).

Su relevancia es metodológica más que práctica: publica métricas de referencia honestas que muestran que el sistema todavía no alcanza calidad utilizable en OCR de página completa (CER del 68,58 % en el test end-to-end de 64 páginas frente al 33,01 % de Tesseract en el mismo subconjunto de 24 páginas). Es útil como material de auditoría reproducible y como línea base de investigación, no como componente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC CNN/Transformer (Lucent); piloto de documento con U-Net de segmentacion de layout + reconocedor CTC CNN/Transformer; smoke test procedural en CPU |
| Parametros totales | 392.417 (Lucent, lineas) · 1.037.096 (Lucent Document: 386.968 de layout + 650.128 de reconocimiento) · 54.240 (smoke test de referencia) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible (modelo de vision/OCR, no de lenguaje con ventana de contexto) |
| Tipos de cuantizacion | No disponible; se documenta checkpoint en safetensors y carga estricta en CPU |
| Idiomas soportados | No disponible de forma declarada; el entrenamiento de Lucent Document usa ingles (ADIP-DocLayNet-English) y Lucent usa clases alfanumericas EMNIST (47 clases + espacio + blank CTC) |
| Licencia | No disponible en la informacion proporcionada; el protocolo remite a derechos y atribucion de los datasets (EMNIST Balanced CC BY 4.0; ADIP-DocLayNet-English CDLA-Permissive-1.0) |
| Formato de pesos | safetensors (`lucent-weights.safetensors`, SHA-256 `d7dd770db33cf835a14da06705ac2c54627d1b35a8c31b13e404f41759f33938`) |

## Arquitectura y entrenamiento

Lucent es un reconocedor de líneas de texto inicializado aleatoriamente con arquitectura CNN seguida de Transformer y función de pérdida CTC. Se entrena sobre líneas de longitud variable compuestas artificialmente a partir de glifos manuscritos reales de NIST Special Database 19 (vía el espejo EMNIST Balanced, CC BY 4.0). Cubre 47 clases alfanuméricas más espacio y el token *blank* de CTC. El entrenamiento registrado se completó en una Tesla T4 con 1.200 actualizaciones (92,2 s de tiempo de plataforma en Kaggle, versión v385874330) y el checkpoint resultante se verificó por hash y por recarga con predicciones idénticas.

El piloto Lucent Document añade un segmentador de layout U-Net (386.968 parámetros) delante del reconocedor CTC (650.128 parámetros), con inicialización aleatoria en ambos módulos. Se entrenó sobre ADIP-DocLayNet-English con particiones disjuntas por documento fuente (320/32/64 páginas; 256/19/40 documentos fuente) y 700 actualizaciones de layout más 1.800 de reconocimiento en Tesla T4 (568,1 s de plataforma, Kaggle v385881857). No se reportan fases de RLHF, DPO ni ajuste por instrucciones: son modelos discriminativos entrenados con supervisión directa y CTC.

## Capacidades

- Reconocimiento de líneas de texto manuscrito alfanumérico sobre imágenes compuestas (Lucent): salida de secuencia de caracteres mediante decodificación CTC.
- Segmentación de layout de página impresa (detección de regiones de texto y tablas) mediante U-Net en el piloto Lucent Document.
- Reconocimiento de líneas previamente alineadas por oráculo en el piloto de documento: CER del 2,84 % y WER del 13,91 % en validación real de 200 líneas.
- Verificación reproducible: hashes de checkpoint, cargas estrictas en CPU, comprobaciones de causalidad del decodificador y de orden de página en el smoke test.
- Control de puntuación separado (`metric_audit.py`) que valida fixtures de evaluación, no salidas del modelo.
- No dispone de generación de texto libre, razonamiento, *tool calling*, capacidades de agente, multilingüismo declarado ni visión generalista.

## Casos de uso

- Auditoría de protocolos de OCR: el repositorio sirve como referencia metodológica para equipos que quieran verificar métricas (CER, WER, exact match) con hashes y predicciones publicadas antes de reportar resultados.
- Línea base de investigación en reconocimiento manuscrito: Lucent ofrece un punto de partida reproducible (392.417 parámetros, entrenamiento en T4 en menos de dos minutos de plataforma) para comparar variantes de CNN/Transformer con CTC.
- Estudio de segmentación de layout en documentos impresos: el U-Net de 386.968 parámetros permite medir el impacto del primer bloque en el pipeline completo mediante la ablación por regiones oráculo.
- Docencia y reproducción en entornos con recursos limitados: el *smoke test* de 54.240 parámetros se ejecuta en CPU y sirve para ilustrar entrenamiento, causalidad y verificación de pesos sin GPU.
- Validación de pipelines de evaluación: los controles de puntuación permiten comprobar que la métrica implementada se comporta correctamente con fixtures sintéticos antes de aplicarla a modelos reales.
- Análisis de brecha frente a OCR clásico: el piloto documenta explícitamente la diferencia entre un enfoque desde cero y Tesseract en el mismo subconjunto de 24 páginas, útil para decidir si conviene partir de un modelo preentrenado.

## Benchmarks y rendimiento

Resultados registrados de ShamVerse Lucent (1.024 líneas derivadas held-out):

| Metrica | Sin entrenar | Oráculo segmentado por centroide | Lucent |
|---|---:|---:|---:|
| CER | 98,30 % | 42,56 % | 13,19 % |
| WER (tokens por espacio) | 99,70 % | 78,00 % | 37,29 % |
| Exact match de linea completa | 0 % | 8,59 % | 47,36 % (485/1024) |

Ejemplos reales publicados: `ZXJZPQ 01` → `ZXJZPQ 01`; `t6brr3bL` → `t6brr3bL`; error `FE16` → `FRI6`.

Resultados de ShamVerse Lucent Document (piloto v1):

| Evaluacion | CER | WER |
|---|---:|---:|
| Validacion real, 200 lineas alineadas por oraculo | 2,84 % | 13,91 % |
| Test end-to-end de 64 paginas reales | 68,58 % | 79,88 % |
| Ablacion oraculo-region, 64 paginas reales | 48,96 % | 58,12 % |
| Tesseract, mismo subconjunto de 24 paginas | 33,01 % | 39,27 % |
| Lucent, mismo subconjunto de 24 paginas | 68,01 % | 79,07 % |

Otras cifras del piloto: F1 de layout con IoU50 = 6,72 %; 6 de 23 regiones de tabla detectadas; ninguna transcripcion exacta de pagina completa. En formularios sinteticos independientes (24) se obtuvieron 18/48 campos exactos, 24/24 formas de rejilla exactas y 252/288 celdas exactas; el autor aclara que esto no es evidencia de extraccion de tablas reales. El smoke test en CPU registro una perdida que pasa de 5,5787 a 3,8423 en 12 actualizaciones. No hay resultados medidos de CER/WER/coincidencia exacta de citas sobre documentos reales en la primera fase del protocolo (marcados como «Not available»).

## Requisitos de hardware

- Inferencia en CPU: los checkpoints son pequenos (392.417 y 1.037.096 parametros) y el autor declara carga estricta en CPU con pases hacia delante finitos verificados; el smoke test de referencia corre en CPU.
- VRAM estimada: no disponible de forma explicita. Con menos de 1,1 millones de parametros en float32 el peso ocupa unos pocos megabytes, por lo que la memoria necesaria vendria dominada por las imagenes de entrada y los mapas de activacion, no por los pesos.
- GPU recomendadas: ninguna declarada; el entrenamiento registrado se completo en una Tesla T4 (tanto Lucent como Lucent Document).
- GPU de consumo: cabe con holgura en cualquier GPU de consumo; incluso el entrenamiento de Lucent se hizo en T4. No consta prueba en RTX 4090 ni similares.
- Despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). El autor publica `infer.py` como contrato de inferencia acotado y un cuaderno de inferencia; advierte que el wrapper no ha sido ejercitado de forma independiente y que no hay endpoint activo.
- Latencia y throughput: no disponibles. Como referencia de computo, el entrenamiento de Lucent registro 1.200 actualizaciones en 92,2 s de tiempo de plataforma en T4, y el piloto de documento 2.500 actualizaciones en 568,1 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShamVerse Lucent (este repo) | 392.417 | Lineas manuscritas compuestas, 47 clases + espacio + CTC blank | CER 13,19 % / WER 37,29 % / exact 47,36 % en 1.024 lineas derivadas | No disponible | Checkpoint safetensors en HF |
| ShamVerse Lucent Document (este repo) | 1.037.096 | Paginas impresas (layout + lineas) | CER 68,58 % / WER 79,88 % en 64 paginas reales | No disponible | Reportes y codigo en HF |
| Tesseract OCR | No disponible | Paginas impresas | CER 33,01 % / WER 39,27 % en el mismo subconjunto de 24 paginas | Licencia propia (no disponible en la informacion) | Distribucion estandar |
| Modelos OCR comerciales tipo API | No disponible | Paginas y documentos escaneados | No disponible en la informacion proporcionada | Propietaria | Endpoint en vivo |

La unica comparacion directa documentada por el autor es contra Tesseract en el mismo subconjunto de 24 paginas, donde Lucent queda muy por detras en calidad de transcripcion.

## Limitaciones y advertencias

- El piloto documental **no cumple criterios de calidad practica**: CER del 68,58 % y WER del 79,88 % en el test end-to-end de 64 paginas, sin ninguna transcripcion exacta de pagina completa.
- El layout segmentado obtiene un F1 de IoU50 de 6,72 % y solo detecta 6 de 23 regiones de tabla: el cuello de botella esta tanto en segmentacion como en reconocimiento.
- Lucent se evalua solo en lineas compuestas artificialmente a partir de glifos EMNIST; no es evidencia sobre documentos escaneados reales de pagina completa.
- Los experimentos de formularios sinteticos no equivalen a extraccion de tablas reales, segun el propio autor.
- El smoke test de 54.240 parametros y 12 actualizaciones no demuestra precision de OCR ni recuperacion con citas por pagina.
- El contrato de inferencia (`infer.py`) no ha sido ejercitado de forma independiente; no hay endpoint publico activo.
- La licencia del modelo no esta especificada en la informacion disponible: no debe asumirse uso comercial permitido. Los datos tienen atribucion propia (EMNIST Balanced CC BY 4.0, NIST Special Database 19; ADIP-DocLayNet-English CDLA-Permissive-1.0) y no se distribuyen imagenes crudas.
- El documento se autodefine como no aceptado en conferencia: no es un articulo revisado por pares.
- No se han publicado resultados de benchmarks sobre documentos reales generales ni sobre idiomas distintos del material de entrenamiento (ingles y glifos alfanumericos EMNIST).
- El README describe la documentacion como pendiente de verificacion de compilacion exacta en LaTeX; el PDF se renderizo y reviso visualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vamskrish/shamverse-native-vision-ocr
- Revision fijada de referencia: https://huggingface.co/vamskrish/shamverse-native-vision-ocr/tree/377059dbf8be09a49af11fd69d3f74c879149050
- Mapa de fuentes: https://huggingface.co/vamskrish/shamverse-native-vision-ocr/blob/377059dbf8be09a49af11fd69d3f74c879149050/source-map.json
- Cuaderno de referencia: https://huggingface.co/vamskrish/shamverse-native-vision-ocr/blob/377059dbf8be09a49af11fd69d3f74c879149050/run-reference.ipynb
- Experimento Kaggle de Lucent (v385874330): https://www.kaggle.com/code/vams2krish/shamverse-lucent-native-ocr-emnist?scriptVersionId=385874330
- Experimento Kaggle de Lucent Document (v385881857): https://www.kaggle.com/code/vams2krish/shamverse-lucent-native-document-ocr?scriptVersionId=385881857
- Dataset EMNIST Balanced (espejo CC BY 4.0): https://huggingface.co/datasets/Heliosoph/EMNIST/tree/e1ce0ec731a6482d8a708c641c2030d6a6cc1f31
- Archivos citados en la model card (relativos al repo): `MANUSCRIPT.pdf`, `OVERLEAF.zip`, `metric_audit.py`, `metric-audit-results.json`, `LUCENT-RESEARCH-PROTOCOL.md`, `ShamVerse_Lucent_OCR_Kaggle.ipynb`, `lucent.py`, `infer.py`, `lucent-weights.safetensors`, `lucent-report.json`, `lucent-train-log.json`, `lucent-test-predictions.jsonl`, `lucent-verification.json`, `LUCENT-DOCUMENT-V1-RESULTS.md`, `lucent-document-v1-aggregate.json`, `lucent-document-v1-train-log.json`, `LUCENT-DOCUMENT-PROTOCOL.md`, `lucent_document.py`, `ShamVerse_Lucent_Document_Kaggle.ipynb`
