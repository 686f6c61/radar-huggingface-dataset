# ptaru/WordSync

## Resumen

WordSync es un modelo de alineamiento forzado (forced alignment) a nivel de palabra para letras de canciones cantadas. Lo desarrolla ptaru y se publica en Hugging Face bajo licencia Apache 2.0. Su funcion es recibir un stem vocal aislado y la letra correspondiente, y devolver marcas temporales por palabra, incluyendo coros de fondo que se solapan con la voz principal.

El modelo es extremadamente pequeno: 853 KB de pesos en su version WebGPU, con implementaciones en Swift (Core ML), JavaScript (WebGPU) y Python (ONNX). Esta disenado para ejecutarse en dispositivo, con velocidades superiores a 100x tiempo real en CPU modernas y mas de 1000x en GPU y NPU. Su relevancia radica en que resuelve un problema tradicionalmente costoso (alinear letras con audio cantado) con un modelo de menos de 1 MB y latencia minima.

La arquitectura y el numero de parametros no se detallan en la informacion disponible; la model card se centra en el rendimiento y los formatos de despliegue. El modelo lee las letras a traves del alfabeto a-z con diacriticos eliminados, por lo que la romanizacion de la letra es critica para idiomas no latinos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos de 853 KB en formato weightpack) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados en weightpack, ONNX y Core ML) |
| Idiomas soportados | multilingual, en, es, fr, de, it, pt, id, ko, ja, zh, ar, yo, pcm, hi, bn, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | weightpack (0.85 MB), Core ML (.mlpackage 8.4 MB, .aar 0.95 MB), ONNX (20.8 MB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion ni datos de entrenamiento en cuanto a tokens o composicion del dataset). La model card indica que todas las versiones se construyen a partir de un unico conjunto de pesos (`model/wordsync.weightpack`) y que sus marcas temporales coinciden casi siempre con un margen de 20 ms.

El modelo fue entrenado sobre salidas de VocalSplit (un separador de voz) y no sobre mezclas completas, que segun la model card rinden mal. Tampoco se detalla si hubo RLHF, DPO ni tecnicas de alineamiento especificas. La entrada es un stem vocal aislado y la letra (LRC con marcas de linea o texto plano), y la salida son timestamps por palabra.

## Capacidades

- Alineamiento forzado a nivel de palabra entre letra y audio cantado.
- Manejo de coros de fondo entre corchetes, que pueden solaparse con la voz principal y con otras lineas.
- Indicador de confianza para coros de fondo (`sureness`, `isSure`, `line.sure`), conservador: aproximadamente la mitad de las lineas rechazadas estaban bien colocadas.
- Soporte multilingue amplio (20 idiomas listados), condicionado a una buena romanizacion de la letra al alfabeto a-z sin diacriticos.
- Ejecucion en dispositivo en Swift (Core ML, iOS 17 / macOS 14), JavaScript (WebGPU) y Python (ONNX).
- Alineamiento progresivo mientras llega el audio (`WordAligner.Progress`, `createTimer`), con `settled()` para lineas que ya no cambian.
- Deteccion de desajuste entre letra y audio: la funcion devuelve `nil` si la letra no corresponde al audio.
- No se mencionan capacidades de generacion de texto, vision, tool calling ni agentes.

## Casos de uso

- Reproductores de musica con karaoke a nivel de palabra: el modelo alinea la letra con el stem vocal y permite resaltar cada palabra en tiempo real, con marcas de hasta 100 ms en el 90,2% de las palabras en JamendoLyrics.
- Aplicaciones moviles de karaoke en iOS y macOS: la version Core ML (8,4 MB, o 0,95 MB con WeightPack) se integra como paquete Swift y funciona sin conexion en iPhone y Mac.
- Karaoke web sin backend: la version JavaScript con WebGPU se sirve como archivos estaticos (0,85 MB de pesos) y se integra en un reproductor en el navegador, como en VocalSplit-web.
- Edicion y sincronizacion de letras para sellos o plataformas: generar archivos LRC con timestamps por palabra a partir de stems vocales, acelerando la produccion de contenido sincronizado.
- Investigacion en MIR (Music Information Retrieval): usar el modelo como linea base o componente de pipelines de analisis de voz cantada, con implementacion en Python sobre ONNX.
- Herramientas de accesibilidad: sincronizacion de letras para personas con discapacidad auditiva en aplicaciones de reproduccion, con soporte para coros de fondo.
- Procesamiento por lotes en servidor: con mas de 100x tiempo real en CPU y mas de 1000x en GPU, alinear catalogos completos de canciones en minutos.

## Benchmarks y rendimiento

| Conjunto | Palabras colocadas | Dentro de 100 ms | Dentro de 300 ms | Mas de 1 s fuera |
| --- | ---: | ---: | ---: | ---: |
| JamendoLyrics | 90,2% | 98,1% | no disponible | 0,5% |
| 240 canciones comerciales | 85,8% | 98,2% | no disponible | 0,4% |

Ninguno de los dos conjuntos se uso en entrenamiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos ocupan 853 KB (weightpack), 0,95 MB (.aar), 8,4 MB (.mlpackage) y 20,8 MB (.onnx), por lo que la huella de memoria es minima.
- Cabe en cualquier GPU de consumo, e incluso en CPU y NPU; no se requiere GPU dedicada.
- Rendimiento: mas de 100x tiempo real en la mayoria de CPU modernas y mas de 1000x en la mayoria de GPU y NPU modernas.
- Opciones de despliegue: Core ML en iOS 17 / macOS 14 (paquete Swift), WebGPU en navegador (JavaScript), ONNX en Python (`pip install -r python/requirements.txt`).
- Latencia: no se proporcionan cifras absolutas; la carga inicial en dispositivo es lenta y se recomienda reutilizar el objeto `WordTimer` entre canciones.
- Requisito de entrada: stem vocal aislado (salida de VocalSplit); las mezclas completas rinden mal.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. La model card no incluye comparativas con otras herramientas de alineamiento forzado (como Montreal Forced Aligner, WhisperX o similares). Criterios a comparar si se dispusiera de datos: tamano de pesos (853 KB frente a modelos de decenas o cientos de MB), ejecucion en dispositivo (Core ML, WebGPU, ONNX), soporte de coros de fondo solapados, licencia Apache 2.0 y cobertura de 20 idiomas.

## Limitaciones y advertencias

- Requiere un stem vocal aislado; con mezclas completas el rendimiento es pobre.
- La letra debe romanizarse al alfabeto a-z sin diacriticos; el resultado depende de la calidad de la romanizacion, especialmente en arabe, hindi, coreano, japones y chino.
- Los coros de fondo son mucho mas dificiles de alinear que la voz principal; el indicador de confianza es conservador y conviene usar resaltado por linea cuando no sea fiable.
- Para texto plano sin marcas de linea, las lineas ya mostradas pueden moverse al completarse la cancion; se recomienda ejecutar un alineamiento completo al final.
- Las marcas de linea del LRC de entrada pueden estar desviadas en uno o dos segundos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limites de contexto.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ptaru/WordSync
- VocalSplit: https://huggingface.co/ptaru/VocalSplit
- VocalSplit-web (reproductor con runtime WebGPU): https://github.com/ptaru/vocalsplit-web
- WeightPack (reconstruccion del paquete en dispositivo): https://github.com/ptaru/weightpack
- Repositorio de WordSync: no disponible como URL independiente en la informacion proporcionada (se citan rutas internas `Sources/`, `web/`, `python/`, `model/`, `build/` y `download/`).
