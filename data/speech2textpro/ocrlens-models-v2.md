# Speech2TextPro/OCRLens-Models-v2

## Resumen

OCRLens-Models-v2 es un repositorio de pesos y ficheros de inferencia publicados por Speech2TextPro para realizar reconocimiento optico de caracteres (OCR) en local, sin conexion a red. No se trata de un unico modelo neuronal entrenado de forma especifica: es un empaquetado de terceros que reune modelos Tesseract, un encoder de formulas matematicas basado en pix2text-mfr y el runtime ONNX Runtime Web en formato WASM. El repo ocupa 1,2 GB y se distribuye bajo licencia "other", que agrega las licencias de los componentes subyacentes.

Los componentes citados son 123 modelos Tesseract de `tessdata_best` (Apache 2.0, commit `e12c65a9`), el modelo para sorani `ckb` procedente de `tesstrain-ckb` (Apache 2.0, commit `bf3727a6`), la pareja encoder/decoder de `pix2text-mfr-quantized` (licencia MIT en la model card del origen, commit `4b1c45ae`, derivada de `breezedeus/pix2text-mfr`) y `runtime.bin`, que es ONNX Runtime Web 1.22.0 SIMD WASM (MIT, Microsoft). La finalidad declarada por el autor es ofrecer exclusivamente ficheros publicos de inferencia, sin documentos de usuario ni credenciales.

