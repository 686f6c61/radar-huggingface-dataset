# schift-io/schift-voice-voxcpm2-emo

## Resumen

Schift-Voice-VoxCPM2-Emo es un plugin de sintesis de voz expresiva desarrollado por schift-io que se acopla sobre el modelo base openbmb/VoxCPM2 (2.38B parametros, congelado al 100%) para anadir control desacoplado de hablante y emocion. El plugin anade unicamente 9M parametros entrenables en FP32 y opera sobre el AudioVAE V2 del modelo base, que genera audio a 48 kHz. Resuelve el problema de preservar una identidad de voz concreta entre idiomas (coreano, ingles, japones y chino) sin almacenar audio en bruto, mediante ficheros portables `.svoice` v2 de aproximadamente 12.9 KB que contienen latentes continuos del VAE.

El sistema incorpora dos componentes diferenciados: por un lado, los paquetes de voz `.svoice` v2, que codifican 3 segundos de latentes del AudioVAE V2 con forma `[64, 75]` en float16 y verificacion SHA-256; por otro, un conjunto de 17 etiquetas de audio al estilo ElevenLabs empaquetadas en un fichero `.semo` de 2.92 MB, que cubren 8 emociones nucleares, 6 reacciones no verbales (risas, susurros, suspiros, jadeos, llanto, gritos) y 3 marcadores de ritmo (pausas, vacilaciones, habla acelerada), mas una linea base neutral.

