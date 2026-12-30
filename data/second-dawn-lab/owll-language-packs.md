# Second-Dawn-Lab/owll-language-packs

## Resumen

Owl-L language packs es un repositorio de paquetes de traduccion automatica offline para Owl-L, un traductor de escritorio gratuito, privado y sin conexion desarrollado por Second-Dawn-Lab sobre las librerias compartidas dawn-core. El repositorio no contiene un modelo unico, sino 22 archivos comprimidos (2,4 GB en total) que empaquetan modelos de traduccion de la familia OPUS-MT de Helsinki-NLP convertidos al formato CTranslate2 con pesos cuantizados a int8.

Cada paquete incluye un modelo CTranslate2 (`model.bin`, `config.json`, `shared_vocabulary.json`), dos modelos SentencePiece (`source.spm` y `target.spm`) y un `manifest.json` descriptivo. La aplicacion descarga bajo demanda los paquetes que necesita el usuario, verifica el hash sha256 contra un catalogo y los descomprime en su almacen local. El ingles actua como idioma pivote: los paquetes traducen hacia o desde el ingles, y los pares entre otros idiomas se resuelven mediante traduccion en dos saltos a traves del ingles.

Su relevancia practica radica en la distribucion: ofrece modelos de traduccion ligeros (la mayoria entre 62 y 70 MB) listos para ejecutarse en CPU sin conexion, con URLs ancladas a un commit concreto del repositorio para garantizar reproducibilidad y verificacion criptografica. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion (OPUS-MT) convertido a CTranslate2 |
| Parametros totales | No disponible (los modelos individuales son de la familia OPUS-MT; no se publica el conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos cuantizados en los paquetes) |
| Idiomas soportados | Paquetes ar, de, es, fr, it, ja, ru, tr, zh, en con ingles como pivote; paquetes multilingues para ur, hi, pa, bn y pares eslavos; lista completa no disponible al truncarse la model card |
| Licencia | cc-by-4.0-or-apache-2.0 (varia por paquete: Apache-2.0 o CC-BY-4.0 segun el modelo origen) |
| Formato de pesos | CTranslate2 (`model.bin`) dentro de archivos zip, con SentencePiece (`source.spm`, `target.spm`) |
| Tamano del repositorio | 2,4 GB (22 archivos) |
| Libreria | ctranslate2 |
| Pipeline | translation |

## Arquitectura y entrenamiento

Los paquetes contienen modelos de traduccion neuronal de la familia OPUS-MT de Helsinki-NLP, basados en arquitectura Transformer encoder-decoder con vocabulario compartido en formato SentencePiece. Second-Dawn-Lab no entrena los modelos: tomando los pesos originales publicados en Hugging Face, los convierte a CTranslate2 y los cuantiza a int8 para reducir el tamano y acelerar la inferencia en CPU. Cada paquete es un zip autocontenido con el modelo, los dos modelos SentencePiece y un manifiesto con metadatos.

No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento como RLHF o DPO; esos datos pertenecen a los modelos OPUS-MT originales y no se detallan en la model card. La innovacion del repositorio es de empaquetado y distribucion: verificacion sha256, URLs fijadas a un commit y catalogo centralizado en dawn-core, orientados a despliegue privado y offline en escritorio.

## Capacidades

- Traduccion automatica entre ingles y varios idiomas europeos y asiaticos (arabe, aleman, espanol, frances, italiano, japones, ruso, turco, chino) en ambos sentidos.
- Traduccion multilingue mediante paquetes OPUS-MT `tc-bible-big`: de en, de, fr, es y pt hacia ur, hi, pa y bn, y viceversa.
- Traduccion de pares no ingleses mediante encadenamiento a traves del ingles como idioma pivote.
- Ejecucion completamente offline en CPU con CTranslate2 int8.
- Integracion en aplicaciones de escritorio mediante descarga bajo demanda y verificacion de integridad sha256.
- Uso programatico directo de los archivos como modelos CTranslate2 estandar.
- No soporta generacion de texto abierta, razonamiento, codigo, vision ni tool calling: son modelos dedicados de traduccion.

## Casos de uso

