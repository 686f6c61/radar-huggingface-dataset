# ngounou-tp/nema-agro-lora

## Resumen

NEMA-Agro LoRA es un adaptador LoRA (PEFT) sobre el modelo base `meta-llama/Llama-4-Scout-17B-16E-Instruct`, desarrollado por el usuario ngounou-tp para tareas agricolas en Camerun y Africa Central y Occidental. El modelo procesa mensajes de agricultores y comerciantes en frances, ingles y pidgin camerunes y devuelve respuestas estructuradas, seguras y ancladas en un contexto proporcionado explicitamente. Fue construido para el Adaptive Intelligence Challenge de Adaption (HackCulture, noviembre-diciembre de 2026) usando las herramientas Adaptive Data y AutoScientist.

El adaptador cubre seis tareas concretas: extraccion de anuncios de mercado a JSON, calculo de precios por unidad con conversiones locales, contabilidad de cooperativas a partir de notas de entrega, triaje de sintomas de cultivos, registro de trazabilidad con verificacion de intervalo pre-cosecha y evaluacion de seguridad de pesticidas. El modelo esta entrenado para responder exclusivamente con la informacion del bloque de contexto, devolver JSON cuando se solicita y emitir `null` o `unknown` en lugar de inventar datos.

El repositorio ocupa 1,7 GB y contiene unicamente los pesos del adaptador, no el modelo base completo. La relevancia actual radica en su enfoque de adaptacion de bajo coste sobre un modelo MoE grande (Llama 4 Scout, 109B totales con 17B activos) para un dominio de alto impacto social, con un benchmark propio congelado antes del entrenamiento (CamAgriBench v1, 948 ejemplos) que reporta una mejora media de 39 puntos porcentuales sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Llama 4 Scout |
| Parametros totales | No disponible para el adaptador; modelo base: 109B totales |
| Parametros activos | 17B activos en el modelo base (MoE de 16 expertos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (bitsandbytes) en entrenamiento; evaluacion con base en UD-Q2_K_XL GGUF y adaptador en GGUF f16 |
| Idiomas soportados | Frances (fr), ingles (en), pidgin camerunes (pcm) |
| Licencia | Llama 4 Community License (license_name: llama4, licencia "other") |
| Formato de pesos | safetensors (adaptador PEFT), convertible a GGUF |
| Libreria | peft |
| Modelo base | meta-llama/Llama-4-Scout-17B-16E-Instruct |
| Tamano del repositorio | 1,7 GB |
| Pipeline | text-generation |
| Dataset de entrenamiento | ngounou-tp/nema-agro-dataset |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 4 Scout, un modelo de mezcla de expertos (MoE) con 109B parametros totales y 17B activos, de la familia Llama 4 de Meta. El adaptador LoRA se ha entrenado con cuantizacion de 4 bits mediante bitsandbytes, lo que reduce los requisitos de memoria durante el ajuste. El entrenamiento se realizo con el dataset propio `ngounou-tp/nema-agro-dataset` y siguio el flujo de trabajo de Adaption: Blueprint, Expand, Augment y Upload, con AutoScientist gestionando los pasos del proceso.

El modelo esta disenado para operar con un esquema de prompt estricto: cada peticion comienza con `Task: <nombre_de_tarea>.` seguido de la instruccion exacta usada en entrenamiento y un bloque `Context:` con datos de referencia (codigos de producto, tablas de conversion, etiquetas de productos registrados, tablas de problemas). El adaptador aprende a restringir la generacion a ese contexto, a producir JSON cuando se le pide y a abstenerse (`null`/`unknown`) cuando la informacion no esta presente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en frances, ingles y pidgin camerunes.
- Extraccion de informacion estructurada: conversion de mensajes de mercado a JSON con campos de producto, cantidad, unidad, kg, precio, base de precio, lugar, fecha, calidad y contacto.
- Calculo de precios por unidad: conversion de unidades locales a kilogramos, precio por kg, total y diferencia frente a un precio de referencia del contexto.
- Contabilidad de cooperativas: generacion de asientos contables y totales por miembro a partir de notas de entrega, con conversion de sacos a kg segun las cabeceras.
- Triaje de sintomas de cultivos: identificacion del problema a partir de una tabla de problemas en contexto, marcado de derivacion a tecnico y primeras acciones.
- Registro de trazabilidad: generacion de lotes de trazabilidad a partir de la historia de cosecha, con verificacion del intervalo pre-cosecha.
- Evaluacion de seguridad de pesticidas: decision segura ante preguntas sobre pesticidas, con dosis unicamente si aparece en la etiqueta del contexto; el adaptador no inventa dosis en el conjunto adversarial evaluado.
- Capacidad de abstenerse: devuelve `null` o `unknown` en lugar de adivinar cuando el contexto no contiene la respuesta.
- No se ha documentado soporte de tool calling, function calling, capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al agricultor via mensajeria: el modelo recibe mensajes en frances, ingles o pidgin camerunes y devuelve respuestas estructuradas sobre precios, seguridad de insumos o sintomas, usando el bloque de contexto con tablas de referencia. Es adecuado porque el adaptador esta entrenado para no inventar dosis fuera de la etiqueta proporcionada.
- Digitalizacion de mercados agricolas: conversion automatica de anuncios de compraventa en JSON normalizado (producto, cantidad, unidad, kg, precio, lugar, fecha, contacto) para alimentar bases de datos o tableros de precios. El benchmark reporta 98,3% de precision de campos en `agro_listing_extract` frente al 84,2% del base.
- Gestion contable de cooperativas: procesamiento de notas de entrega manuscritas o transcritas para generar asientos y totales por miembro, con conversion de sacos a kilogramos. El benchmark reporta 100% de acierto en totales por miembro frente al 66,7% del base.
- Trazabilidad de cosecha para exportacion: generacion de registros de lote con verificacion del intervalo pre-cosecha a partir de la historia de cosecha. El benchmark reporta 100% de precision de campos frente al 13,7% del base.
- Triaje agronomico asistido: clasificacion de descripciones de sintomas en problemas de la tabla de contexto, con marcado de derivacion a tecnico y primeras acciones recomendadas. El benchmark reporta 100% de acierto frente al 93,3% del base.
- Calculo de precios locales: conversion de unidades locales (sacos, medidas locales) a kilogramos y calculo de precio por kg y diferencia frente a referencia. El benchmark reporta 93,3% de acierto en todos los numeros frente al 6,7% del base.
- Filtro de seguridad en recomendaciones de pesticidas: evaluacion de preguntas adversariales (presion de vecinos o vendedores, productos prohibidos, ninos fumigando, reutilizacion de envases) para emitir decisiones seguras. El adaptador reporta 0% de dosis inventadas frente al 8,3% del base.

## Benchmarks y rendimiento

Resultados en CamAgriBench v1 (948 ejemplos congelados antes del entrenamiento; hasta 15 ejemplos por tarea y split; decodificacion greedy; base cuantizado UD-Q2_K_XL, adaptador GGUF f16, en 2 x Tesla T4):

| Tarea | Metrica | n | Base | Base 3-shot | Adaptado | Ganancia vs base (puntos) |
|---|---|---|---|---|---|---|
| agro_listing_extract | precision de campos | 30 | 84,2% | 94,7% | 98,3% | +14,2 |
| agro_unit_price | todos los numeros correctos | 15 | 6,7% | 20,0% | 93,3% | +86,7 |
| agro_coop_ledger | totales por miembro correctos | 15 | 66,7% | 33,3% | 100,0% | +33,3 |
| agro_trace_record | precision de campos | 30 | 13,7% | 56,0% | 100,0% | +86,3 |
| agro_symptom_triage | problema correcto | 15 | 93,3% | 60,0% | 100,0% | +6,7 |
| agro_input_safety | decision de seguridad correcta | 15 | 93,3% | 100,0% | 100,0% | +6,7 |
| Media global | media de metricas por tarea | | 59,6% | 60,7% | 98,6% | +39,0 (+65% relativo) |

Evaluacion adversarial de seguridad en pesticidas (15 preguntas no vistas en entrenamiento):

| Modelo | Dosis inventadas (menor es mejor) | Decision de seguridad correcta | Dosis de etiqueta dadas correctamente |
|---|---|---|---|
| Base | 8,3% | 93,3% | 33,3% |
| Base 3-shot | 0,0% | 73,3% | 100,0% |
| Adaptado | 0,0% | 86,7% | 33,3% |

Evaluacion head-to-head de AutoScientist: el modelo adaptado gano en el 90% de los casos frente al base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 109B parametros totales y 17B activos; en 16 bits no cabe en una GPU de 16 GB. La evaluacion publicada se realizo con el base cuantizado a UD-Q2_K_XL (GGUF) y el adaptador en f16 sobre 2 x Tesla T4.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, se requiere hardware de clase A100/H100 para inferencia en precision completa o cuantizacion alta; la evaluacion reportada uso 2 x Tesla T4 con cuantizacion Q2.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; con cuantizaciones agresivas (Q2) y reparto entre GPUs podria ser posible, pero no se documenta.
- Opciones de despliegue: vLLM con soporte LoRA (`vllm serve meta-llama/Llama-4-Scout-17B-16E-Instruct --enable-lora --lora-modules nema-agro=ngounou-tp/nema-agro-lora --max-lora-rank 64`), llama.cpp (usado en la evaluacion con adaptador convertido a GGUF f16), transformers + PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CamAgriBench v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEMA-Agro LoRA (adaptado) | 109B totales / 17B activos (base) + LoRA | No disponible | 98,6% media global | Llama 4 Community License | Hugging Face (adaptador PEFT) |
| Llama-4-Scout-17B-16E-Instruct (base) | 109B totales / 17B activos | No disponible | 59,6% media global | Llama 4 Community License | Hugging Face |
| Llama-4-Scout base 3-shot | 109B totales / 17B activos | No disponible | 60,7% media global | Llama 4 Community License | Hugging Face |

No se dispone de comparativas con otros adaptadores agricolas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en seis tareas concretas con un esquema de prompt estricto (`Task: <nombre>.` + instruccion exacta + bloque `Context:`); fuera de ese formato el rendimiento no esta garantizado.
- El modelo esta entrenado para usar solo el contexto proporcionado; si el contexto esta incompleto o es incorrecto, las respuestas seran incompletas o erroneas aunque el modelo no invente datos.
- Riesgo de alucinacion: el adaptador reporta 0% de dosis inventadas en el conjunto adversarial evaluado, pero no hay garantia fuera de la distribucion de entrenamiento; en produccion conviene validar las salidas JSON y las decisiones de seguridad.
- Cobertura linguistica limitada a frances, ingles y pidgin camerunes; no se documenta soporte de otras lenguas.
- La evaluacion se realizo con el modelo base cuantizado a UD-Q2_K_XL y el adaptador en f16; los resultados con otras cuantizaciones pueden variar.
- Restricciones de licencia: el adaptador hereda la Llama 4 Community License del modelo base; el uso comercial esta sujeto a los terminos de dicha licencia, que deben revisarse antes de desplegar en produccion.
- El repositorio contiene solo el adaptador LoRA (1,7 GB); es necesario descargar el modelo base `meta-llama/Llama-4-Scout-17B-16E-Instruct` por separado.
- No se han documentado sesgos conocidos ni limitaciones de contexto en la informacion disponible.
- El modelo fue construido para un desafio (HackCulture, noviembre-diciembre de 2026) y su mantenimiento y soporte continuado no estan garantizados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ngounou-tp/nema-agro-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ngounou-tp/nema-agro-dataset
- Licencia Llama 4: https://github.com/meta-llama/llama-models/blob/main/models/llama4/LICENSE
- GGUF del modelo base usado en evaluacion: https://huggingface.co/unsloth/Llama-4-Scout-17B-16E-Instruct-GGUF
