# Phoonnx/glowtts-fa-custom

## Resumen

GlowTTS-fa-custom es un modelo de sintesis de voz (text-to-speech) en persa (farsi) basado en la arquitectura Glow-TTS desarrollada originalmente por Coqui. El modelo ha sido empaquetado en formato ONNX por Phoonnx para su uso con la libreria de inferencia `phoonnx`, lo que facilita su despliegue en entornos Python y en el asistente de voz OVOS. Se trata de un modelo acustico que convierte fonemas IPA (generados mediante espeak-ng) en formas de onda de audio.

El modelo procede del catalogo oficial de Coqui TTS (version 0.10.1) y conserva la licencia CC-BY-4.0 declarada por el autor original. Su relevancia actual radica en que cubre un idioma con escasa representacion en el ecosistema TTS open source (persa) y ofrece una via de despliegue ligera mediante ONNX, con un repositorio de apenas 0,1 GB.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni los datos de entrenamiento en la model card proporcionada, por lo que varios campos tecnicos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glow-TTS (flow-based, no autorregresiva) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | Persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fomemas espeak-ng en alfabeto IPA |
| Libreria de inferencia | phoonnx |
| Tamano del repositorio | 0,1 GB |
| Descargas | 90 |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

Glow-TTS es un modelo generativo basado en normalizing flows que mapea fonemas a representaciones mel-espectrales de forma no autorregresiva, apoyandose en un alineador monotono (MAS, Monotonic Alignment Search) para aprender la correspondencia entre texto y audio sin necesidad de alineamientos externos. Esta arquitectura permite sintesis paralela, lo que se traduce en latencias bajas en comparacion con modelos autorregresivos como Tacotron 2.

El modelo concreto es la variante `tts_models--fa--custom--glow-tts` publicada por Coqui en la release v0.10.1 de su repositorio TTS. No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning posterior. El front-end de texto utiliza el fonemizador `EspeakPhonemizer` de la libreria `scriptconv` (extra `scriptconv[espeak]`), que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis. El autor advierte que el uso del port espyak de espeak-ng puede producir diferencias foneticas y errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz en persa (farsi) a partir de texto escrito.
- Conversion texto a fonemas IPA mediante espeak-ng y normalizacion con scriptconv.
- Generacion de audio en formato WAV a traves de la API `synthesize_wav` de phoonnx.
- Integracion con el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en CPU o GPU a traves del runtime ONNX (no se especifica en la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo puramente acustico).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada exclusivamente al persa.

## Casos de uso

- **Asistentes de voz en persa**: integracion en OVOS o en cualquier sistema basado en Mycroft para dotar de voz a un asistente domestico en farsi, seleccionando la voz `coqui-fa-custom-glow-tts` en la configuracion `mycroft.conf`.
- **Lectura de articulos y documentos**: conversion de texto a audio para aplicaciones de accesibilidad o de consumo de contenido en persa, con sintesis por frase y baja latencia gracias a la naturaleza no autorregresiva de Glow-TTS.
- **Avisos y notificaciones automatizadas**: generacion de mensajes de voz dinamicos en sistemas de telefonia, IoT o domotica para usuarios persohablantes.
- **Prototipado de interfaces conversacionales**: uso como componente TTS en pipelines de investigacion sobre dialogos en persa, aprovechando el formato ONNX para desplegar en entornos sin GPU dedicada.
- **Audiolibros y contenido educativo**: sintesis de material didactico o narrativo en farsi, con la salvedad de que la calidad depende de la fonemizacion correcta mediante espeak-ng.
- **Sistemas embebidos y edge computing**: el reducido tamano del repositorio (0,1 GB) y el formato ONNX permiten desplegar el modelo en dispositivos con recursos limitados.
- **Pruebas de regresion en pipelines TTS**: uso como referencia para comparar la calidad de otros modelos TTS en persa dentro de un mismo framework de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en cualquier GPU consumer.
- GPU recomendadas: no disponible; al ser un modelo ONNX de pequeno tamano, es probable que funcione correctamente en CPU y en GPUs de gama baja, aunque no se confirma en la model card.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de memoria, aunque el dato no esta confirmado.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlowTTS-fa-custom (este modelo) | Glow-TTS | Persa | ONNX | CC-BY-4.0 | Hugging Face (Phoonnx) |
| Coqui TTS `tts_models--fa--custom--glow-tts` | Glow-TTS | Persa | PyTorch (.pth) | CC-BY-4.0 | GitHub Coqui TTS v0.10.1 |
| Otros modelos Glow-TTS de la coleccion Phoonnx | Glow-TTS | Multiples | ONNX | Segun modelo | Hugging Face (coleccion Phoonnx) |

No se dispone de informacion sobre modelos alternativos especificos para TTS en persa (como VITS o FastSpeech2 entrenados en farsi) en la documentacion proporcionada, por lo que la comparativa se limita al modelo upstream y a la coleccion de modelos empaquetados por Phoonnx.

## Limitaciones y advertencias

- **Idioma unico**: el modelo solo sintetiza persa; no admite otros idiomas ni cambio de voz.
- **Dependencia de espeak-ng**: la calidad de la sintesis depende de la fonemizacion correcta; el uso del port espyak puede provocar errores de pronunciacion en algunas palabras.
- **Sesgos**: no se documentan sesgos conocidos, pero al ser un modelo entrenado con un dataset no especificado, puede heredar sesgos de pronunciacion o prosodia del corpus original.
- **Alucinacion acustica**: como todo modelo TTS, puede generar artefactos o prosodia incorrecta en textos fuera de dominio, aunque no se trata de alucinacion semantica.
- **Restricciones de licencia**: la licencia CC-BY-4.0 permite uso comercial siempre que se atribuya la autoria; es necesario conservar la atribucion a Coqui y a Phoonnx.
- **Falta de datos tecnicos**: no se publican parametros, contexto ni detalles de entrenamiento, lo que dificulta la evaluacion rigurosa del modelo.
- **Ecosistema limitado**: la libreria phoonnx esta en fase pre-release (`pip install --pre phoonnx`), lo que implica posible inestabilidad en produccion.
- **Sin soporte de agentes ni tool calling**: no es un modelo de lenguaje, por lo que no puede utilizarse para tareas de razonamiento o generacion de texto.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/glowtts-fa-custom)
- [Repositorio upstream de Coqui TTS (v0.10.1)](https://github.com/coqui-ai/TTS/releases/download/v0.10.1_models/tts_models--fa--custom--glow-tts.zip)
- [Libreria phoonnx](https://github.com/TigreGotico/phoonnx)
- [Libreria scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion Glow-TTS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/glow-tts-6af8ea830386ac5f126ba7e3)
