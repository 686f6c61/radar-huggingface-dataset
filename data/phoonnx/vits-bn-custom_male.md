# Phoonnx/vits-bn-custom_male

## Resumen

vits-bn-custom_male es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo genera voz masculina en bengali (codigo de idioma `bn`) a partir de texto en caracteres, sin necesidad de un fonemizador complejo: utiliza un `GraphemePhonemizer` que convierte directamente los grafemas del texto en la entrada del modelo.

El modelo resuelve la necesidad de sintesis de voz en bengali dentro del ecosistema OVOS (Open Voice OS), un asistente de voz open source. Al estar empaquetado en ONNX y disponible a traves de phoonnx, se puede integrar tanto en aplicaciones Python como en el plugin `ovos-tts-plugin-phoonnx` para asistentes de voz. Su licencia Apache 2.0 y su reducido tamano de repositorio (0,1 GB) lo hacen adecuado para despliegues ligeros.

La relevancia actual del modelo radica en su caracter practico: no es un modelo de proposito general, sino una pieza concreta dentro de un pipeline de TTS para bengali, con una unica voz masculina y una interfaz de uso bien definida. No se dispone de informacion sobre el numero de parametros ni sobre el proceso de entrenamiento en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | bengali (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para phoonnx) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS genera forma de onda directamente desde la representacion latente, sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia.

El modelo original fue publicado por Coqui dentro de su release v0.13.3 de TTS, bajo el identificador `tts_models--bn--custom--vits_male`. Phoonnx lo ha convertido a ONNX y lo ha empaquetado para su libreria. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El front-end de texto utiliza un `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en la secuencia de entrada del modelo sin pasar por un diccionario fonetico.

## Capacidades

- Sintesis de voz (text-to-speech) en bengali a partir de texto en caracteres.
- Generacion de voz masculina unica (no hay seleccion de multiples hablantes).
- Normalizacion de texto de entrada mediante scriptconv antes de la sintesis.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Salida en formato WAV mediante la API `synthesize_wav`.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada.
- No dispone de modo thinking ni capacidades de agente.

## Casos de uso

- Asistente de voz en bengali con OVOS: el modelo se integra como plugin TTS en `mycroft.conf` para que el asistente responda oralmente en bengali, aprovechando la infraestructura existente de OVOS.
- Lectura de noticias o articulos en bengali: se puede usar para convertir texto de paginas web o documentos en audio, dado que acepta texto en caracteres y no requiere fonemizacion manual.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido escrito en bengali para su escucha en aplicaciones de lectura de pantalla.
- Generacion de avisos automatizados: emision de mensajes de voz pregrabados dinamicamente en bengali para sistemas de megafonia o telefonia.
- Prototipado de interfaces de voz: al ser un modelo ligero (0,1 GB) y con licencia Apache 2.0, es adecuado para experimentar con TTS en bengali sin coste de licencia.
- Educacion y aprendizaje de idiomas: generacion de pronunciacion de texto bengali para materiales didacticos, aunque limitado a una unica voz masculina.
- Integracion en pipelines de Python: la API de phoonnx permite llamar al modelo desde scripts para generar lotes de audio a partir de ficheros de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo pequeno que probablemente cabe en CPU y en GPUs de gama baja.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que funcione en cualquier GPU consumer, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente si, dado el tamano del repositorio, aunque no se dispone de confirmacion oficial.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede mencionar que existen otros modelos VITS empaquetados en la coleccion de Phoonnx, pero no se aportan datos de rendimiento ni especificaciones que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vits-bn-custom_male | no disponible | no aplica | Apache 2.0 | Hugging Face (Phoonnx) |
| Otros VITS de la coleccion Phoonnx | no disponible | no aplica | no disponible | Hugging Face (Phoonnx) |

## Limitaciones y advertencias

- Una sola voz masculina: no permite seleccionar hablante ni genero, lo que limita su uso en aplicaciones que requieran diversidad de voces.
- Idioma unico: solo soporta bengali (`bn`); no se ha documentado soporte para otros idiomas.
- Front-end basado en grafemas: al usar `GraphemePhonemizer`, la calidad de pronunciacion puede ser inferior a la de modelos con fonemizacion completa, especialmente en palabras ambiguas o prestamos linguisticos.
- Sin datos de entrenamiento: se desconoce el dataset, el numero de horas de audio y las condiciones de grabacion, lo que impide evaluar sesgos acusticos o de dominio.
- Riesgo de alucinacion acustica: como todo modelo TTS, puede generar artefactos o pronunciaciones incorrectas en texto fuera de dominio.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de Coqui, no documentada en la model card.
- Fecha de creacion futura: la model card indica una fecha de creacion de 2026-11-14, lo que puede indicar un error de metadatos o una publicacion programada; conviene verificar la vigencia del repositorio.
- Sin benchmarks: no hay metricas objetivas (MOS, WER) que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-bn-custom_male
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Modelo original de Coqui (release v0.13.3): https://github.com/coqui-ai/TTS/releases/download/v0.13.3_models/tts_models--bn--custom--vits_male.zip
