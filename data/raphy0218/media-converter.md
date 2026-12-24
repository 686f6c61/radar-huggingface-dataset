# Raphy0218/Media-Converter

## Resumen

Media Converter v0.4.1 es una aplicacion de escritorio para Windows 10/11 (64 bits) escrita en Rust que convierte imagenes y videos priorizando explicitamente la preservacion de la informacion frente a la mera capacidad de conversion. No es un modelo de lenguaje ni una red neuronal: es una herramienta de linea de comandos con interfaz grafica distribuida a traves de Hugging Face y GitHub bajo licencia GPL-3.0-or-later.

Su propuesta tecnica consiste en analizar cada archivo y la configuracion de salida antes de convertir, mostrando por separado que campos se conservan, cuales se pierden y cuales no se pueden determinar; las conversiones con perdida o no deterministas solo se ejecutan si el usuario las autoriza de forma explicita. Ademas, prioriza rutas que no requieren recodificacion (copia directa, transcodificacion reversible tipo JPEG Recompression y remux o stream copy) sobre el decodificado y recodificado, y verifica el resultado comparando la prediccion previa con mediciones reales.

Es relevante porque aplica de forma practica el principio de minimizar la perdida no intencionada en flujos de trabajo con formatos modernos como JPEG XL (integrando las herramientas cjxl, djxl y jxlinfo de libjxl v0.13.0) y codecs de video H.264, H.265 y AV1 mediante ffmpeg. El repositorio de Hugging Face ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion de escritorio nativa en Rust con interfaz grafica; no es un modelo de IA |
| Parametros totales | No disponible (no aplica) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles en la ficha de Hugging Face; la model card esta redactada en japones |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | No disponible (no aplica); distribucion como `Media-Converter-v0.4.1-windows-x64.zip` |
| Version | v0.4.1 |
| Sistema operativo | Windows 10/11 64 bits |
| Dependencias externas | ffmpeg y ffprobe (no incluidos); herramientas JPEG XL cjxl, djxl y jxlinfo (incluidas en la carpeta `tools`, libjxl v0.13.0) |
| Entrada/salida de imagen | JPEG, PNG, GIF, APNG y JPEG XL (JXL), entre otros formatos soportados |
| Codecs de video | H.264, H.265 y AV1 en contenedor MP4; modos de copia, remux y Lossless |
| Formatos de informe | JSON (opcion "guardar informe") |
| SHA256 del paquete | `5900269072333474672a7be2bcc3e6d5491a79b5be7d34fa44e6d4cedec71c39` |
| Tamano del repositorio en Hugging Face | 0.0 GB |
| Creado / actualizado | 2026-12-24 |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay dataset, tokens de entrenamiento ni fases de RLHF o DPO. La arquitectura es la de una aplicacion de escritorio nativa implementada en Rust para Windows, con una base de datos interna de rutas de conversion que describe, para cada combinacion de formato de entrada y salida, el metodo aplicable, el motor usado, si permite coincidencia exacta de pixeles, si permite restaurar el bitstream original, la retencion de metadatos, la posibilidad de aumento de tamano, el estado de implementacion y el estado de verificacion en maquina real. El comando `media-converter.exe --routes` exporta esa tabla de auditoria, y tanto el analisis mostrado en pantalla como dicha tabla consultan la misma base de datos.

El orden de prioridad de metodos es explicito: primero transformacion directa o de bitstream que conserva los datos comprimidos originales; segundo transcodificacion reversible o recompresion; tercero remux o stream copy; cuarto codificacion sin perdida que preserva exactamente los pixeles y las muestras de audio; y quinto codificacion con perdida de alta calidad. Cada ruta se clasifica en tres niveles de madurez: teoricamente posible pero no implementada; implementada pero sin verificacion real medida (incluida la verificacion parcial); e implementada y verificada con mediciones reales sobre material sintetico. En imagen destaca JPEG Recompression, que convierte JPEG a JPEG XL conservando la informacion comprimida original sin decodificar y recodificar, de modo que el JPEG original puede restaurarse byte a byte mediante djxl y comprobarse con SHA256. En video, la verificacion de modos Lossless se apoya en la comparacion de series framemd5 de todos los fotogramas, junto con comprobaciones independientes de formato de pixel, profundidad de bit, submuestreo de croma, espacio de color, rango de color, audio, subtitulos, capitulos y metadatos.

## Capacidades