La relevancia del modelo reside en su control de intensidad en tiempo de ejecucion: con `emotion="neutral"` o `intensity=0.0` el delta residual es identicamente cero, lo que garantiza una preservacion neutral bit-exacta respecto al modelo base, y el parametro `intensity` (de 1.0 a 2.0) escala la expresividad sin reentrenamiento. Se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plugin de inyeccion sobre VoxCPM2 (modelo base congelado) con clasificador de emociones JEV de 18 clases sobre `dit_hidden` (2048d) |
| Parametros totales | 9.0M entrenables en el plugin; 2.38B en el modelo base VoxCPM2 (congelado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (referencia de voz de 3 segundos por paquete `.svoice`) |
| Tipos de cuantizacion | no disponible (plugin en FP32; latentes de voz en float16) |
| Idiomas soportados | coreano (ko), ingles (en), japones (ja), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch `.pt` (`disentangled_emo_best.pt`), ficheros JSON `.svoice` v2 y `.semo` |

## Arquitectura y entrenamiento

El plugin no modifica el modelo base VoxCPM2, que permanece completamente congelado, sino que inyecta un delta residual sobre las representaciones internas para modular la expresividad. El modulo de emociones se entrena de forma conjunta con una cabeza clasificadora de 18 clases (17 etiquetas mas neutral) que opera sobre la representacion `dit_hidden` de 2048 dimensiones; segun la model card, alcanza un 100.0% de exactitud en validacion retenida con una perdida de flow matching (`val_diff`) de 0.7271. El diseno garantiza que en modo neutral el delta residual sea cero, de modo que la salida coincide exactamente con la del modelo base.

La representacion de hablante se realiza mediante latentes continuos del AudioVAE V2 (forma `[64, 75]`, float16) extraidos de una referencia de 3 segundos, sin almacenar ninguna forma de onda en bruto. Estos latentes se serializan en JSON sin pickle y con verificacion SHA-256, lo que facilita su transporte y reduce el riesgo de ejecucion de codigo malicioso en la carga. No se especifican en la informacion disponible el volumen de datos de entrenamiento del plugin ni la composicion exacta del dataset.

## Capacidades

- Sintesis de voz expresiva a 48 kHz mediante el AudioVAE V2 del modelo base.
- Control desacoplado de identidad de hablante y emocion.
- 17 etiquetas de audio: 8 emociones nucleares, 6 reacciones no verbales (risas, susurros, suspiros, jadeos, llanto, gritos) y 3 marcadores de ritmo (pausas, vacilaciones, habla acelerada), mas neutral.
- Control de intensidad expresiva en tiempo de ejecucion mediante el parametro `intensity` (1.0 a 2.0).
- Preservacion de hablante entre idiomas (coreano, ingles, japones y chino) a partir de una unica referencia de 3 segundos.
- Creacion de paquetes de voz portables `.svoice` v2 de aproximadamente 12.9 KB sin audio en bruto.
- Preservacion neutral bit-exacta respecto al modelo base.
- No se documentan en la informacion disponible capacidades de tool calling, agentes ni vision.

## Casos de uso

- Doblaje multilingue con identidad de voz constante: a partir de una referencia de 3 segundos se genera un paquete `.svoice` que permite sintetizar el mismo hablante en coreano, ingles, japones y chino, util para localizacion de contenido audiovisual sin regrabar al actor de voz.
- Audiolibros y narracion expresiva: las 17 etiquetas permiten insertar risas, suspiros o pausas y ajustar la intensidad emocional por escena con el parametro `intensity`, sin reentrenar el modelo.
- Asistentes de voz con control emocional: el desacoplamiento hablante-emocion permite mantener una voz de marca fija y variar el tono (neutral, entusiasmado, susurrante) segun el contexto conversacional.
- Prototipado rapido de voces: los paquetes `.svoice` de 12.9 KB se pueden versionar y distribuir en repositorios sin almacenar audio sensible, lo que simplifica la gestion de voces en pipelines de desarrollo.
- Accesibilidad y lectura en voz alta: el control de ritmo (pausas, vacilaciones, habla acelerada) permite adaptar la velocidad y cadencia a distintos perfiles de usuario.
- Produccion de contenido para redes: la sintesis a 48 kHz y un RTF de 0.264 (3.8x tiempo real en RTX PRO 6000) permiten generar locuciones expresivas de forma interactiva en flujos de creacion de video.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Frecuencia de muestreo de salida | 48.000 Hz (AudioVAE V2) |
| Velocidad de sintesis (RTF) | 0.264 (3.8x tiempo real, RTX PRO 6000, PyTorch eager) |
| Parametros entrenables del plugin | 9.0M FP32 |
| Perdida de flow matching en validacion (`val_diff`) | 0.7271 |
| Exactitud del clasificador JEV de 18 clases (validacion) | 100.0% |
| Tamano del paquete `.svoice` v2 | ~12.9 KB |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS (como MMLU, HumanEval o GSM8K, no aplicables a esta tarea) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el plugin anade solo 9M parametros FP32, por lo que el grueso del consumo corresponde al modelo base VoxCPM2 de 2.38B.
- GPU recomendadas: la model card reporta mediciones en RTX PRO 6000; para el modelo base de 2.38B se requiere una GPU con memoria suficiente para sus pesos, aunque el dato concreto de VRAM no esta disponible.
- GPU de consumo: no disponible; no se confirma que quepa en GPU de gama consumer.
- Opciones de despliegue: el codigo de ejemplo usa PyTorch eager con el modulo `runtime.SchiftVoiceVoxCPM2` y la libreria `soundfile`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0.264 (3.8x tiempo real) medido en RTX PRO 6000 con PyTorch eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / referencia | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| schift-io/schift-voice-voxcpm2-emo | 9.0M plugin + 2.38B base | Referencia de 3 s | ko, en, ja, zh | Apache 2.0 | Control emocional de 17 etiquetas y paquetes `.svoice` de 12.9 KB |
| openbmb/VoxCPM2 | 2.38B | no disponible | no disponible en la informacion | Apache 2.0 | Modelo base, sin el plugin de emociones |
| Alternativas TTS comerciales (ElevenLabs) | no disponible | no disponible | multiple | propietaria | Inspiracion de las etiquetas de audio; no comparable en parametros |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- El plugin depende del modelo base openbmb/VoxCPM2 y de su AudioVAE V2; cualquier cambio en el base puede afectar al comportamiento del plugin.
- Solo se documentan cuatro idiomas (coreano, ingles, japones y chino); el rendimiento en otros idiomas no esta disponible.
- La exactitud del 100.0% del clasificador JEV corresponde a validacion retenida segun la model card; no se aportan datos de evaluacion en dominios externos.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion disponible; como sistema TTS, el riesgo principal es la mala pronunciacion o la deriva prosodica en textos fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base VoxCPM2, tambien Apache 2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se documentan requisitos de VRAM ni soporte en frameworks de despliegue estandar, lo que dificulta estimar costes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schift-io/schift-voice-voxcpm2-emo
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
