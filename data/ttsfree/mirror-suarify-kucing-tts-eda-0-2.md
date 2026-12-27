# ttsfree/mirror-suarify-kucing-tts-eda-0.2

## Resumen

`ttsfree/mirror-suarify-kucing-tts-eda-0.2` es un espejo sin modificaciones del repositorio `Suarify/kucing-tts-eda-0.2`, publicado por el usuario `ttsfree` para que las voces de la aplicacion TTSFree4U sigan funcionando si el repositorio original se mueve o desaparece. No se trata de un modelo nuevo, sino de una copia de los ficheros de ejecucion con integridad verificada (SHA-256) frente a la revision fijada del origen.

El artefacto es un modelo de sintesis de voz (texto a voz) en formato ONNX cuantizado de 8.461.467 bytes (unos 8,5 MB), lo que por tamano corresponde a un modelo pequeno de generacion de habla, del linaje que la model card asocia a Kucing TTS y a su frontend G2P para malayo. La ficha del origen se publica bajo licencia Apache 2.0 y se clasifica en TTSFree4U con "rights class: clean".

Su relevancia es acotada: interesa a quien necesite replicar el pipeline de voz malaya de TTSFree4U de forma reproducible y con trazabilidad de procedencia, no a quien busque un TTS generalista multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS exportado a grafo ONNX; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado en ONNX (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (por referencia al G2P malayo incluido); resto no disponible |
| Licencia | Apache 2.0 (herencia del origen `Suarify/kucing-tts-eda-0.2`) |
| Formato de pesos | ONNX cuantizado (unico fichero: `onnx/model_quantized.onnx`, 8.461.467 bytes) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Autor del espejo | ttsfree |
| Revision del origen fijada | `e7deaf800aedbc4417b848a4d738077daaf77661` |
| Tamano del repo | 0,0 GB |
| Descargas | 0 |
| Likes | 0 |
| Pipeline declarado | no disponible |
| SHA-256 del fichero ONNX | `1cea368cb3ba9304eb981c8788d73a17bcfb7b245c91586e7888a43df3a646f5` |
| Fecha de creacion | 2026-12-27 |
| Fecha de actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del sintetizador: unicamente indica que el fichero distribuido es un grafo ONNX cuantizado. La procedencia declarada por TTSFree4U apunta a "Kucing TTS weights and Malay G2P Apache-2.0 (Suarify)", con audio de maestro sintetico procedente de Chatterbox Multilingual (MIT), linaje Paradee/Kokoro (Apache 2.0) y audio de referencia de Kitten TTS solo como referencia.

Respecto al frontend de texto, el G2P malayo utiliza un lexicon incrustado bajo CC BY-SA 4.0 con origen en WikiPron/Wiktionary; el NOTICE asociado se referencia en `src/lib/tts/ms-frontend/NOTICE`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, la duracion del audio empleado ni si hubo etapas de RLHF o DPO, algo por otra parte poco habitual en modelos TTS. Tampoco hay detalle sobre la estrategia de cuantizacion aplicada (INT8, dinamica a nivel de operador, etc.).

## Capacidades

- Sintesis de voz (texto a voz) para malayo, segun la pertenencia del modelo al pipeline G2P malayo de Kucing TTS.
- Inferencia mediante ONNX, compatible con los runtimes habituales (`onnxruntime` en CPU, `onnxruntime-gpu`, web con `onnxruntime-web`).
- Modelo de tamano muy reducido (8,5 MB cuantizado), apto para ejecucion en navegador o entornos con memoria limitada.
- Integracion prevista en el flujo de TTSFree4U como fichero de runtime descargado desde el espejo.
- No se documentan capacidades de vision, audio, tool calling, uso de agentes, razonamiento multi-paso ni modo de pensamiento.
- Cobertura multilingue no disponible; la unica lengua identificable en la documentacion es el malayo.

## Casos de uso

- Reproducibilidad de un servicio TTS en produccion: TTSFree4U descarga el fichero ONNX desde este espejo y verifica su SHA-256, de modo que el servicio sigue operativo aunque el repo `Suarify/kucing-tts-eda-0.2` cambie de nombre o se elimine.
- Archivado con trazabilidad de procedencia: un equipo puede guardar la revision `e7deaf800aedbc4417b848a4d738077daaf77661` junto con el hash del fichero, lo que permite reconstruir exactamente que pesos se sirvieron en una fecha concreta.
- Sintesis de voz en cliente web: al ser un ONNX de 8,5 MB, el modelo se puede cargar en el navegador con `onnxruntime-web` sin depender de una API de pago, un escenario coherente con un frontend Vercel como el de TTSFree4U.
- Locucion de contenido en malayo en entornos sin GPU: la inferencia ONNX en CPU es viable con un peso tan reducido, sirviendo para generar avisos, noticias o guiones breves en malayo.
- Audiolibros y lectura asistida en malayo: con el frontend G2P malayo delante, el modelo puede convertir texto normalizado en voz para lectura de articulos o documentos.
- Prototipado de aplicaciones de accesibilidad: integrar el ONNX en una app de lectura de pantalla con requisitos minimos de memoria, sustituyendo el modulo por otro de la misma interfaz si la calidad no es suficiente.
- Verificacion de cadena de custodia: auditar el fichero contra el SHA-256 publicado para detectar modificaciones antes de desplegarlo en un sistema de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay MOS, WER de transcripcion inversa, RTF, ni comparaciones con otros TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero cuantizado ocupa 8,46 MB, por lo que el consumo de memoria se situa en el orden de decenas de megabytes, incluyendo el grafo y las activaciones.
- GPU recomendadas: no disponible; con un modelo de este tamano no es necesario acelerador dedicado.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650) y tambien en CPU; el limite practico es el runtime, no la memoria.
- Opciones de despliegue: `onnxruntime` (Python, C, C++, Java, Android), `onnxruntime-web` (navegador con WebAssembly/WebGPU), ONNX Runtime Mobile. No hay pesos GGUF ni safetensors, por lo que no aplica llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de RTF ni de tiempo por segundo de audio generado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/mirror-suarify-kucing-tts-eda-0.2 | TTS malayo, ONNX cuantizado | no disponible (8,46 MB en disco) | no disponible | Apache 2.0 | Hugging Face (espejo) |
| Suarify/kucing-tts-eda-0.2 | TTS malayo, origen | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Kitten TTS | TTS de referencia | no disponible | no disponible | no disponible en la informacion | citado como audio de referencia |
| Kokoro (linaje Paradee/Kokoro) | TTS | no disponible | no disponible | Apache 2.0 segun la model card | Hugging Face |

