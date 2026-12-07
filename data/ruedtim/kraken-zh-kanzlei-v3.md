# ruedtim/kraken-zh-kanzlei-v3

## Resumen

kraken-zh-kanzlei-v3 es un modelo de reconocimiento de texto manuscrito (HTR) y OCR especializado en manos de la cancillería de Zúrich del periodo aproximado 1450-1550. Lo desarrolla y cura Tim Rüdiger para el Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich). No es un modelo de lenguaje generativo: es un reconocedor de líneas de texto sobre imagen, integrado en el motor kraken, que convierte recortes de líneas de documentos históricos en transcripciones.

El problema que resuelve es concreto: la lectura automática de volúmenes manuscritos de la administración zuriquesa, en particular el volumen StAZH B VIII 87 (Abschiede, c. 1510-1530) y series similares (Rats- und Richtebücher, Ratsmanuale, fuentes jurídicas SSRQ). Se afina a partir de PP-OCRv6 (medium) en tres rondas sucesivas, con la tercera ronda incorporando pseudo-etiquetas del propio B VIII 87. El resultado es, según el autor, el mejor modelo individual del proyecto y el primer lector de su ensemble.

La relevancia actual reside en su rendimiento medido: un CER (character error rate) del 2,8 % en modo lenient sobre líneas aleatorias verificadas por una persona del B VIII 87, frente al 9,58 % del modelo base PP-OCRv6 en el conjunto de referencia. El modelo se distribuye como pesos safetensors para kraken 7.1 o superior, ocupa unos 0,1 GB y se entrenó en un Apple M2 Max en aproximadamente 3,5 horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de lineas kraken, `PPOCRv6Model` (medium), altura de linea 96 px, normalizacion NFD |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-texto por lineas, no secuencial) |
| Tipos de cuantizacion | no disponible (pesos safetensors de precision completa para kraken) |
| Idiomas soportados | aleman (manuscrito historico, manos de la cancilleria de Zurich) |
| Licencia | MIT para el repositorio; los pesos derivan de PP-OCRv6 (Apache-2.0), cuyos terminos aplican |
| Formato de pesos | safetensors (`kraken-zh-kanzlei-v3.safetensors`, kraken >= 7.1) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de kraken construido sobre la clase `PPOCRv6Model` en su variante medium, con entrada normalizada a 96 px de altura de linea y normalizacion Unicode NFD. No es un transformer de lenguaje: procesa una imagen de linea y emite la secuencia de caracteres correspondiente. La segmentacion de pagina la realiza kraken por separado mediante el modelo de segmentacion general para impreso y manuscrito (DOI 10.5281/zenodo.22879549, Apache-2.0); el reconocedor lee cada linea a lo largo de su linea base.

El entrenamiento se hizo con ketos sobre kraken 7.1.1, en tres rondas. La ronda 3 parte de `ruedtim/kraken-zh-kanzlei-v2` durante 2 epocas con todas las fuentes mezcladas: 284 lineas de A 62 (peso x3), 4.298 lineas de QZH realineadas, 4.245 lineas de los Rats- und Richtebücher XV-XVI (solo paginas con ground truth), 3.582 lineas de Ratsmanuale del siglo XVI, 15.469 lineas de SSRQ ZH realineadas y 10.007 pseudo-etiquetas del propio B VIII 87 generadas por los modelos de la ronda 2 (lineas donde kraken v2, TrOCR-large v2 y el modelo Bullinger se desvian como maximo un 8 % de la lectura del ensemble). Hiperparametros clave: tasa de aprendizaje 5e-5, warmup 200, schedule coseno, batch 8 con acumulacion de 2, resize union, 2 epocas. La precision de validacion por epoca sobre 75 paginas retenidas fue 93,03 % y 93,10 %; se conservan los pesos de la epoca 2. Las 12 dobles paginas de referencia de B VIII 87 y las paginas de test de las demas fuentes quedaron fuera del entrenamiento.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imagenes de lineas de documentos historicos en aleman de los siglos XV-XVI.
- Lectura de manos de la cancilleria de Zurich (c. 1450-1550), incluyendo convenciones paleograficas como u/v, i/j, ss/sz, diacriticos y abreviaturas.
- Segmentacion de pagina completa delegada a kraken (modelo de segmentacion general), con lectura a lo largo de la linea base.
- Funciona como primer lector del ensemble del proyecto y como modelo individual de referencia.
- Salida en texto plano por linea; admite comparacion lenient (normaliza convenciones de transcripcion) y strict (NFC).
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento: su unica tarea es imagen-a-texto.

## Casos de uso

