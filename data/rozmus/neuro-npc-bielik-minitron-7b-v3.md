# rozmus/neuro-npc-bielik-minitron-7b-v3

## Resumen

neuro-npc-bielik-minitron-7b-v3 es un ajuste fino del modelo polaco Bielik-Minitron-7B-v3.0-Instruct desarrollado por el usuario rozmus, orientado especificamente a motores de juego de texto y a la interpretacion de personajes no jugadores (NPC). No es un modelo de proposito general: es el componente linguistico del juego Neuro Processor, donde un unico modelo cubre tres funciones: dar voz a personajes (comerciantes, mercenarios, companeros), actuar como master de juego describiendo rondas de combate y ejecutar pequenas tareas estructuradas en JSON (interpretar la intencion del jugador, extraer hechos de la conversacion, inventar objetos de comerciante).

La relevancia del modelo es fundamentalmente practica: es la variante pequena de un modelo hermano de 11B entrenado con exactamente la misma receta (SFT + DPO) y los mismos datos, y su proposito es reducir el coste de inferencia en produccion. Segun la model card, pasa de unos 8,4 GB de memoria de GPU a unos 5,7 GB y de 2,1 s a 1,4 s por intervencion, con una calidad que el propio autor califica de comparable pero no superior al modelo de 11B. Es, por tanto, una pieza de ingenieria de juego mas que un modelo de investigacion.

El modelo tiene 7.477.727.232 parametros, se distribuye en safetensors bf16 bajo licencia Apache 2.0, trabaja exclusivamente en polaco y usa plantilla ChatML. Su contexto operativo declarado en el juego es de 8192 tokens. El autor es explicito sobre las limitaciones: en las evaluaciones por pares ciegos el modelo de 11B se percibe ligeramente mejor, y la decision documentada del proyecto es mantener el 11B en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama; base Bielik-Minitron-7B-v3.0-Instruct) |
| Parametros totales | 7.477.727.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de juego declarada) |
| Tipos de cuantizacion | bf16 (repo principal); GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo alternativo |

## Arquitectura y entrenamiento

El modelo parte de speakleash/Bielik-Minitron-7B-v3.0-Instruct, un transformer decoder-only de la familia Llama con 7,48 mil millones de parametros. Sobre esa base se aplico la misma receta que en el modelo hermano de 11B: ajuste supervisado (SFT) seguido de optimizacion por preferencias directas (DPO), con QLoRA como tecnica de ajuste eficiente segun las etiquetas del repositorio. Los datos de entrenamiento son los mismos que los del neuro-npc-bielik-11b-v3, es decir, conversaciones y tareas especificas del juego Neuro Processor, no un corpus general.

La innovacion no esta en la arquitectura sino en el diseno del sistema: el modelo no decide resultados de juego (precios, impactos, quien sabe que), sino que verbaliza decisiones ya tomadas por el motor del juego o rellena esquemas JSON que el motor valida antes de mostrarlos al jugador. El prompt de sistema describe la personalidad y el conocimiento del personaje, y cada mensaje del jugador termina con un bloque [GRA] que contiene lo que el juego ha resuelto. Las respuestas de personaje comienzan con una etiqueta de estado de animo. Para las tareas de "mente" se usa un prompt de sistema con esquema JSON y se exige respetar el orden de claves. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de dialogo de personaje en polaco con etiqueta de estado de animo inicial y estilo breve (media de 105 caracteres por intervencion en las pruebas del autor).
- Funcion de master de juego: descripcion de cada ronda de combate siguiendo el protocolo del juego.
- Tareas estructuradas en JSON: interpretacion de la intencion del jugador (oferta, venta, persuasion), extraccion de hechos nuevos de la conversacion, generacion de objetos inventados por un comerciante y resumen de lo que un personaje ha dicho de si mismo.
- Conversacion multi-turno con contexto de 8192 tokens.
- No se documenta soporte de tool calling generico, razonamiento multi-paso libre, vision, audio ni modo de pensamiento explicito; las etiquetas think no aparecen en la model card.
- Capacidad multilingue limitada al polaco.

## Casos de uso

- Dialogo de NPC en juegos de texto o RPG: el modelo recibe la ficha del personaje y el resultado ya resuelto por el motor, y devuelve una intervencion corta con marca de estado de animo; encaja porque el juego valida cifras, nombres y citas antes de mostrar el texto.
- Comercio y negociacion dentro del juego: el motor fija el precio y el modelo lo verbaliza en el registro del personaje, evitando que el modelo invente cantidades.
- Narracion de combate: descripcion de cada ronda segun el protocolo del juego, adecuada porque la respuesta se limita a vestir con palabras un resultado ya calculado.
- Extraccion de informacion de conversaciones: conversion de lo dicho por el jugador en hechos estructurados en JSON para actualizar la memoria del mundo.
- Generacion de contenido diegetico: invencion de objetos de comerciante coherentes con el contexto, con salida en esquema JSON validable.
- Prototipado de agentes conversacionales en polaco con restricciones fuertes de formato, gracias a su tamano reducido y a la plantilla ChatML documentada.
- Despliegue en hardware modesto para demos o entornos de desarrollo: con cuantizacion Q4_K_M o Q5_K_M en formato GGUF puede ejecutarse en GPU de consumo, segun los ficheros publicados en el repo GGUF.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del juego, no benchmarks academicos estandar.

