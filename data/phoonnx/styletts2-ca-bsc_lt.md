# Phoonnx/styletts2-ca-bsc_lt

## Resumen

styletts2-ca-bsc_lt es un modelo de sintesis de voz (text-to-speech) en catalan, empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo original es obra de BSC-LT (Barcelona Supercomputing Center - Language Technologies), que lo publico como `BSC-LT/styletts2-catalan-multispeaker`, un sistema multispeaker entrenado con la arquitectura StyleTTS2. Phoonnx se limita a convertirlo a ONNX y a integrarlo en su ecosistema, incluyendo el plugin de OVOS.

StyleTTS2 es una arquitectura de sintesis neuronal que combina un generador de estilo basado en difusion con un discriminador de multiples periodos y un decodificador de voz, disenada para producir habla natural con control de estilo y capacidad de clonacion de voz a partir de audio de referencia. Este paquete concreto acepta fonemas espeak en alfabeto IPA como entrada de texto, lo que lo hace dependiente de espeak-ng para la fonemizacion previa.

El modelo es relevante para desarrolladores que necesiten TTS en catalan de forma local, sin depender de servicios en la nube, con una huella de repositorio de 0,8 GB y una licencia GPL-3.0 que condiciona su uso comercial. Su integracion con OVOS y con la libreria phoonnx facilita el despliegue en asistentes de voz y aplicaciones de lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalan (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Voces disponibles | 12 voces (bsc/ca-bet, ca-eli, ca-eva, ca-jan, ca-mar, ca-ona, ca-pau, ca-pep, ca-pol, ca-styletts2, ca-teo, ca-uri) |
| Tamano del repositorio | 0,8 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo se basa en StyleTTS2, una arquitectura de sintesis de voz que emplea un generador de estilo y un decodificador acustico entrenados de forma adversarial, con un discriminador de multiples periodos y un discriminador de multiples escalas. StyleTTS2 incorpora un modulo de difusion para modelar la prosodia y el estilo, lo que permite generar habla con entonacion natural y controlable. El modelo original de BSC-LT es multispeaker, de ahi que el paquete de Phoonnx exponga 12 voces distintas bajo el prefijo `bsc/`.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino preferencial. La unica innovacion documentada en este paquete es el empaquetado en ONNX para inferencia portable y su integracion con el front-end de texto de phoonnx, que utiliza `scriptconv` y el fonemizador `EspeakPhonemizer` para normalizar el texto y convertirlo a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz en catalan a partir de texto, con salida en formato WAV.
- Soporte de multiples voces (12 speakers) dentro del mismo modelo multispeaker.
- Clonacion de voz a partir de audio de referencia, segun indica la model card.
- Entrada basada en fonemas espeak en alfabeto IPA, lo que permite control fino de la pronunciacion.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia via ONNX, lo que facilita el despliegue en entornos sin GPU dedicada.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en catalan sobre OVOS: el modelo se integra como plugin TTS y permite seleccionar una de las 12 voces mediante configuracion en `mycroft.conf`, lo que lo hace adecuado para asistentes domesticos que requieran habla local sin enviar texto a la nube.
- Lectura de contenido web o documentos: con una huella de 0,8 GB y formato ONNX, puede desplegarse en un servidor modesto para convertir articulos o notificaciones a audio en catalan.
- Accesibilidad para personas con discapacidad visual: sintesis local de textos largos en catalan con voces multiples para adaptar el tono o el speaker al usuario.
- Audiolibros y narracion automatizada: la capacidad de clonacion de voz permite generar narraciones con una voz de referencia concreta, util para editoriales que quieran mantener una identidad sonora.
- Pruebas de pronunciacion y aprendizaje de idioma: al aceptar fonemas IPA, se puede controlar la pronunciacion exacta de palabras concretas, lo que sirve para materiales didacticos de catalan.
- Prototipado de interfaces conversacionales: al ser ONNX y ejecutable en CPU, permite iterar rapidamente en el diseno de flujos de voz antes de invertir en infraestructura mayor.
- Generacion de avisos y locuciones en sistemas de megafonia o transporte publico en catalan, con voces diferenciadas por tipo de mensaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser un modelo TTS de 0,8 GB en ONNX, es probable que quepa en CPU y en GPUs de gama baja, pero no se han publicado cifras concretas.
- GPU recomendadas: no disponible. No se especifican requisitos minimos ni recomendados.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el formato ONNX sugiere que puede ejecutarse en CPU sin GPU dedicada.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.
- Dependencia externa: es necesario instalar espeak-ng (por ejemplo `apt install espeak-ng`) o el extra `phoonnx[espeak]`; sin ello la fonemizacion no funciona correctamente.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Voces | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| styletts2-ca-bsc_lt (este) | StyleTTS2 | Catalan | 12 | ONNX | GPL-3.0 | Hugging Face |
| BSC-LT/styletts2-catalan-multispeaker | StyleTTS2 | Catalan | Multiples | no disponible | GPL-3.0 | Hugging Face |
| Otros StyleTTS2 de la coleccion Phoonnx | StyleTTS2 | Segun modelo | Segun modelo | ONNX | Segun modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: cualquier uso comercial o distribucion del modelo o de obras derivadas debe cumplir con los terminos copyleft de la GPL, lo que puede ser incompatible con productos propietarios.
- Dependencia de espeak-ng: la fonemizacion se realiza con espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Idioma unico: solo soporta catalan; no es multilingue.
- Riesgo de alucinacion o artefactos acusticos: como todo modelo TTS neuronal, puede generar prosodia incorrecta o ruidos en entradas atipicas (simbolos, numeros, siglas).
- Sin datos de sesgo: no se ha publicado informacion sobre sesgos de genero, acento o variedad dialectal del catalan.
- Clonacion de voz: la capacidad de clonar speakers a partir de audio de referencia plantea riesgos de suplantacion; debe usarse con consentimiento y dentro del marco legal aplicable.
- Sin benchmarks publicados: no hay metricas objetivas (MOS, WER) en la informacion disponible para evaluar la calidad frente a alternativas.
- Modelo empaquetado, no original: las mejoras o correcciones deben provenir de BSC-LT o de Phoonnx; el paquete no documenta cambios respecto al modelo upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/styletts2-ca-bsc_lt
- Modelo upstream: https://huggingface.co/BSC-LT/styletts2-catalan-multispeaker
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion StyleTTS2 de Phoonnx: https://huggingface.co/collections/Phoonnx/styletts2-6af8ea97037f3d7eaf4b89c7
