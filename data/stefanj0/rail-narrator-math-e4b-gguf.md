# stefanj0/rail-narrator-math-e4b-GGUF

## Resumen

rail-narrator-math-e4b es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-E4B-it, desarrollado por el usuario stefanj0, especializado en la narración oral de matematicas para el proyecto de codigo abierto rail-narrator, un lector de documentos que lee en voz alta PDFs academicos, incluyendo las formulas. El modelo resuelve un problema muy concreto: convertir notacion matematica compleja en texto hablado natural y comprensible, evitando la lectura simbolo a simbolo que resulta ininteligible para quien escucha.

El modelo se distribuye en formato GGUF para su uso con llama.cpp, con cuantizaciones Q4_K_M (con importance matrix derivada de las conversaciones de entrenamiento) y Q8_0, ademas del proyector multimodal BF16 original para procesar los recortes de pagina. Parte de una base de 7.463.013.674 parametros y esta entrenado para responder al prompt `math-interpret/8` de la aplicacion rail-narrator v0.1.18.

Es relevante porque demuestra un caso de uso de accesibilidad muy especifico y medido: reduce las lecturas erroneas del 19% al 9% en pasajes retenidos y hace que el validador de la aplicacion acepte la primera respuesta en el 97,2% de los casos, frente al 82,3% del modelo sin ajustar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma-4-E4B-it, con proyector multimodal) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion de servicio con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (con importance matrix), Q8_0; proyector multimodal en BF16 |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador original esta en el repo `stefanj0/rail-narrator-math-e4b` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Gemma-4-E4B-it de Google, un transformer multimodal que combina un modelo de lenguaje con un proyector multimodal capaz de procesar imagenes (en este caso, recortes de pagina de PDFs). El ajuste se realiza mediante un adaptador LoRA (repo `stefanj0/rail-narrator-math-e4b`) entrenado con conversaciones generadas por un modelo profesor (DeepSeek), que actua como referencia de calidad en la narracion matematica.

El entrenamiento esta orientado a la tarea `math-interpret/8`: el modelo recibe un turno de usuario con los recortes de pagina como imagenes base64 seguidas del texto de la capa de texto (habitualmente corrupta en las formulas) y un mensaje de sistema que define las reglas de narracion. La innovacion principal es la destilacion de un comportamiento muy especifico: nombrar cantidades por su nombre en el documento, omitir subindices que solo cuentan, describir la forma de una expresion cuando no se esta seguro de su significado y no escribir nunca simbolos, letras griegas ni LaTeX. La cuantizacion Q4_K_M se genera con una importance matrix derivada de las conversaciones de entrenamiento, y segun el autor no se pierde calidad medible respecto a Q8_0. El modelo incluye un MTP drafter que eleva el rendimiento en CPU de 18,5 a 23,3 tokens/s.

## Capacidades