- Digitalizacion masiva de fondos del Staatsarchiv: procesar volumenes completos como B VIII 87 pasando cada pagina a kraken, que segmenta y transcribe linea a linea con un CER lenient en torno al 2,8-4,9 % segun el conjunto, reduciendo drasticamente el tiempo de transcripcion manual.
- Busqueda full-text en archivos historicos: generar transcripciones indexables de Rats- und Richtebücher y Ratsmanuale para permitir busquedas por terminos en corpus de los siglos XV-XVI.
- Edicion academica asistida: producir borradores de transcripcion para editores de fuentes (QZH, SSRQ) que luego se revisan manualmente, aprovechando el modo lenient para aislar errores de lectura reales de las variantes de convencion.
- Analisis diplomatico y paleografico a escala: comparar lecturas entre manos y periodos (1450-1550) sobre grandes volumenes de lineas para estudios de evolucion grafica.
- Enriquecimiento de catalogos y metadatos: extraer texto de recortes de lineas para alimentar descripciones archivisticas y registros de autoridades.
- Pipeline de investigacion reproducible: integrar el modelo en flujos con kraken >= 7.1 via `hf_hub_download` y el comando `kraken -i page.jpg page.txt segment -bl ocr`, encadenando segmentacion y reconocimiento sobre lotes de imagenes.

## Benchmarks y rendimiento

CER sobre lineas retenidas. Lenient normaliza convenciones de transcripcion (mayusculas, puntuacion, u/v, i/j, ss/sz, diacriticos, nn/n, ck/gk); strict compara el texto normalizado NFC.

| Conjunto de test | Lineas | Lenient | Strict |
|---|---|---|---|
| B VIII 87, lineas aleatorias verificadas por persona | 121 | 2,8 % (2,2-3,5) | 3,7 % |
| B VIII 87, lecturas de referencia | 111 | 4,93 % | 10,96 % |
| A 62, paginas 2r y 5v | 73 | 3,03 % | 4,35 % |
| QZH, piezas 061, 084, 100 | 193 | 2,91 % | 6,31 % |
| SSRQ ZH, 11 documentos 1465-1530 | 527 | 4,86 % | 6,63 % |

Comparativa con el modelo base PP-OCRv6 (CER lenient): 9,58 % en B VIII 87 referencia, 4,92 % en A 62, 6,05 % en QZH y 8,13 % en SSRQ. El autor advierte que las cifras de lineas aleatorias son optimistas para el volumen completo: quien verifico vio la propuesta del modelo y se omitieron 24 de las primeras 149 lineas (numeros aislados, recortes vacios, manos posteriores). En recortes rectangulares de lineas pre-cortadas kraken pierde rendimiento (14,96 % lenient en una muestra de Rats- und Richtebücher, frente a ~6 % de los modelos TrOCR).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,1 GB y el modelo es de tamano medio, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte para kraken; el entrenamiento se hizo en un Apple M2 Max (GPU de 38 nucleos, 64 GB) en unas 3,5 horas, lo que da idea de la carga.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y Apple Silicon con MPS.
- Despliegue: kraken >= 7.1 (comando `kraken` con `segment -bl ocr`); descarga de pesos via `huggingface_hub`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | CER lenient (B VIII 87 ref.) | Licencia | Disponibilidad |
|---|---|---|---|---|
| kraken-zh-kanzlei-v3 | HTR kraken (PP-OCRv6 medium afinado) | 4,93 % | MIT (repo) + Apache-2.0 (base) | Hugging Face |
| PP-OCRv6 (medium) | HTR/OCR base | 9,58 % | Apache-2.0 | Zenodo (DOI 10.5281/zenodo.21788410) |
| kraken-zh-kanzlei-v2 | HTR kraken (ronda previa) | no disponible en esta ficha | MIT | Hugging Face |
| TrOCR-large v2 | HTR transformer | ~6 % en lineas pre-cortadas de Rats- und Richtebücher (no directamente comparable) | no disponible | no disponible |

## Limitaciones y advertencias

- Especializado en un dominio muy estrecho: manos de la cancilleria de Zurich c. 1450-1550 y documentos similares; el rendimiento fuera de ese corpus no esta medido.
- Solo aleman historico; no soporta otros idiomas ni texto moderno de forma fiable.
- Las cifras de lineas aleatorias estan sesgadas al alza: el verificador vio la propuesta del modelo y se omitieron lineas problematicas.
- En recortes de lineas pre-cortadas el rendimiento cae notablemente (14,96 % lenient); el flujo previsto es pasar la pagina completa y dejar que kraken segmente.
- Riesgo de error en numeros aislados, recortes vacios y manos posteriores, segun la propia nota de evaluacion.
- Licencia: el repositorio es MIT, pero los pesos derivan de PP-OCRv6 (Apache-2.0) y sus terminos aplican a lo derivado; conviene revisar ambos antes de uso comercial.
- Los datos de entrenamiento incluyen SSRQ bajo CC BY-NC-SA 4.0, lo que puede condicionar el uso comercial del modelo resultante; el autor no lo aclara explicitamente.
- No es un modelo generativo: no admite prompts, tool calling ni razonamiento multi-paso; cualquier expectativa de ese tipo es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v3
- Version anterior v2: https://huggingface.co/ruedtim/kraken-zh-kanzlei-v2
- Dataset Ratsmanuale: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset Rats- und Richtebücher: https://huggingface.co/datasets/dh-unibe/image-text_rats-und-richtebuecher_xv-xvi
- PP-OCRv6 (modelo base): https://doi.org/10.5281/zenodo.21788410
- Modelo de segmentacion general: https://doi.org/10.5281/zenodo.22879549
- Contacto: tim.ruediger@zh.ch
