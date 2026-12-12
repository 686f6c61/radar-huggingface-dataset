# oytaub/onira-voices

## Resumen

Onira narration voices es una coleccion de tres voces de sintesis de voz (TTS) para la aplicacion de autohipnosis y relajacion Onira, distribuidas por el usuario oytaub. No es un modelo de lenguaje: son tres modelos VITS de la familia Piper, en calidad media y a 22,05 kHz, empaquetados para su ejecucion integra en el dispositivo mediante sherpa-onnx. Cada voz corresponde a un idioma (frances, ingles y espanol) y contiene tres identificadores de hablante que representan registros de locucion distintos dentro de una sesion de hipnosis: induccion, cuerpo de la sesion y vuelta a la vigilia.

La relevancia de esta ficha es acotada y conviene dejarla clara desde el principio: no hay innovacion arquitectonica ni resultados de benchmarks publicados. El interes esta en el proceso de construccion, que evita cualquier voz de persona real. Cada voz se diseno a partir de una descripcion textual con Qwen3-TTS VoiceDesign, se genero un corpus de aproximadamente 600 frases (61 minutos de guiones de hipnosis en los tres registros) mediante clonacion con Qwen3-TTS Base, se re-transcribio cada frase con Whisper y se hizo un ajuste fino de 2.000 epocas sobre una voz Piper media del idioma correspondiente.

