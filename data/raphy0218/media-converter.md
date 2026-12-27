# Raphy0218/Media-Converter

## Resumen

Media Converter v0.5.1 es una aplicacion de escritorio para Windows 10/11 (64 bits) orientada a la conversion de imagenes y videos con un principio rector claro: priorizar la preservacion de la informacion frente a la mera capacidad de convertir. No es un modelo de inteligencia artificial ni un repositorio de pesos: es un proyecto de software publicado en Hugging Face cuyo repositorio no contiene archivos de modelo (tamano de 0,0 GB). El codigo esta escrito en Rust y se distribuye como ejecutable empaquetado en un ZIP para Windows.

El problema que aborda es el de las conversiones de medios que provocan perdidas silenciosas de calidad, metadatos o capacidad de reconstruccion del original. Para ello analiza cada archivo antes de convertir, clasifica la operacion (LOSSLESS, REMUX, PIXEL-PRESERVED, LOSSY, ALPHA-LOSS, entre otras), exige autorizacion explicita del usuario cuando hay perdida y verifica el resultado comparando prediccion y medicion real. Su relevancia actual radica en el soporte de JPEG XL (libjxl v0.13.0) con recompresion reversible de JPEG y en la gestion de codecs de video modernos (H.264, H.265, AV1) mediante remux y stream copy siempre que sea posible.

El proyecto esta desarrollado por Muse AI con diseno de Raphy0218, se publica bajo licencia GPL-3.0-or-later y depende de ffmpeg/ffprobe externos, que no se incluyen por motivos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion de escritorio nativa (Rust, interfaz egui) |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Interfaz en 20 idiomas: japones, ingles, chino simplificado, chino tradicional, coreano, espanol, frances, aleman, portugues, italiano, ruso, arabe, hindi, indonesio, vietnamita, tailandes, turco, polaco, neerlandes y sueco |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | No aplica; distribucion como `Media-Converter-v0.5.1-windows-x64.zip` |
| Plataforma | Windows 10/11 64 bits |
| Dependencias externas | ffmpeg y ffprobe (no incluidos); herramientas JPEG XL cjxl, djxl y jxlinfo incluidas en carpeta `tools` (libjxl v0.13.0, BSD-3-Clause) |
| Tamano del repositorio | 0,0 GB |
| Version documentada | v0.5.1 (con version anterior v0.4.1) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, dataset ni proceso de RLHF/DPO. La arquitectura del software se basa en una aplicacion nativa de escritorio implementada en Rust con interfaz grafica egui, que orquesta herramientas externas de linea de comandos: ffmpeg y ffprobe para el procesamiento de video y audio, y el conjunto cjxl/djxl/jxlinfo de libjxl para JPEG XL.

La innovacion tecnica principal es una base de datos interna de rutas de conversion que clasifica cada combinacion de formato de entrada y salida segun el metodo optimo. El orden de prioridad es: conversion directa o de flujo de bits manteniendo los datos comprimidos originales; transcodificacion reversible o recompresion; remux o stream copy; codificacion sin perdida que preserve exactamente las muestras decodificadas; y, en ultimo lugar, codificacion con perdida de alta calidad. Cada ruta se etiqueta con su estado de implementacion y verificacion (teoricamente posible no implementada, implementada sin verificacion empirica, implementada y verificada). La tabla de auditoria de rutas puede exportarse con el argumento `--routes`.

Un aspecto destacable es la recompresion de JPEG a JPEG XL: cuando la entrada es JPEG y la salida JXL, el programa prioriza la transcodificacion reversible que conserva la informacion comprimida del JPEG en lugar de decodificar y recodificar. Si la recompresion no esta disponible, el programa bloquea la ejecucion en lugar de degradar silenciosamente a una conversion con perdida. La verificacion posterior comprueba de forma separada la coincidencia de pixeles y la reconstruccion byte a byte del JPEG original mediante djxl y SHA256. En la direccion inversa (JXL a JPEG), si existen datos de restauracion, se recupera el JPEG original sin recodificar.

