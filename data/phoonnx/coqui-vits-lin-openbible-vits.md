# Phoonnx/coqui-vits-lin-openbible-vits

## Resumen

Phoonnx/coqui-vits-lin-openbible-vits es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, originalmente entrenado por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo esta especializado en el idioma lingala (codigo ISO `ln`), una lengua bantu hablada principalmente en la Republica Democratica del Congo y la Republica del Congo, y fue entrenado a partir del corpus OpenBible.

El modelo no es una novedad arquitectonica: se trata de un VITS clasico de Coqui (version 0.6.2 de su catalogo de modelos), reempaquetado para inferencia ONNX. Su relevancia actual es practica: permite sintetizar voz en lingala dentro de ecosistemas Python y OVOS sin depender del framework original de Coqui, que ceso su actividad comercial. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto y ligero, adecuado para despliegues en dispositivos con recursos limitados.

La ficha se basa exclusivamente en la informacion disponible en la model card y en los metadatos de Hugging Face; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el tamano del repo, 0,1 GB, sugiere cuantizacion o modelo compacto) |
| Idiomas soportados | lingala (`ln`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |
| Entrada de texto | caracteres (graphemes) |
| Autor original | Coqui |
| Empaquetado por | Phoonnx |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruction y adversariales. El modelo original fue entrenado por Coqui sobre el corpus OpenBible en lingala, y su front-end de texto utiliza graphemes directamente (el `GraphemePhonemizer` de la libreria scriptconv), sin conversion fonetica intermedia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino adicional. El empaquetado por parte de Phoonnx consiste en la conversion a ONNX y la integracion en su pipeline de inferencia, no en un reentrenamiento. No se documentan innovaciones tecnicas adicionales mas alla de las propias de VITS.

## Capacidades

- Sintesis de voz a partir de texto en lingala (`ln`).
- Generacion de audio en formato WAV mediante la API de phoonnx (`voice.synthesize_wav`).
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto de entrada mediante scriptconv (graphemes).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue limitada al lingala segun la model card.

## Casos de uso

- **Lectura de textos religiosos en lingala**: el modelo fue entrenado sobre OpenBible, por lo que es adecuado para narrar pasajes biblicos y material devocional en lingala con una prosodia coherente con el dominio de entrenamiento.
- **Accesibilidad para hablantes de lingala**: conversion de texto escrito a voz para personas con discapacidad visual o dificultades de lectura, desplegable en local gracias al reducido tamano del modelo (0,1 GB).
- **Asistentes de voz en OVOS**: integracion directa como plugin TTS en `mycroft.conf`, permitiendo respuestas habladas en lingala en asistentes domesticos autoalojados.
- **Contenido educativo y divulgativo**: generacion de narraciones en lingala para materiales de aprendizaje de la lengua o para alfabetizacion.
- **Sistemas de anuncios y avisos automatizados**: sintesis de mensajes cortos en lingala para aplicaciones de comunicacion comunitaria o servicios publicos en regiones donde se habla la lengua.
- **Investigacion en TTS de bajos recursos**: punto de partida y referencia para experimentos de sintesis en lenguas africanas con pocos datos, al ser un modelo abierto y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un repositorio de 0,1 GB, el modelo cabe holgadamente en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050 o superior, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y runtime ONNX estandar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/coqui-vits-lin-openbible-vits | VITS (ONNX) | lingala | no aplica | CC-BY-SA-4.0 | Hugging Face (phoonnx) |
| Coqui TTS `tts_models--lin--openbible--vits` | VITS | lingala | no aplica | CC-BY-SA-4.0 | GitHub Coqui (upstream) |
| Otros modelos VITS empaquetados por Phoonnx | VITS (ONNX) | varios | no aplica | variable | Coleccion VITS en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre OpenBible en lingala: el dominio y el estilo pueden estar sesgados hacia registro religioso y prosodia de lectura biblica.
- Riesgo de pronunciacion incorrecta o artefactos en palabras fuera del vocabulario o en textos con prestamos de otros idiomas.
- Cobertura limitada a un unico idioma (`ln`); no es multilingue.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; revisar implicaciones para uso comercial.
- No hay informacion publicada sobre sesgos de voz (genero, edad, acento) ni sobre la calidad subjetiva (MOS).
- El modelo depende de la libreria phoonnx y de scriptconv; la compatibilidad futura no esta garantizada.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento ni tareas de NLP.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Phoonnx/coqui-vits-lin-openbible-vits)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Modelo original Coqui TTS (v0.6.2)](https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--lin--openbible--vits.zip)
- [Repositorio Coqui TTS](https://github.com/coqui-ai/TTS)
