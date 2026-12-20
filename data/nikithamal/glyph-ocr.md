# NikitHamal/glyph-ocr

## Resumen

Glyph OCR (Glyph Core v1 Preview) es un modelo ligero de reconocimiento optico de caracteres (OCR) desarrollado por Prashant Chataut y Nikit Hamal, disenado para texto impreso y manuscrito en nepalí (devanagari) e ingles (latin), incluyendo digitos y simbolos matematicos y cientificos. El reconocedor `glyph-core.int8.onnx` tiene 6,1 millones de parametros en formato ONNX cuantizado a INT8 (8,93 MB) y emplea una arquitectura CTC de reconocimiento de lineas de texto; se acompana de un detector de lineas PP-OCRv3 DB (`det.onnx`, 2,43 MB, FP32) bajo licencia Apache-2.0.

El modelo esta pensado para ejecutarse localmente en CPU o en el navegador mediante ONNX Runtime, lo que lo hace adecuado para escenarios de OCR en el borde sin GPU. La entrada se normaliza a una altura de 64 px con un estiramiento horizontal de 1,25 y un ancho maximo de 1536 px (stride 4), y la salida se decodifica con CTC usando el vocabulario de `charset.json` (indice en blanco 0). Su relevancia radica en cubrir el nepalí manuscrito e impreso, un nicho con pocas alternativas abiertas y ligeras, y en ofrecer un pipeline completo (deteccion + reconocimiento) de menos de 12 MB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor CTC de lineas de texto (image-to-text) sobre ONNX; detector PP-OCRv3 DB |
| Parametros totales | 6,1 M (reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen: alto 64 px, ancho max. 1536 px, stride 4) |
| Tipos de cuantizacion | INT8 (reconocedor); FP32 (detector) |
| Idiomas soportados | Nepalí (devanagari), ingles (latin), digitos, simbolos matematicos y cientificos |
| Licencia | Glyph OCR Model License v1.0 (reconocedor); Apache-2.0 (detector) |
| Formato de pesos | ONNX (`glyph-core.int8.onnx`, `det.onnx`) |

## Arquitectura y entrenamiento

El reconocedor `glyph-core.int8.onnx` es un modelo de reconocimiento de lineas de texto con decodificacion CTC, cuantizado a INT8 y exportado a ONNX. Recibe lineas recortadas y redimensionadas a 64 px de alto (estiramiento horizontal 1,25, ancho maximo 1536 px) y produce logits que se decodifican con el vocabulario de `charset.json`, donde el indice 0 es el token en blanco. El detector `det.onnx` es un PP-OCRv3 DB (Differentiable Binarization) en FP32 bajo licencia Apache-2.0, que localiza las cajas de lineas de texto antes del reconocimiento.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre tecnicas de ajuste como RLHF o DPO. La model card tampoco detalla la arquitectura interna exacta (capas, dimensiones, mecanismo de atencion) mas alla de la descripcion como reconocedor CTC y las especificaciones de geometria de entrada.

## Capacidades

- Reconocimiento de texto impreso en nepalí (devanagari) e ingles (latin).
- Reconocimiento de escritura manuscrita en nepalí e ingles.
- Reconocimiento de digitos y simbolos matematicos y cientificos.
- Deteccion de lineas de texto mediante el detector PP-OCRv3 DB incluido.
- Procesamiento de paginas de cuaderno y extraccion de tablas (segun el codigo de referencia del repositorio).
- Ejecucion local en CPU o en el navegador via ONNX Runtime.
- No se menciona soporte de tool calling, agentes, modo de razonamiento ni otras modalidades (audio, vision general).

## Casos de uso