## Capacidades

- Conversion de imagenes entre formatos, con JPEG XL como formato destacado y soporte de recompresion reversible de JPEG.
- Conversion de video con seleccion de codec de imagen (H.264, H.265, AV1) y modo automatico que prioriza stream copy y remux.
- Analisis previo de cada archivo con clasificacion del tipo de conversion (LOSSLESS, REMUX, PIXEL-PRESERVED, LOSSY, ALPHA-LOSS y otras) y desglose por items de lo que se conserva o se pierde.
- Flujo de autorizacion explicita: las conversiones con perdida, no reversibles o no determinables solo se ejecutan tras confirmacion del usuario, y ver la advertencia no equivale a autorizar.
- Verificacion posterior a la conversion comparando prediccion y medicion real, marcando como "no verificado" los items que no se hayan podido comprobar.
- Gestion de animaciones GIF y APNG hacia JXL con comprobacion de numero de fotogramas, duracion de visualizacion, transparencia y bucle.
- Procesamiento por lotes con arrastrar y soltar, anadido de carpetas, busqueda en subcarpetas y reproduccion de la estructura de directorios en la salida.
- Modo de duplicado de carpeta de origen que crea una carpeta hermana con sufijo descriptivo de la conversion (por ejemplo, `ABC123 jxl` o `ABC123 mp4 H.265`) y puede copiar tambien los archivos no convertibles con verificacion SHA256.
- Politica de nombres de salida con numeracion secuencial, omision o sobrescritura, prohibiendo siempre sobrescribir el archivo original.
- Pausa a nivel de archivo (no interrumpe la conversion en curso) y cancelacion que elimina los archivos parciales `.part`.
- Exportacion de informes en JSON con claves y codigos de clasificacion en ingles para su procesamiento automatico.
- Interfaz multiidioma con deteccion del idioma del sistema y cambio inmediato sin reinicio, con preferencias guardadas en `media-converter-settings.json`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision por IA.

## Casos de uso

- Digitalizacion de archivo fotografico a JPEG XL sin perdida: el programa permite convertir una coleccion de JPEG a JXL mediante recompresion reversible, conservando la posibilidad de recuperar byte a byte el JPEG original, lo que resulta adecuado para fondos documentales que exigen reversibilidad.
- Reduccion de almacenamiento en servidores de medios: la conversion de imagenes a JXL con verificacion de pixeles y de tamano antes y despues permite auditar el ahorro real sin asumir perdidas no declaradas.
- Normalizacion de codecs de video en pipelines internos: el modo automatico con prioridad de stream copy y remux evita recodificaciones innecesarias de H.264 y H.265, reduciendo el coste computacional y la perdida generacional.
- Migracion de bibliotecas de video a AV1 o H.265: la seleccion explicita de codec permite planificar transcodificaciones con advertencias previas sobre el tipo de perdida y la verificacion posterior del resultado.
- Produccion de copias de trabajo con estructura de carpetas replicada: el modo de duplicado crea una carpeta hermana con sufijo de conversion y reproduce la jerarquia original, util para equipos que necesitan mantener el original intacto y una copia convertida paralela.
- Gestion de activos graficos con transparencia y animacion: la clasificacion ALPHA-LOSS y la verificacion de fotogramas, duraciones y alfa en GIF y APNG permiten detectar perdidas de canal alfa o cambios en el bucle antes de dar por valida la conversion.
- Auditoria y trazabilidad en entornos regulados: la exportacion de informes JSON con codigos en ingles y la tabla de rutas (`--routes`) facilitan registrar que metodo se aplico a cada archivo y que items quedaron sin verificar.
- Uso en estaciones de trabajo Windows sin conocimientos de linea de comandos: la interfaz grafica con 20 idiomas y la deteccion automatica de ffmpeg y de las herramientas JPEG XL reducen la barrera de entrada para usuarios no tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion incluye mediciones cualitativas de verificacion (por ejemplo, que en una prueba con APNG de 4 fotogramas, duraciones de 100, 200, 300 y 50 ms, bucle 3 y mezcla semitransparente, se conservaron numero de fotogramas, duraciones y alfa, pero el numero de bucles paso a infinito), sin cifras de rendimiento, latencia ni throughput.

