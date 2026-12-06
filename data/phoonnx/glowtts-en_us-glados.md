# Phoonnx/glowtts-en_us-glados

## Resumen

GlowTTS-en_us-glados es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura Glow-TTS, desarrollado originalmente por Rhasspy dentro del proyecto Larynx y empaquetado en formato ONNX por Phoonnx para su uso con su libreria de inferencia TTS. El modelo genera espectrogramas mel a partir de fonemas IPA del ingles estadounidense (en-US) y delega la sintesis de forma de onda final en un vocoder HiFi-GAN independiente (hifigan-multi-vctk-small).

La particularidad de esta variante es su voz: reproduce el timbre de GLaDOS, la inteligencia artificial antagonista del videojuego Portal. Se trata, por tanto, de un modelo de nicho orientado a proyectos creativos, prototipos de asistentes con personalidad marcada o demos de sintesis vocal, mas que a produccion generalista.

El modelo es muy ligero (el repositorio completo ocupa 0,1 GB) y esta disenado para ejecutarse en CPU o GPU modesta mediante ONNX Runtime. Su licencia figura como "other" sin texto registrado, lo que introduce incertidumbre juridica relevante para uso comercial. La integracion se realiza a traves de la libreria phoonnx (Python) o del plugin ovos-tts-plugin-phoonnx en el ecosistema OVOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (normalizing flow, no autoregresiva) + vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase; sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; la model card no detalla variantes) |
| Idiomas soportados | ingles estadounidense (en-US) |
| Licencia | other (sin texto de licencia registrado) |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Vocoder | hifigan-multi-vctk-small (ONNX, descargado por phoonnx) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx (Python) / OVOS |

## Arquitectura y entrenamiento

Glow-TTS es un modelo de sintesis no autoregresivo que emplea un normalizing flow condicionado por texto para mapear una distribucion latente a espectrogramas mel. A diferencia de los modelos autoregresivos tipo Tacotron, permite paralelizar la generacion del espectrograma completo, lo que reduce la latencia. La arquitectura incorpora un alineador monotono (MAS, Monotonic Alignment Search) que aprende la correspondencia entre fonemas y frames sin necesidad de alineaciones externas.

El modelo procede del release v1.0 de Larynx (Rhasspy), entrenado sobre corpus de habla en ingles estadounidense. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino; estos datos deben considerarse no disponibles. La voz GLaDOS se obtuvo presumiblemente mediante ajuste sobre grabaciones de la actriz Ellen McLain para el personaje, aunque la model card no lo confirma. El front-end de texto utiliza el fonemizador gruut de scriptconv para normalizar y convertir el texto a IPA antes de la inferencia.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense, con salida en fichero WAV.
- Generacion de espectrogramas mel mediante Glow-TTS y conversion a audio con vocoder HiFi-GAN.
- Entrada basada en fonemas IPA (gruut), lo que permite control fino de pronunciacion si se proporciona la transcripcion.
- Normalizacion de texto y conversion de grafemas a fonemas via scriptconv.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Voz con timbre caracteristico (GLaDOS) para aplicaciones creativas o de entretenimiento.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.
- No dispone de capacidades multilingues: solo en-US.

## Casos de uso

- Prototipos de asistentes con personalidad: usar la voz GLaDOS en demos de chatbots o asistentes de voz para dotarles de un caracter reconocible, aprovechando la ligereza del modelo para iterar rapido.
- Videojuegos y mods: generar dialogos para personajes inspirados en Portal en proyectos amateur o mods, con sintesis local sin depender de servicios en la nube.
- Contenido audiovisual creativo: producir narraciones o voces en off con un timbre distintivo para videos, podcasts o cortometrajes.
- Pruebas de integracion TTS en OVOS: validar pipelines de voz en el asistente OVOS usando el plugin ovos-tts-plugin-phoonnx con esta voz como referencia.
- Educacion y experimentacion: estudiar el funcionamiento de Glow-TTS y del front-end gruut en un caso practico con pesos ONNX ligeros.
- Sistemas embebidos o de bajos recursos: desplegar sintesis de voz en CPU o dispositivos con poca memoria gracias al tamano reducido del modelo (0,1 GB) y a la inferencia ONNX.
- Accesibilidad en aplicaciones en ingles: leer texto en pantalla con una voz alternativa en herramientas donde el timbre robotico sea aceptable o deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo completo (TTS + vocoder) ocupa alrededor de 0,1 GB en disco, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050 o superior, RTX 2060, RTX 3060, RTX 4090) acelera la inferencia, aunque no es necesaria.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos con CPU moderna (Raspberry Pi 4 en adelante, previsiblemente).
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx en OVOS, ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un modelo no autoregresivo, se espera baja latencia por frase, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| glowtts-en_us-glados (este) | Glow-TTS + HiFi-GAN | en-US | 0,1 GB | other (sin texto) | ONNX |
| Piper (Rhasspy) | VITS | Multiples | ~20-60 MB por voz | MIT (segun proyecto) | ONNX |
| Coqui TTS (XTTS v2) | GPT condicionado + decoder | Multiples (clonacion) | ~1,8 GB | Coqui Public Model License (no comercial) | PyTorch |
| Piper glow-tts (otras voces Larynx) | Glow-TTS + HiFi-GAN | en-US y otros | ~0,1 GB | other / MIT segun voz | ONNX |

Nota: los datos de los modelos alternativos se incluyen a modo orientativo; no se dispone de benchmarks comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa de calidad o latencia.

## Limitaciones y advertencias

- Licencia "other" sin texto registrado: existe incertidumbre juridica sobre el uso comercial. Es imprescindible revisar el release upstream de Larynx antes de cualquier despliegue en produccion.
- La voz imita a un personaje de videojuego (GLaDOS, Portal); su uso comercial o publico puede plantear problemas de derechos de imagen o de propiedad intelectual del personaje.
- Solo soporta ingles estadounidense; no hay capacidades multilingues.
- Al ser un modelo TTS pequeno y antiguo (Larynx v1.0), la naturalidad y prosodia seran inferiores a las de modelos neuronales modernos de mayor tamano.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o nombres propios; el front-end gruut mitiga parcialmente el problema pero no lo elimina.
- No dispone de control de emocion ni de estilo; la expresividad esta fijada por la voz entrenada.
- Requiere instalar dependencias especificas (phoonnx, scriptconv con extra gruut) y descargar el vocoder por separado, lo que anade pasos de configuracion.
- No apta para tareas de razonamiento, codigo, vision ni agentes: es exclusivamente sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/glowtts-en_us-glados
- Release upstream (Larynx v1.0, voz en-us_glados): https://github.com/rhasspy/larynx/releases/download/v1.0/en-us_glados-glow_tts.tar.gz
- Vocoder hifigan-multi-vctk-small: https://huggingface.co/Phoonnx/hifigan-multi-vctk-small
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Glow-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3
- Proyecto Larynx (Rhasspy): https://github.com/rhasspy/larynx