- Conversion de imagenes entre formatos soportados, con JPEG XL como destino destacado y modo JPEG Recompression reversible para entradas JPEG.
- Conversion de video con seleccion de codec de imagen (automatico con preferencia por copia, H.264, H.265, AV1) y modos Lossless por codec (x264 qp0, x265 lossless=1, SVT-AV1 lossless=1).
- Remux y stream copy cuando el contenedor destino admite el flujo original, evitando recodificacion.
- Analisis previo por archivo con clasificacion de la conversion (LOSSLESS, REMUX, PIXEL-PRESERVED, LOSSY, ALPHA-LOSS, COLOR-LOSS, entre otras) y detalle item por item de lo que se conserva y lo que se pierde.
- Ejecucion bloqueada por defecto ante conversiones con perdida, no reversibles o no determinables, hasta que el usuario las autoriza explicitamente.
- Verificacion posterior que contrasta la prediccion con mediciones reales y marca como "no verificado" todo lo que no se pudo comprobar, sin contabilizarlo como apto.
- Restauracion del JPEG original desde un JXL generado por Recompression, con comparacion SHA256 byte a byte, incluso con EXIF presente.
- Conservacion de animaciones GIF y APNG hacia JXL en modo Lossless, con verificacion de numero de fotogramas, tiempos de visualizacion, alfa, bucle y tratamiento de blend/dispose.
- Gestion de metadatos, audio, subtitulos, capitulos y estructura de carpetas.
- Procesamiento por lotes con arrastrar y soltar, anadido de archivos y de carpetas, busqueda en subcarpetas y reproduccion de la estructura de salida.
- Modo de salida basado en duplicar la carpeta de origen junto a la original, con sufijo descriptivo del contenido de la conversion, y opcion de copiar tambien los archivos no convertibles y las carpetas vacias con comprobacion SHA256.
- Politica de nombres para colisiones (numeracion correlativa, omision o sobreescritura), con prohibicion absoluta de sobrescribir el archivo de origen.
- No modifica ni elimina archivos originales y no realiza falsas conversiones basadas solo en cambiar la extension.
- Pausa en el limite entre archivos y cancelacion con eliminacion de las salidas incompletas (`.part`).
- Generacion de informes JSON por archivo con el detalle de la verificacion.
- Interfaz en japones; no consta soporte multilingue adicional.

## Casos de uso

- Archivado fotografico con preservacion demostrable: convertir una biblioteca JPEG a JPEG XL mediante JPEG Recompression, de forma que se reduce el tamano sin perder el flujo comprimido original y pueda restaurarse el JPEG exacto si se necesita. Apropiado porque el propio flujo verifica la restauracion byte a byte con SHA256.
- Migracion de material de video entre codecs (por ejemplo H.264 a H.265 o AV1) en proyectos donde la integridad de los pixeles decodificados es obligatoria: el modo Lossless con verificacion mediante framemd5 permite confirmar que todos los fotogramas coinciden antes de dar por buena la conversion.
- Reempaquetado rapido sin recodificacion: cambiar de contenedor o reorganizar un lote de MP4 recurriendo a remux o stream copy, con lo que se evita perdida generacional y se reduce el tiempo de proceso.
- Cadena de produccion con control de calidad: usar el informe JSON de cada archivo como evidencia auditable de que la conversion fue sin perdida, de que campos quedaron sin verificar y de la variacion de tamano antes y despues.
- Preparacion de lotes de imagenes para web o distribucion: conversiones con perdida previamente analizadas y autorizadas, con conocimiento explicito de que campos como alfa, perfil de color o metadatos se pierden y con aviso en el momento del analisis.
- Consolidacion de carpetas de proyecto: la duplicacion de estructura con sufijos descriptivos (por ejemplo `ABC123 jxl` o `ABC123 mp4 H.265`) permite generar una version convertida junto a la original sin alterar la jerarquia de trabajo.
- Digitalizacion de animaciones GIF y APNG hacia JXL con comprobacion de fotogramas y tiempos de visualizacion, asumiendo y registrando las limitaciones conocidas, como el bucle que pasa a ser infinito en la verificacion realizada.
- Auditoria de metodos de conversion en un entorno corporativo: ejecutar `media-converter.exe --routes` para obtener la tabla de rutas y su estado de verificacion antes de definir una politica interna de normalizacion de formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye observaciones de verificacion sobre casos concretos, no metricas comparativas:

| Prueba descrita | Resultado reportado |
|---|---|
| JPEG con EXIF a JPEG XL (Recompression) y restauracion mediante djxl | Restauracion del JPEG original con coincidencia byte a byte por SHA256 |
| Pixeles del JXL decodificado directamente frente al JPEG decodificado | Diferencias de hasta +/- unos pocos valores por redondeo en la conversion de color, registradas en el informe |
| APNG de 4 fotogramas (100/200/300/50 ms, bucle 3, alfa, blend, dispose) a JXL Lossless | Coincidencia de numero de fotogramas, tiempos de visualizacion y alfa; el numero de bucle no se conserva y pasa a infinito; pixeles compuestos con diferencias de hasta +/-1 |
| Tamano de salida | Se muestra la variacion porcentual; un aumento de tamano se considera resultado normal y no un error |

## Requisitos de hardware

- No aplica VRAM de GPU: es una aplicacion de escritorio que no ejecuta inferencia de modelos de IA. El consumo depende de la CPU, el disco y la memoria del sistema.
- CPU: no se especifica requisito minimo; el trabajo pesado lo realizan ffmpeg y las herramientas de libjxl, por lo que se beneficia de procesadores multinucleo.
- GPU: no se documenta uso de aceleracion por GPU en la informacion disponible.
- Sistema operativo: Windows 10/11 de 64 bits.
- Espacio en disco: requiere espacio libre suficiente para los archivos de salida, con posibilidad de aumento de tamano en modos Lossless y en remux de video.
- Dependencias: ffmpeg y ffprobe deben estar instalados por separado; se buscan junto al ejecutable, en `ffmpeg\bin`, en `C:\ffmpeg\bin` y en el PATH. Las herramientas de JPEG XL se incluyen en `tools` (libjxl v0.13.0, jxl-x64-windows-static.zip).
- Opciones de despliegue: ejecutable independiente para Windows empaquetado en ZIP, mas repositorio de codigo en GitHub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Formatos y codecs clave | Licencia | Notas diferenciales |
|---|---|---|---|---|
| Media Converter v0.4.1 | Aplicacion de escritorio para Windows (Rust) | Imagen (incluido JPEG XL) y video (H.264, H.265, AV1 en MP4) | GPL-3.0-or-later | Analisis previo de perdida, autorizacion explicita, prioridad por no recodificar y verificacion posterior con informe JSON |
| cjxl / djxl (libjxl v0.13.0) | Herramientas de linea de comandos | JPEG y otras imagenes a JPEG XL, y viceversa | BSD-3-Clause y otras (segun NOTICE) | Motor de conversion incluido dentro de la aplicacion; no gestiona la interfaz, el analisis de perdida ni los flujos por lotes |
| ffmpeg / ffprobe | Suite de linea de comandos | Practicamente todos los codecs y contenedores | Segun la compilacion; advertencias de patentes en H.264, H.265 y AAC | Dependencia externa obligatoria; no impide por si misma las conversiones con perdida sin confirmacion |
| MusicBee o herramientas de conversion multimedia de escritorio | Aplicaciones de escritorio | Imagen y audio, con soporte variable de video | Propietaria o licencias variadas | No disponibles datos concretos en la informacion proporcionada para comparar |

En la informacion disponible no constan comparativas oficiales frente a otras aplicaciones; la tabla anterior se limita a herramientas mencionadas en la propia documentacion.

## Limitaciones y advertencias

- No es un modelo de IA: las secciones de arquitectura y entrenamiento no se aplican y los parametros quedan como no disponibles.
- La interfaz y la documentacion estan en japones; no consta traduccion a castellano ni a otros idiomas.
- Requiere ffmpeg y ffprobe instalados aparte. La compilacion de ffmpeg usada puede conllevar obligaciones o riesgos de licencia por patentes en codecs como H.264, H.265 y AAC, que dependen de esa compilacion concreta.
- No existe transformacion directa de bitstream entre codecs de video distintos (por ejemplo H.264 a H.265): esas conversiones implican recodificacion, y la aplicacion los indica como tales.
- Las conversiones Lossless en video pueden aumentar el tamano del archivo; un aumento de tamano no se trata como error.
- En la verificacion de animaciones APNG a JXL Lossless se midio que el numero de bucle pasa a infinito y que los pixeles compuestos difieren en hasta +/-1; la model card indica que no se puede distinguir si la causa es la conservacion dentro del JXL o la escritura al exportar con djxl.
- Los pixeles de un JXL generado por Recompression pueden diferir en unos pocos valores de los del JPEG decodificado, por redondeo en la conversion de color; la restauracion exacta se comprueba aparte con djxl y SHA256.
- La verificacion framemd5 cubre solo los datos planos de pixeles decodificados y no incluye etiquetas de espacio de color, audio, subtitulos ni metadatos; el resto de campos se verifica en items separados y puede quedar como "desconocido".
- Las conversiones con pixel format convertido (por ejemplo entrada 4:4:4 encodada como 4:2:0) se marcan como COLOR-LOSS y la coincidencia framemd5 solo aplica al formato de salida.
- El repositorio de Hugging Face muestra 0 descargas y 0 likes, y no contiene datos de idiomas ni de pipeline; la informacion de funcionamiento procede de la model card y de las etiquetas, no de pruebas independientes.
- Estado de verificacion heterogeneo: hay rutas unicamente descritas como teoricamente posibles y otras implementadas pero no verificadas; las partes no verificadas no se contabilizan como aprobadas.
- Licencia GPL-3.0-or-later: afecta a la redistribucion y a las obras derivadas, por lo que conviene revisar las implicaciones antes de integrarla en productos propietarios.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Raphy0218/Media-Converter
- Repositorio en GitHub: https://github.com/Raphy0218/Media-Converter
- Publicaciones de libjxl v0.13.0 (origen de cjxl, djxl y jxlinfo): https://github.com/libjxl/libjxl/releases/tag/v0.13.0
- Artifacto descargable citado: `Media-Converter-v0.4.1-windows-x64.zip` (SHA256 `5900269072333474672a7be2bcc3e6d5491a79b5be7d34fa44e6d4cedec71c39`)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