Test de conversaciones del juego (TEST29): 96 escenarios, 4 semillas, 2280 intervenciones, con intervalos de confianza del 95 % por bootstrap.

| Indicador | 11B (run23) | Este modelo | Diferencia (pp) [95 %] |
|---|---|---|---|
| Intervenciones con error, % | 2,1 | 2,2 | +0,18 [−0,64; +0,99] |
| Intervenciones con error grave, % | 1,1 | 1,0 | −0,13 [−0,72; +0,47] |
| Repeticiones, % | 0,7 | 0,9 | +0,26 [−0,18; +0,72] |
| Estilo, % | 0,3 | 0,4 | +0,09 [−0,22; +0,42] |
| Errores gramaticales segun Raroga, % | 0,1 | 0,4 | +0,22 [−0,09; +0,54] |
| Tareas de "mente": falsas alarmas, % (n = 164) | 7,3 | 5,5 | −1,83 [−6,25; +2,45] |
| Tareas de "mente": omisiones (n = 192) | 0 | 2 | no disponible |
| Longitud media de intervencion (caracteres) | 110 | 105 | no disponible |

Comparacion por pares ciega con dos jueces LLM (Claude y GPT): proporcion de victorias de este modelo 0,458 [95 %: 0,378; 0,539], con desacuerdo fuerte entre jueces en 39 de 120 pares (32,5 %). El autor lo califica de no concluyente.

PingPong-PL 1.5 (juez local Bielik-11B-v3.2 con informe Raroga, escala 1-5): la informacion proporcionada solo incluye la fila de la base Bielik-Minitron-7B-v3.0-Instruct con puntuacion 3 (truncada); no hay resultados completos de este modelo en esa prueba.

## Requisitos de hardware

- Memoria de GPU estimada: aproximadamente 5,7 GB en la configuracion usada por el autor, frente a 8,4 GB del modelo de 11B.
- Pesos completos en bf16: el repositorio ocupa 15,0 GB, por lo que la inferencia en bf16 requiere del orden de 16 GB de VRAM.
- Cuantizaciones GGUF disponibles (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF; Q4_K_M deberia permitir ejecucion en GPU de consumo con 8 GB o menos, aunque no se publican cifras exactas de VRAM por cuantizacion.
- GPUs recomendadas: no disponible de forma explicita; por tamano, una RTX 4090 o A100/H100 son holgadas en bf16, y las cuantizaciones GGUF estan pensadas para equipos de consumo.
- Opciones de despliegue: transformers (ejemplo oficial con AutoModelForCausalLM y dtype bfloat16), llama.cpp y Ollama mediante los GGUF, y text-generation-inference segun las etiquetas del repositorio.
- Latencia declarada por el autor: 1,4 s por intervencion frente a 2,1 s del modelo de 11B. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| neuro-npc-bielik-minitron-7b-v3 | 7,48 B | 8192 | Apache 2.0 | Este modelo; ajustado para NPC, mas rapido y ligero |
| neuro-npc-bielik-11b-v3 | no disponible | no disponible | no disponible | Modelo hermano del mismo autor y misma receta; percibido ligeramente mejor en juicios por pares, pero usa unos 8,4 GB de GPU y 2,1 s por intervencion |
| Bielik-Minitron-7B-v3.0-Instruct | 7,48 B | no disponible | no disponible | Base sin ajuste de juego; en PingPong-PL 1.5 obtiene 3 (puntuacion truncada en la informacion disponible) |

No se dispone de datos para comparar con otros modelos polacos de proposito general en esta ficha.

## Limitaciones y advertencias

- El propio autor indica que el modelo no es mejor que el de 11B: los indicadores automaticos son comparables y la evaluacion por pares sugiere que el 11B se percibe algo mejor; la decision del proyecto es mantener el 11B en produccion.
- La comparacion por pares tiene desacuerdo fuerte entre jueces (32,5 %) y carece de arbitraje, por lo que no debe tomarse como evidencia solida.
- Modelo especializado: fuera de prompts con la forma del juego rinde peor; no es adecuado como modelo generalista.
- Solo polaco; no hay soporte documentado de otros idiomas.
- Riesgo de alucinacion mitigado por el diseno del sistema (el motor valida cifras, nombres y citas), pero no eliminado: se observaron falsas alarmas del 5,5 % y 2 omisiones en las tareas de "mente".
- Errores gramaticales medidos con Raroga del 0,4 % frente al 0,1 % del 11B, sin significacion estadistica declarada.
- No se documentan sesgos especificos; al entrenarse sobre datos de juego, puede reproducir estereotipos de personajes del corpus original.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rozmus/neuro-npc-bielik-minitron-7b-v3
- Version GGUF: https://huggingface.co/rozmus/neuro-npc-bielik-minitron-7b-v3-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-Minitron-7B-v3.0-Instruct
- Modelo hermano de 11B: https://huggingface.co/rozmus/neuro-npc-bielik-11b-v3-GGUF
- Juego Neuro Processor (GitHub): https://github.com/sebastianrozmus/neuro-processor
