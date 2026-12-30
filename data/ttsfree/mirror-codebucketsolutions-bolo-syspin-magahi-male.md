# ttsfree/mirror-codebucketsolutions-bolo-syspin-magahi-male

## Resumen

`ttsfree/mirror-codebucketsolutions-bolo-syspin-magahi-male` es un espejo de los ficheros de inferencia del modelo `codebucketsolutions/bolo-syspin-magahi-male`, una voz sintetica masculina de magahi (codigo de idioma `mag`) convertida a ONNX para el servidor de voz `bolo`, basado en sherpa-onnx y sin dependencia de PyTorch. El modelo original es `SYSPIN/vits_Magahi_Male` (revision `5a41e6164f74fff08918e5a1642ebbf50100c691`), desarrollado por el proyecto SYSPIN del SPIRE Lab del Indian Institute of Science (IISc) de Bengaluru, y entrenado con el corpus SYSPIN (licencia CC-BY-4.0).

Tecnicamente se trata de un sistema text-to-speech de arquitectura VITS (Coqui) convertido a ONNX sin reentrenamiento: el repositorio contiene un unico fichero `model.onnx` de 114.211.923 bytes (aproximadamente 114 MB) con SHA-256 verificado frente al origen. El espejo existe para que TTSFree4U (https://ttsfree4u.vercel.app) pueda seguir sirviendo la voz si el repositorio original se mueve, manteniendo la licencia MIT de los pesos y la atribucion al proyecto SYSPIN.

Su relevancia es acotada pero concreta: aporta una voz TTS para una lengua de bajos recursos (magahi) en formato ONNX portable, apto para despliegue en entornos sin GPU y sin stack PyTorch, algo poco frecuente en idiomas indoarios minoritarios. No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, Coqui) convertida a ONNX |
| Parametros totales | no disponible (peso del fichero ONNX: 114.211.923 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo de texto) |
| Tipos de cuantizacion | no disponible; se distribuye un unico `model.onnx` sin variantes cuantizadas declaradas |
| Idiomas soportados | magahi (`mag`) |
| Licencia | MIT (pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `SYSPIN/vits_Magahi_Male`, un checkpoint VITS de Coqui para sintesis de voz en magahi, convertido posteriormente a ONNX mediante `tools/voices/export_syspin.py` del proyecto bolo (https://github.com/cb-Sigma/bolo). La conversión es solo de formato: los pesos no se reentrenaron ni se modificaron. VITS es una arquitectura de TTS end-to-end que combina un encoder de texto, un prior variacional alineado de forma monotona con el audio y un decoder generativo con discriminador adversarial; en este caso se usa en modo inferencia a traves de sherpa-onnx, lo que elimina la necesidad de PyTorch en tiempo de ejecucion.

Los datos de entrenamiento proceden del corpus SYSPIN del IISc, distribuido bajo CC-BY-4.0. No se dispone de informacion sobre el numero de horas de audio, la composicion del corpus, ni sobre el uso de tecnicas de ajuste adicionales (RLHF, DPO o similares), que por otra parte no son estandar en modelos TTS. El espejo anade unicamente metadatos de trazabilidad (revision fijada del origen, hashes SHA-256 y notas de atribucion de TTSFree4U), sin cambios en los pesos ni licencia nueva.

## Capacidades

- Sintesis de voz (text-to-speech) en magahi a partir de texto, con una unica voz masculina identificada en el repositorio de origen como `syspin-mag-male`.
- Inferencia en runtime ONNX via sherpa-onnx, sin PyTorch ni CUDA obligatoria.
- Integracion con el servidor de voz `bolo` mediante el comando `bolo pull syspin-mag-male`.
- Distribucion de un unico fichero de modelo auto-contenido, lo que simplifica el empaquetado y la replicacion.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, capacidades de agente, modo de razonamiento ni procesamiento de audio de entrada (ASR).

## Casos de uso

- Lectura de texto en magahi en aplicaciones web o moviles: el fichero ONNX de 114 MB puede cargarse en el navegador o en un dispositivo cliente mediante sherpa-onnx, sin depender de servidores con GPU, para verbalizar contenido en esa lengua de bajos recursos.
- Servidor de voz ligero autoalojado: con `bolo pull syspin-mag-male` y el servidor bolo, se puede levantar un endpoint HTTP de TTS en una maquina modesta para servir peticiones de sintesis en magahi a una aplicacion interna.
- Preservacion y accesibilidad linguistica: generar audio de lectura para materiales educativos o administrativos en magahi, donde la disponibilidad comercial de voces TTS es practicamente nula.
- Pruebas de integracion en pipelines de audio: usar el modelo como fixture determinista en tests de servidores de voz, validando el formato de salida y los tiempos de respuesta de extremo a extremo.
- Prototipado de asistentes de voz locales: combinado con un sistema de ASR en el mismo stack sherpa-onnx, permite construir prototipos de dialogo para magahi sin salir del entorno CPU.
- Espejo de resiliencia para aplicaciones que ya usan el modelo original: TTSFree4U y otros proyectos pueden fijar este repositorio por hash SHA-256 para garantizar replicabilidad si el repositorio de origen cambia de nombre o desaparece.
- Investigacion comparativa de TTS de bajos recursos: base reproducible (con revision y hashes fijados) para medir metricas de calidad subjetiva y latencia frente a otros sistemas VITS o MMS-TTS en idiomas indoarios minoritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo se ejecuta en CPU con sherpa-onnx; el peso del fichero es de 114 MB, por lo que el consumo de memoria en inferencia es del orden de cientos de MB, suficiente para hardware de gama baja.
- GPU recomendadas: no son necesarias; cualquier GPU con soporte ONNX Runtime sirve, pero no aporta una ventaja decisiva para un modelo de este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (incluso integradas), y tambien en CPU sin aceleracion dedicada.
- Opciones de despliegue: sherpa-onnx como runtime principal, servidor `bolo` (https://github.com/cb-Sigma/bolo), ONNX Runtime directamente o wrappers que consuman `model.onnx`. No se declara soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a TTS VITS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `syspin-mag-male` (este espejo) | VITS TTS | magahi (`mag`) | ONNX | MIT (pesos), CC-BY-4.0 (datos) | Hugging Face, via bolo / sherpa-onnx |
| `SYSPIN/vits_Magahi_Male` (origen) | VITS TTS (Coqui) | magahi (`mag`) | Checkpoint Coqui | MIT (pesos), CC-BY-4.0 (datos) | Hugging Face |
| `Meta MMS-TTS` (variante magahi) | VITS TTS (MMS) | multilingue, incluye `mag` | Distintos formatos (incl. ONNX) | CC-BY-NC 4.0 | Hugging Face, `willwade/mms-tts-multilingual-models-onnx` |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se han encontrado otros TTS en magahi con datos verificables. La diferencia clave frente a MMS-TTS en magahi es la licencia: MMS-TTS es CC-BY-NC 4.0 (solo uso no comercial), mientras que los pesos de SYSPIN son MIT.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: no debe reportarse como un desarrollo de `ttsfree`; todos los derechos pertenecen a los autores originales del proyecto SYSPIN.
- Cobertura linguistica limitada a magahi (`mag`); no se declaran otros idiomas y la calidad fuera de este idioma no esta soportada.
- Voz unica (masculina); no hay control de hablante, emocion ni estilo.
- Riesgo de alucinacion entendido como artefactos de sintesis (pronunciacion incorrecta, prosodia degradada) en textos fuera de la distribucion del corpus, especialmente con numeros, siglas o prestamos.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision: el pipeline es exclusivamente text-to-speech.
- El espejo no declara cuantizacion ni variantes optimizadas; cualquier compresion adicional corre por cuenta del usuario.
- Caveat importante: en el mismo proyecto TTSFree4U convive otra voz, «Sunita», derivada de Meta MMS-TTS y licenciada CC-BY-NC 4.0, por lo que no se puede usar en planes comerciales. Esta ficha corresponde unicamente a `syspin-mag-male`, con licencia MIT en los pesos; debe verificarse el fichero exacto antes de uso comercial.
- La licencia MIT de los pesos no exime de cumplir la atribucion CC-BY 4.0 del corpus SYSPIN: la redistribucion debe conservar la nota de atribucion al proyecto SYSPIN, SPIRE Lab, IISc y al corpus usado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; conviene fijar el SHA-256 para verificar integridad.

## Enlaces

- Hugging Face (este espejo): https://huggingface.co/ttsfree/mirror-codebucketsolutions-bolo-syspin-magahi-male
- Repositorio de origen (bolo): https://huggingface.co/codebucketsolutions/bolo-syspin-magahi-male
- Modelo base SYSPIN en Hugging Face: https://huggingface.co/SYSPIN/vits_Magahi_Male
- Revision fijada del modelo base: `5a41e6164f74fff08918e5a1642ebbf50100c691`
- Revision fijada del origen (espejo): `50eeb4a7637d20a0681ac2ac84d06e9cfbf51e2e`
- Proyecto bolo (servidor de voz sobre sherpa-onnx): https://github.com/cb-Sigma/bolo
- Aplicacion TTSFree4U: https://ttsfree4u.vercel.app
- Licencia del corpus SYSPIN: https://creativecommons.org/licenses/by/4.0/
- Voz TTS alternativa (Meta MMS-TTS, CC-BY-NC 4.0) en ONNX: willwade/mms-tts-multilingual-models-onnx (en Hugging Face)
- Paper de referencia no disponible en la informacion proporcionada.
