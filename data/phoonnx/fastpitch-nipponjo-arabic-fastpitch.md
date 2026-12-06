# Phoonnx/fastpitch-nipponjo-arabic-fastpitch

## Resumen

fastpitch-nipponjo-arabic-fastpitch es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura FastPitch, desarrollado originalmente por el usuario nipponjo a partir de su publicacion nipponjo/tts-arabic-onnx y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo genera espectrogramas a partir de texto en arabe y requiere un vocoder externo, concretamente hifigan-ar-nipponjo, para convertir dichos espectrogramas en audio. Esta orientado exclusivamente al idioma arabe y utiliza una representacion fonetica basada en el alfabeto Buckwalter mediante el fonemizador Mantoq.

La relevancia de esta ficha es acotada: se trata de un artefacto de empaquetado (0,2 GB de repositorio) con 88 descargas y nula traccion en la comunidad (0 likes). No es un modelo de lenguaje generativo ni un sistema de razonamiento, sino un componente de sintesis de voz de un unico hablante o conjunto de voces limitado, integrable en pipelines de TTS y en el asistente OVOS. Su interes practico reside en la posibilidad de desplegar TTS en arabe sobre ONNX Runtime sin dependencias de frameworks de aprendizaje profundo pesados.

Conviene subrayar desde el inicio que la model card no registra licencia concreta (figura como "other" y el propio autor advierte de que no hay licencia registrada), por lo que cualquier uso comercial exige verificar la publicacion original upstream antes de proceder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastPitch (TTS acustico, genera espectrogramas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo ocupa 0,2 GB) |
| Idiomas soportados | arabe (ar) |
| Licencia | other (sin licencia registrada; verificar upstream) |
| Formato de pesos | ONNX |
| Vocoder asociado | hifigan-ar-nipponjo (HiFi-GAN) |
| Entrada de texto | fonemas mantoq en alfabeto Buckwalter |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

FastPitch es una arquitectura de sintesis de voz no autorregresiva derivada de FastSpeech 2, que predice duraciones foneticas y genera un espectrograma mel a partir de una secuencia de fonemas. En este caso el modelo se distribuye en formato ONNX, lo que permite ejecutarlo con ONNX Runtime sin necesidad de PyTorch en produccion. La entrada no es texto libre en ortografia arabe, sino fonemas mantoq codificados en alfabeto Buckwalter, de modo que el pipeline completo requiere una etapa previa de normalizacion y fonemizacion a cargo de scriptconv (extra `scriptconv[ar-phonemizers]`, que incluye `MantoqPhonemizer`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el numero de hablantes ni si se aplicaron tecnicas de alineamiento o ajuste fino con RLHF (no aplicable en TTS). Tampoco se documentan innovaciones tecnicas adicionales mas alla del empaquetado ONNX y la integracion con el ecosistema phoonnx/OVOS. La generacion de audio se completa con el vocoder HiFi-GAN referenciado, que phoonnx descarga automaticamente junto con la voz.

## Capacidades

- Sintesis de voz en arabe a partir de texto, mediante conversion previa a fonemas mantoq en alfabeto Buckwalter.
- Generacion de espectrogramas mel que un vocoder HiFi-GAN convierte en forma de onda de audio.
- Integracion nativa con la libreria phoonnx (Python) y con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion sobre ONNX Runtime, lo que facilita el despliegue en entornos sin GPU y en dispositivos de recursos limitados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No es un modelo multilingue: unicamente arabe.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Lectura de contenido en arabe en aplicaciones de accesibilidad: el modelo convierte texto de articulos o interfaces en audio inteligible para usuarios con discapacidad visual, aprovechando su ejecucion ligera en ONNX.
- Asistentes de voz locales en OVOS: se selecciona la voz `nipponjo/tts-arabic-fastpitch` en `mycroft.conf` y el asistente responde en arabe sin depender de servicios en la nube.
- Generacion de avisos y notificaciones habladas en arabe: integrado en un backend que sintetiza mensajes cortos (recordatorios, alertas) por frase, adecuado por la entrada por frase del modelo.
- Prototipado de interfaces conversacionales en arabe: permite validar flujos de voz antes de invertir en un proveedor comercial de TTS, dado su bajo coste de despliegue.
- Sistemas de navegacion o kioscos con indicaciones en arabe: la inferencia ONNX permite ejecutar en hardware modesto embebido, siempre que se acepte la calidad de un modelo FastPitch de un solo autor.
- Investigacion en TTS arabe: sirve como linea base reproducible en formato ONNX para comparar con otros sistemas y para experimentar con normalizacion y fonemizacion (scriptconv, Mantoq).
- Educacion de idiomas: lectura de frases en arabe con pronunciacion sintetizada para ejercicios de escucha, asumiendo las limitaciones de naturalidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,2 GB, por lo que la huella de memoria es reducida y probablemente inferior a 1 GB en inferencia.
- GPU recomendadas: no se especifican; al ejecutarse en ONNX Runtime puede correr en CPU y en GPU consumer de gama baja (por ejemplo, GTX 1650 o superiores) sin problemas esperados.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 2 GB o mas de VRAM; tambien en CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastpitch-nipponjo-arabic-fastpitch | FastPitch + HiFi-GAN | Arabe | ONNX | other (sin registrar) | Hugging Face (Phoonnx) |
| nipponjo/tts-arabic-onnx (upstream) | FastPitch + HiFi-GAN | Arabe | ONNX | no disponible | Hugging Face (nipponjo) |
| Otras voces FastPitch de la coleccion Phoonnx | FastPitch | Multiples idiomas | ONNX | other | Coleccion FastPitch de Phoonnx |
| Piper (rhasspy) | VITS | Multiples idiomas | ONNX | MIT (segun modelo) | GitHub / Hugging Face |

La comparacion cuantitativa de calidad (MOS, WER de sintesis) no esta disponible en la informacion proporcionada. Frente a Piper, este modelo carece de una licencia clara y de una comunidad amplia, lo que lo hace menos recomendable para produccion sin una verificacion legal previa.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada y remite a verificar la publicacion upstream; el uso comercial es arriesgado sin aclaracion legal.
- Dependencia de un fonemizador no libre: `scriptconv[ar-phonemizers]` se distribuye como paquete `scriptconv_nonfree`, lo que puede condicionar el uso comercial.
- Entrada restringida a fonemas mantoq en Buckwalter: no acepta texto libre sin la etapa de normalizacion y fonemizacion previa.
- Modelo de un unico autor con 88 descargas y 0 likes: sin validacion comunitaria ni garantias de mantenimiento.
- Calidad de sintesis no documentada: no hay MOS ni evaluaciones publicadas; el riesgo de prosodia artificial o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento es real.
- Sin soporte multilingue ni de cambio de hablante documentado.
- No apto para tareas de razonamiento, codigo, vision o agentes: es exclusivamente un modelo acustico de TTS.
- Riesgo de alucinacion en el sentido de fonemas mal alineados o silencios anomalos en entradas atipicas (numeros, siglas, texto mixto), no documentado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/fastpitch-nipponjo-arabic-fastpitch
- Modelo upstream: https://huggingface.co/nipponjo/tts-arabic-onnx
- Vocoder: https://huggingface.co/Phoonnx/hifigan-ar-nipponjo
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion FastPitch de Phoonnx: https://huggingface.co/collections/Phoonnx/fastpitch-6af8ea827005c1385348ed60
