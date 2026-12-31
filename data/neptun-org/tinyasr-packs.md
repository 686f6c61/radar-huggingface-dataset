# neptun-org/tinyasr-packs

## Resumen
neptun-org/tinyasr-packs es un repositorio espejo que redistribuye sin modificar 13 packs de idiomas del proyecto TinyASR, desarrollado originalmente por dkaraush. Cada pack agrupa los modelos de reconocimiento automatico del habla (ASR) correspondientes a un conjunto de idiomas emparentados o geograficamente cercanos, con tamanos individuales de entre 31,3 MB y 38,3 MB comprimidos, y un tamano total del repositorio de 0,5 GB.

El proposito del repositorio no es desarrollar modelos nuevos, sino ofrecer una direccion fija y versionada desde la que las aplicaciones pueden descargar los pesos. La revision de origen es `c2e03f2` del repositorio GitHub de TinyASR, y la documentacion, nuevas versiones y soporte siguen residiendo en el proyecto original.

Su relevancia practica radica en que proporciona transcripcion de voz en 36 idiomas (entre ellos ingles, ruso, ucraniano, arabe persa, hindi, tailandes y numerosas lenguas europeas de menor cobertura) con modelos de muy bajo peso, licencia Apache 2.0 y entrenamiento declarado sobre YODAS v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (arquitectura no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato propietario `.tzf.gz`) |
| Idiomas soportados | 36: af, az, bg, bs, cs, da, en, et, fa, fi, he, hi, hr, hu, id, is, lo, lt, lv, mk, mr, ms, nl, no, pl, ro, ru, sk, sl, sq, sr, sv, th, tr, uk, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | `.tzf.gz` (13 packs comprimidos; no safetensors ni GGUF) |

Tamano por pack, segun la model card:

| Pack | Idiomas | Tamano |
|---|---|---|
| `bg-sr-hr-bs-sl-mk.tzf.gz` | bulgaro, serbio, croata, bosnio, esloveno, macedonio | 36,8 MB |
| `en-ru-uk.tzf.gz` | ingles, ruso, ucraniano | 33,4 MB |
| `fa.tzf.gz` | persa | 35,8 MB |
| `he.tzf.gz` | hebreo | 37,8 MB |
| `hi-mr-ur.tzf.gz` | hindi, marati, urdu | 31,8 MB |
| `hu-fi-et.tzf.gz` | hungaro, finlandes, estonio | 37,8 MB |
| `id-ms.tzf.gz` | indonesio, malayo | 31,3 MB |
| `lt-lv.tzf.gz` | lituano, leton | 36,8 MB |
| `nl-sv-no-da-is-af.tzf.gz` | neerlandes, sueco, noruego, danes, islandes, afrikaans | 38,3 MB |
| `pl-cs-sk.tzf.gz` | polaco, checo, eslovaco | 31,8 MB |
| `ro-sq.tzf.gz` | rumano, albanes | 36,8 MB |
| `th-lo.tzf.gz` | tailandes, lao | 36,8 MB |
| `tr-az.tzf.gz` | turco, azerbaiyano | 31,3 MB |

La model card incluye el hash SHA-256 de cada fichero para verificacion de integridad.

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna de TinyASR (tipo de encoder/decoder, atencion, capas o dimensiones). Lo unico confirmado es que cada pack contiene los modelos de ASR agrupados por familias linguisticas, con ficheros comprimidos de decenas de megabytes.

Segun el repositorio original, los modelos se entrenaron principalmente sobre YODAS v3 (ESPnet, licencia CC BY 3.0), un corpus de audio de YouTube con licencias Creative Commons; la dataset card de YODAS v3 recoge la atribucion de cada fuente. No se informa de numero de tokens, horas de audio, composicion exacta del dataset ni de tecnicas de ajuste como RLHF o DPO.

