# VannethYann/VoxPocket-TTS-Khmer-onnx

## Resumen

VoxPocket-TTS-Khmer-onnx es la conversion a formato ONNX de VoxPocket-TTS-Khmer, un modelo de sintesis de voz (text-to-speech) para jemer (khmer) desarrollado por muyleanging y afinado a partir de VoxCPM 1.5 de OpenBMB. Este repositorio, publicado por VannethYann, no introduce pesos nuevos: contiene los mismos pesos del modelo original exportados de PyTorch a ONNX en precision float32, con un peso aproximado de 3,4 GB. Su proposito es permitir la inferencia del modelo fuera del ecosistema PyTorch, en entornos que consumen grafos ONNX.

El modelo resuelve la generacion de audio de voz en jemer a partir de texto, con soporte adicional de ingles segun las etiquetas del repositorio. La arquitectura subyacente combina un modelo de lenguaje de 24 capas derivado de MiniCPM-4 que procesa texto y audio, un modelo de lenguaje residual de 8 capas, un transformer de difusion (LocDiT) que opera con un paso de Euler, un encoder local y un AudioVAE que convierte entre audio a 44,1 kHz y representaciones latentes.

La relevancia de esta publicacion es practica: al fragmentar la red en ficheros ONNX independientes (base_lm en tres bloques de 8 capas, residual_lm, dit, encoder, embed, heads y el par vae_encoder/vae_decoder), facilita el despliegue en aplicaciones de escritorio que generan voces en jemer de forma local, como la aplicacion Khmer Dubber que lo utiliza. El bucle de generacion (tokenizador, caches KV, decision de parada y solver de Euler con classifier-free guidance) no forma parte de los ficheros exportados y debe implementarlo el consumidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en modelo de lenguaje (MiniCPM-4, 24 capas) + modelo de lenguaje residual (8 capas) + transformer de difusion LocDiT + AudioVAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 (exportacion ONNX); no se documentan otras precisiones |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (multiples ficheros), tokenizer.json, voxpocket.json |

## Arquitectura y entrenamiento

La arquitectura procede de VoxCPM 1.5 y se organiza en varios componentes exportados por separado a ONNX. El nucleo es un modelo de lenguaje de 24 capas basado en MiniCPM-4 que procesa conjuntamente texto y audio, dividido en tres bloques de 8 capas (base_lm_0, base_lm_1, base_lm_2). A este se suma un modelo de lenguaje residual de 8 capas (residual_lm) y un transformer de difusion denominado LocDiT (dit.onnx), que ejecuta un unico paso de Euler. El encoder local (encoder.onnx) y su proyeccion hacia el modelo de lenguaje, junto con las embeddings de texto (embed.onnx) y las cabezas que transforman los estados del modelo en la condicion de difusion y los logits de parada (heads.onnx), completan el pipeline. El AudioVAE se divide en vae_encoder.onnx y vae_decoder.onnx y opera con audio a 44,1 kHz.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; esos detalles corresponden a la model card del modelo original. La exportacion se verifico contra los modulos propios de VoxCPM 1.5.0. Una innovacion relevante de este repositorio es la fragmentacion del grafo en ficheros independientes, que permite cargar y ejecutar cada red por separado en un runtime ONNX, aunque obliga al consumidor a implementar el bucle de generacion completo: tokenizacion, gestion de caches KV, criterio de parada y solver de Euler con classifier-free guidance.

## Capacidades

- Sintesis de voz a partir de texto en jemer, con soporte declarado de ingles.
- Generacion de audio a 44,1 kHz mediante el decodificador del AudioVAE.
- Inferencia portable a traves de runtime ONNX, sin dependencia de PyTorch en tiempo de ejecucion.
- Ejecucion local en el equipo del usuario, orientada a privacidad y a funcionamiento sin conexion.
- Integracion en aplicaciones de escritorio, como la app Khmer Dubber.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada en la informacion disponible.

## Casos de uso

- Doblaje de video al jemer: la aplicacion Khmer Dubber emplea estos ficheros para generar voces en jemer localmente; el modelo es adecuado porque produce audio directamente desde texto sin depender de servicios en la nube.
- Lectura de contenido en voz alta: integracion en lectores de articulos o documentos para sintetizar texto jemer en audio a 44,1 kHz, apropiado por la calidad de muestreo del AudioVAE.
- Accesibilidad para personas con discapacidad visual: conversion de texto en pantalla a voz en jemer dentro de aplicaciones de escritorio, gracias a la inferencia local y sin latencia de red.
- Asistentes de voz sin conexion: el pipeline ONNX permite desplegar la sintesis en entornos sin acceso a internet, util en dispositivos o redes restringidas.
- Prototipado de interfaces de voz: desarrolladores que necesitan un motor TTS jemer para pruebas de UX pueden cargar los grafos ONNX en su runtime preferido y controlar el bucle de generacion.
- Localizacion de contenidos educativos: generacion de narraciones en jemer para cursos o materiales formativos, con la posibilidad de procesar lotes de texto de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,6 GB y los pesos se exportan en float32 (unos 3,4 GB), por lo que se necesita espacio de memoria suficiente para cargar los grafos y mantener las caches KV; no se especifica una cifra exacta de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano de los pesos en float32 sugiere que puede requerir tarjetas con varios GB de memoria, pero no hay datos oficiales.
- Opciones de despliegue: cualquier runtime compatible con ONNX (ONNX Runtime, entre otros); el bucle de generacion debe implementarse en el cliente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| VoxPocket-TTS-Khmer-onnx (este) | no disponible | no disponible | km, en | Apache-2.0 | ONNX |
| VoxPocket-TTS-Khmer (original) | no disponible | no disponible | km, en | Apache-2.0 | PyTorch |
| VoxCPM 1.5 (base) | no disponible | no disponible | no disponible | no disponible | PyTorch |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye el bucle de generacion: tokenizador, caches KV, decision de parada y solver de Euler con classifier-free guidance deben implementarse en el consumidor, lo que incrementa la complejidad de integracion.
- Los pesos son una conversion de formato sin cambios; cualquier limitacion del modelo original (sesgos, calidad de sintesis, cobertura linguistica) se hereda intacta.
- El soporte de ingles figura en las etiquetas, pero la informacion disponible no detalla su calidad ni su alcance real.
- Riesgo de alucinacion o artefactos en la sintesis no documentado; no hay evaluaciones publicadas en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE y las condiciones del modelo original y de VoxCPM 1.5.
- El modelo esta pensado para generacion de voz; no debe emplearse para suplantacion de identidad sin consentimiento.
- No se documentan requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VannethYann/VoxPocket-TTS-Khmer-onnx
- Modelo original: https://huggingface.co/muyleanging/VoxPocket-TTS-Khmer
- Modelo base VoxCPM 1.5: https://huggingface.co/openbmb/VoxCPM1.5
- Licencia: https://huggingface.co/VannethYann/VoxPocket-TTS-Khmer-onnx/blob/main/LICENSE
