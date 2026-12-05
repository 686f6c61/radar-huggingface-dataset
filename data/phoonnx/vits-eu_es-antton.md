# Phoonnx/vits-eu_es-antton

## Resumen

vits-eu_es-antton es un modelo de síntesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por el HiTZ Center (Universidad del País Vasco) bajo el identificador HiTZ/TTS-eu_antton, y empaquetado por Phoonnx para su uso con la librería ONNX phoonnx. El modelo convierte texto en euskera (variante eu-ES) en audio, tomando como entrada fonemas en alfabeto IPA generados por el fonemizador AhoTTS.

Se trata de un modelo especializado y de alcance limitado: un único idioma, una única voz (Antton) y una arquitectura VITS clásica orientada a inferencia ligera en ONNX. Su relevancia actual radica en que cubre una lengua de bajos recursos como el euskera dentro de un ecosistema de TTS open source desplegable en local, con licencia Apache 2.0 y un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo hace apto para entornos con recursos limitados.

No es un modelo de lenguaje generativo ni un sistema multimodal: es un componente de conversión texto-a-voz que se integra en pipelines de asistentes de voz (OVOS) y aplicaciones de síntesis. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es escasa, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (modelo generativo adversario condicionado a texto, extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | euskera (eu-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas ahotts en alfabeto IPA |
| Voz | Antton (voz unica) |
| Tamano del repositorio | ~0,1 GB |
| Libreria de despliegue | phoonnx (Python y plugin OVOS) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un modelo de sintesis de voz extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversario entrenado de forma conjunta. VITS es conocida por producir audio de calidad natural sin necesidad de un vocoder externo, ya que integra la generacion de forma de onda en el propio modelo.

El modelo original procede de HiTZ/TTS-eu_antton, desarrollado por el HiTZ Center. Phoonnx se limita a empaquetar los pesos en formato ONNX y a integrar el front-end de texto mediante la libreria scriptconv, que normaliza el texto y lo convierte a fonemas IPA con el fonemizador AhoTTS (AhoTTSPhonemizer, disponible en el extra scriptconv[eu]).

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, el numero de tokens ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. Tampoco se documentan innovaciones tecnicas propias mas alla de las inherentes a VITS.

## Capacidades

- Sintesis de voz a partir de texto en euskera (eu-ES) con una voz masculina concreta (Antton).
- Conversion de texto a fonemas IPA mediante el fonemizador AhoTTS integrado en scriptconv.
- Generacion de audio en formato WAV a traves de la API de phoonnx (`synthesize_wav`).
- Integracion como plugin de TTS en el ecosistema OVOS (`ovos-tts-plugin-phoonnx`).
- Inferencia en ONNX, lo que permite ejecucion en CPU sin GPU dedicada.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada a un unico idioma.

## Casos de uso

- Asistentes de voz en euskera con OVOS: el modelo se selecciona como modulo TTS en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en euskera en asistentes domesticos o de escritorio.
- Lectura de contenido en euskera: conversion de articulos, noticias o documentacion a audio para aplicaciones de accesibilidad o consumo pasivo, usando la API `synthesize_wav` de phoonnx.
- Sistemas de anuncios y avisos automatizados: generacion de mensajes hablados en euskera para transporte publico, aeropuertos o comercios, donde el tamano reducido del modelo (~0,1 GB) permite despliegue en dispositivos de bajo coste.
- Prototipado de interfaces de voz: desarrolladores que necesiten una voz en euskera para pruebas de concepto pueden integrarla rapidamente con `pip install --pre phoonnx "scriptconv[eu]"` sin depender de servicios en la nube.
- Educacion y aprendizaje de euskera: generacion de audio de apoyo para materiales didacticos o aplicaciones de pronunciacion, gracias a la salida fonemica IPA controlada por el front-end.
- Investigacion en TTS de bajos recursos: el modelo sirve como referencia o linea base para comparar sistemas de sintesis en euskera, al estar disponible en ONNX y con licencia Apache 2.0.
- Integracion en pipelines offline: al ejecutarse en ONNX sobre CPU, es adecuado para entornos sin conectividad o con requisitos de privacidad, donde el audio no debe salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es probable que la inferencia se realice en CPU sin GPU dedicada, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamano del modelo, no requiere GPU de gama alta; cualquier GPU consumer moderna podria ejecutarlo, pero no hay datos oficiales.
- Cabe en GPU consumer: si, por el reducido tamano del repositorio, aunque no se especifican modelos concretos.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion ONNX mediante runtime compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-eu_es-antton (este modelo) | eu-ES | VITS | ONNX | Apache 2.0 | Hugging Face, phoonnx |
| HiTZ/TTS-eu_antton | eu-ES | VITS | no disponible | Apache 2.0 | Hugging Face (upstream) |
| Otros modelos VITS de la coleccion Phoonnx | varios | VITS | ONNX | variable | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo monotema y monoidioma: solo sintetiza euskera (eu-ES) y con una unica voz; no admite cambio de hablante.
- Requiere un front-end especifico: el texto debe pasar por el fonemizador AhoTTS de scriptconv; un texto mal normalizado o fuera de dominio puede degradar la calidad del audio.
- Riesgo de alucinacion en sentido estricto no aplica, pero si puede producir pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento, siglas o neologismos.
- No se documentan sesgos conocidos, pero al entrenarse con una voz concreta puede reflejar caracteristicas del hablante original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream (HiTZ/TTS-eu_antton) y de las dependencias (scriptconv, phoonnx) antes de produccion.
- El paquete se instala con `pip install --pre phoonnx`, lo que indica que la libreria esta en estado pre-release; la API podria cambiar.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision.
- No se documentan limitaciones de longitud de entrada ni de calidad en textos largos.

## Enlaces

- [Hugging Face: Phoonnx/vits-eu_es-antton](https://huggingface.co/Phoonnx/vits-eu_es-antton)
- [Modelo upstream: HiTZ/TTS-eu_antton](https://huggingface.co/HiTZ/TTS-eu_antton)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
