# WadePTCZ/AxiomOCR-E6-dual-reader-ocria1

## Resumen

AxiomOCR E6 es la variante "dual-reader" de la familia AxiomOCR, una tubería de OCR y extracción de campos para documentos financieros taiwaneses (facturas, recibos, comprobantes de gastos) desarrollada por el usuario independiente WadePTCZ. El modelo combina dos lectores: por un lado la cadena E4/E5, basada en PaddleOCR (detección PP-OCRv6_medium_det, reconocimiento PP-OCRv6_medium_rec y ch_RepSVTR_rec), análisis de layout, CTC con conjunto de caracteres restringido y un solver de restricciones de dominio; por otro, OCRia-1, un VLM de documentos de 4B parámetros derivado de Qwen3.5-4B, que actúa como segundo lector de la página completa en formato Markdown.

La fusión se realiza campo a campo: cuando ambos lectores coinciden, el valor se acepta; cuando discrepan, se aplican reglas de fusión definidas en `fusion_params.json` junto con las restricciones de dominio. La transcripción completa de OCRia-1 sirve además para recuperar campos que las cajas de detección no capturaron. Es el único método de la familia AxiomOCR que emplea un VLM, y requiere una GPU NVIDIA con aproximadamente 10,5 GB de memoria.

El modelo es relevante porque ejemplifica un patrón híbrido pragmático: usar OCR determinista y barato como lector principal, y reservar el VLM para desempatar y cubrir huecos, en lugar de confiar toda la extracción a un modelo generativo. El repositorio ocupa 10,5 GB, se publicó en diciembre de 2026 y depende explícitamente de E4 y E5, que deben descargarse por separado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: PaddleOCR (LCNetV4 + RepLKFPN + DB head para detección; SVTR/CTC para reconocimiento) más VLM de documentos OCRia-1 (transformer, base Qwen3.5-4B) |
| Parametros totales | No disponible como cifra agregada; componentes conocidos: detector PP-OCRv6_medium_det 15,5M; OCRia-1 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para OCRia-1 en la información proporcionada |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantización declarada) |
| Idiomas soportados | Chino (zh) e inglés (en); dominio específico de documentos taiwaneses |
| Licencia | OCRia-1 License (modificación de OpenRAIL-M) para el VLM; Apache-2.0 para los modelos PaddleOCR; parámetros propios del proyecto sin licencia seleccionada |
| Formato de pesos | safetensors (incluye `SHA256SUMS.txt` por carpeta para verificación) |

## Arquitectura y entrenamiento

La tubería E6 no es un modelo único entrenado de extremo a extremo, sino un ensamblaje de componentes congelados. El lector A es la cadena E4/E5: detección de texto con PP-OCRv6_medium_det (15,5M parámetros, backbone LCNetV4 con RepLKFPN y cabeza DB), reconocimiento con PP-OCRv6_medium_rec y un segundo reconocedor ch_RepSVTR_rec usado para generar candidatos adicionales en campos de tipo fecha. Sobre esa base se aplican análisis de layout, OCR multi-pista, CTC con conjunto de caracteres restringido, un solver de restricciones de dominio y una capa de conocimiento alimentada por el registro fiscal público taiwanés (`registry.sqlite`). E5 añade un modelo decisor H2O-Lightning-4B que solo elige entre candidatos ya generados.

El lector B y el árbitro C son OCRia-1, un VLM de documentos de 4B parámetros construido sobre Qwen3.5-4B y publicado por LlamaIndex. OCRia-1 relee recortes campo a campo (lector B) y transcribe la página completa en Markdown (árbitro C); esa transcripción completa se usa para recuperar campos sin caja detectada. Los pesos de terceros se redistribuyen sin modificar, tal como los publican sus autores. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en OCRia-1; los parámetros propios del proyecto (JSON de compuertas, parámetros del solver, ranker `.pkl`, modelo LiLT de nombres de comercio) fueron ajustados por el autor y no se detalla su procedimiento.

## Capacidades

- OCR de página completa sobre imágenes y PDF (una imagen por página) con salida de líneas, cajas y puntuaciones de confianza.
- Extracción de campos clave (KIE) para facturas, recibos y comprobantes: fecha, total, vendedor, número de registro fiscal y otros slots definidos en el esquema.
- Fusión de dos lectores con reglas por campo y verificación de restricciones de dominio.
- Recuperación de campos no detectados mediante la transcripción Markdown del VLM.
- Detección y lectura de casillas (checkboxes) y códigos QR de factura electrónica, como salidas opcionales.
- Re-escalado automático de páginas con texto pequeño, reutilizado por el lector VLM.
- Salida JSON unificada y estable entre E1 y E6, con valores por sistema en las siete claves `E1`, `E1b`, `E2`, `E3`, `E4`, `E5`, `E6`.
- Soporte de ejecución en Windows sin Triton (decodificación no compilada, misma salida, aproximadamente el doble de lenta).
- No se documentan capacidades de tool calling, razonamiento multi-paso genérico ni audio.

## Casos de uso