Su relevancia ahora es operativa mas que investigadora: permite desplegar OCR multilingue y reconocimiento de formulas en navegador o en entornos offline sin depender de servicios externos. Sin embargo, el repositorio no documenta arquitectura propia, parametros, contexto, cuantizacion ni benchmarks, por lo que cualquier evaluacion tecnica debe remitirse a los modelos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo unico; empaquetado de modelos Tesseract (CNN/LSTM de linea) y pix2text-mfr (encoder-decoder con ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se cita un fork cuantizado de pix2text-mfr (`pix2text-mfr-quantized`), sin precision especificada |
| Idiomas soportados | No disponibles en la model card; implicitamente multilingue por los 123 modelos Tesseract y el modelo sorani `ckb` |
| Licencia | other (agregado de licencias de terceros enlazadas) |
| Formato de pesos | Tesseract `traineddata`, ONNX (`.bin`) y WASM (`runtime.bin`) |

## Arquitectura y entrenamiento

No existe un proceso de entrenamiento propio documentado en la model card. El repositorio agrupa artefactos ya entrenados por terceros: los 123 modelos de reconocimiento de texto de Tesseract `tessdata_best` (redes recurrentes sobre caracteristicas LSTM en el pipeline de Tesseract), el modelo `ckb` de sorani de `tesstrain-ckb` renombrado de `ckbLayer` a `ckb`, y el par encoder/decoder de reconocimiento de formulas matematicas de `pix2text-mfr`, que segun el autor se han de usar concatenando `a.bin` y `b.bin` en un unico fichero ONNX. El uso concreto de los modelos Tesseract y de las claves de idioma dentro de OCRLens no se detalla en la informacion disponible.

El componente de ejecucion es `runtime.bin`, correspondiente a ONNX Runtime Web 1.22.0 con SIMD WASM, lo que sugiere un objetivo de inferencia en navegador o en entornos JavaScript/WebAssembly. No se informa de datos de entrenamiento, numero de tokens, composicion del dataset, RLHF/DPO, decodificacion especulativa ni ninguna innovacion tecnica propia por parte de Speech2TextPro.

## Capacidades

- Reconocimiento de texto OCR en 123 idiomas o scripts distintos mediante los modelos Tesseract enlazados.
- Reconocimiento de escritura sorani (`ckb`) con el modelo especifico incluido.
- Reconocimiento de formulas matematicas mediante el encoder y decoder ONNX de `pix2text-mfr`.
- Inferencia local y offline: los ficheros se orientan a ejecucion sin servicio remoto.
- Ejecucion en navegador o WebAssembly mediante ONNX Runtime Web 1.22.0 con SIMD.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision general ni audio.
- No se declara soporte multilingue a nivel de modelo unico ni deteccion de idioma.

## Casos de uso

- Digitalizacion de documentos escaneados offline: usar los modelos Tesseract de `tessdata_best` para extraer texto de PDF e imagenes en entornos sin red, con cobertura de 123 idiomas y sin enviar documentos a terceros.
- Procesamiento en el navegador: desplegar `runtime.bin` junto con los pesos ONNX para ejecutar OCR del lado del cliente en una aplicacion web, evitando subir imagenes al servidor.
- Digitalizacion de textos en sorani: aplicar el modelo `ckb` a documentos en escritura sorani, un script con menos cobertura en motores OCR generalistas.
- Extraccion de formulas matematicas: convertir imagenes de ecuaciones en representacion estructurada con el encoder/decoder de `pix2text-mfr`, util en escaneo de apuntes y articulos tecnicos.
- Digitalizacion para cumplimiento de privacidad: al no incluir documentos de usuario ni credenciales y ejecutarse localmente, encaja en flujos con requisitos de tratamiento on-premise.
- Ingesta para pipelines de busqueda: pasar paginas escaneadas por Tesseract y volcar el texto a un indice para busqueda documental o RAG, manteniendo todo el proceso en la infraestructura propia.
- Digitalizacion asistida en escritorio: integrar los modelos en herramientas de captura masiva de documentos con lotes de imagenes y control local de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas de exactitud de caracter o palabra, ni cifras de latencia o throughput para OCRLens-Models-v2, ni comparativas con otros motores. Tampoco se informa del rendimiento por idioma de los 123 modelos Tesseract.

## Requisitos de hardware

- VRAM: no disponible. Los modelos Tesseract y los ONNX no requieren GPU y funcionan en CPU; no se indican requisitos de memoria concretos.
- GPU recomendadas: no aplica segun la informacion disponible; el ejecutable citado es WASM sobre ONNX Runtime Web.
- GPU de consumo: el empaquetado no depende de GPU NVIDIA/AMD para su funcionamiento declarado; puede ejecutarse en CPU, aunque no se detalla consumo.
- Despliegue: inferencia local con los ficheros incluidos y `runtime.bin` (ONNX Runtime Web 1.22.0 SIMD WASM) en navegador o entorno WebAssembly; los modelos Tesseract se sirven desde su formato nativo `traineddata`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repositorio ocupa 1,2 GB, cantidad a considerar en clientes web y en dispositivos con poco espacio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| OCRLens-Models-v2 | Empaquetado de OCR (Tesseract + ONNX) | 123 modelos Tesseract y sorani `ckb` | other (agregada) | Hugging Face, 1,2 GB |
| tesseract-ocr/tessdata_best | Conjunto de pesos OCR | 123 modelos | Apache 2.0 | GitHub, commit citado |
| breezedeus/pix2text-mfr | Encoder/decoder de formulas | No disponible | MIT segun la model card de origen | Hugging Face |
| 6ebeng/tesstrain-ckb | OCR sorani | Sorani | Apache 2.0 | GitHub, commit citado |

Las tres alternativas son las fuentes directas de los componentes, por lo que no hay diferencias de rendimiento documentadas: simplemente permiten obtener los mismos pesos sin el empaquetado de Speech2TextPro.

## Limitaciones y advertencias

- No hay documentacion propia del proceso de entrenamiento, evaluacion ni de los datos usados; los unicos datos tecnicos provienen de los repositorios de origen.
- La licencia declarada es "other": el uso comercial exige verificar individualmente las licencias de los componentes Tesseract (Apache 2.0), sorani (Apache 2.0), pix2text-mfr (MIT) y ONNX Runtime Web (MIT). El campo de licencia combinado no aclara las condiciones exactas.
- Los modelos Tesseract tienen sesgos de dominio y precisión variable segun calidad de imagen, idioma y tipografia; no se reportan tasas de error.
- El modelo de formulas `pix2text-mfr` puede fallar en ecuaciones manuscritas o con notacion compleja; no hay metricas publicadas para esa variante cuantizada.
- El paquete pesa 1,2 GB, lo que afecta al tiempo de carga en navegador y al uso de memoria del cliente.
- Los 123 modelos Tesseract cubren idiomas distintos; no se indica la calidad por idioma ni una deteccion automatica de idioma.
- La inferencia en wyebAssembly con SIMD depende de compatibilidad del navegador o runtime; entornos sin SIMD pueden no ejecutar `runtime.bin`.
- No se declara contexto, parametros ni capacidad de generacion: el paquete es exclusivamente OCR y reconocimiento de formulas.
- El repositorio tiene 0 descargas y 0 likes y una unica actualizacion el 2026-12-26, sin historial de mantenimiento que garantice soporte a largo plazo.

## Enlaces

- Hugging Face: https://huggingface.co/Speech2TextPro/OCRLens-Models-v2
- Tesseract `tessdata_best`: https://github.com/tesseract-ocr/tessdata_best/tree/e12c65a915945e4c28e237a9b52bc4a8f39a0cec
- Tesstrain sorani `ckb`: https://github.com/6ebeng/tesstrain-ckb/tree/bf3727a6fa59acf438679a065f867b1672e96654
- Pix2Text MFR cuantizado: https://huggingface.co/Brian314/pix2text-mfr-quantized/tree/4b1c45ae364c5e97c644281b89c25987ee1bce8c
- Pix2Text MFR original: https://huggingface.co/breezedeus/pix2text-mfr
- ONNX Runtime Web 1.22.0 (SIMD WASM, MIT, Microsoft): incluido como `runtime.bin` en el repositorio; no se proporciona enlace directo en la model card.
