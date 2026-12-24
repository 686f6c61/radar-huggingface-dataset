# Titlehhhh/captchaocr-ppocrv6-medium_onnx

## Resumen

CaptchaOCR PP-OCRv6 medium (ONNX) es la exportacion a ONNX Runtime Web de un reconocedor OCR especializado en captchas basado en la arquitectura PP-OCRv6 en su variante medium, afinado por el usuario Titlehhhh sobre 24 tipos de captcha resolubles por OCR. El repositorio contiene unicamente los pesos en fp16 (`model_fp16.onnx`) y la lista de caracteres (`character_list.txt`) con 18.762 clases de salida, con un tamano total de 0,1 GB.

El modelo resuelve el reconocimiento de texto en imagenes de captcha de distintos generadores (incluidos tipos asociados a mapas de Minecraft), produciendo una secuencia de hasta 40 caracteres por imagen. Su relevancia radica en que es un checkpoint pequeño, de licencia Apache-2.0 y directamente ejecutable en navegador mediante ONNX Runtime Web, lo que permite desplegar un solucionador de captchas sin backend.

La entrada es un tensor `pixel_values` float32 de forma `[batch, 3, 48, 320]` en orden de canales BGR normalizado a [-1, 1], y la salida son logits float32 de forma `[batch, 40, 18762]` antes de softmax. El checkpoint original en formato Transformers es `Titlehhhh/captchaocr-ppocrv6-medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 (reconocedor de texto, variante medium) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de imagen `[batch, 3, 48, 320]`, salida de hasta 40 caracteres) |
| Tipos de cuantizacion | fp16 (unico archivo publicado: `model_fp16.onnx`) |
| Idiomas soportados | no disponibles (alfabeto de 18.762 clases; incluye renders en cirilico segun `dataset/out_ru`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (fp16) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto PP-OCRv6 en variante medium, exportado a ONNX para su ejecucion en ONNX Runtime Web. El checkpoint fue afinado sobre 24 tipos de captcha "OCR-ables" (receta `all24_v1`), con un vocabulario de salida de 18.762 clases donde el indice 0 es el caracter en blanco. La salida son logits crudos de hasta 40 posiciones por imagen.

El entrenamiento se realizo sobre renders locales (`dataset/out` y `dataset/out_ru`) con los generadores sin semilla fija. No se dispone de informacion sobre el numero de tokens, composicion del dataset ni sobre el uso de RLHF o DPO; al tratarse de un modelo OCR, estos conceptos no aplican de la misma forma que en un LLM. La model card menciona protocolos de decodificacion evaluados: greedy, greedy enmascarado, beam enmascarado y TTA + beam enmascarado. No se documenta ninguna innovacion arquitectonica adicional respecto a PP-OCRv6.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de captcha de 24 tipos distintos.
- Salida de hasta 40 caracteres por imagen con un vocabulario de 18.762 clases (incluye alfabetos no latinos como cirilico, segun los renders `out_ru`).
- Ejecucion en navegador mediante ONNX Runtime Web, sin backend.
- Compatible con estrategias de decodificacion avanzadas (greedy, beam enmascarado, TTA) que mejoran la precision frente a greedy simple.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio: es un modelo especifico de OCR de captchas.
- Los 3 tipos de captcha "word-to-number" no se resuelven por OCR; requieren un solucionador aparte (`webapp/numberword.py`).

## Casos de uso

- Automatizacion de pruebas de extremo a extremo: el modelo permite resolver captchas en suites de test que validan flujos de registro o login sin intervencion humana, ejecutandose en el navegador con ONNX Runtime Web.
- Demostracion interactiva en navegador: integrado en la demo publica `titlehhhh.github.io/CaptchaOCR/demo/`, permite a un usuario subir una imagen de captcha y obtener la transcripcion directamente en cliente.
- Investigacion sobre robustez de captchas: al evaluar sobre 27 tipos con 5.400 imagenes, sirve como linea base para medir que generadores resisten mejor el OCR (los mas debiles son `XProtect/map`, `InstantlyMoist/Captcha`, `XProtect/code` y `sonar/complex`).
- Procesamiento offline en entornos con recursos limitados: al ocupar 0,1 GB en fp16, cabe en dispositivos sin GPU dedicada y puede ejecutarse en CPU.
- Clasificacion y filtrado de imagenes en pipelines de datos: permite etiquetar automaticamente captchas recogidos en datasets de scraping para su posterior analisis o limpieza.
- Integracion como componente en un solucionador completo: combinado con `webapp/numberword.py` para los 3 tipos word-to-number, cubre los 27 tipos evaluados.
- Auditoria de seguridad de captchas propios: un desarrollador puede usar el modelo para comprobar si los captchas que genera su aplicacion son resistentes al reconocimiento automatico.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos sobre renders locales, con banda de respuesta real cuando el tipo la tiene y fotograma completo en caso contrario; generadores sin semilla):

Holdout agrupado del split de entrenamiento (24 tipos OCR-ables, 4.802 filas, decodificacion greedy):

| Metrica | Valor |
|---|---|
| Exactitud mediana (exact) | 0,9475 |
| Exactitud micro (exact) | 0,8873 |
| CER mediano | 0,0153 |
| CER micro | 0,0318 |

Muestra independiente con semilla 42 sobre los 27 tipos (200 filas por tipo, 5.400 filas; los 3 tipos word-to-number excluidos del entrenamiento puntuan 0):

| Decodificacion | Exact mediana | Exact micro | CER |
|---|---:|---:|---:|
| Greedy base | 0,9300 | 0,7872 | 0,1391 |
| Greedy enmascarado | 0,9300 | 0,7876 | 0,1381 |
| Beam enmascarado | 0,9400 | 0,7893 | 0,1373 |
| TTA + beam enmascarado | 0,9450 | 0,7983 | 0,1350 |

Resultado especifico adicional: `haq/mapcha/map` alcanza 0,925 con TTA + beam enmascarado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita, pero el repositorio completo ocupa 0,1 GB en fp16, por lo que la huella en memoria es inferior a 1 GB.
- GPU recomendadas: no se especifican; al ser un modelo de 0,1 GB, cualquier GPU moderna (o incluso CPU) es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: ONNX Runtime Web (objetivo principal, ejecucion en navegador), y cualquier runtime compatible con ONNX como ONNX Runtime en Python/C++. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos publicados que permitan comparar este modelo con alternativas concretas de la misma categoria (reconocedores OCR especializados en captcha en formato ONNX). Los datos disponibles solo comparan el modelo consigo mismo bajo distintas estrategias de decodificacion. Se indica por tanto "no disponible".

## Limitaciones y advertencias

- Los 3 tipos de captcha word-to-number no se resuelven por OCR y puntuan 0; requieren el solucionador `webapp/numberword.py`.
- Los tipos mas debiles son `XProtect/map`, `InstantlyMoist/Captcha`, `XProtect/code` y `sonar/complex`.
- La evaluacion se realizo sobre renders locales con generadores no sembrados, lo que introduce variabilidad no controlada en las metricas.
- El vocabulario de 18.762 clases incluye caracteres de alfabetos no latinos (se menciona `dataset/out_ru`), pero no se documenta que idiomas estan cubiertos formalmente.
- El uso de este modelo para resolver captchas de terceros puede infringir los terminos de servicio de los sitios afectados y, en algunas jurisdicciones, la legislacion aplicable; la licencia Apache-2.0 no exime de esas obligaciones.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (en el sentido de confusiones de caracteres) mas alla de las metricas CER publicadas, ni de comportamiento en dominios fuera de los captchas evaluados.
- El modelo no es un LLM y no debe usarse para generacion de texto, razonamiento ni tareas generales.

## Enlaces

- Hugging Face (ONNX): https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium_onnx
- Checkpoint Transformers original: https://huggingface.co/Titlehhhh/captchaocr-ppocrv6-medium
- Demo en navegador: https://titlehhhh.github.io/CaptchaOCR/demo/
