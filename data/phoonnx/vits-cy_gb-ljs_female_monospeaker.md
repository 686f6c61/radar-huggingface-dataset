# Phoonnx/vits-cy_gb-ljs_female_monospeaker

## Resumen

vits-cy_gb-ljs_female_monospeaker es un modelo de sintesis de voz (text-to-speech) de una sola hablante femenina para gales (cy-GB), empaquetado en formato ONNX por el proyecto Phoonnx a partir del modelo original de ylacombe (vits_ljs_welsh_female_monospeaker). Emplea la arquitectura VITS, un modelo generativo end-to-end que combina un encoder de texto, un predictor de duraciones y un decodificador basado en flujos normalizadores y un vocoder HiFi-GAN integrado, lo que permite generar audio de forma directa sin etapas separadas de alineamiento.

El modelo no trabaja sobre texto plano: espera fonemas en alfabeto IPA generados por espeak-ng (o su port espyak), y la libreria phoonnx se encarga de la normalizacion y conversion mediante scriptconv. Esta pensado para integrarse en asistentes de voz y sistemas OVOS, donde el plugin ovos-tts-plugin-phoonnx permite seleccionar la voz desde la configuracion.

Su relevancia actual radica en que ofrece una voz galesa ligera (repositorio de 0,1 GB), con licencia MIT y ejecutable en CPU mediante ONNX Runtime, lo que cubre un idioma con escasa representacion en TTS neuronal y facilita su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end, flujos normalizadores + vocoder HiFi-GAN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | gales (cy-GB) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Hablantes | una, femenina |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis neuronal end-to-end que integra en un unico modelo el encoder de texto, el predictor de duraciones (con alineamiento monotono), el decodificador generativo basado en flujos normalizadores y un vocoder HiFi-GAN. El resultado es audio crudo generado directamente a partir de la secuencia de fonemas, sin necesidad de un modelo acustico y un vocoder separados. La condicion de hablante unica hace que el modelo no requiera embeddings de hablante.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de pasos ni si se aplicaron tecnicas de RLHF o ajuste fino. El autor original es ylacombe y el modelo deriva de vits_ljs_welsh_female_monospeaker; la conversion a ONNX la realizo BricksDisplay (vits-eng-welsh-female/onnx) y Phoonnx lo empaqueta junto con su front-end de texto. La innovacion practica de este empaquetado es la integracion del fonemizador espeak-ng y la normalizacion de texto mediante scriptconv, que abstrae al usuario de la conversion de texto a fonemas.

## Capacidades

- Sintesis de voz a partir de texto en gales (cy-GB), con salida en WAV.
- Voz femenina de una sola hablante.
- Conversion de texto a fonemas IPA mediante espeak-ng (o espyak como alternativa).
- Normalizacion y conversion de texto a traves de scriptconv.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js, con demo en linea.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en gales: el modelo se integra en OVOS seleccionando la voz en mycroft.conf, de modo que el asistente responde en cy-GB con una voz femenina natural y ligera.
- Lectura de contenido en gales: conversion de articulos, noticias o documentacion a audio para accesibilidad o consumo en movilidad, aprovechando que el modelo corre en CPU y no exige infraestructura GPU.
- Interfaces de voz para aplicaciones web: mediante phoonnx.js y su demo, se puede sintetizar texto galés en el navegador, util para sitios bilingues o servicios publicos que requieran atencion en gales.
- Sistemas de informacion publica y transporte: anuncios pregrabados o dinamicos en gales para estaciones, aeropuertos o paneles, donde el bajo coste computacional permite desplegar en dispositivos empotrados.
- Prototipado de productos de voz para mercados minoritarios: al tener licencia MIT y pesos ONNX, equipos pequenos pueden validar experiencias de voz en gales sin depender de APIs comerciales.
- Investigacion en TTS de bajos recursos: sirve como linea base reproducible para comparar tecnicas de sintesis en lenguas celtas, con un pipeline documentado de fonemizacion y evaluacion.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de ejemplo en gales a partir de texto, integrable en aplicaciones de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU, el modelo cabe holgadamente en cualquier GPU con al menos 1 GB de memoria, dado el tamano de 0,1 GB del repositorio.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no aporta ventaja sustancial frente a CPU para este tamano.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en dispositivos empotrados con CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Hablantes | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-cy_gb-ljs_female_monospeaker (este) | VITS | cy-GB | 1 femenina | MIT | ONNX | Hugging Face (Phoonnx) |
| ylacombe/vits_ljs_welsh_female_monospeaker | VITS | cy-GB | 1 femenina | no disponible en la informacion | no disponible | Hugging Face (upstream) |
| BricksDisplay/vits-eng-welsh-female | VITS | ingles-gales | 1 femenina | no disponible en la informacion | ONNX | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks ni de otros modelos TTS en gales para una comparacion cuantitativa.

## Limitaciones y advertencias

- Solo soporta gales (cy-GB); el texto en otros idiomas producira pronunciaciones incorrectas.
- Requiere espeak-ng instalado; con espyak algunos fonemas difieren y ciertas palabras pueden pronunciarse mal.
- Al ser una voz de una sola hablante, no permite cambiar de voz ni de estilo sin reentrenar o sustituir el modelo.
- Riesgo de prosodia limitada y de errores en palabras fuera del dominio de entrenamiento o en neologismos.
- No se documentan sesgos especificos, pero al derivar de un corpus no descrito no puede evaluarse su representatividad.
- Licencia MIT: permite uso comercial, pero el autor remite a los terminos de la release upstream, que no se detallan en la informacion disponible.
- No apta para clonacion de voz ni para sintesis multihablante.
- El rendimiento en produccion depende del front-end de fonemizacion; cambios en espeak-ng pueden alterar la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-cy_gb-ljs_female_monospeaker
- Modelo upstream: https://huggingface.co/ylacombe/vits_ljs_welsh_female_monospeaker
- Conversion ONNX: https://huggingface.co/BricksDisplay/vits-eng-welsh-female/tree/main/onnx
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en linea: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