## Requisitos de hardware

- Sistema operativo: Windows 10/11 de 64 bits; no se documenta soporte para Linux ni macOS.
- GPU: no se requiere GPU; el procesamiento lo realizan ffmpeg y las herramientas de libjxl, que pueden aprovechar aceleracion por hardware si el build de ffmpeg la incluye, aunque la documentacion no lo detalla.
- VRAM: no aplica.
- CPU y RAM: no se especifican minimos en la documentacion disponible.
- Almacenamiento: el paquete se distribuye como ZIP; el tamano del repositorio en Hugging Face es de 0,0 GB, por lo que el ejecutable y las herramientas incluidas son ligeros, aunque no se da la cifra exacta.
- Dependencias obligatorias: ffmpeg y ffprobe deben instalarse por separado. El programa los busca junto al ejecutable, en `ffmpeg\bin`, en `C:\ffmpeg\bin` y en el PATH, y permite indicar la carpeta manualmente.
- Despliegue: aplicacion de escritorio local; no se documentan opciones de servidor, contenedores ni API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El proyecto es una utilidad de conversion de medios y no un modelo de IA, por lo que no existen modelos comparables en el sentido habitual de la ficha. Como alternativas funcionales del mismo ambito podrian citarse interfaces graficas sobre ffmpeg (HandBrake, Shutter Encoder) o herramientas de linea de comandos como ImageMagick y libjxl, pero no se dispone de datos en la informacion proporcionada para establecer una comparativa con cifras.

## Limitaciones y advertencias

- El repositorio de Hugging Face no contiene pesos ni modelo: es un proyecto de software con licencia GPL-3.0-or-later. Cualquier uso que implique redistribucion debe cumplir con las obligaciones de copyleft de dicha licencia.
- Requiere ffmpeg y ffprobe instalados aparte; sin ellos la aplicacion no puede procesar medios. Los codecs H.264, H.265 y AAC pueden estar sujetos a patentes y licencias segun el build de ffmpeg utilizado.
- Solo funciona en Windows 10/11 de 64 bits; no hay versiones documentadas para Linux, macOS ni ARM.
- La documentacion esta mayoritariamente en japones; la interfaz si esta traducida a 20 idiomas, pero el soporte de arabe no garantiza un diseño RTL completo ni la conformacion correcta de caracteres por limitaciones de egui.
- La verificacion no cubre todos los items: lo que no se puede comprobar se marca como "no verificado" y no se considera aprobado.
- Limitaciones conocidas en animaciones hacia JXL: en la prueba documentada el numero de bucles no se conservo y paso a infinito, y las operaciones de mezcla y descarte se convierten a fotogramas compuestos con diferencias de hasta mas o menos 1 en los pixeles; ademas, la decodificacion directa del JXL puede diferir en pocas unidades respecto a la del JPEG por redondeo en la conversion de color.
- El programa no modifica ni elimina archivos originales y prohibe sobrescribir el origen, pero el modo de duplicado puede acumular sufijos si se reconvierten carpetas ya convertidas (por ejemplo, `ABC123 jxl jxl`).
- Si la recompresion de JPEG no esta disponible, la ejecucion se bloquea en lugar de aplicar una conversion con perdida por defecto, lo que puede requerir intervencion manual del usuario.
- No se documentan politicas de sesgo, alucinacion ni comportamiento linguistico propias de modelos generativos, al no ser un modelo de IA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Raphy0218/Media-Converter
- Codigo fuente en GitHub: https://github.com/Raphy0218/Media-Converter
- Distribucion de libjxl v0.13.0 (origen de las herramientas JPEG XL incluidas): https://github.com/libjxl/libjxl/releases/tag/v0.13.0
