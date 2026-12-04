# PhaneendraN/shruti-personal-asr-lora

## Resumen

Shruti personal-voice LoRA es un adaptador LoRA de bajo rango sobre el modelo de reconocimiento automatico del habla udgamlabs/Shruti, un sistema de transcripcion offline de aproximadamente 30 MB especializado en hinglish (code-switching ingles-hindi) e indian english. Lo desarrolla Venkat Phaneendra Nittala (usuario PhaneendraN en Hugging Face) como parte de Muse, un proyecto personal de IA offline, y esta ajustado sobre la voz del propio autor con acento de Bombay.

El modelo resuelve un problema muy concreto: adaptar un ASR generico de tamano reducido a un unico hablante para su uso en agentes de voz que corren en el dispositivo, sin conexion a red. El entrenamiento se hizo con 35,6 minutos de audio propio (571 clips) y el resultado se distribuye tanto como adaptador safetensors como en formato fusionado `shruti_tuned.cact` (29,6 MB, cuantizacion W4A8) listo para el motor Cactus.

Es relevante como ejemplo practico de personalizacion de ASR en local: demuestra que un LoRA de rango 16 entrenado en CPU en JAX puede mejorar marginalmente el WER de un modelo base ya diminuto. No obstante, se trata de un experimento de un solo hablante, no de un modelo de proposito general, y sus mejoras no son extrapolables a otras voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 32) sobre udgamlabs/Shruti; la arquitectura del modelo base no se detalla en la informacion disponible |
| Parametros totales | No disponible (el modelo fusionado ocupa 29,6 MB en W4A8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (entrenamiento consciente de cuantizacion y modelo fusionado en ese formato) |
| Idiomas soportados | Ingles (en), hindi (hi); entrenado sobre habla hinglish e indian english |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), `.cact` (modelo fusionado para el motor Cactus) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre udgamlabs/Shruti, un modelo de speech-to-text offline de aproximadamente 30 MB orientado a hinglish. La informacion disponible no describe la arquitectura interna del modelo base (tipo de encoder, atencion, capas), por lo que ese dato debe consultarse en la model card de udgamlabs/Shruti. El adaptador es un LoRA de rango 16 con alpha 32, entrenado con cuantizacion consciente (W4A8) para que el resultado fusionado funcione directamente en el motor Cactus.

El conjunto de entrenamiento son 35,6 minutos de habla del autor: 571 clips que combinan lectura de guiones y grabaciones cotidianas de tipo think-aloud, con acento de Bombay y alternancia de codigo ingles-hindi. El entrenamiento se hizo localmente en CPU con JAX (cactus-compute), con batch 2, learning rate 1e-4 y seleccion del mejor de 3 epochs por perdida de validacion. Las grabaciones originales no se han publicado.

## Capacidades

- Transcripcion de voz a texto en ingles, hindi y habla mezclada hinglish.
- Reconocimiento optimizado para un unico hablante (la voz del autor) y su acento.
- Ejecucion completamente offline y en dispositivo, gracias al formato `.cact` de 29,6 MB.
- Integracion con el motor Cactus mediante la clase `Whistle` (`from cactus.agent.whistle import Whistle`).
- Distribucion dual: adaptador LoRA aplicable sobre el modelo base y modelo fusionado listo para desplegar.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision ni audio mas alla del ASR.

## Casos de uso

- Agentes de voz personales offline: el modelo transcribe la voz del usuario en el propio dispositivo sin enviar audio a la nube, adecuado para asistentes privados donde la latencia y la confidencialidad importan.
- Dictado personal en movil: al estar ajustado a un solo hablante y ocupar menos de 30 MB, puede integrarse en aplicaciones de notas por voz que funcionan sin conexion.
- Prototipado de ASR personalizado: sirve como plantilla para que otros desarrolladores entrenen su propio LoRA sobre Shruti con unas decenas de minutos de audio y lo desplieguen en Cactus.
- Investigacion en adaptacion de hablante: permite estudiar como un LoRA de rango 16 afecta al WER y al CER en un modelo base ya muy comprimido, con un pipeline reproducible en CPU.
- Interfaces de voz para entornos con conectividad limitada: al no requerir red, encaja en dispositivos embebidos o escenarios de campo donde el habla es hinglish.
- Evaluacion de cuantizacion W4A8 en ASR: el par adaptador/fusionado permite comparar el comportamiento del modelo cuantizado frente al base en tareas de transcripcion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre habla leida reservada (45 clips, 445 palabras, un solo hablante):

| Modelo | WER | CER |
|---|---|---|
| Shruti base | 8,09 % | 3,76 % |
| Shruti + este LoRA | 7,64 % | 3,08 % |

El propio autor advierte que el conjunto de test es pequeno y de un unico hablante, por lo que la mejora debe considerarse indicativa. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el modelo fusionado ocupa 29,6 MB, por lo que el consumo de memoria es muy bajo y cabe en cualquier dispositivo con unos pocos cientos de MB libres.
- GPU recomendadas: no se requieren; el entrenamiento se realizo en CPU con JAX.
- Cabe en GPU consumer: si, y tambien en CPU y en dispositivos moviles o embebidos.
- Opciones de despliegue: motor Cactus (formato `.cact`); el adaptador safetensors puede aplicarse sobre udgamlabs/Shruti en frameworks compatibles con LoRA, aunque la informacion no detalla otros runners.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|
| Shruti personal-voice LoRA (este) | Adaptador LoRA sobre ~30 MB; fusionado 29,6 MB | en, hi (hinglish) | Apache 2.0 | ASR personal, un hablante, on-device |
| udgamlabs/Shruti (base) | ~30 MB | en, hi (hinglish) | No disponible en la informacion | ASR offline generico |
| Whisper (variantes pequenas de OpenAI) | Decenas a cientos de millones de parametros | Multilingue amplio | MIT | ASR generico multilingue |
| Alternativas ASR on-device de tamano similar | No disponible | No disponible | No disponible | No disponible |

La comparacion con Whisper es orientativa: no se dispone de resultados de benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo ajustado a un unico hablante: es probable que ofrezca poca mejora o incluso empeore el rendimiento sobre otras voces, segun advierte el propio autor.
- El conjunto de evaluacion es muy pequeno (45 clips, 445 palabras) y de un solo hablante; las cifras de WER y CER no son estadisticamente robustas.
- Las grabaciones de entrenamiento no se publican, lo que limita la reproducibilidad exacta del ajuste.
- Riesgo de sesgo hacia el acento de Bombay y hacia los patrones de code-switching del autor; puede fallar con otros acentos del subcontinente o con habla fuera del dominio hinglish.
- No hay informacion sobre alucinaciones en ASR ni sobre comportamiento en audio ruidoso o con solapamiento de hablantes.
- Uso comercial permitido por la licencia Apache 2.0, pero conviene verificar la licencia del modelo base udgamlabs/Shruti antes de desplegar en produccion.
- El despliegue esta pensado para el motor Cactus; fuera de ese ecosistema la integracion no esta documentada.
- No se han publicado datos de latencia, throughput ni consumo energetico en dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PhaneendraN/shruti-personal-asr-lora
- Modelo base udgamlabs/Shruti: https://huggingface.co/udgamlabs/Shruti
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
