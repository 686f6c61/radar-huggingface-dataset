# Panga-Azazia/Wuro-Mali-Tanle-v0

## Resumen

Wuro-Mali-Tanle-v0 es un modelo de texto a voz (TTS) basado en un LLM, desarrollado por Panga-Azazia como un ajuste fino (finetune) del modelo RobotsMali/Wuro, que a su vez deriva de maya-research/maya1. Su objetivo es la sintesis de voz para lenguas de Mali y de Africa Occidental, un ambito con muy poca cobertura en los sistemas TTS comerciales. El modelo se publica bajo licencia Apache 2.0 y esta orientado a la generacion de audio hablado a partir de texto en idiomas como bambara (bm), bomu (bmq), bobo (bbo), mossi (mos), dogon (dts), kaocine (kao), fulfulde (ffm) y el ingles (en).

El modelo cuenta con aproximadamente 3.300 millones de parametros en formato safetensors (13,2 GB de repositorio) y se distribuye a traves de la libreria transformers, con compatibilidad con text-generation-inference y endpoints. La ficha oficial lo etiqueta como text-to-speech y llm-based-tts, lo que indica que la sintesis se aborda como una tarea de generacion de tokens de audio condicionada por texto, un enfoque que ha ganado traccion frente a los pipelines TTS clasicos.

Es relevante ahora porque cubre un hueco claro: la mayoria de los TTS open source se centran en ingles, chino o grandes lenguas europeas, y los idiomas malienses apenas tienen recursos. Wuro-Mali-Tanle-v0 ofrece una base ajustada especificamente para ese contexto, aunque su acceso esta restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM para TTS (basado en maya-research/maya1, finetune de RobotsMali/Wuro) |
| Parametros totales | 3.300.928.512 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bm (bambara), bmq (bomu), en (ingles), myk, bbo (bobo), mos (mossi), dts (dogon), kao (kaocine), ffm (fulfulde) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de TTS basado en LLM: en lugar de un pipeline acustico clasico (texto a fonemas, fonemas a mel-espectrograma y vocoder), se emplea un modelo de lenguaje que genera directamente representaciones de audio condicionadas por el texto de entrada. La base es maya-research/maya1, un modelo multimodal orientado a voz, sobre el que se ha realizado un finetune especifico (RobotsMali/Wuro) y posteriormente un ajuste adicional por parte de Panga-Azazia para el conjunto de lenguas malienses.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los tags del repositorio mencionan el uso de Unsloth para el entrenamiento, lo que sugiere un ajuste eficiente en memoria, y la presencia de text-generation-inference indica que el modelo puede servirse como un LLM estandar. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en lenguas malienses y en ingles.
- Generacion de audio hablado mediante el paradigma llm-based-tts, lo que permite integrarse en stacks de transformers.
- Soporte multilingue limitado a los idiomas listados: bambara, bomu, bobo, mossi, dogon, kaocine, fulfulde, myk e ingles.
- Compatibilidad con text-generation-inference y endpoints, lo que facilita el despliegue como servicio.
- Al estar basado en un LLM, potencialmente hereda capacidades de generacion de texto del modelo base, aunque no se documentan explicitamente.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio de entrada.

## Casos de uso

- Audiolibros y narracion en bambara: el modelo puede convertir texto escrito en bambara a voz, util para producir contenido educativo y literario para hablantes de esa lengua, donde hay escasez de voces sinteticas.
- Accesibilidad para personas con discapacidad visual en Mali: lectura en voz alta de documentos y noticias en lenguas locales, aprovechando el soporte de varios idiomas malienses en un unico modelo.
- Locucion automatica para radio comunitaria: generacion de boletines y avisos en mossi, dogon o fulfulde, reduciendo el coste de produccion de audio en emisoras locales.
- Asistentes de voz para servicios publicos: integracion en lineas de atencion o aplicaciones moviles que respondan en la lengua del usuario, con el ingles como idioma de respaldo.
- Doblaje y subtitulado accesible: conversion de guiones a voz en kaocine o bobo para contenido formativo, usando la salida del modelo como pista de audio base.
- Investigacion en TTS de bajos recursos: servir como punto de partida para experimentos de adaptacion a nuevas lenguas africanas, dado que es un finetune abierto sobre una base conocida.
- Prototipado de interfaces conversacionales multilingues: al ser compatible con text-generation-inference, puede desplegarse detras de una API y combinarse con un ASR para construir un pipeline de voz completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 6,6 GB solo para pesos, mas overhead de activaciones y cache, por lo que se recomiendan 12-16 GB como minimo.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para despliegues de produccion; RTX 3090/4080 para experimentacion.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16; con cuantizacion a 8 bits o 4 bits podria caber en 8 GB, aunque no se documentan formatos de cuantizacion oficiales.
- Opciones de despliegue: transformers, text-generation-inference (segun los tags), y potencialmente vLLM o llama.cpp si se generan pesos compatibles, aunque no esta confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wuro-Mali-Tanle-v0 | 3.300 M | no disponible | Lenguas malienses + en | Apache 2.0 | Gated en HF |
| RobotsMali/Wuro (base) | no disponible | no disponible | Lenguas malienses | no disponible | HF |
| maya-research/maya1 (base) | no disponible | no disponible | Multilingue | no disponible | HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso al modelo esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.
- La informacion sobre el dataset de entrenamiento, el numero de tokens y las tecnicas de alineacion es inexistente, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinacion en la generacion de audio: al ser un modelo generativo, puede producir pronunciaciones incorrectas o artefactos en palabras poco frecuentes.
- Cobertura limitada a los idiomas listados; no se garantiza un comportamiento correcto fuera de ellos.
- No se documentan pruebas de robustez ante texto con ruido, abreviaturas o code-switching entre lenguas.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base (maya1) y del finetune intermedio (Wuro) por si imponen restricciones adicionales.
- El numero de descargas (12) y la ausencia de likes sugieren poca validacion por parte de la comunidad; no hay evidencia de uso en produccion.
- No se dispone de informacion sobre latencia, throughput ni calidad perceptual (MOS) del audio generado.

## Enlaces

- Hugging Face: https://huggingface.co/Panga-Azazia/Wuro-Mali-Tanle-v0
- Modelo base intermedio: https://huggingface.co/RobotsMali/Wuro
- Modelo base original: https://huggingface.co/maya-research/maya1
