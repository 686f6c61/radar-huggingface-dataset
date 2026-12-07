# siriusahelp/zedpdf-voices

## Resumen

ZedPdf voices es un repositorio de voces de síntesis de voz (text-to-speech) en formato Piper y ONNX, publicado por el usuario siriusahelp. No se trata de un modelo de lenguaje generativo, sino de una colección de modelos acústicos de TTS empaquetados para su uso en la aplicación Android ZedPdf, que ofrece lectura en voz alta en el propio dispositivo. El repositorio agrupa las voces originales del proyecto rhasspy/piper-voices (con licencia MIT) junto con algunas voces comunitarias publicadas por k2-fsa/sherpa-onnx.

El paquete incluye un fichero `voices.json` que cataloga cada voz con su fichero, tamano, hash SHA-256, calidad (standard o high) y licencia, ademas de un directorio `voices/<id>/` por voz que contiene el modelo `.onnx`, su fichero de configuracion `.onnx.json` y un `MODEL_CARD` con creditos y licencia. El repositorio ocupa 5,0 GB y esta etiquetado unicamente para el idioma ingles.

Su relevancia es practica: ofrece un conjunto listo para desplegar de voces TTS ligeras y ejecutables en el dispositivo (sin conexion), pensadas para integracion en aplicaciones moviles. Conviene senalar que la licencia global figura como "other" y que cada voz conserva su propia licencia, con varias restringidas a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (modelos acusticos ONNX para TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other (cada voz mantiene su propia licencia; varias solo no comercial) |
| Formato de pesos | ONNX (`.onnx` con configuracion `.onnx.json`) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de los modelos. Por el etiquetado y la libreria declarada (piper), se trata de voces del sistema Piper, que emplea modelos acusticos exportados a ONNX para sintesis de voz local. Cada voz se distribuye como un fichero `.onnx` acompanado de un `.onnx.json` con sus parametros de configuracion, y el conjunto se organiza mediante un `voices.json` que actua como indice con metadatos de tamano, hash SHA-256 y calidad.

No se proporciona informacion sobre datos de entrenamiento (numero de horas de audio, composicion del corpus, idioma de los hablantes) ni sobre procesos de ajuste o evaluacion. Las voces proceden de dos fuentes: el proyecto rhasspy/piper-voices (MIT) y algunas voces comunitarias de k2-fsa/sherpa-onnx. Cada voz incluye su propio `MODEL_CARD` con creditos y licencia, que es la referencia autorizada para conocer sus condiciones de uso.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto.
- Ejecucion en el dispositivo mediante modelos ONNX, sin dependencia de servicios en la nube.
- Dos niveles de calidad declarados en el catalogo: standard y high.
- Integracion prevista en la aplicacion Android ZedPdf para lectura en voz alta.
- Verificacion de integridad de cada voz mediante hash SHA-256 incluido en `voices.json`.
- Soporte de multiples voces seleccionables a traves del indice `voices.json`.

## Casos de uso

- Lectura en voz alta en Android: la aplicacion ZedPdf puede cargar las voces ONNX y sintetizar el texto de un PDF en el propio dispositivo, sin enviar contenido a servidores externos.
- Accesibilidad para personas con discapacidad visual: integracion de TTS local en lectores de documentos para convertir texto en audio de forma offline.
- Aplicaciones de lectura de noticias o ebooks: seleccion de voz desde `voices.json` segun calidad (standard o high) y recursos del dispositivo.
- Asistentes de voz embebidos: uso de las voces Piper en dispositivos con recursos limitados gracias al formato ONNX y a la ejecucion local.
- Prototipado de interfaces de voz: incorporacion rapida de TTS en proyectos que ya usan el ecosistema Piper o sherpa-onnx.
- Verificacion y empaquetado de modelos: el catalogo con hash SHA-256 y licencias por voz facilita la auditoria y el cumplimiento legal en pipelines de distribucion de aplicaciones.
- Traduccion de texto a audio en entornos sin conectividad: escenarios de campo, educativos o industriales donde no hay red disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de modelos TTS ONNX ligeros, la inferencia suele ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; el diseno apunta a ejecucion en dispositivo movil y CPU.
- Compatibilidad con GPU de consumo: no se especifica; no requiere GPU para su funcionamiento previsto.
- Opciones de despliegue: Piper y sherpa-onnx (segun el origen de cada voz); integracion en aplicaciones Android mediante los ficheros `.onnx` y `.onnx.json`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 5,0 GB, aunque el despliegue real solo requiere las voces seleccionadas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZedPdf voices (este repo) | Coleccion de voces Piper/ONNX | en | ONNX | other (por voz; varias no comercial) | Hugging Face |
| rhasspy/piper-voices | Coleccion de voces Piper | Multiples | ONNX | MIT (proyecto) | Hugging Face |
| k2-fsa/sherpa-onnx | Toolkit TTS/ASR con voces | Multiples | ONNX | Segun componente | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay voces en castellano ni en otros idiomas en este repositorio.
- La licencia global es "other" y cada voz conserva su propia licencia: varias estan restringidas a uso no comercial, lo que limita su empleo en productos comerciales.
- No es un modelo de lenguaje: no genera texto, razona ni responde a instrucciones; unicamente sintetiza voz.
- No se documentan sesgos, calidad subjetiva de las voces ni tasas de error de pronunciacion.
- No se especifican requisitos minimos de hardware ni latencias, lo que dificulta planificar el rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; su madurez y mantenimiento no estan contrastados.
- Es imprescindible revisar el `MODEL_CARD` de cada voz antes de redistribuirla o integrarla en una aplicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siriusahelp/zedpdf-voices
- Voces originales Piper: https://huggingface.co/rhasspy/piper-voices
- Proyecto sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
