# Tree-AI-lab/kouman-tts-bau-multiloc

## Resumen

Kouman TTS Bau Multiloc es un modelo de sintesis de voz (text-to-speech) desarrollado por Tree-AI-lab, orientado especificamente al idioma baoule (codigo ISO `bci`), una lengua kwa hablada principalmente en Costa de Marfil. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors con la libreria transformers, lo que facilita su integracion en pipelines estandar de Hugging Face.

Tecnicamente se trata de una implementacion de la familia VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), la misma arquitectura que emplean los modelos MMS-TTS de Meta. Con 39.642.224 parametros (unos 39,6 millones), es un modelo compacto disenado para inferencia ligera, no para generacion de texto general. Su relevancia radica en cubrir una lengua de bajos recursos para la que practicamente no existen sistemas TTS publicos de calidad.

El modelo forma parte del ecosistema Kouman-IA y se ha entrenado con el dataset WaxalNLP de Google, una coleccion de corpus de voz para lenguas africanas. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El repositorio ocupa 57,3 GB, un tamano desproporcionado respecto a los parametros del modelo, lo que sugiere la presencia de multiples checkpoints, artefactos de entrenamiento o datos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS, variacional con aprendizaje adversarial) |
| Parametros totales | 39.642.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la entrada es texto fonetizado, no contexto de tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | baoule (`bci`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-to-speech |
| Dataset de entrenamiento | google/WaxalNLP |
| Tamano del repositorio | 57,3 GB |
| Acceso | restringido (gated) |
| Descargas | 459 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS, un sistema TTS end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial multi-periodo entrenado con perdidas GAN. Esta diseno permite generar waveforms directamente desde texto sin necesidad de un vocoder separado, a diferencia de los pipelines TTS clasicos de dos etapas (acustico + vocoder). La variante `mms-tts` en las etiquetas indica que la implementacion sigue el esquema de Meta AI para MMS-TTS, lo que implica compatibilidad con la clase `VitsModel` de transformers.

El entrenamiento se ha realizado sobre el dataset `google/WaxalNLP`, un corpus multilingue de voz para lenguas africanas de bajos recursos. No se dispone de informacion detallada sobre el numero de horas de audio utilizadas, la composicion exacta del split de entrenamiento ni si se aplicaron tecnicas de aumento de datos, normalizacion fonetica o ajuste fino adicional. Tampoco se documenta si hubo etapas de RLHF/DPO (no aplicables tipicamente a TTS) ni detalles sobre la tokenizacion de texto empleada para el baoule.

## Capacidades

- Sintesis de voz a partir de texto en baoule (`bci`), generando audio waveform directamente.
- Integracion nativa con la clase `VitsModel` y el pipeline `text-to-speech` de transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`), lo que permite despliegue gestionado.
- Salida de audio en formato estandar (waveform) consumible por librerias como torchaudio o soundfile.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo especializado exclusivamente en TTS.
- No dispone de modo thinking, vision ni audio de entrada; solo texto a audio.
- Capacidad multilingue limitada al baoule segun los metadatos del modelo.

## Casos de uso

- Accesibilidad para hablantes de baoule: lectura automatica de textos, noticias o documentos en la lengua local, permitiendo que personas con discapacidad visual o baja alfabetizacion accedan a contenido escrito.
- Locucion para medios locales: generacion de narraciones para radio comunitaria, podcasts o videos en baoule, donde la disponibilidad de voces profesionales es practicamente nula.
- Asistentes de voz en lengua local: integracion en aplicaciones de atencion ciudadana o servicios publicos en Costa de Marfil para responder en baoule mediante una capa ASR + LLM + TTS.
- Preservacion linguistica: produccion de material audio para ensenanza del baoule, diccionarios sonoros o archivos de patrimonio oral, aprovechando la licencia Apache 2.0 para uso educativo y cultural.
- Sistemas de anuncios y senaletica: generacion de mensajes hablados para transporte publico, aeropuertos o comercios en regiones baoulehablantes.
- Investigacion en TTS de bajos recursos: servir como baseline o punto de partida para fine-tuning con otros corpus o para comparar tecnicas de adaptacion en lenguas de bajos recursos, dado su tamano compacto y su licencia permisiva.
- Prototipado rapido en entornos de desarrollo: al integrarse en el pipeline `text-to-speech` de transformers y ser compatible con endpoints, permite desplegar demos funcionales en pocas lineas de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~39,6 M de parametros, los pesos en float32 ocupan aproximadamente 158 MB. En float16, unos 79 MB. La VRAM adicional necesaria para buffers de inferencia VITS es moderada, por lo que el modelo cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (`VitsModel` + pipeline `text-to-speech`), Hugging Face Inference Endpoints (tag `endpoints_compatible`), y servidores propios con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no son runtimes adecuados para VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de decenas a cientos de milisegundos por utterance en GPU, pero no se aportan mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Tree-AI-lab/kouman-tts-bau-multiloc | 39,6 M | no aplica (TTS) | baoule (`bci`) | Apache 2.0 | Gated |
| facebook/mms-tts (familia) | ~36 M por lengua | no aplica (TTS) | decenas de lenguas, incluida alguna africana | CC-BY-NC 4.0 | Abierto |
| Coqui TTS (modelos VITS) | variable (~20-80 M) | no aplica (TTS) | multilingue segun checkpoint | MPL 2.0 / variable | Abierto |

La comparacion directa con `facebook/mms-tts` es la mas relevante: comparten arquitectura VITS y un orden de magnitud de parametros similar. La diferencia clave es la cobertura idiomatica (kouman se centra en baoule, mms-tts cubre un conjunto mas amplio pero no necesariamente baoule con calidad) y la licencia (Apache 2.0 frente a CC-BY-NC 4.0, lo que permite uso comercial en kouman). Coqui TTS ofrece checkpoints VITS con licencias variables, pero no se documenta un modelo especifico para baoule en la informacion disponible.

## Limitaciones y advertencias

- Cobertura idiomatica muy restringida: solo baoule (`bci`). No es un modelo multilingue ni debe usarse con texto en otros idiomas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que anade friccion a la integracion automatica en CI/CD.
- Tamano del repositorio desproporcionado (57,3 GB) frente a los ~158 MB de pesos en float32: probablemente incluye checkpoints intermedios, optimizadores o datos; conviene inspeccionar el contenido antes de descargar todo el repo.
- No se documentan evaluaciones formales de calidad (MOS, WER, inteligibilidad) ni benchmarks, por lo que la calidad percibida no esta cuantificada publicamente.
- Riesgo de alucinacion acustica: como todo TTS, puede generar prosodia incorrecta, artefactos o pronunciaciones erroneas en palabras fuera del vocabulario de entrenamiento o en nombres propios.
- Sesgos potenciales derivados del corpus WaxalNLP: posible sobrerrepresentacion de determinados acentos, generos o registros segun la composicion del dataset original.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer terminos adicionales que deben revisarse antes de desplegar en produccion.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision: es exclusivamente un modelo TTS.
- La fecha de creacion del repositorio (2026-11-12) es posterior a la fecha actual de referencia, lo que sugiere que los metadatos pueden ser prospectivos o contener errores; conviene verificar en la pagina oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Tree-AI-lab/kouman-tts-bau-multiloc
- Dataset de entrenamiento: https://huggingface.co/datasets/google/WaxalNLP
- Documentacion de transformers sobre VITS: https://huggingface.co/docs/transformers/model_doc/vits
- Documentacion de transformers sobre pipelines TTS: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextToAudioPipeline
