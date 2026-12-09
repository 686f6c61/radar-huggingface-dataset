# pshetye/lm-kit-tessdata-fast

## Resumen

`pshetye/lm-kit-tessdata-fast` no es un modelo de lenguaje, sino un espejo (mirror) de ficheros de datos de Tesseract OCR. Concretamente, replica byte a byte el contenido del repositorio `lm-kit/tessdata-fast` en su revision `bc1f3580293f86fabee4b57cdff0c96a7d15bef0`, que agrupa los ficheros `*.traineddata` del paquete "fast" de Tesseract para 36 idiomas. El autor declara explicitamente que no ha modificado ningun fichero y que todos los creditos corresponden a los autores originales.

El proposito de este repositorio es servir de origen fiable y estable para que la herramienta TinyBench.Tools pueda descargar los datos de Tesseract sin depender de la disponibilidad o de los cambios en el repositorio original. Cada fichero se verifica con SHA-256 antes de su uso, lo que garantiza integridad binaria. El tamano total del repo es de aproximadamente 0,1 GB.

Es relevante unicamente en el contexto de pipelines de OCR con Tesseract que necesiten una fuente replicable de modelos de reconocimiento de texto por idioma. No contiene pesos de red neuronal en el sentido de un LLM, no tiene tokenizador ni ventana de contexto, y no debe evaluarse como un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ficheros de datos de Tesseract OCR, no es un modelo neuronal unico) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | 36 ficheros: ara, bul, ces, chi_sim, chi_tra, dan, deu, ell, eng, fas, fin, fra, heb, hin, hrv, hun, hye, ind, ita, jpn, kor, nld, nor, pol, por, ron, rus, slk, spa, srp, swe, tha, tur, ukr, vie |
| Licencia | Apache-2.0 |
| Formato de pesos | `.traineddata` (formato binario propio de Tesseract); el tag `onnx` figura en el repo pero los ficheros listados son `.traineddata` |

## Arquitectura y entrenamiento

No aplica en el sentido habitual. Los ficheros `.traineddata` de Tesseract empaquetan varios componentes: el modelo LSTM de reconocimiento de lineas de texto, datos de segmentacion, tablas de caracteres y, en su caso, datos del motor legacy. El paquete "fast" de Tesseract se entrena con un compromiso entre velocidad y precision, a costa de un tamano reducido por idioma (entre ~430 KB y ~7,9 MB por fichero en este repositorio). No hay informacion en la model card sobre el dataset de entrenamiento, numero de tokens, ni proceso de ajuste; el autor solo documenta la procedencia y los hashes.

La innovacion tecnica relevante aqui no es de modelado, sino de reproducibilidad: el repositorio fija una revision concreta y publica el SHA-256 de cada fichero, de modo que un consumidor puede verificar la integridad antes de cargarlos en Tesseract.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de texto para los 36 idiomas listados, usando Tesseract como motor.
- Cobertura de escrituras latinas, cirilicas, griega, arabe, hebrea, devanagari, armenia, tailandesa, japonesa, coreana, china simplificada y tradicional, entre otras.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo "thinking", vision mas alla del OCR clasico, ni audio.
- Verificacion de integridad mediante SHA-256 por fichero, util para pipelines reproducibles.

## Casos de uso

- Digitalizacion de archivos historicos en varios idiomas: cargar el `.traineddata` correspondiente (por ejemplo `spa.traineddata` o `fra.traineddata`) en Tesseract para extraer texto de escaneos sin necesidad de un LLM.
- Procesamiento de facturas y documentos administrativos: usar `eng.traineddata` o `spa.traineddata` con Tesseract en un pipeline batch para extraer campos de PDFs escaneados, apoyandose en la verificacion SHA-256 para garantizar que la version del modelo no cambia entre despliegues.
- OCR multilingue en aplicaciones de accesibilidad: integrar los ficheros en una app de escritorio que lea en voz alta texto de imagenes en el idioma detectado, cambiando de `.traineddata` dinamicamente.
- Pipelines de CI/CD con reproducibilidad estricta: descargar los ficheros desde este mirror fijado por revision y validar hashes antes de ejecutar tests de OCR, evitando fallos por cambios en el repositorio original.
- Extraccion de texto de capturas y documentacion tecnica: usar el paquete "fast" cuando la latencia importa mas que la precision maxima, por ejemplo en un servicio web que procesa muchas imagenes pequenas.
- Preprocesamiento para busqueda documental: convertir imagenes a texto con Tesseract y estos datos para alimentar un indice de busqueda, sin depender de un modelo generativo.
- Soporte a la traduccion asistida: extraer texto en un idioma (por ejemplo `deu.traineddata`) y pasarlo a un traductor posterior, usando este repo solo como capa OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; Tesseract es CPU-bound y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU o incluso en entornos sin GPU; el requisito es CPU y RAM suficiente para cargar el `.traineddata` del idioma en uso (maximo ~7,9 MB por fichero en este repo).
- Almacenamiento: ~0,1 GB para el repositorio completo.
- Opciones de despliegue: Tesseract (CLI o libreria), con los ficheros colocados en `TESSDATA_PREFIX`; tambien puede consumirse desde herramientas que envuelvan Tesseract (por ejemplo, wrappers de Python o Java).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la imagen, el idioma y la configuracion de Tesseract.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pshetye/lm-kit-tessdata-fast` (este repo) | Mirror de datos Tesseract "fast" | 36 | ~0,1 GB total | Apache-2.0 | Hugging Face |
| `lm-kit/tessdata-fast` (original) | Datos Tesseract "fast" | 36 | Similar | Apache-2.0 | Hugging Face |
| `tesseract-ocr/tessdata_fast` (upstream oficial) | Datos Tesseract "fast" | Amplio conjunto | Similar | Apache-2.0 | GitHub |
| `tesseract-ocr/tessdata_best` | Datos Tesseract "best" (mayor precision, mas lentos) | Amplio conjunto | Mayor | Apache-2.0 | GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts.
- La calidad del OCR depende de Tesseract y de la calidad de la imagen; el paquete "fast" prioriza velocidad sobre precision frente a "best".
- El tag `onnx` del repositorio no se corresponde con los ficheros listados (todos son `.traineddata`); conviene verificar el contenido real antes de asumir formatos.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y el README original incluidos en la carpeta `original/`.
- El repositorio es un mirror no oficial; la responsabilidad de mantenimiento y actualizaciones recae en el autor del mirror, no en los autores originales.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto porque no aplican a este tipo de artefacto.
- Para produccion, conviene fijar la revision y validar los SHA-256 publicados, tal como hace TinyBench, para evitar cambios silenciosos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/lm-kit-tessdata-fast
- Repositorio original replicado: https://huggingface.co/lm-kit/tessdata-fast/tree/bc1f3580293f86fabee4b57cdff0c96a7d15bef0
- TinyBench.Tools: https://tinybench.tools
- Proyecto Tesseract OCR (upstream): https://github.com/tesseract-ocr/tesseract
- Datos oficiales Tesseract "fast": https://github.com/tesseract-ocr/tessdata_fast