No hay datos de rendimiento comparativo en la informacion disponible; la comparativa se limita a procedencia, licencia y formato.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: cualquier bug, sesgo o problema de calidad es responsabilidad del origen `Suarify/kucing-tts-eda-0.2`; el espejo no incorpora correcciones.
- La model card del espejo no documenta arquitectura, parametros, datos de entrenamiento ni evaluaciones, lo que dificulta cualquier decision de despliegue basada en metricas.
- Cobertura de idiomas no declarada en los metadatos; el malayo es la unica lengua inferida del texto de la model card. No se puede asumir soporte de castellano.
- Riesgo de degradacion si el origen cambia: el espejo fija la revision `e7deaf800aedbc4417b848a4d738077daaf77661`; las actualizaciones posteriores del autor original no se reflejaran.
- Restriccion de atribucion: el lexicon malayo incrustado procede de WikiPron/Wiktionary bajo CC BY-SA 4.0, con obligaciones de share-alike sobre ese componente; hay que revisar el NOTICE antes de redistribuir.
- El audio de maestro sintetico proviene de Chatterbox Multilingual (MIT) y del linaje Kokoro (Apache 2.0): conviene conservar las atribuciones al redistribuir.
- No hay datos sobre calidad de voz, sesgos de pronunciacion ni comportamiento ante texto fuera de dominio; en produccion conviene hacer una evaluacion manual en malayo antes de exponerlo a usuarios.
- Ausencia de benchmarks y de cero descargas y likes en el momento de la consulta: no hay validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-eda-0.2
- Repositorio de origen: https://huggingface.co/Suarify/kucing-tts-eda-0.2
- Revision fijada del origen: https://huggingface.co/Suarify/kucing-tts-eda-0.2/tree/e7deaf800aedbc4417b848a4d738077daaf77661
- Aplicacion que consume el modelo: https://ttsfree4u.vercel.app
- Fichero ONNX: https://huggingface.co/ttsfree/mirror-suarify-kucing-tts-eda-0.2/blob/main/onnx/model_quantized.onnx
- Licencia Apache 2.0: http://www.apache.org/licenses/
