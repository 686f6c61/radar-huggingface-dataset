# yaroslavtk/tgnews-ocr

## Resumen

`yaroslavtk/tgnews-ocr` no es un modelo de lenguaje ni una red neuronal entrenada por el autor: es un repositorio de copias de seguridad de los ficheros de OCR que utiliza la aplicacion Android TgNews. Concretamente, contiene los ficheros de datos de idioma de Tesseract (`ukr.traineddata`, `rus.traineddata` y `eng.traineddata`) procedentes de `tessdata_fast`, junto con la libreria `tesseract4android-4.9.0.aar` de Tesseract4Android en su version 4.9.0.

Su relevancia es limitada y de caracter practico: sirve como espejo reproducible (con hashes SHA-256 documentados) de los artefactos necesarios para compilar o distribuir la aplicacion, no como un modelo evaluable con benchmarks o capacidades generativas. El repositorio declara un tamano de 0.0 GB, 0 descargas y 0 likes, y no incluye pipeline, licencia ni idiomas declarados en los metadatos de Hugging Face, aunque la model card si detalla las licencias de origen (Apache 2.0 para ambos proyectos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio; motor OCR Tesseract (LSTM) empaquetado en Tesseract4Android 4.9.0 |
| Parametros totales | No disponible (ficheros `.traineddata` de `tessdata_fast`, sin recuento publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (OCR, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (los `.traineddata` de `tessdata_fast` son modelos LSTM ya compactados) |
| Idiomas soportados | Ucraniano (`ukr`), ruso (`rus`) e ingles (`eng`) |
| Licencia | Apache 2.0 (segun la model card; no declarada en los metadatos de Hugging Face) |
| Formato de pesos | `.traineddata` (Tesseract) y `.aar` (biblioteca Android) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por su autor. Los tres ficheros `.traineddata` provienen de la rama `main` de `tesseract-ocr/tessdata_fast`, que distribuye modelos LSTM de Tesseract optimizados para velocidad de inferencia (a costa de algo de precision frente a `tessdata_best`). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste como RLHF o DPO, porque no se trata de un modelo generativo.

El cuarto artefacto, `tesseract4android-4.9.0.aar`, es la biblioteca de integracion de Tesseract para Android publicada en JitPack por `adaptech-cz/Tesseract4Android` en su release 4.9.0. La model card indica explicitamente que los ficheros no han sido modificados y proporciona hashes SHA-256 para verificar la integridad: `d59e53e2...` para `ukr.traineddata`, `e16e5e03...` para `rus.traineddata`, `7d4322bd...` para `eng.traineddata` y `bce5d641...` para el `.aar`.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, mediante el motor Tesseract incluido en Tesseract4Android.
- Deteccion de texto en tres alfabetos/idiomas: ucraniano, ruso (cirilico) e ingles (latino).
- Uso embebido en aplicaciones Android mediante la libreria `.aar`, sin necesidad de servicios en la nube.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, soporte de agentes, modo de razonamiento ni capacidades de audio.
- No se documenta soporte multilingue fuera de los tres idiomas incluidos.

## Casos de uso

- Extraccion de texto en fotos dentro de la app TgNews (Android): el caso de uso original declarado en la model card, donde el usuario fotografia contenido y la aplicacion aplica OCR local con Tesseract.
- Digitalizacion de documentos en ucraniano y ruso en dispositivos Android: los `.traineddata` de `tessdata_fast` permiten reconocer texto cirilico sin conexion, adecuado para entornos con conectividad limitada.
- Escaneo de carteles, etiquetas o notas en ingles: el fichero `eng.traineddata` cubre texto latino en ingles con el mismo motor embebido.
- Verificacion de integridad de dependencias en builds reproducibles: los hashes SHA-256 publicados permiten comprobar que los artefactos descargados coinciden con los usados por la aplicacion.
- Empaquetado offline de una app Android con OCR: al incluir el `.aar` y los `.traineddata` en el repositorio, se evita depender de descargas en tiempo de compilacion o de JitPack.
- Base para pipelines de OCR movil en proyectos derivados: al ser copias sin modificar de proyectos Apache 2.0, se pueden reutilizar en otras apps Android que necesiten OCR en ucraniano, ruso o ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, latencia ni throughput para los ficheros `.traineddata` ni para la libreria `.aar`.

## Requisitos de hardware

- VRAM: no aplica; el OCR de Tesseract se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier dispositivo Android compatible con Tesseract4Android 4.9.0, incluidos telefonos de gama media y baja.
- Opciones de despliegue: integracion como dependencia `.aar` en un proyecto Android (Gradle) junto con los ficheros `.traineddata` en el directorio de datos de la app; tambien es posible usar los `.traineddata` con el binario de Tesseract en escritorio, aunque el repositorio esta orientado a Android.
- Latencia y throughput: no disponibles; dependen del dispositivo, del tamano de la imagen y del idioma seleccionado.

## Comparativa con modelos similares

| Aspecto | `yaroslavtk/tgnews-ocr` | `tessdata_fast` (origen) | `tessdata_best` (Tesseract) |
|---|---|---|---|
| Tipo | Copia de artefactos OCR + `.aar` | Modelos LSTM de Tesseract | Modelos LSTM de Tesseract de mayor precision |
| Idiomas incluidos | `ukr`, `rus`, `eng` | Todos los de Tesseract | Todos los de Tesseract |
| Licencia | Apache 2.0 (segun model card) | Apache 2.0 | Apache 2.0 |
| Modificaciones | Ninguna (copias sin modificar) | N/A | N/A |
| Uso previsto | App Android TgNews | Uso general en Tesseract | Uso general con mayor precision |
| Rendimiento | No disponible | Optimizado para velocidad | Mayor precision, menor velocidad |

Frente a alternativas de OCR neuronal como PaddleOCR o EasyOCR, este repositorio no aporta modelos propios ni metricas comparables; su valor es exclusivamente como copia verificable de dependencias de Tesseract para Android.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo entrenado por el autor; no debe evaluarse como tal.
- Los metadatos de Hugging Face no declaran licencia ni idiomas; la licencia Apache 2.0 solo aparece en la model card y debe verificarse en los proyectos originales.
- Solo cubre tres idiomas (ucraniano, ruso e ingles); no hay soporte para espanol ni otros idiomas.
- Los modelos `tessdata_fast` priorizan velocidad sobre precision; en documentos complejos o de baja calidad la tasa de error puede ser mayor que con `tessdata_best`.
- El OCR de Tesseract es sensible a la calidad de imagen, orientacion, iluminacion y resolucion; no incluye deteccion de texto ni correccion de perspectiva por si mismo.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia de mantenimiento ni de uso en produccion fuera de la app mencionada.
- Al ser copias de terceros, cualquier actualizacion de seguridad o correccion de errores depende de los proyectos originales (`tesseract-ocr/tessdata_fast` y `adaptech-cz/Tesseract4Android`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yaroslavtk/tgnews-ocr
- `tessdata_fast` (origen de los `.traineddata`): https://github.com/tesseract-ocr/tessdata_fast
- Tesseract4Android (origen del `.aar`): https://github.com/adaptech-cz/Tesseract4Android
- Release 4.9.0 en JitPack: https://github.com/adaptech-cz/Tesseract4Android/releases/tag/4.9.0
