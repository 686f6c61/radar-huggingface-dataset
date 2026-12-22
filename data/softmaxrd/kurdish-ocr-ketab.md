# SoftMaxRD/Kurdish-OCR-Ketab

## Resumen

SoftMax Kurdish OCR Ketab es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto impreso en kurdo sorani (codigo de idioma `ckb`), desarrollado por SoftMax Research & Development como un ajuste fino del modelo base `iw4p/ketab-ocr`. Su funcion es convertir imagenes de lineas de texto impresas en kurdo sorani en texto Unicode editable y limpio, resolviendo un problema concreto: el modelo base, entrenado para escritura arabe generica, confunde las letras propias del sorani (ە, ڵ, ڕ, ێ, ۆ, ھ) con caracteres arabes visualmente similares e inserta joiners de ancho cero.

La relevancia del modelo radica en la mejora cuantitativa reportada por el autor: la tasa de error de caracteres (CER) pasa del 36,39 % al 1,35 % sobre un conjunto de 867 lineas reales de libros kurdos, lo que equivale a una precision del 98,65 % frente al 63,61 % del modelo original. El modelo se distribuye en formato ONNX con un tamano de 23 MB y esta disenado para ejecutarse en CPU mediante ONNX Runtime, sin necesidad de GPU. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo OCR de imagen a texto, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa lineas de texto, no secuencias de contexto) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX de 23 MB) |
| Idiomas soportados | kurdo sorani (`ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ketab_sorani.onnx`, 23 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `iw4p/ketab-ocr` ni del ajuste fino; se describe como un modelo OCR de lineas de texto exportado a ONNX, con el alfabeto almacenado dentro del propio archivo del modelo. El ajuste fino se realizo sobre el modelo base de iw4p, que estaba orientado a escritura arabe en general y no reconocia correctamente las letras especificas del sorani.

El entrenamiento del ajuste fino utilizo texto publicamente disponible y lineas generadas sinteticamente, cubriendo una amplia variedad de fuentes kurdas, tamanos, texto en negrita y calidades de escaneo. La model card no indica el numero de tokens, el volumen del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la correccion del alfabeto: el modelo emite las letras correctas del sorani (ە, ڵ, ڕ, ێ, ۆ, ھ) en lugar de caracteres arabes equivalentes, y produce Unicode limpio sin joiners de ancho cero ni diacriticos separados.

## Capacidades

- Reconocimiento de texto impreso en kurdo sorani a partir de imagenes de lineas.
- Salida en Unicode limpio y editable, apta para busqueda y procesamiento posterior.
- Procesamiento de imagenes con varias lineas apiladas: el modelo las separa y las lee linea por linea.
- Manejo de diversos tipos de letra, tamanos, texto en negrita y calidades de escaneo variables.
- Ejecucion en CPU mediante ONNX Runtime, sin requisito de GPU.
- No soporta escritura manuscrita.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales mas alla de la lectura de imagen a texto.

## Casos de uso

- Digitalizacion de libros kurdos impresos: el modelo convierte lineas escaneadas de libros en texto Unicode editable, con una precision del 98,65 % en caracteres sobre lineas reales, lo que reduce drasticamente la correccion manual posterior.
- Creacion de corpus de texto en sorani para investigacion linguistica: al producir Unicode limpio sin joiners espurios, el texto resultante se puede indexar y buscar directamente en bases de datos o motores de busqueda.
- Digitalizacion de documentos administrativos o educativos en kurdo: el modelo procesa lineas impresas de documentos con distintos tipos de letra y calidades de escaneo, adecuado para archivos con material impreso.
- Integracion en pipelines de OCR de pagina completa: combinado con un detector de lineas que recorte la pagina, el modelo lee cada linea y reconstruye el texto del documento.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar 23 MB, permite desplegar el OCR en entornos con recursos limitados o en procesos masivos de digitalizacion.
- Extraccion de texto para aplicaciones de lectura accesible: el texto limpio generado puede alimentar lectores de pantalla o sistemas de sintesis de voz en kurdo sorani.

## Benchmarks y rendimiento

| Modelo | CER (867 lineas reales de kurdo) | Precision de caracteres |
|---|---|---|
| Modelo base original (`iw4p/ketab-ocr`) | 36,39 % | 63,61 % |
| SoftMax Kurdish OCR Ketab | 1,35 % | 98,65 % |

La model card indica ademas una precision de caracteres del 99,6-100 % en paginas de prueba impresas limpias. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no requiere GPU; el autor indica que funciona en una CPU convencional.
- Compatibilidad con GPU de consumo: no aplica, al no necesitar GPU.
- Opciones de despliegue: ONNX Runtime a traves del paquete `ketab-ocr` (`pip install ketab-ocr`), con la clase `KetabOCR` cargando el archivo `ketab_sorani.onnx`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo indica que el modelo es rapido y ligero (23 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OCR (sorani) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoftMax Kurdish OCR Ketab | no disponible (ONNX de 23 MB) | no aplica (lineas) | 98,65 % precision de caracteres (CER 1,35 %) | Apache 2.0 | Hugging Face, ONNX |
| iw4p/ketab-ocr (modelo base) | no disponible | no aplica (lineas) | 63,61 % precision de caracteres (CER 36,39 %) | no disponible | Hugging Face |
| Otros modelos OCR para sorani | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable documentado en la informacion disponible es el modelo base `iw4p/ketab-ocr`, del que este modelo es un ajuste fino con una reduccion de errores de aproximadamente 27 veces.

## Limitaciones y advertencias

- Solo admite texto impreso en kurdo sorani; la escritura manuscrita no esta soportada.
- Las lineas que contienen palabras en ingles o formulas matematicas se leen con menor precision.
- Los escaneos muy danados o borrosos reducen la precision del reconocimiento.
- El modelo lee lineas de texto, no paginas completas: para paginas enteras es necesario recortar las lineas con un detector previo o proporcionar una imagen de lineas apiladas.
- La model card no documenta sesgos especificos ni tasas de alucinacion; al ser un modelo OCR, el riesgo principal es la sustitucion de caracteres en condiciones de imagen degradada.
- El modelo base pertenece a iw4p y este ajuste fino no esta respaldado por los autores originales; la licencia Apache 2.0 permite uso comercial con las obligaciones de atribucion correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/SoftMaxRD/Kurdish-OCR-Ketab
- Modelo base: https://huggingface.co/iw4p/ketab-ocr
