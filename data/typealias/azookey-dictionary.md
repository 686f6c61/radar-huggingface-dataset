# typealias/azooKey-dictionary

## Resumen

`typealias/azooKey-dictionary` no es un modelo de lenguaje entrenado, sino un paquete de datos: el diccionario de conversion kana-kanji del teclado japones azooKey, empaquetado sin modificaciones como un unico Apple Archive (`dictionary.aar`) comprimido con LZFSE. Lo publica el usuario `typealias` a partir del repositorio `ensan-hcl/azooKey_dictionary_storage`, y su proposito es permitir que un teclado en iOS descargue el diccionario completo en una sola transferencia verificable mediante SHA-256.

El archivo contiene 3.626 ficheros que ocupan 42 MB descomprimidos, aunque el tamano del repositorio en Hugging Face figura como 0.0 GB. Se usa junto a la libreria `AzooKeyKanaKanjiConverter` (licencia MIT) pasandole la ruta del directorio `Dictionary` extraido. Es relevante para desarrolladores de teclados o IME en japones que necesiten un diccionario de conversion con licencia permisiva (Apache 2.0) y una distribucion reproducible.

Al tratarse de un artefacto de datos y no de una red neuronal, no hay parametros, contexto, arquitectura ni benchmarks que reportar; los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un diccionario de datos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Apple Archive (`dictionary.aar`, compresion LZFSE); no son pesos de modelo |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Contenido | 3.626 ficheros, 42 MB descomprimidos |
| Origen | `ensan-hcl/azooKey_dictionary_storage`, commit `b96b78357d5697eea1809850aad0a8032995aa65` (2026-11-09), carpeta `Dictionary/` |
| SHA-256 | `e79e9d92b3f6170fced2a58d374997c0a147d1469f4c2c5b98818bd26ac536cd` |
| Tamano del repo en Hugging Face | 0.0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

No aplica. El artefacto no es un modelo entrenado ni contiene pesos: es un empaquetado del diccionario de conversion kana-kanji de azooKey tal cual, sin modificaciones, en un unico Apple Archive comprimido con LZFSE. El diccionario proviene del repositorio `ensan-hcl/azooKey_dictionary_storage` en el commit indicado y se extrae en plataformas Apple con `mkdir Dictionary && aa extract -i dictionary.aar -d Dictionary` o mediante el framework AppleArchive.

La unica "innovacion" tecnica del paquete es la forma de distribucion: agrupar los 3.626 ficheros en un solo archivo con hash SHA-256 publicado, de modo que un teclado iOS pueda descargarlo y verificarlo en una unica transferencia. El consumo se realiza con `AzooKeyKanaKanjiConverter` (MIT) mediante `KanaKanjiConverter(dictionaryURL: …/Dictionary)`.

## Capacidades

- Conversion kana-kanji para entrada de texto en japones (IME / teclado).
- Datos de diccionario en formato de ficheros de texto/binarios consumibles por `AzooKeyKanaKanjiConverter`.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- Unico idioma soportado: japones.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Teclado japones en iOS: distribuir el diccionario de azooKey a la app mediante una unica descarga de `dictionary.aar` y verificar la integridad con el SHA-256 publicado antes de extraerlo en el directorio `Dictionary`.
- Integracion con `AzooKeyKanaKanjiConverter`: inicializar el conversor con `KanaKanjiConverter(dictionaryURL:)` para obtener conversion kana-kanji en una app propia.
- Pipelines de compilacion y empaquetado de apps: incluir el archivo en el bundle o en un servidor de recursos y automatizar la comprobacion de hash en CI.
- Replicacion reproducible del diccionario: fijar la version exacta mediante el commit de origen y el SHA-256 para garantizar builds deterministas.
- Desarrollo de IME alternativos: reutilizar el diccionario Apache 2.0 en otros teclados o prototipos de entrada en japones.
- Auditoria y estudio de diccionarios de conversion kana-kanji: inspeccionar los 3.626 ficheros extraidos para analizar cobertura lexica o disenar mejoras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es un artefacto de datos de 42 MB descomprimidos.
- Almacenamiento: aproximadamente 42 MB para el directorio `Dictionary` extraido, mas el tamano del `.aar` comprimido.
- Plataformas de extraccion: AppleArchive (`aa extract`) o el framework AppleArchive en macOS/iOS; en otras plataformas hace falta una herramienta compatible con Apple Archive y LZFSE.
- No aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste relevante es la descarga y la extraccion del archivo.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion recibida; el artefacto es un diccionario empaquetado, no un modelo, por lo que la comparacion con modelos de lenguaje no resulta aplicable.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; solo aporta datos de conversion kana-kanji.
- Solo cubre japones; no hay soporte multilingue.
- El paquete se distribuye "unmodified": no incorpora correcciones ni actualizaciones respecto al commit `b96b78357d5697eea1809850aad0a8032995aa65` del repositorio de origen.
- La extraccion depende de herramientas AppleArchive/LZFSE; en entornos no Apple puede requerir software adicional.
- El repositorio figura con 0.0 GB y 0 descargas, por lo que la disponibilidad y el mantenimiento del paquete no estan contrastados.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de LICENSE y NOTICE del proyecto original.
- La libreria consumidora `AzooKeyKanaKanjiConverter` tiene licencia MIT, distinta de la del diccionario; hay que respetar ambas.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/azooKey-dictionary
- Repositorio de origen del diccionario: https://github.com/ensan-hcl/azooKey_dictionary_storage
- Proyecto azooKey: https://github.com/azooKey/azooKey
- Libreria conversora: https://github.com/azooKey/AzooKeyKanaKanjiConverter
