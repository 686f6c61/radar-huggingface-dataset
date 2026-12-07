# stvmllvk/AI-stem-splitter

## Resumen

AI-stem-splitter es un repositorio de Hugging Face publicado por el usuario stvmllvk cuyo contenido no es un modelo de pesos abiertos, sino material promocional de un servicio web de separacion de pistas de audio (stem separation) llamado stemout. El repositorio no incluye pesos, arquitectura, tokenizador ni configuracion de inferencia; la model card describe exclusivamente las funcionalidades del producto comercial stemout.app, accesible via navegador.

El servicio que promociona realiza separacion de fuentes musicales mediante IA: divide una cancion en 2, 7 o hasta 20 pistas (voces principales y de coro, bateria desglosada, bajo, guitarra, piano, vientos, cuerdas y otros), con modos de calidad "Standard" y "Studio". Acepta subidas de hasta 100 MB y 30 minutos en MP3, WAV, FLAC, M4A y OGG, y permite exportar en MP3, M4A, WAV y FLAC sin marca de agua.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: no hay informacion publica sobre el modelo subyacente, su arquitectura, sus datos de entrenamiento ni sus benchmarks. Cualquier evaluacion rigurosa del modelo es imposible con los datos disponibles; lo unico verificable es la existencia del repositorio y la descripcion del servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo de separacion de fuentes. La model card no menciona el tipo de red (por ejemplo, U-Net sobre espectrogramas, arquitecturas tipo Demucs, HTDemucs, Spleeter o modelos generativos de audio), ni el numero de parametros, ni la funcion de perdida.

Tampoco se detallan los datos de entrenamiento: no se indica el corpus musical utilizado, el numero de horas de audio, la composicion por generos ni si hubo etapas de ajuste fino o evaluacion subjetiva (MOS). La unica informacion tecnica indirecta es la existencia de dos modos de calidad ("Standard" y "Studio" con bajo sangrado o bleed) y de configuraciones de 2, 7 y 20 pistas, lo que sugiere distintos modelos o cabezas de salida, pero no se confirma.

## Capacidades

- Separacion de audio musical en 2 pistas (voces e instrumental).
- Separacion en 7 pistas de banda completa: voces, instrumental, bateria, bajo, guitarra, piano y otros.
- Separacion en hasta 20 pistas en modo Full Multitrack, incluyendo voces principales y de coro, piezas de bateria, vientos y cuerdas.
- Herramientas dedicadas de voz: eliminador de voz, generador de instrumental y extractor de acapella.
- Herramientas de bateria: eliminador de bateria (genera pista sin bateria y stem de bateria en una sola ejecucion) y separador de bateria en 6 o 10 piezas (bombo, caja, toms, hi-hat, platos, palmas, shakers, pandereta, etc.).
- Previsualizacion sincronizada en navegador con controles de solo, mute y volumen.
- Exportacion en MP3, M4A, WAV y FLAC sin marca de agua, en un unico ZIP.
- Procesamiento por lotes (batch uploading) para cuentas con creditos.
- Almacenamiento en la nube de 30 dias y borrado manual desde el espacio de trabajo.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por no tratarse de un modelo de lenguaje.

## Casos de uso

- Creacion de pistas de acompanamiento para versiones vocales: el servicio separa voces e instrumental en dos stems, lo que permite a un cantante practicar o grabar una cover sobre la base original sin la voz del artista.
- Extraccion de acapellas para remezclas y mashups: el modo de 2 pistas o la suite vocal aíslan la voz manteniendo profundidad estereo, util para DJs y productores que necesitan samples limpios.
- Aprendizaje auditivo de instrumentos: un baterista puede obtener la pista sin bateria y la pista de bateria aislada en una sola ejecucion para practicar sobre el tema original.
- Produccion musical en DAW: el separador de bateria en 6 o 10 piezas entrega bombos, cajas, toms, hi-hats y percusiones por separado, listos para mezcla o sampleo en el DAW.
- Karaoke y bandas sonoras para video: el eliminador de voz genera instrumentales limpias para karaoke, videos o actuaciones en directo sin necesidad de software de escritorio.
- Educacion musical y transcripcion: separar guitarra, piano, bajo o cuerdas permite a estudiantes y transcriptores escuchar cada parte aislada para transcribir acordes, lineas de bajo o arreglos de cuerda.
- Postproduccion de audio para podcast o video: la separacion de voces e instrumental facilita limpiar mezclas, sustituir musica de fondo o reequilibrar niveles sin rehacer la grabacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (SDR, SI-SDR, BSS Eval, MOS) ni comparaciones cuantitativas con otros sistemas de separacion de fuentes.

## Requisitos de hardware

- Al tratarse de un servicio en navegador, el usuario no necesita hardware local: el procesamiento se ejecuta en la infraestructura de stemout.app.
- No se especifica la GPU utilizada en servidor ni el tiempo medio de procesamiento por cancion.
- No hay pesos descargables, por lo que no aplican requisitos de VRAM, GPU recomendadas (A100, H100, RTX 4090) ni opciones de despliegue local con vLLM, llama.cpp, Ollama o TGI.
- El unico requisito del lado del cliente es un navegador moderno y conexion a internet; los archivos subidos pueden llegar a 100 MB y 30 minutos de duracion.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-stem-splitter (stemout) | Servicio web propietario | 2, 7 y hasta 20 | no disponible | Navegador, pago por uso |
| Demucs (Meta) | Modelo abierto | 4 (voz, bateria, bajo, otros) | MIT (repositorio) | Local, codigo abierto |
| Spleeter (Deezer) | Modelo abierto | 2, 4 y 5 | MIT | Local, codigo abierto |
| LALAL.AI | Servicio web propietario | 2 y multiples | Propietaria | Navegador, suscripcion |

La comparacion es aproximada: no se dispone de datos de calidad objetiva del servicio stemout que permitan situarlo frente a Demucs o Spleeter. La principal diferencia es que stemout es un servicio cerrado con facturacion por uso, mientras que Demucs y Spleeter son modelos abiertos ejecutables localmente.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene un modelo: no hay pesos, configuracion ni codigo de inferencia, solo texto promocional. No es utilizable como modelo abierto.
- No se declara licencia, lo que impide determinar condiciones de uso comercial o redistribucion.
- No se especifican los modelos subyacentes, la arquitectura ni los datos de entrenamiento, por lo que no es posible auditar sesgos, calidad o procedencia del entrenamiento.
- No hay benchmarks publicados; las afirmaciones de calidad ("Studio-grade", "low-bleed") no estan respaldadas por metricas verificables.
- El servicio es de pago por uso (pay-as-you-go) con creditos que no caducan; no hay plan gratuito ilimitado, solo creditos de registro.
- La privacidad se declara en la model card (los archivos no se usan para entrenar y se pueden borrar), pero no se aportan terminos legales ni politica de privacidad verificable en el repositorio.
- El limite de 100 MB y 30 minutos puede ser insuficiente para mezclas largas o archivos de alta resolucion.
- Riesgo de confusion: el nombre del repositorio sugiere un modelo de IA, pero el contenido es marketing de un producto; conviene no citarlo como modelo de referencia en contextos tecnicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stvmllvk/AI-stem-splitter
- Sitio del servicio promocionado: https://stemout.app
