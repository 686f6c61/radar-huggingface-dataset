# tlano/chibi-tts-torano

## Resumen

`tlano/chibi-tts-torano` es un modelo de síntesis de voz (text-to-speech) en japonés, de un solo hablante, derivado mediante fine-tuning de `simulacra-inc/chibi-tts`. Lo publica el usuario `tlano` en Hugging Face y está pensado para inferencia ligera incluso en CPU: el repositorio ocupa menos de 0,1 GB y el modelo ronda los 4,53 millones de parámetros de pesos totales segun los metadatos del Hub.

El modelo sintetiza voz a 24 kHz con una única voz denominada `torano`, generada a partir de audio sintético producido con Irodori-TTS v4.1-Small (licencia MIT) como referencia de entrenamiento, sin grabaciones de personas reales. Su relevancia practica radica en que ofrece un TTS japonés muy compacto, con licencia Apache 2.0, integrable en aplicaciones locales (por ejemplo, el cliente ToraSpeech) y ejecutable sin GPU dedicada.

La arquitectura concreta no se detalla en la informacion disponible: la model card solo indica que se basa en `simulacra-inc/chibi-tts` y que soporta inferencia en CPU, sin especificar tipo de red, longitud de contexto ni esquema de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de `simulacra-inc/chibi-tts`, inferencia en CPU) |
| Parametros totales | 4.532.683 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tag `safetensors`; repo de 0,0 GB) |
| Frecuencia de muestreo de salida | 24 kHz |
| Tamano aproximado | ~17,3 MB (segun la model card) |
| Voces incluidas | `torano` (unica) |
| Modelo base | `simulacra-inc/chibi-tts` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `simulacra-inc/chibi-tts` (tipo de red, mecanismo de atencion, codec o vocoder), por lo que este dato debe considerarse no disponible. Lo que si se indica es que el modelo es un fine-tuning del base para aislar un unico hablante (`torano`) y que funciona con inferencia en CPU, con un tamano de aproximadamente 17,3 MB y salida a 24 kHz.

En cuanto a los datos de entrenamiento, el hablante `torano` se construyo usando como referencia de audio sintetico generado con Irodori-TTS v4.1-Small (licencia MIT) a partir de descripciones textuales; no se emplearon grabaciones de personas reales. La model card señala que las atribuciones de datos y modelos upstream estan recogidas en el campo `data` de `config.json`. No se informa del numero de horas de audio, del numero de pasos de entrenamiento ni de si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un TTS de este tipo, pero no se confirma ningun detalle).

## Capacidades

- Sintesis de voz en japones a 24 kHz para un unico hablante (`torano`).
- Conversion de texto japones a voz mediante el flujo `chibi_tts.infer.load` / `speak`, con un lector de texto (`chibi-yomi`) para el preprocesado de lectura.
- Inferencia en CPU, sin requerir GPU.
- Integracion en la aplicacion ToraSpeech colocando la carpeta del modelo en `models/tts/chibi-tts-torano/`.
- No se documentan capacidades de clonacion de voz, control de emociones, estilos, multilingue, tool calling ni agentes.

## Casos de uso

- Locucion local en escritorio: integrar el modelo en ToraSpeech o en una aplicacion similar para leer en voz alta texto japones en un equipo sin GPU, aprovechando su tamano de ~17 MB y su soporte de inferencia en CPU.
- Asistentes de voz embebidos en japonés: usar el modelo como capa TTS de un asistente domestico o de un bot local que necesite una voz fija y ligera, sin depender de servicios en la nube.
- Prototipado rapido de interfaces de voz: al cargarse con `chibi_tts.infer.load(..., device="cpu")`, permite generar audio de prueba en scripts Python en segundos, util para validar flujos de UX antes de invertir en un TTS mayor.
- Accesibilidad y lectura de contenidos: convertir articulos, avisos o notificaciones en japones a audio para usuarios con discapacidad visual o para consumo en movilidad, con una huella de disco minima.
- Generacion de audio para videojuegos o aplicaciones indie: disponer de una voz consistente para dialogos o narraciones en proyectos pequenos donde el coste de licencias de voces comerciales es prohibitivo (licencia Apache 2.0).
- Pipelines de datos sinteticos: emplear la voz `torano` para generar corpus de audio japones etiquetado en tareas de investigacion sobre ASR o evaluacion de TTS, dado el origen sintetico de su voz de referencia.
- Pruebas de integracion continua: incluir el modelo en tests automatizados de sintesis (comprobar que el texto se convierte en audio valido) gracias a su baja latencia esperada en CPU y a su reducido peso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; el modelo esta pensado para ejecutarse en CPU. Con ~4,53 millones de parametros y ~17,3 MB de pesos, el consumo de memoria en CPU es muy bajo (del orden de decenas o centenares de MB incluyendo el runtime).
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) seria mas que suficiente si se desea acelerar la inferencia, aunque no es un requisito.
- Cabe en GPU consumer: si, con margen amplio, y tambien en CPU.
- Opciones de despliegue: el paquete Python `chibi-tts` (`chibi_tts.infer.load`, `speak`) y la aplicacion ToraSpeech. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Voces | Licencia | Notas |
|---|---|---|---|---|---|
| `tlano/chibi-tts-torano` | ~4,53 M | Japones | 1 (`torano`) | Apache 2.0 | Fine-tuning de chibi-tts, CPU, 24 kHz |
| `simulacra-inc/chibi-tts` | No disponible | Japones | No disponible | No disponible en esta ficha | Modelo base del que deriva |
| Irodori-TTS v4.1-Small | No disponible | Japones | No disponible | MIT | Usado para generar el audio sintetico de referencia |

No se dispone de datos de rendimiento (benchmarks) para establecer una comparacion cuantitativa entre estos modelos.

## Limitaciones y advertencias

- Una sola voz (`torano`): no hay control de hablante, emocion ni estilo.
- Solo japones: no se garantiza un comportamiento correcto con texto en otros idiomas.
- Voz sintetica: el hablante se entreno con audio generado por Irodori-TTS v4.1-Small, por lo que hereda las caracteristicas y posibles artefactos de ese sistema.
- Riesgo de pronunciacion incorrecta en nombres propios, kanji ambiguos o texto sin normalizar; depende del lector `chibi-yomi`.
- No se documentan limites de longitud de texto por llamada ni comportamiento ante entradas muy largas.
- Licencia Apache 2.0: permite uso comercial, pero deben mantenerse las atribuciones de datos y modelos upstream indicadas en `config.json`.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de validacion por parte de la comunidad.
- No se han publicado benchmarks ni evaluaciones subjetivas (MOS) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tlano/chibi-tts-torano
- Repositorio del modelo base (chibi-tts): https://github.com/simulacra-inc/chibi-tts
- Modelo base en Hugging Face: https://huggingface.co/simulacra-inc/chibi-tts
- Irodori-TTS v4.1-Small (voz de referencia sintetica): https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
