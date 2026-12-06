# Phoonnx/glowtts-en-us-cmu_lnh

## Resumen

GlowTTS en-US CMU LNH es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo genera espectrogramas mel a partir de fonemas IPA del ingles estadounidense (en-US), que posteriormente son convertidos en audio por el vocoder HiFi-GAN multi-VCTK small. No es un modelo de lenguaje ni un transformer generativo de texto: es un sistema acustico especializado en la conversion texto-a-espectrograma.

El modelo resuelve el problema de la sintesis de voz local y ligera en entornos con recursos limitados, como asistentes de voz embebidos o sistemas domoticos. Su integracion con phoonnx y con el ecosistema OVOS (Open Voice OS) lo hace adecuado para despliegues en dispositivos de baja potencia, ya que el repositorio completo ocupa apenas 0,1 GB y los pesos se distribuyen en formato ONNX optimizado para inferencia en CPU.

La relevancia actual del modelo es limitada pero concreta: cubre el nicho de TTS offline para asistentes de voz de codigo abierto, con una voz concreta (en-us-cmu_lnh) dentro de la coleccion de voces Larynx. No compite con modelos TTS neuronales modernos de gran escala, pero ofrece una alternativa determinista, ligera y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow) + vocoder HiFi-GAN multi-VCTK small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el autor no documenta variantes) |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | other (sin licencia registrada; consultar upstream) |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que aprende una correspondencia monotona entre fonemas de entrada y frames de espectrograma mel. A diferencia de los modelos autorregresivos como Tacotron 2, Glow-TTS utiliza un mecanismo de alineamiento monotono (MAS, Monotonic Alignment Search) durante el entrenamiento, lo que permite una sintesis paralela y por tanto una inferencia mas rapida. La arquitectura combina un encoder de texto, un bloque de flows invertibles y un decoder que produce el espectrograma.

El modelo original fue entrenado por Rhasspy como parte de Larynx v1.0, un proyecto de TTS offline para asistentes de voz. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo TTS de este tipo). El vocoder asociado, HiFi-GAN multi-VCTK small, convierte el espectrograma mel en forma de onda de audio y se descarga automaticamente junto con la voz a traves de phoonnx.

La innovacion tecnica principal es el empaquetado en ONNX para inferencia portable y la integracion con la libreria scriptconv para normalizacion de texto y fonemizacion mediante gruut, lo que permite ejecutar el pipeline completo en Python o dentro de OVOS sin dependencias de frameworks de deep learning pesados.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles estadounidense.
- Conversion de texto a fonemas IPA mediante el fonemizador gruut de scriptconv.
- Generacion de espectrogramas mel y sintesis de audio WAV mediante el vocoder HiFi-GAN.
- Ejecucion en CPU mediante pesos ONNX, sin requerir GPU.
- Integracion con el ecosistema OVOS a traves del plugin ovos-tts-plugin-phoonnx.
- Soporte de una unica voz predefinida: larynx/en-us-cmu_lnh-glow_tts.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingue: no; solo en-US.

## Casos de uso

- Asistentes de voz domoticos offline: el modelo se integra en OVOS mediante el plugin ovos-tts-plugin-phoonnx y permite que un asistente local responda con voz sintetizada sin conexion a internet, gracias a su tamano reducido (0,1 GB) y su inferencia en CPU.
- Lectura de notificaciones y alertas en sistemas embebidos: puede sintetizar mensajes cortos en ingles en dispositivos de baja potencia como Raspberry Pi, donde un modelo TTS mas grande no cabria en memoria.
- Prototipado rapido de interfaces de voz: al instalarse con pip install --pre phoonnx y scriptconv[gruut], permite incorporar TTS en un script Python en pocos minutos para pruebas de concepto.
- Generacion de audio para pruebas automatizadas: util para crear ficheros WAV de referencia en pipelines de test de sistemas de reconocimiento de voz o de calidad de audio.
- Accesibilidad en aplicaciones de escritorio: lectura en voz alta de texto en ingles para usuarios con discapacidad visual en entornos sin acceso a servicios TTS en la nube.
- Sistemas de megafonia o anuncios automatizados: sintesis de anuncios pregrabados en ingles estadounidense para entornos controlados donde la calidad de voz no es critica pero si la fiabilidad offline.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en en-US a partir de transcripciones foneticas IPA, aprovechando la entrada basada en fonemas gruut.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la mayoria de despliegues; el modelo esta pensado para ejecucion en CPU con pesos ONNX. En GPU, el consumo seria minimo (por debajo de 1 GB), aunque no se documenta oficialmente.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU compatible con ONNX Runtime podria ejecutarlo, pero no es el caso de uso previsto.
- Compatibilidad con GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo e incluso en CPU. El repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: phoonnx (Python), OVOS mediante ovos-tts-plugin-phoonnx, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Tamano |
|---|---|---|---|---|---|
| GlowTTS en-US CMU LNH (este modelo) | Glow-TTS + HiFi-GAN | en-US | ONNX | other (sin registrar) | 0,1 GB |
| Piper (voces en-US) | VITS | Multiples, incl. en-US | ONNX | MIT (mayoria de voces) | ~0,05-0,1 GB por voz |
| Coqui TTS (modelos VITS) | VITS / Tacotron2 | Multiples | Varios | MPL 2.0 / otras | Variable |
| Larynx (otras voces) | Glow-TTS / VITS | Multiples | ONNX | other | ~0,1 GB por voz |

La comparativa se basa en caracteristicas generales de proyectos conocidos; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. Piper es el competidor mas directo por su enfoque en TTS offline ligero en ONNX, mientras que Coqui TTS ofrece mayor variedad de arquitecturas y modelos a costa de mayor complejidad.

## Limitaciones y advertencias

- Licencia sin registrar: la model card indica explicitamente que no hay licencia registrada para este modelo y recomienda consultar la release upstream antes de usarlo. El uso comercial no esta garantizado.
- Idioma unico: solo sintetiza en-US; no soporta otros idiomas ni acentos.
- Voz unica: unicamente la voz en-us-cmu_lnh; no hay variantes de hablante.
- Entrada fonetica: el modelo espera fonemas gruut en alfabeto IPA, por lo que depende de la calidad del fonemizador para la pronunciacion correcta.
- Calidad de audio limitada: al usar el vocoder HiFi-GAN multi-VCTK small, la calidad sera inferior a la de modelos TTS modernos de mayor escala.
- Riesgo de alucinacion acustica: como todo modelo generativo, puede producir artefactos o pronunciaciones incorrectas en palabras fuera de vocabulario o textos anomalos.
- Sin soporte de contexto largo: no es un modelo de lenguaje; no mantiene contexto conversacional ni procesa instrucciones complejas.
- Dependencia del ecosistema phoonnx: el uso esta ligado a la libreria phoonnx y scriptconv, con versiones pre-release (pip install --pre), lo que puede implicar inestabilidad de API.
- Sin datos de benchmarks ni de rendimiento publicados: no es posible evaluar su calidad objetiva frente a alternativas con la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en-us-cmu_lnh
- Repositorio upstream (Rhasspy Larynx v1.0): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_cmu_lnh-glow_tts.tar.gz
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS en Hugging Face: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Vocoder HiFi-GAN multi-VCTK small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