- Digitalizacion de documentos en nepalí: el pipeline det+rec permite extraer texto de documentos impresos en devanagari ejecutandose en CPU, sin depender de servicios en la nube.
- Reconocimiento de notas manuscritas: con un CER reportado del 6,35 % en escritura manuscrita nepalí, es adecuado para transcribir apuntes y cuadernos de estudiantes.
- OCR en el navegador: al ejecutarse con ONNX Runtime en Web Worker, permite aplicaciones web de escaneo de documentos sin enviar imagenes a un servidor, lo que reduce riesgos de privacidad.
- Extraccion de formulas y notacion cientifica: con un CER reportado del 0,72 % en 600 lineas cientificas, sirve para digitalizar apuntes tecnicos y articulos con simbolos matematicos.
- Procesamiento de paginas de cuaderno: el modelo reporta un CER del 14,21 % en 30 paginas de cuaderno, util para pipelines de digitalizacion masiva con revision posterior.
- Digitalizacion de formularios y tablas: el repositorio de referencia incluye extraccion de tablas, adecuado para convertir formularios escaneados en datos estructurados.
- Integracion en dispositivos de bajo recursos: con 8,93 MB de reconocedor y 2,43 MB de detector, cabe en entornos embebidos o aplicaciones de escritorio sin GPU.

## Benchmarks y rendimiento

Resultados reportados en la model card (CER, menor es mejor):

| Benchmark | CER reportado |
|---|---:|
| Escritura manuscrita nepalí | 6,35 % |
| Nepalí impreso | 4,82 % |
| IAM ingles | 7,46 % |
| Paginas de cuaderno (30 paginas) | 14,21 % |
| Lineas cientificas (600 lineas) | 0,72 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un modelo OCR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU. En GPU el consumo seria minimo (menos de 1 GB), pero no se reportan datos.
- GPU recomendadas: no disponible; el modelo no requiere GPU.
- Cabe en consumer GPU: si, aunque su proposito es ejecucion en CPU o navegador.
- Opciones de despliegue: ONNX Runtime (CPU o Web Worker en navegador); el repositorio de referencia incluye codigo TypeScript para deteccion, reconocimiento, extraccion de tablas y scoring.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glyph OCR (este modelo) | 6,1 M (reconocedor) | Imagen 64 px alto, ancho max. 1536 px | CER 4,82 % nepalí impreso; 6,35 % manuscrito nepalí; 7,46 % IAM | Glyph OCR Model License v1.0 (reconocedor); Apache-2.0 (detector) | ONNX en Hugging Face |
| PP-OCRv3 (detector incluido) | No disponible | Deteccion de lineas | No disponible | Apache-2.0 | Incluido como `det.onnx` |
| Tesseract OCR | No disponible | Imagen de pagina | No disponible | Apache-2.0 | Ampliamente disponible |
| TrOCR | No disponible | Imagen de linea | No disponible | MIT (segun version) | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- El modelo es una version preview ("Glyph Core v1 Preview"); su rendimiento puede cambiar en versiones futuras.
- El CER en paginas de cuaderno (14,21 %) es notablemente superior al de lineas aisladas, por lo que se recomienda revision humana en ese escenario.
- La licencia Glyph OCR Model License v1.0 exige atribucion ("Powered by Glyph OCR" mas enlace al repositorio) y prohibe la redistribucion de pesos modificados y el entrenamiento de otros modelos OCR/VLM sobre los pesos o las salidas.
- El uso comercial esta permitido con atribucion, pero las restricciones sobre pesos derivados deben revisarse antes de integrar el modelo en productos.
- No se detalla la composicion del dataset de entrenamiento, por lo que no se puede evaluar el sesgo de dominio (tipos de fuente, calidad de escaneo, condiciones de iluminacion).
- El alcance linguistico se limita a nepalí (devanagari) e ingles (latin); no hay soporte declarado para otros idiomas o escrituras.
- El riesgo de alucinacion en OCR se manifiesta como sustituciones de caracteres; no se reportan tasas de error por tipo de caracter.
- No se especifican requisitos de calidad minima de imagen ni preprocesado recomendado mas alla de la geometria de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/glyph-ocr
- Repositorio GitHub: https://github.com/prashantchataut/ocr
- Demo en vivo: https://prashantchataut.github.io/ocr/
- Licencia de modelos: https://github.com/prashantchataut/ocr/blob/main/LICENSE-MODELS.md
- Notas de evaluacion: https://github.com/prashantchataut/ocr#accuracy-and-evaluation