- Traductor de escritorio offline: Owl-L descarga los paquetes que necesita el usuario y traduce localmente sin enviar texto a servidores, lo que resulta adecuado para documentos confidenciales.
- Traduccion de correo y mensajeria en entornos aislados: integracion de los modelos CTranslate2 en herramientas internas sin acceso a internet, con verificacion sha256 para asegurar la procedencia de los pesos.
- Localizacion de contenidos hacia espanol: el par en-es (69 MB, Apache-2.0) permite traducir documentacion tecnica o fichas de producto en lotes con bajo consumo de memoria.
- Traduccion multilingue de textos religiosos o literarios hacia idiomas del subcontinente indio: los paquetes `tc-bible-big-inc` cubren de en, de, fr, es y pt a ur, hi, pa y bn.
- Procesamiento de documentos juridicos o administrativos entre idiomas europeos: el pivote por ingles permite cubrir pares como de-fr o it-es encadenando dos modelos sin mantener matrices completas de pares.
- Traduccion de interfaces y cadenas de software en pipelines de CI: los modelos int8 pueden ejecutarse en servidores sin GPU para pre-traducir recursos de localizacion antes de la revision humana.
- Analisis de contenido en ruso o japones: los pares ru-en y ja-en (65-68 MB) permiten normalizar textos hacia ingles para posteriores procesos de busqueda o clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los paquetes int8 de 62-70 MB caben holgadamente en cualquier GPU consumer; el consumo real de memoria es de unos pocos cientos de MB con overhead de runtime. Los paquetes multilingues `tc-bible-big` (220-223 MB) requieren algo mas de memoria pero siguen siendo ligeros.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (GTX 10xx en adelante y equivalentes).
- Opciones de despliegue: CTranslate2 (libreria nativa), aplicacion de escritorio Owl-L; al ser modelos OPUS-MT estandar tambien son utilizables con herramientas compatibles con CTranslate2. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; la cuantizacion int8 y el diseno para CPU sugieren inferencia rapida en hardware modesto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| Owl-L language packs (este repo) | OPUS-MT en CTranslate2 int8 | 62-223 MB por paquete | Apache-2.0 / CC-BY-4.0 por paquete | Offline, descarga por paquete con sha256 | Pensado para Owl-L; pivote en ingles |
| Helsinki-NLP/opus-mt-* (originales) | OPUS-MT Transformer | Mayor (pesos sin cuantizar) | Apache-2.0 / CC-BY-4.0 | Hugging Face, requiere conversion | Mismos modelos origen; sin empaquetado para escritorio |
| NLLB-200 (Meta) | Transformer multilingue | 600M-54B | CC-BY-NC (uso no comercial en la mayoria de variantes) | Hugging Face | Cobertura de 200 idiomas; licencia restrictiva para uso comercial |
| M2M-100 (Meta) | Transformer encoder-decoder | 418M-10B | MIT en pesos, con condiciones | Hugging Face | Traduccion directa entre muchos pares sin pivote; modelos mas grandes |

## Limitaciones y advertencias

- La model card esta truncada en la informacion disponible: la tabla de paquetes se corta en el paquete eslavo (`opus-mt-tc-bible-big-sla-en`), por lo que no se conoce la lista completa de los 22 archivos.
- La licencia varia por paquete (Apache-2.0 o CC-BY-4.0) y la licencia agregada del repositorio es `other` con doble opcion `cc-by-4.0-or-apache-2.0`; es necesario revisar la licencia de cada archivo antes de redistribuirlo.
- Algunos paquetes derivados de modelos CC-BY-4.0 (en-de, en-tr, ru-en) exigen atribucion a Helsinki-NLP / OPUS-MT.
- La calidad de traduccion depende de los modelos OPUS-MT originales, entrenados principalmente con corpus OPUS; no se han publicado mediciones de calidad en este repositorio.
- El pivote por ingles introduce errores acumulados en pares entre dos idiomas no ingleses.
- No aptos para tareas generativas, razonamiento, codigo o dialogo; son exclusivamente traductores.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad para estos modelos empaquetados.
- Ponerse en produccion requiere validar el rendimiento por par de idiomas, ya que no hay benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Second-Dawn-Lab/owll-language-packs
- Proyecto Owl-L: https://github.com/Second-Dawn-Lab/owll
- Librerias dawn-core: https://github.com/Second-Dawn-Lab/dawn-core
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Modelos origen OPUS-MT: https://huggingface.co/Helsinki-NLP (cada paquete enlaza su modelo fuente en la tabla de la model card)
