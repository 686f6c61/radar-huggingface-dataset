# Phoonnx/optispeech-mush42_optispeech-convnext-en-us-emily

## Resumen

optispeech-convnext-en-us-emily es un modelo de sintesis de voz (text-to-speech) en ingles estadounidense desarrollado originalmente por mush42 dentro de la familia OptiSpeech, y empaquetado por Phoonnx para su libreria de inferencia ONNX homonima. El modelo toma fonemas en alfabeto IPA generados por espeak-ng como entrada y produce audio de voz, empleando una arquitectura OptiSpeech con bloques ConvNeXt en el decodificador. Su autoria efectiva corresponde a mush42; Phoonnx actua como distribuidor y mantenedor del formato de ejecucion.

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar distribuido en formato ONNX dentro de un repositorio de apenas 0,1 GB, puede ejecutarse en CPU sin depender de GPUs dedicadas ni de servicios en la nube, lo que lo hace adecuado para asistentes embebidos y despliegues de borde. La voz concreta se identifica como "emily" y esta orientada a un registro de voz femenina en ingles de Estados Unidos.

Es relevante ahora porque encaja en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, lo que permite integrar sintesis neuronal en asistentes de voz autoalojados con una configuracion minima. La licencia MIT del modelo upstream facilita su uso comercial y su redistribucion, aunque la informacion publica sobre arquitectura interna, datos de entrenamiento y metricas de calidad es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OptiSpeech con bloques ConvNeXt (decodificador convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no generativo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python), plugin OVOS |
| Autor upstream | mush42 |
| Empaquetador | Phoonnx |

## Arquitectura y entrenamiento

La arquitectura declarada es OptiSpeech, una familia de modelos TTS que en esta variante incorpora bloques ConvNeXt, es decir, un diseño predominantemente convolucional en lugar de un transformer autorregresivo clasico. El modelo no recibe texto crudo sino fonemas en alfabeto IPA producidos por espeak-ng, de modo que el front-end linguistico queda externalizado en la herramienta de fonemizacion y el modelo se concentra en la conversion fonema-a-audio.

No se dispone de informacion publica sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del corpus, la duracion total de audio utilizada ni si se aplicaron etapas de ajuste fino con preferencias humanas. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el unico detalle arquitectonico confirmado es el uso de ConvNeXt y la naturaleza ONNX del artefacto distribuido.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Conversion texto-a-fonemas delegada en espeak-ng (o en el port espyak incluido en el extra `phoonnx[espeak]`).
- Ejecucion local en CPU mediante ONNX Runtime a traves de phoonnx, sin requisito de GPU.
- Integracion con asistentes de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Voz unica identificada como "emily", de registro femenino en en-US.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo TTS.
- No dispone de capacidades de vision, audio de entrada ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles estadounidense; no se declaran otros idiomas.

## Casos de uso

- Asistentes de voz autoalojados: integracion en OVOS mediante `ovos-tts-plugin-phoonnx`, declarando la voz en `mycroft.conf` para que el asistente sintetice respuestas habladas en local sin enviar texto a servicios externos.
- Lectura de notificaciones y alertas en sistemas embebidos: el tamano de 0,1 GB y la ejecucion en CPU permiten desplegar la sintesis en dispositivos de bajos recursos como Raspberry Pi para anuncios del sistema.
- Accesibilidad para personas con discapacidad visual: conversion de contenido textual (articulos, correos, documentacion) a audio en ingles mediante un script Python que invoque `voice.synthesize_wav`.
- Generacion de audiolibros o podcasts de prototipo: sintesis por lotes de parrafos en en-US, aprovechando que el modelo no requiere GPU y puede ejecutarse en pipelines nocturnos sobre CPU.
- Pruebas de integracion en CI/CD de sistemas de voz: validacion automatizada de pipelines TTS con un modelo ligero y de licencia permisiva, verificando que la fonemizacion espeak-ng produce audio correcto.
- Voice prototyping para interfaces conversacionales: generacion rapida de muestras de voz "emily" para evaluar tono y naturalidad antes de comprometerse con un proveedor comercial de TTS.
- Educacion y demostraciones de TTS neuronal: uso en cursos o talleres sobre sintesis de voz, ya que el modelo es pequeno, de licencia MIT y ejecutable con `pip install --pre phoonnx`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas como MOS (Mean Opinion Score), CMOS, WER de transcripcion inversa ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso habitual; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un modelo de 0,1 GB, cualquier GPU moderna (RTX 3060 o superior) podria ejecutarlo, pero no es el escenario objetivo.
- Compatibilidad con GPU de consumo: si, en la practica cualquier GPU consumer puede alojar el modelo dado su tamano, aunque la ruta soportada es CPU.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; requiere espeak-ng instalado en el sistema (`apt install espeak-ng`) o el extra `phoonnx[espeak]` con el port espyak.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| optispeech-convnext-en-us-emily | TTS convolucional (ConvNeXt) | no disponible | en-US | MIT | ONNX | Hugging Face, via phoonnx |
| Piper (rhasspy/piper) | TTS VITS | no disponible | multi-idioma | MIT | ONNX | Hugging Face, ecosistema amplio |
| Coqui TTS (XTTS v2) | TTS transformer | no disponible | multi-idioma | CPML (no comercial en algunas variantes) | PyTorch | Hugging Face |
| Kokoro TTS | TTS ligero | ~82M | multi-idioma | Apache 2.0 | ONNX/PyTorch | Hugging Face |

La comparacion cuantitativa de calidad (MOS, naturalidad) no esta disponible para este modelo, por lo que la tabla se limita a caracteristicas estructurales y de licencia. Frente a Piper y Kokoro, comparte el enfoque ligero y ONNX, pero carece de la documentacion publica y la comunidad de esos proyectos.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican parametros, datos de entrenamiento ni metricas de calidad, lo que dificulta evaluar su idoneidad en produccion.
- Dependencia de espeak-ng: si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, segun advierte la propia model card.
- Un solo idioma (en-US) y una sola voz ("emily"); no hay variantes regionales ni control de prosodia documentado.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede producir pronunciaciones incorrectas en palabras fuera de vocabulario, siglas o nombres propios no cubiertos por la fonemizacion.
- Sesgos: no se documentan sesgos demograficos, de genero ni de acento; la voz esta fijada a un registro femenino estadounidense, lo que limita la representatividad.
- Licencia MIT declarada por el upstream, permisiva para uso comercial, pero conviene verificar la cadena de licencias del modelo original de mush42 antes de redistribuir.
- Fecha de creacion del repositorio posterior a la actual (2026-11-14), lo que sugiere un empaquetado reciente y poca validacion comunitaria (0 likes, 119 descargas).
- Sin soporte de streaming documentado ni metricas de latencia, por lo que no se recomienda para aplicaciones de voz en tiempo real estricto sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/optispeech-mush42_optispeech-convnext-en-us-emily
- Repositorio upstream (mush42/optispeech, ONNX convnext-tts en-US): https://huggingface.co/mush42/optispeech/tree/main/onnx/convnext-tts/en-us
- Coleccion OptiSpeech empaquetada para phoonnx: https://huggingface.co/collections/Phoonnx/optispeech-6af8ea9492a4f8f4e0f1cf30
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv (normalizacion y fonemizadores): https://github.com/TigreGotico/scriptconv
