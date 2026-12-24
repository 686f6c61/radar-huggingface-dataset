# ternlabs/tre-ocr

## Resumen

tre-ocr es un reconocedor de texto (OCR) basado en PaddleOCR PP-OCRv6 medium, afinado por Tern Labs para documentos vietnamitas. Su proposito concreto es leer comunicados bursatiles escaneados de empresas cotizadas en HOSE y HNX (resoluciones, avisos y explicaciones), donde la exactitud en la extraccion de cifras es critica. El modelo se distribuye como un reconocedor de linea de texto que se integra en la herramienta tre-ocr, que lo empareja con el reconocedor estandar de PaddleOCR sobre las mismas cajas de texto.

La aproximacion del proyecto prioriza la fiabilidad sobre la cobertura: solo se reporta un numero cuando ambos reconocedores coinciden con una confianza de al menos 0.95, y en caso contrario se deja vacio como `[?]` en lugar de arriesgar una cifra incorrecta. Segun el autor, el modelo usado en solitario, fuera de ese emparejamiento, no ha sido medido.

El repo ocupa aproximadamente 0.1 GB, la licencia es Apache 2.0 y el unico idioma declarado es el vietnamita (`vi`). El modelo base es `PaddlePaddle/PP-OCRv6_medium_rec` y la libreria asociada es `paddleocr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de texto OCR de PaddleOCR PP-OCRv6 (medium), afinado sobre `PP-OCRv6_medium_rec`; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, no generativo de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | archivo comprimido `round1-rec.tar.gz` con SHA-256 `010c5757be568a258d6657402a3acbbf6450f46dd978840e4f5a298e1e22fd5e`; formato interno no especificado |

## Arquitectura y entrenamiento

El modelo es un refinamiento (fine-tuning) de `PaddlePaddle/PP-OCRv6_medium_rec`, el reconocedor de texto mediano de la familia PP-OCRv6 de PaddleOCR. La arquitectura concreta (backbone, cabeza de reconocimiento, etc.) no se detalla en la model card; el pipeline declarado en Hugging Face es `image-to-text` y la libreria es `paddleocr`.

El entrenamiento se realizo unicamente sobre comunicados publicos mecanografiados renderizados para simular escaneos. Cada archivo del conjunto de test y toda pagina que mencionara una empresa del conjunto de test fueron excluidos del entrenamiento, para evitar fuga de datos. No se reporta el numero de tokens ni la composicion detallada del dataset, ni el uso de RLHF o DPO (no disponible). La evaluacion se realizo una sola vez sobre un conjunto F de 40 paginas escaneadas no vistas en entrenamiento, con como maximo 2 paginas por empresa y marcas de aceptacion fijadas de antemano.

## Capacidades

- Reconocimiento optico de caracteres sobre texto impreso vietnamita en escaneos de documentos.
- Extraccion de cifras y campos estructurados (por ejemplo, el campo "company"), con marcado `[?]` cuando no hay certeza.
- Integracion con la herramienta tre-ocr para emparejar la salida con el reconocedor estandar de PaddleOCR y filtrar cifras por acuerdo entre modelos y umbral de confianza 0.95.
- Lectura de comunicados bursatiles de empresas de HOSE y HNX (resoluciones, avisos, explicaciones).
- Desde la version v0.4.0 de la herramienta, lectura de estados financieros, marcados como medidos pero no aprobados.
- No dispone de generacion de texto, razonamiento, tool calling, agentes ni vision general: es un OCR especializado en reconocimiento de linea de texto.

## Casos de uso

- Revision de comunicados bursatiles: extraer importes, fechas y cifras de resoluciones y avisos escaneados de empresas cotizadas, usando la doble verificacion con el reconocedor estandar para evitar cifras incorrectas.
- Auditoria documental de informes financieros: contrastar los numeros de estados financieros frente a las fuentes publicadas, tratandolos como no aprobados segun el propio autor.
- Digitalizacion de archivos historicos de HOSE y HNX: procesar lotes de PDFs escaneados con `tools/read_pdf.py` para generar borradores en cache.
- Pipelines de extraccion de entidades en documentacion regulatoria: extraer el campo "company" (medido con 91.7% de acierto sobre 24 casos) para clasificar los documentos por emisor.
- Control de calidad en procesos de ingesta de datos: usar la cobertura (87.4%) y la tasa de error cuando hay certeza (0.19%) para decidir que documentos requieren revision humana.
- Automatizacion de due diligence: procesar lotes de comunicados de un emisor concreto y marcar los campos dudosos como `[?]` para revision posterior.
- Integracion en herramientas de ingenieria de documentos en vietnamita: sustituir u complementar el reconocedor generico de PaddleOCR en entornos donde se necesita alta fiabilidad en cifras.

## Benchmarks y rendimiento

Resultados del conjunto F (40 paginas escaneadas no vistas en entrenamiento, maximo 2 por empresa), medidos una sola vez con marcas fijadas de antemano:

| Metrica | Objetivo | Resultado | Intervalo de confianza al 95% |
|---|---|---|---|
| Recall de numeros | ≥ 98% | 98.7% (607 de 615) | 97.5 a 99.3 |
| Error cuando hay certeza | ≤ 1% | 0.19% (1 de 535) | 0.0 a 1.1 |
| Cobertura | ≥ 85% | 87.4% | no disponible |
| Campo "company" | ≥ 90% | 91.7% (22 de 24) | 74.2 a 97.7 |

El autor indica que el candidato supero cada marca, pero que los intervalos de confianza llegan a cruzar esas marcas, por lo que los resultados son "cercanos a las marcas, no claramente por encima". Las marcas de tono (diacriticos del vietnamita) se puntuaron contra una lectura no verificada por personas, por lo que se reportan en METHOD.md y no se usan como criterio de aprobacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el repo ocupa unos 0.1 GB, lo que sugiere que el modelo es ligero, pero no se documentan requisitos de VRAM.
- Opciones de despliegue: la libreria declarada es `paddleocr`; la ejecucion documentada es a traves de la herramienta tre-ocr (`pip install -r requirements-reader.txt`, con dependencia de `poppler-utils`, y `bash tools/get_weights.sh` para descargar y verificar los pesos). No se documentan despliegues alternativos como vLLM, llama.cpp, Ollama o TGI (no disponibles para un modelo de reconocimiento OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Uso | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| ternlabs/tre-ocr | OCR de documentos vietnamitas (comunicados bursatiles) | vi | Apache 2.0 | Hugging Face y GitHub de ternlabs |
| PaddlePaddle/PP-OCRv6_medium_rec (modelo base) | OCR generico multilingue (reconocedor de PaddleOCR) | no disponible en la informacion | no disponible en la informacion | PaddleDir/PP-OCRv6 |
| Reconocedor estandar de PaddleOCR | OCR generico usado como pareja de verificacion en tre-ocr | no disponible | no disponible | PaddleOCR |

No se dispone de datos comparativos de rendimiento con otros modelos en la informacion proporcionada; la comparativa se limita a proposito, idioma, licencia y disponibilidad.

## Limitaciones y advertencias

- Los estados financieros no han superado la evaluacion; desde v0.4.0 la herramienta los lee marcandolos como "medidos pero no aprobados".
- No se han medido la escritura a mano, otros tipos de documento ni otras condiciones de escaneo.
- Usado en solitario, fuera del emparejamiento con el reconocedor estandar de PaddleOCR, el modelo no ha sido medido.
- Los intervalos de confianza de las metricas cruzan los objetivos fijados: el resultado es "cercano" a las marcas, no claramente superior.
- Las marcas de tono del vietnamita se evaluaron contra una lectura sin verificacion humana y no se usan como criterio de aprobacion.
- Soporte exclusivo de vietnamita (`vi`); no se documentan otros idiomas.
- Riesgo de sesgo y de alucinacion no documentado especificamente, pero el diseno mitigate las cifras incorrectas dejando `[?]` en lugar de adivinar.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones de la licencia (aviso de copyright y de licencia, cambios documentados).
- Para produccion: el propio autor advierte de que el rendimiento solo esta validado en la tarea concreta de comunicados bursatiles y con el esquema de doble verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/ternlabs/tre-ocr
- Repositorio GitHub: https://github.com/ternlabs/tre-ocr
- Metodologia: https://github.com/ternlabs/tre-ocr/blob/main/METHOD.md
- Sitio del autor: https://ternlabs.io
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