El resultado son tres paquetes de unos 80 MB cada uno, con licencia CC BY 4.0, pensados para inferencia local sin GPU y sin dependencia de servicios en la nube. Es un caso practico de sintesis de voz sintetica para un dominio muy concreto (narracion terapeutica), no un modelo generalista de TTS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Piper, calidad media, 22,05 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (TTS; entrada de texto por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX en el paquete) |
| Idiomas soportados | frances (fr_FR), ingles (en_US), espanol (es_ES, acento latinoamericano con fonemas espeak-ng `es`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json`), `tokens.txt`, `espeak-ng-data/`; distribucion en `.tar.bz2` |

Detalle de los paquetes:

| Fichero | Idioma | Tamano | SHA-256 |
|---|---|---|---|
| `vits-piper-fr_FR-onira-hypno-v1-medium.tar.bz2` | Frances | 80.451.027 bytes | `56577081f71b44e16a8638fc04096e69f22bd08c35478534e6a1f11e634301c4` |
| `vits-piper-en_US-onira-hypno-v1-medium.tar.bz2` | Ingles | 80.435.107 bytes | `4cd3195bfc34d085ce1868377871858cb4c5960074b5ac21f69399602dd19c07` |
| `vits-piper-es_ES-onira-hypno-v1-medium.tar.bz2` | Espanol | 80.457.346 bytes | `01fcee7d69d7606696422da84f4caf1f3bd1761714e75465ef7a86324deb240b` |

Registros de locucion (identificadores de hablante):

| sid | Registro | Uso |
|---|---|---|
| 0 | `calm` | Induccion: asentamiento, ritmo lento y calido |
| 1 | `deep` | Cuerpo de la sesion: mas lento, mas grave, finales de frase descendentes |
| 2 | `emerge` | Vuelta: mas brillante y animado |

## Arquitectura y entrenamiento

Cada voz es un modelo VITS de Piper en calidad media, muestreo a 22,05 kHz, exportado a ONNX con la estructura de directorios que espera `OfflineTtsVitsModelConfig` de sherpa-onnx (modelo, configuracion JSON, `tokens.txt` y datos de espeak-ng para la fonemizacion). No hay transformer autoregresivo ni decodificacion especulativa: es un TTS neuronal no autoregresivo con fonemizacion externa via espeak-ng.

El proceso de datos es el punto mas interesante. Primero se diseno una voz de referencia sintetica a partir de una descripcion textual con Qwen3-TTS VoiceDesign (Apache-2.0); despues se genero el corpus de entrenamiento (unas 600 frases, 61 minutos de guiones de hipnosis repartidos entre los tres registros) clonando esa referencia con Qwen3-TTS Base y aplicando un ecualizado suave. Cada frase se re-transcribio con Whisper para verificar la correspondencia texto-audio, con una tasa de error de caracteres mediana del 0 %. El ajuste fino se hizo durante 2.000 epocas por voz, partiendo de una voz Piper media del idioma: `siwis` para frances, `ljspeech` para ingles estadounidense y `ald` para espanol mexicano.

No se documentan en la informacion disponible el numero de tokens de audio, la composicion exacta del corpus mas alla de la descripcion anterior, ni si hubo etapas de RLHF o DPO (no aplicables en un pipeline de TTS de este tipo).

## Capacidades

- Sintesis de voz a partir de texto en frances, ingles y espanol, con salida a 22,05 kHz.
- Tres registros de locucion por voz (`calm`, `deep`, `emerge`) seleccionables mediante identificador de hablante, orientados a las fases de una sesion de hipnosis.
- Ejecucion completamente local y en el dispositivo mediante sherpa-onnx, sin llamadas a servicios externos.
- Fonemizacion multilingue con espeak-ng incluida en el paquete.
- Adecuada para narracion de ritmo lento y prosodia controlada, no para voces expresivas o emocionales generales.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No incluye vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicacion de autohipnosis y relajacion: es el caso original; el modelo genera la narracion de la sesion alternando los registros `calm`, `deep` y `emerge` segun la fase, con inferencia local que evita enviar guiones a terceros.
- Meditacion guiada y mindfulness: narraciones largas con prosodia lenta y finales de frase descendentes, utiles para inducir relajacion sin depender de la nube.
- Audiolibros y contenido de bienestar: generacion por lotes de pistas de audio para catalogos de contenido, con tres variantes de voz por idioma para evitar monotonía.
- Aplicaciones moviles o de escritorio sin conectividad: al ejecutarse con sherpa-onnx y pesar unos 80 MB por voz, encaja en apps que deben funcionar sin red y con recursos limitados.
- Prototipado de interfaces de voz: pruebas de UX de voz en frances, ingles y espanol con un mismo diseno de voz sintetica, sin depender de APIs de TTS comerciales.
- Investigacion sobre TTS sintetico: el pipeline documentado (VoiceDesign, clonacion con Qwen3-TTS Base, verificacion con Whisper y ajuste fino de Piper) sirve como receta reproducible para crear voces sin locutor real.
- Accesibilidad: lectura en voz alta de textos largos en los tres idiomas, con control del registro para adaptar el tono al contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser modelos ONNX de unos 80 MB por voz, la inferencia esta pensada para CPU.
- GPU recomendadas: no aplica; el diseno es para ejecucion en dispositivo (movil, escritorio, embebido) mediante sherpa-onnx.
- Cabe en cualquier equipo consumer, incluidos telefonos moviles, al no requerir GPU.
- Opciones de despliegue: sherpa-onnx (ruta oficial documentada), Piper y cualquier runtime compatible con modelos VITS ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onira narration voices | VITS Piper (ONNX) | fr, en, es | 22,05 kHz, calidad media | CC BY 4.0 | Hugging Face, paquetes `.tar.bz2` |
| Piper `siwis` (voz base francesa) | VITS Piper | fr | 22,05 kHz, calidad media | CC BY 4.0 | Repositorio Piper |
| Piper `ljspeech` (voz base inglesa) | VITS Piper | en | 22,05 kHz, calidad media | Dominio publico (dataset) | Repositorio Piper |
| Piper `ald` (voz base espanola) | VITS Piper | es | 22,05 kHz, calidad media | Unlicense (dataset) | Repositorio Piper |

La comparativa se limita a las voces base de las que derivan, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio estrecho: el ajuste fino se hizo sobre guiones de hipnosis, por lo que la naturalidad fuera de ese registro (noticias, dialogos rapidos, terminologia tecnica) puede degradarse.
- El espanol usa acento latinoamericano y fonemas espeak-ng `es`; no es castellano peninsular.
- Voces 100 % sinteticas: no corresponden a ninguna persona real y no deben usarse para suplantar identidad.
- Riesgo de alucinacion acustica: como todo TTS, puede producir pronunciaciones incorrectas en palabras extranas, siglas o numeros, sin mecanismo de verificacion propio.
- No hay datos publicados de calidad objetiva (MOS, WER de sintesis) ni de latencia; la validacion queda en manos del integrador.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar la autoria, la licencia y los modelos base (`siwis`, `ljspeech`, `ald`, Piper y sherpa-onnx).
- Dependencia de espeak-ng para la fonemizacion; los paquetes incluyen `espeak-ng-data/`, pero el runtime debe respetar esa estructura.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oytaub/onira-voices
- Aplicacion Onira: https://onirahypno.com
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset SIWIS French Speech Synthesis Database: https://datashare.is.ed.ac.uk/handle/10283/2353
- Dataset LJ Speech: https://keithito.com/LJ-Speech-Dataset/
- Dataset Ald Mexican Spanish speech: https://huggingface.co/datasets/rmcpantoja/Ald_Mexican_Spanish_speech_dataset