- Narracion oral de matematicas: convierte ecuaciones, formulas y expresiones matematicas en texto hablado natural y comprensible.
- Comprension multimodal: procesa recortes de pagina como imagenes junto con la capa de texto del PDF.
- Descripcion semantica de expresiones: explica que significa una formula (que cantidad define, de que depende, que condicion impone) en lugar de leerla simbolo a simbolo.
- Gestion de indices y subindices: distingue subindices que forman parte del nombre de una cantidad de los que solo cuentan, y los trata segun las reglas del prompt.
- Salida limpia para sintesis de voz: genera palabras llanas sin markdown, simbolos, letras griegas ni LaTeX.
- Modo conversacional: responde a un unico turno de usuario con mensaje de sistema, tal como lo envia la aplicacion rail-narrator.
- Soporte de etiquetas think: la model card indica que el razonamiento debe desactivarse ("Thinking off") en el servicio.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` en Hugging Face.

## Casos de uso

- Lectura accesible de articulos academicos: integrado en rail-narrator, permite a personas con discapacidad visual o dificultades de lectura escuchar la argumentacion matematica de un paper mientras siguen el texto resaltado en pantalla.
- Estudio en movilidad: un investigador que repasa un paper mientras camina o trabaja puede escuchar la narracion de las ecuaciones con la pagina a mano para consultar la notacion exacta.
- Generacion de audiolibros tecnicos: conversion de libros de matematicas, estadistica o economia en audio comprensible, sustituyendo la lectura literal de formulas por descripciones semanticas.
- Asistentes de lectura para estudiantes: apoyo a alumnos que encuentran barreras en la notacion matematica, con explicaciones habladas de cada expresion.
- Preprocesado de documentos cientificos: uso del modelo para generar descripciones en lenguaje natural de formulas que alimenten otros sistemas de recuperacion o resumen.
- Evaluacion de calidad de narracion: el propio autor lo emplea como referencia para medir la tasa de lecturas erroneas y la aceptacion del validador de la aplicacion en pasajes retenidos.
- Despliegue local en CPU: con Q4_K_M y llama.cpp, permite servir la narracion en equipos sin GPU a unos 18,5 tokens/s, adecuado para uso personal o integracion en escritorio.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del autor sobre pasajes retenidos, no de benchmarks estandar:

| Metrica | Sin ajustar | Este ajuste (Q4_K_M) |
|---|---|---|
| Lectura erronea (jueces ciegos, pasajes retenidos) | 19% | 9% |
| El validador de la app acepta la primera respuesta | 82,3% | 97,2% |
| Perdida en pasajes retenidos | no disponible | 0,396 |

Comparativa con la ronda 5 y el modelo profesor en 298 pasajes retenidos:

| Modelo | Erroneas | Omisiones | Naturalidad (1-3) | Demasiado largo |
|---|---|---|---|---|
| Gemma-4-E4B-it sin ajustar | 19% | 30% | 2,30 | 6% |
| Ronda 5 (`/7`) | 6% | 4% | 2,22 | 12% |
| Ronda 6 (esta version) | 9% | 16% | 2,58 | 4% |
| DeepSeek (profesor) | 4% | 18% | 2,77 | 3% |

Segun el autor, la diferencia entre el 9% de esta version y el 6% de la ronda 5 no es significativa a este tamano (p = 0,07), mientras que frente al 4% del profesor si lo es (p = 0,011). El validador de la aplicacion acepta la primera respuesta en el 97,2% de 3.304 pasajes retenidos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5,30 GB en disco y Q8_0 7,97 GB; a ello se suma el proyector multimodal BF16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M con offload completo (`-ngl 99`); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas (por ejemplo RTX 3060, 4060, 4070 o superiores) para Q4_K_M.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja --flash-attn on -c 32768 --parallel 4`; el autor recomienda servir un modelo por GPU y cuatro peticiones en paralelo para maximizar el rendimiento.
- Latencia y throughput: en CPU sola con Q4_K_M y una peticion, unos 18,5 tokens/s; con el MTP drafter, 23,3 tokens/s. No se han publicado datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-e4b (este) | 7,46 mil millones | 32.768 | Narracion oral de matematicas | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E4B-it (base) | 7,46 mil millones | no disponible | Multimodal general | Gemma (terminos propios) | Hugging Face |
| Ronda 5 (`v7-round5`, mismo autor) | 7,46 mil millones | 32.768 | Narracion oral de matematicas (prompt `/7`) | Apache 2.0 | GGUF en Hugging Face |
| DeepSeek (profesor, modelo de referencia) | no disponible | no disponible | Generacion de narraciones de referencia | no disponible | no disponible |

No se dispone de comparativas con otros modelos especializados en narracion matematica en la informacion proporcionada.

## Limitaciones y advertencias

- Tasa de error del 9% en lecturas erroneas: los errores restantes son principalmente indices tratados como parte del nombre, matrices descritas por su forma con perdida de entradas y parafrasis con significado inventado.
- Omisiones del 16%: el modelo omite mas elementos que la ronda 5 (4%) y que el profesor (18%), aunque el autor lo atribuye a las reglas del nuevo prompt.
- Dependencia del prompt `math-interpret/8`: el modelo esta entrenado para ese prompt concreto de rail-narrator v0.1.18; usarlo con otras instrucciones puede degradar la calidad.
- Requiere el proyector multimodal: sin `mmproj-gemma-4-E4B-it-BF16.gguf` no puede procesar los recortes de pagina.
- Salida restringida: no genera simbolos, LaTeX ni markdown por diseno; no es adecuado para tareas que requieran notacion exacta.
- Idiomas: la model card no especifica los idiomas soportados; el prompt y la evaluacion estan en ingles.
- Riesgo de alucinacion: el propio autor senala parafrasis con significado inventado entre los errores tipicos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el modelo base Gemma-4-E4B-it tiene sus propios terminos de uso que deben respetarse.
- Ronda 5 como alternativa: el autor recomienda la ronda 5 cuando la precision importa mas que una narracion agradable de escuchar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-e4b-GGUF
- Adaptador LoRA: https://huggingface.co/stefanj0/rail-narrator-math-e4b
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Tag de la ronda 5 (`v7-round5`): disponible en ambos repositorios del autor