- Automatización de contabilidad de gastos: procesar lotes de recibos y facturas taiwanesas y emitir el JSON con los slots normalizados (fecha, total, vendedor, registro fiscal) para su ingesta directa en el ERP; la fusión de lectores reduce errores en campos numéricos críticos.
- Verificación de comprobantes de reembolso: usar la doble lectura para contrastar el importe y la fecha declarados por el empleado contra el documento, aceptando el valor solo cuando ambos lectores coinciden.
- Digitalización de archivos históricos en PDF: la transcripción Markdown de OCRia-1 recupera texto de documentos con maquetación degradada donde la detección por cajas falla.
- Auditoría fiscal interna: la capa de conocimiento con el registro público de contribuyentes permite validar que el número de registro del vendedor existe y coincide con la razón social extraída.
- Extracción de datos para conciliación bancaria: los campos estructurados por página facilitan el emparejamiento entre recibos y movimientos, con marcas de restricción (`flags`) para revisión manual.
- Investigación sobre ensembles OCR-VLM: el repositorio expone los resultados por sistema en cada campo, lo que permite medir la contribución marginal del VLM frente a la cadena determinista en un conjunto propio.
- Despliegue local en estación de trabajo con GPU: la demo web (`python webapp/app.py`) permite subir imágenes o PDF y comparar los siete métodos sobre el mismo documento sin infraestructura en la nube.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al conjunto de desarrollo de 10 documentos del "師大" (182 campos):

| Sistema | Precisión de campo (dev, 182 campos) |
|---|---|
| OCRia-1 aislado | 82,4 % |
| E6 (fusión dual-reader) | 96,7 % |
| E6 + capa de conocimiento | 98,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas sobre conjunto de test en la información disponible. El autor indica que los conjuntos de desarrollo y test están etiquetados como tales en `findings.md` del repositorio de GitHub.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,5 GB para ejecutar la tubería completa con el VLM en GPU NVIDIA.
- GPU recomendadas: no se especifican modelos concretos; por capacidad de memoria, encajan RTX 4090 (24 GB), RTX 3090 (24 GB), A100 y H100.
- GPU de consumo: sí cabe en tarjetas con 12 GB o más, aunque el margen sobre 10,5 GB es ajustado; no se documenta funcionamiento en GPU de 8 GB.
- Despliegue: aplicación web propia incluida (`webapp/app.py`, por defecto en `http://127.0.0.1:8000/demo`), API Python mediante `Pipeline` y `fuse_page`, y descarga de pesos con `hf download`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en el caso patológico documentado (transcripción de OCRia-1 con repetición en bucle, 478 campos), E6 tarda aproximadamente 5 minutos por página. No se publican cifras de throughput ni latencia típica.
- En Windows sin Triton, la decodificación no compilada duplica aproximadamente el tiempo de ejecución con resultados idénticos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|---|
| AxiomOCR E6 | Ensamble OCR + VLM | 4B (VLM) + componentes PaddleOCR | No disponible | Doble lector con fusión por campo | Mixta: OCRia-1 License, Apache-2.0, parámetros propios sin licencia |
| AxiomOCR E4 | Cadena OCR determinista | Componentes PaddleOCR | No disponible | Solver de restricciones sin VLM | Apache-2.0 (componentes) |
| AxiomOCR E5 | OCR + decisor | 4B (decisor) + PaddleOCR | No disponible | Decisor que elige entre candidatos | Mixta |
| OCRia-1 (LlamaIndex) | VLM de documentos | 4B | No disponible | Transcripción de página a Markdown | OCRia-1 License (OpenRAIL-M modificada) |

No se dispone de datos de benchmarks comparativos frente a otros sistemas OCR comerciales o de código abierto en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados por el autor; el dominio se limita a documentos taiwaneses, lo que puede introducir sesgos de formato y de distribución geográfica.
- Alucinación y repetición: OCRia-1 puede entrar en bucles repetitivos en la transcripción completa; el caso documentado (comprobante de tren de alta velocidad) repitió una misma línea 350 veces, generó 478 campos y elevó el tiempo de proceso a unos 5 minutos. La corrección por truncado de repeticiones está pendiente.
- Idioma: solo chino e inglés; no hay soporte declarado para castellano ni otras lenguas.
- Licencia restrictiva: la OCRia-1 License impide el uso, salvo uso personal o de investigación, a organizaciones con ingresos anuales superiores a 2 millones de dólares en el año anterior, y prohíbe usos competitivos con el licenciante fuera de investigación. Cualquier uso comercial debe revisarse contra el texto completo en `OCRia-1/LICENSE`.
- Los parámetros propios del proyecto (compuertas, solver, ranker, modelo LiLT) no tienen licencia seleccionada; el autor se reserva los derechos.
- Seguridad: los archivos `.pkl` son pickles de scikit-learn y solo deben cargarse desde fuentes de confianza.
- Dependencia de terceros: requiere descargar E4 y E5 por separado y copiar `registry.sqlite`, `kie_ranker.pkl` y `webapp_data` a la carpeta de la aplicación; una instalación incompleta rompe la tubería.
- Rendimiento en Windows sin Triton: aproximadamente el doble de lento, aunque con resultados idénticos.
- Validación limitada: las métricas publicadas proceden de un conjunto de desarrollo de 10 documentos; no hay resultados de test independientes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Repositorio de código: https://github.com/wadePTCZ/AxiomOCR
- Modelo E4 (dependencia): https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Modelo E5 (dependencia): https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Modelo E1: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Modelo E1b: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Modelo E2: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Modelo E3: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- OCRia-1 (LlamaIndex): https://huggingface.co/llamaindex/OCRia-1
- Licencia OCRia-1: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1/blob/main/OCRia-1/LICENSE
- Modelos PaddleOCR: https://huggingface.co/PaddlePaddle
- Detector PP-OCRv6_medium_det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