## Capacidades
- Reconocimiento automatico del habla (speech-to-text) en 36 idiomas europeos, asiaticos y de Oriente Medio.
- Cobertura multilingue agrupada por packs: un mismo fichero cubre varios idiomas relacionados (por ejemplo, `en-ru-uk`, `pl-cs-sk` o `bg-sr-hr-bs-sl-mk`), lo que reduce el numero de descargas necesarias.
- Huella de almacenamiento muy reducida: entre 31,3 MB y 38,3 MB por pack comprimido.
- Verificabilidad de integridad mediante SHA-256 publicado para cada fichero.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion, marcas de tiempo, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Transcripcion de subtitulos para creadores de contenido: un pack como `en-ru-uk` permite transcribir audio en tres idiomas con un unico fichero de 33,4 MB, adecuado para flujos donde el espacio en disco o el ancho de banda de descarga es critico.
- Aplicaciones moviles o embebidas con ASR: el tamano de decenas de megabytes por pack facilita el despliegue en dispositivos con almacenamiento limitado que necesitan dictado de voz en idiomas como turco o azerbaiyano (`tr-az`).
- Busqueda y indexacion de archivos de audio en bibliotecas de podcasts o archivos de YouTube: el entrenamiento sobre YODAS v3 (audio de YouTube) hace que el dominio de los modelos sea afin a contenido hablado de esa procedencia.
- Atencion al cliente en idiomas de menor cobertura: packs como `ro-sq`, `lt-lv` o `hu-fi-et` aportan transcripcion automatica a mercados donde los modelos ASR grandes suelen ofrecer cobertura desigual.
- Archivado y documentacion de reuniones internas multilingues en organizaciones europeas: los packs regionales (`nl-sv-no-da-is-af`, `bg-sr-hr-bs-sl-mk`) cubren varios idiomas de un mismo entorno geografico con un solo artefacto.
- Prototipado e investigacion en ASR multilingue de bajo coste: la licencia Apache 2.0 y unos pesos de tamano contenido permiten integrar TinyASR en pipelines de evaluacion y comparacion sin coste de licencia.
- Despliegue reproducible en produccion: al fijar una revision concreta (`c2e03f2`) y publicar hashes SHA-256, el repositorio sirve como direccion estable para descargas automatizadas en sistemas CI/CD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, MMLU, HumanEval ni ninguna otra metrica, ni comparativas con otros sistemas ASR.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; no se publican parametros ni precision de los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Almacenamiento: 0,5 GB para el repositorio completo; entre 31,3 MB y 38,3 MB por pack comprimido.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; los pesos usan el formato `.tzf.gz` del proyecto TinyASR y requieren su runtime o libreria correspondiente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de rendimiento ni de especificaciones detalladas que permitan una comparativa cuantitativa fiable. A modo orientativo, las alternativas habituales de ASR multilingue (como Whisper de OpenAI, con modelos desde 39 M hasta 1,55 B de parametros, o MMS de Meta) no aparecen referenciadas en la informacion proporcionada; sus cifras no se incluyen para no introducir datos no verificados.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; no se documenta el equilibrado demografico ni dialectal de YODAS v3 ni de los datos de entrenamiento.
- Riesgo de alucinacion o de transcripciones incorrectas: no se publican tasas de error (WER) que permitan acotarlo.
- Sesgos de dominio: el entrenamiento declarado proviene de audio de YouTube con licencias Creative Commons, lo que puede infrarepresentar dominios tecnicos, medicos o jerga especializada.
- Idiomas disponibles: solo los 36 listados; no hay soporte declarado para espanol, frances, aleman, portugues, italiano ni chino, lo que limita su uso en equipos hispanohablantes sin otros modelos complementarios.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el dataset subyacente (YODAS v3, CC BY 3.0) exige atribucion de las fuentes, recogidas en su dataset card.
- Caveat de distribucion: este repositorio es una copia no modificada de terceros; no es la pagina oficial del proyecto y no ofrece soporte, documentacion ni actualizaciones. Conviene fijar la revision y verificar los SHA-256 antes de desplegar.
- Formato no estandar: no hay versiones en safetensors ni GGUF, por lo que pueden ser necesarios procesos de conversion o herramientas especificas del proyecto original.
- Datos ausentes: no se publican parametros, contexto, cuantizaciones, benchmarks ni requisitos de GPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/neptun-org/tinyasr-packs
- Repositorio original TinyASR: https://github.com/dkaraush/tinyasr
- Revision de origen de los modelos (`c2e03f2`): https://github.com/dkaraush/tinyasr/tree/c2e03f26442ab2e4b9e14c3919a85eede2f86d84/models
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 3.0: https://creativecommons.org/licenses/by/3.0/
