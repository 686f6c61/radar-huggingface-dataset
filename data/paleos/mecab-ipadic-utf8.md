# Paleos/mecab-ipadic-utf8

## Resumen

`Paleos/mecab-ipadic-utf8` no es un modelo de lenguaje, sino un paquete de datos: el diccionario morfologico japones **mecab-ipadic 2.7.0-20070801** para el analizador [MeCab](https://taku910.github.io/mecab/), codificado en UTF-8 y ya compilado. Lo publica el usuario Paleos como dependencia del traductor de navegador Globasa, que ejecuta MeCab 0.996 compilado a WebAssembly para segmentar texto japones antes del analizador de Apertium en el par japones → globasa (jpn→qgb).

El contenido es byte a byte el del paquete Debian/Ubuntu `mecab-ipadic-utf8 2.7.0-20070801+main-3`, sin modificaciones, con cada fichero comprimido en gzip para su descarga. La pagina del traductor recupera estos ficheros desde un commit fijado del repositorio y produce una salida identica a la de MeCab nativo.

Su relevancia es de infraestructura, no de modelado: sirve para reproducir en el navegador una pipeline de analisis morfologico japones determinista. No hay pesos neuronales, ni parametros, ni contexto, ni capacidad de generacion. Cualquier uso previsto debe ser el de diccionario para MeCab (o para un front end compatible), no el de un modelo de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (diccionario compilado para MeCab, no es un modelo neuronal) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica (ficheros binarios de diccionario, comprimidos en gzip) |
| Idiomas soportados | japones (ja) |
| Licencia | other, con nombre `ipadic` (copyright NAIST 2000-2003; condiciones ICOT Free Software) |
| Formato de pesos | no aplica; ficheros `sys.dic`, `matrix.bin`, `char.bin`, `unk.dic`, `dicrc` (cada uno en `.gz`) |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni entrenamiento. Se trata del diccionario IPAdic compilado con el formato binario de MeCab 0.996: un lexico (`sys.dic`, 49.202.279 bytes sin comprimir), una matriz de costes de conexion (`matrix.bin`, 3.463.716 bytes), una tabla de categorias de caracteres (`char.bin`, 262.496 bytes), un diccionario de palabras desconocidas (`unk.dic`, 5.690 bytes) y el fichero de configuracion `dicrc` (692 bytes). El total descomprimido ronda los 53 MB; comprimido en gzip, unos 13,4 MB, dominados por `sys.dic.gz` (11.728.393 bytes) y `matrix.bin.gz` (1.674.835 bytes).

El autor documenta los sha256 de cada fichero descomprimido, lo que permite verificar la integridad. El material de origen es el repositorio [taku910/mecab](https://github.com/taku910/mecab) en el commit de la release 0.996 (`5a7db65`), y el paquete binario de Ubuntu. No hay innovacion tecnica propia: la unica aportacion es el empaquetado UTF-8 compilado y su uso como recurso web en Wasm.

## Capacidades

- Segmentacion morfologica de texto japones (tokenizacion con informacion de categoria gramatical, lectura y forma base, segun el formato de salida de MeCab).
- Analisis morfologico determinista, sin generacion de texto ni razonamiento.
- Integracion como front end de MeCab en pipelines de Apertium (par jpn→qgb) y en cualquier herramienta que consuma el formato binario de MeCab 0.996.
- Ejecutable en navegador mediante MeCab compilado a WebAssembly; salida byte a byte identica a la de MeCab nativo.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Cobertura limitada al japones; no es multilingue.

## Casos de uso

- Traduccion automatica japones → globasa en el navegador: el traductor de Globasa carga estos ficheros desde un commit fijado y los usa para segmentar el japones antes del analizador de Apertium, sin instalar nada en el cliente.
- Preprocesado de corpus japoneses: tokenizacion y lematizacion para construir indices, contar frecuencias o alimentar pipelines de NLP clasico (no neuronal) de forma reproducible.
- Reproduccion de entornos Debian/Ubuntu: al ser el contenido exacto del paquete `mecab-ipadic-utf8`, permite fijar la misma version del diccionario en contenedores o CI sin depender de los repositorios de la distribucion.
- Verificacion de integridad en despliegues: los sha256 publicados de cada fichero permiten comprobar que el diccionario desplegado no se ha alterado.
- Educacion e investigacion en morfologia japonesa: analisis de segmentacion y etiquetado gramatical con una salida determinista y bien documentada.
- Aplicaciones web ligeras de analisis de texto japones: al comprimirse a unos 13,4 MB y ejecutarse en Wasm, es viable cargarlo bajo demanda en el navegador cuando se activa el modo japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no ser un modelo de lenguaje, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican.

## Requisitos de hardware

- No requiere GPU ni VRAM: es un diccionario, no un modelo neuronal.
- Inferencia en CPU; el binario de MeCab es ligero y el cuello de botella es la lectura del diccionario (unos 53 MB descomprimidos, 13,4 MB comprimidos).
- Cabe en cualquier equipo de consumo y en el navegador mediante WebAssembly.
- Despliegue: MeCab 0.996 nativo (Linux, macOS, Windows) o compilado a Wasm para web; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del entorno y del tamano del texto de entrada.

## Comparativa con modelos similares

| Criterio | `Paleos/mecab-ipadic-utf8` | mecab-ipadic (original, EUC-JP) | mecab-ipadic-utf8 (paquete Debian/Ubuntu) | mecab-unidic |
|---|---|---|---|---|
| Tipo | Diccionario MeCab compilado | Diccionario MeCab compilado | Diccionario MeCab compilado | Diccionario MeCab compilado |
| Codificacion | UTF-8 | EUC-JP | UTF-8 | UTF-8 |
| Version | 2.7.0-20070801 | 2.7.0-20070801 | 2.7.0-20070801+main-3 | no disponible |
| Licencia | ipadic (NAIST/ICOT) | ipadic (NAIST/ICOT) | ipadic (NAIST/ICOT) | no disponible en esta ficha |
| Disponibilidad | Hugging Face, commit fijado | taku910.github.io / GitHub | Repositorios de la distribucion | Repositorios y proyectos UniDic |
| Uso en navegador | Si (Wasm, gzip) | No empaquetado para web | No empaquetado para web | No empaquetado para web |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas. Usarlo como sustituto de un LLM es un error de categoria.
- Solo japones; no cubre otros idiomas.
- Diccionario de 2007: puede no reflejar neologismos, nombres propios recientes ni variantes actuales del japones, lo que aumenta las palabras desconocidas.
- La licencia no es OSI estandar: se etiqueta como `other`/`ipadic` y exige conservar el aviso de copyright de NAIST y las condiciones de ICOT Free Software en cualquier copia, modificada o no. Conviene revisar `COPYING` antes de redistribuir.
- Sin garantia explicita: la licencia declara el software "experimental" y descarga de responsabilidad a NAIST e ICOT.
- Dependencia de la version de MeCab: los ficheros binarios estan compilados para MeCab 0.996; otras versiones o front ends pueden requerir recompilacion.
- El repositorio figura con 0 descargas y 0 likes y un tamano reportado de 0.0 GB, dato que no cuadra con los ficheros descritos; verificar el contenido real antes de confiar en las metricas de la plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Paleos/mecab-ipadic-utf8
- Licencia (`COPYING`): https://huggingface.co/Paleos/mecab-ipadic-utf8/blob/main/COPYING
- Pagina oficial de MeCab e IPAdic: https://taku910.github.io/mecab/
- Repositorio de MeCab e IPAdic: https://github.com/taku910/mecab
- Fuente del diccionario en el commit 0.996: https://github.com/taku910/mecab/tree/5a7db65493a0b57d5fc31734e65300320aaf94c8/mecab-ipadic
- Paquete fuente Debian `mecab-ipadic`: https://packages.debian.org/source/sid/mecab-ipadic
- Paquete en Ubuntu (Launchpad): https://launchpad.net/ubuntu/+source/mecab-ipadic
- Archivos originales de la release (Google Drive): https://drive.google.com/drive/folders/1-xcDvik4983YEEAOfkWhliDmarfqani_?usp=sharing
