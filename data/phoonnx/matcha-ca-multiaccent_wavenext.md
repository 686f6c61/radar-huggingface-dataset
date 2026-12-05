# Phoonnx/matcha-ca-multiaccent_wavenext

## Resumen

matcha-ca-multiaccent_wavenext es un modelo de sintesis de voz (text-to-speech) en catalan desarrollado por Projecte AINA y empaquetado por el proyecto Phoonnx para su libreria de TTS en ONNX, phoonnx. Se trata de un reempaquetado del modelo upstream projecte-aina/matxa-tts-cat-multiaccent, que utiliza la arquitectura Matcha-TTS y un vocoder fusionado Wavenext. Su funcion es generar audio hablado en catalan a partir de texto, con soporte multi-acento (multiaccent), lo que permite cubrir las principales variantes dialectales del catalan.

El modelo resuelve la falta de voces TTS libres en catalan de calidad y con cobertura dialectal, algo critico para asistentes de voz, lectores de pantalla y aplicaciones de accesibilidad en territorio de habla catalana. Al estar distribuido en formato ONNX y ejecutarse mediante phoonnx, puede desplegarse de forma eficiente en hardware modesto sin depender de frameworks pesados de deep learning, e integra un front-end fonemizador basado en espeak-ng con alfabeto IPA.

Es relevante ahora porque forma parte del ecosistema de OpenVoiceOS (OVOS), donde phoonnx se instala como plugin TTS (ovos-tts-plugin-phoonnx), permitiendo incorporar esta voz catalana directamente en asistentes de voz open source. El repositorio ocupa unos 0,1 GB y acumula 117 descargas en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS con vocoder Wavenext fusionado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (limitada por la longitud del texto de entrada TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalan (ca) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo se basa en Matcha-TTS, una arquitectura de sintesis de voz que emplea modelos de difusion acelerados (flow matching) para convertir representaciones fonemicas en espectrogramas de mel, con un vocoder que en este caso es una version fusionada de Wavenext integrada en el grafo ONNX. La variante "multiaccent" indica que el modelo fue entrenado para producir voz en catalan con soporte de multiples acentos dialectales, cubriendo las variantes principales del idioma.

La entrada del modelo no es texto plano, sino fonemas generados por espeak-ng en alfabeto IPA. El front-end de phoonnx delega la normalizacion y conversion de texto a la libreria scriptconv, que incluye el fonemizador EspeakPhonemizer. No se ha publicado informacion sobre el numero de horas de audio, tokens de entrenamiento, composicion del dataset ni el uso de tecnicas de alineamiento especificas; el modelo original fue desarrollado por Projecte AINA, iniciativa catalana de modelos de lenguaje open source.

## Capacidades

- Generacion de voz en catalan a partir de texto, con salida en formato WAV.
- Soporte multi-acento: puede sintetizar con diferentes acentos dialectales del catalan.
- Procesamiento de entrada mediante fonemas IPA generados por espeak-ng, con normalizacion de texto a cargo de scriptconv.
- Ejecucion local y eficiente gracias al formato ONNX, sin necesidad de GPU.
- Integracion directa como voz en asistentes OpenVoiceOS mediante el plugin ovos-tts-plugin-phoonnx.
- API de uso sencilla en Python a traves de phoonnx (metodo synthesize_wav).

## Casos de uso

- Asistentes de voz open source en catalan: integrado en OpenVoiceOS via el plugin ovos-tts-plugin-phoonnx, permite que dispositivos y asistentes caseros respondan con voz catalana natural seleccionando la voz en mycroft.conf.
- Lectores de pantalla y accesibilidad: al ejecutarse en CPU con ONNX, es adecuado para aplicaciones de lectura de texto para personas con discapacidad visual en catalan, sin requerir hardware especializado.
- Aplicaciones moviles o de escritorio con TTS offline: el tamano reducido del repositorio (0,1 GB) y el formato ONNX lo hacen viable para despliegues locales donde no se desea enviar texto a la nube.
- Sistemas de atencion telefonica o IVR en catalan: puede generar respuestas de voz para menus telefonicos y anuncios automaticos en las variantes dialectales adecuadas a cada territorio.
- Produccion de locucion para contenido multimedia: generacion de narraciones para videos, podcasts o anuncios en catalan con control del acento dialectal segun la audiencia objetivo.
- Prototipado y investigacion en TTS de lenguas cooficiales: al ser open source (GPL-3.0) y estar empaquetado con una API simple, es util como base para experimentos de sintesis de voz en catalan y para adaptaciones a otras variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Tampoco se disponen de metricas de calidad de voz (MOS, similaridad de hablante) ni de mediciones de latencia para este empaquetado concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo ONNX de unos 0,1 GB, es razonable asumir que ejecuta en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se requiere GPU para el uso previsto.
- Consumer GPU: no aplicable, el modelo esta pensado para ejecucion en CPU; cualquier ordenador moderno deberia ser suficiente dado el tamano del modelo.
- Opciones de despliegue: libreria phoonnx en Python (pip install --pre phoonnx), con espeak-ng instalado en el sistema (apt install espeak-ng) o mediante el extra "phoonnx[espeak]" que incluye el port espyak; integracion nativa en OpenVoiceOS como plugin ovos-tts-plugin-phoonnx.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato |
|---|---|---|---|---|
| Phoonnx/matcha-ca-multiaccent_wavenext | Matcha-TTS + Wavenext | Catalan (multi-acento) | GPL-3.0 | ONNX |
| projecte-aina/matxa-tts-cat-multiaccent (upstream) | Matcha-TTS | Catalan (multi-acento) | GPL-3.0 | no disponible |
| Otros modelos Matcha-TTS empaquetados para phoonnx | Matcha-TTS | varian segun modelo | varian | ONNX |

Este modelo es funcionalmente identico a su upstream matxa-tts-cat-multiaccent de Projecte AINA, pero se diferencia en el empaquetado: pesos en ONNX, vocoder Wavenext fusionado, front-end espeak-ng integrado y compatibilidad directa con phoonnx y OVOS. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- La licencia GPL-3.0 es copyleft fuerte: cualquier producto derivado que distribuya el modelo o codigo vinculado debe hacerlo bajo la misma licencia, lo que puede restringir su uso en productos comerciales propietarios.
- El uso del port espyak (sin espeak-ng nativo) puede provocar pronunciaciones incorrectas en algunas palabras, ya que algunos fonemas de espyak difieren de los de espeak-ng; se recomienda instalar espeak-ng nativo para maxima calidad.
- La calidad de la normalizacion de texto depende de scriptconv y espeak-ng; textos con numeros, abreviaturas o nombres propios poco comunes pueden fonemizarse de forma suboptima.
- No hay datos publicos de calidad (MOS) ni de robustez frente a alucinaciones de contenido, algo menos aplicable en TTS pero relevante en la pronunciacion de texto ambiguo.
- No se ha documentado la cobertura exacta de acentos dialectales ni su seleccion en tiempo de inferencia.
- El modelo esta limitado al catalan; no sirve para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-ca-multiaccent_wavenext
- Modelo upstream (Projecte AINA): https://huggingface.co/projecte-aina/matxa-tts-cat-multiaccent
- Libreria phoonnx (GitHub): https://github.com/TigreGotico/phoonnx
- Libreria scriptconv (GitHub): https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS para phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
