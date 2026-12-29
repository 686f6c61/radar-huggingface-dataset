# webmp3/Sakura-MicroQuality-Kolibri-1-GGUF

## Resumen
Sakura-MicroQuality-Kolibri-1-GGUF es una coleccion de cuantizaciones GGUF de terceros del modelo Kolibri-1 de Aleph Alpha, publicada por el usuario webmp3 dentro de su linea Sakura (etiquetas «sakura» y «sakura-micro»). Kolibri-1 es un modelo abierto de 78.103.074.560 parametros (unos 78,1 mil millones) con arquitectura de mezcla de expertos: 3,5 mil millones de parametros activos, 384 expertos enrutados mas un experto compartido por capa, entrenado para aleman e ingles, con modo de razonamiento (etiquetas think) y soporte de llamadas a herramientas.

El repositorio no contiene el modelo original, sino tres ficheros GGUF de distinto tamano (20,94, 28,75 y 38,07 GiB) generados a partir del GGUF Q8_0 del modelo base mediante un metodo propio de cuantizacion mixta guiada por sensibilidad («measured mixed-codec»). El autor declara medir cada fichero contra la receta estandar de llama.cpp de su misma clase y publicar solo los que la superan, con reducciones de divergencia KL del 40 % al 59 % respecto al Q8_0 de referencia.

La relevancia practica es doble: permite ejecutar un MoE de 78B en equipos con entre 21 y 38 GiB de memoria de GPU unificada o dedicada, pero exige aplicar un parche a llama.cpp porque la arquitectura `kolibri1` no esta integrada en la version principal. Es una cuantizacion comunitaria independiente, no un lanzamiento oficial de Aleph Alpha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (transformer MoE): 384 expertos enrutados mas un experto compartido por capa |
| Parametros totales | 78.103.074.560 (78,1B) |
| Parametros activos | 3,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (2,30 bpw), IQ3_XXS (3,16 bpw), IQ4_XS (4,19 bpw); cuantizacion mixta con IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q2_K, Q4_K y Q8_0 |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con llama.cpp y derivados) |
| Tamano de ficheros | 20,94 GiB / 28,75 GiB / 38,07 GiB |
| Tamano del repositorio | 94,2 GB |
| Modelo base | Aleph Alpha/Kolibri-1 (metadatos del Hub: Aleph-Alpha/Bienenelfe-1 como base de la cuantizacion) |
| Descargas / likes | 1.062 / 8 |

## Arquitectura y entrenamiento
Kolibri-1 es un modelo de mezcla de expertos de 78,1B parametros con 3,5B activos y 384 expertos enrutados mas un experto compartido por capa, desarrollado por Aleph Alpha para aleman e ingles. El dato de que el experto compartido se sume en cada capa es propio de los MoE de tipo DeepSeek, y explica que la inferencia solo compute una fraccion de los parametros totales. La arquitectura llama.cpp asociada se denomina `kolibri1`.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de RLHF, DPO o tecnicas de post-entrenamiento. La model card de esta cuantizacion solo describe la innovacion del proceso de cuantizacion: asignacion del presupuesto de bits por tensor segun la sensibilidad medida (no segun reglas fijas), con una matriz de importancia propia y evaluacion mediante `llama-perplexity` y divergencia KL frente al Q8_0 de referencia, sobre cuatro textos held-out (en, dev, wiki, de).

Los tres ficheros emplean exclusivamente tipos ggml estandar de llama.cpp. La distribucion por bytes del IQ2_XS de 20,94 GiB es 70 % IQ2_XXS, 11 % IQ2_XS, 8 % IQ3_XXS, 5 % Q8_0, 4 % IQ4_XS y 2 % Q2_K; la del IQ3_XXS de 28,75 GiB es 69 % IQ3_XXS, 8 % Q8_0, 5 % IQ2_XS, 5 % IQ2_S, 4 % IQ4_XS, 4 % IQ3_S, 2 % Q2_K y 2 % IQ2_XXS; la del IQ4_XS de 38,07 GiB es 65 % IQ4_XS, 14 % IQ3_S, 8 % Q4_K, 7 % Q8_0 y 4 % IQ3_XXS.

## Capacidades
- Generacion de texto en aleman e ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento explicito mediante modo de pensamiento (etiquetas think), segun la model card del modelo base.
- Llamadas a herramientas y funciones (tool calling), declarado en la model card.
- Conversacion multi-turno; el repositorio incluye la etiqueta `conversational` y `endpoints_compatible` para su uso con puntos de conexion compatibles.
- No se documenta soporte de vision, audio, agentes autonomos ni otras modalidades en la informacion disponible.
- Capacidades de codigo, matematicas y uso de agentes: no disponibles (no documentadas).

## Casos de uso
- Atencion al cliente en aleman e ingles: el modelo esta entrenado especificamente en esos dos idiomas y admite conversacion multi-turno, por lo que puede gestionar hilos de soporte; el contexto maximo no esta documentado, por lo que la ventana de conversacion debe validarse antes de desplegar.
- Procesamiento de documentacion administrativa alemana: con 3,5B parametros activos sobre 78B totales, el coste por token es bajo para tareas de resumen y clasificacion en lotes sobre corpus en `de`.
- Agentes con herramientas: la model card declara tool calling, lo que permite integrar el modelo en flujos que consultan bases de datos, APIs internas o funciones calculadas, con el planeamiento expuesto en modo de razonamiento.
- Asistente de desarrollo en entornos con memoria limitada: la variante IQ2_XS de 20,94 GiB cabe en GPU con 24 GB de VRAM y permite inferencia local de un MoE de 78B donde una cuantizacion de 4 bits completa no cabria.
- Evaluacion comparativa de cuantizaciones: las metricas KL y PPL contra el Q8_0 por texto (en, dev, wiki, de) permiten escoger el equilibrio tamano/calidad en un pipeline de investigacion reproducible.
- Servicio de generacion en servidor con 48 GB de VRAM: la variante IQ4_XS de 38,07 GiB ofrece la mayor fidelidad al Q8_0 (KLD en 0,0291 frente a 0,0758 en IQ2_XS) para un punto de servicio de produccion.
- Traduccion tecnica aleman-ingles y normalizacion terminologica: el soporte bilingue del modelo base lo hace adecuado para tareas de reescritura controlada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son de fidelidad de cuantizacion frente al Q8_0 de referencia:

| Fichero | Tamano | bpw | KLD en | KLD dev | KLD wiki | KLD de | Mismo token top (media) | PPL en (Q8_0: 2,460) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Sakura-Kolibri-1-IQ2_XS-20.94GiB.gguf | 20,94 GiB | 2,30 | 0,0758 | 0,0381 | 0,2237 | 0,0987 | 90,5 % | 2,462 |
| Sakura-Kolibri-1-IQ3_XXS-28.75GiB.gguf | 28,75 GiB | 3,16 | 0,0452 | 0,0206 | 0,1283 | 0,0607 | 93,5 % | 2,457 |
| Sakura-Kolibri-1-IQ4_XS-38.07GiB.gguf | 38,06 GiB | 4,19 | 0,0291 | 0,0173 | 0,0886 | 0,0376 | 95,0 % | no disponible |

Comparacion con las recetas estandar de llama.cpp de la misma clase (medidas por el autor con la misma matriz de importancia y el mismo contexto):

| Cuantizacion | Origen | Tamano | KLD en | KLD dev | KLD wiki | KLD de | Mismo token top (media) |
|---|---|---:|---:|---:|---:|---:|---:|
| Sakura IQ2_XS | este repositorio | 20,94 GiB | 0,0758 | 0,0381 | 0,2237 | 0,0987 | 90,5 % |
| IQ2_XS | llama.cpp predeterminado | 21,41 GiB | 0,1859 | 0,1113 | 0,4540 | 0,2548 | 84,6 % |
| IQ3_XXS | llama.cpp predeterminado | 28,12 GiB | 0,0917 | 0,0519 | 0,2667 | 0,1187 | 89,6 % |
| Sakura IQ3_XXS | este repositorio | 28,75 GiB | 0,0452 | 0,0206 | 0,1283 | 0,0607 | 93,5 % |
| Sakura IQ4_XS | este repositorio | 38,07 GiB | 0,0291 | 0,0173 | 0,0886 | 0,0376 | 95,0 % |
| IQ4_XS | llama.cpp predeterminado | 38,91 GiB | no disponible | no disponible | no disponible | no disponible | no disponible |

Porcentajes declarados por el autor frente a la receta estandar: 59 % menos de KL en IQ2_XS (0,46 GiB mas pequeno), 53 % menos en IQ3_XXS (0,63 GiB mas grande) y 40 % menos en IQ4_XS (0,84 GiB mas pequeno), con mejoria en los cuatro textos en todos los casos. Perplejidad de referencia Q8_0 declarada: en 2,460, dev 1,928, wiki 24,848, de 2,908.

## Requisitos de hardware
- VRAM estimada de pesos: 20,94 GiB (IQ2_XS), 28,75 GiB (IQ3_XXS) y 38,07 GiB (IQ4_XS); hay que anadir el margen de contexto KV y el uso de memoria del runtime.
- GPU consumer: la variante IQ2_XS cabe con dificultad en tarjetas de 24 GB (RTX 3090, RTX 4090) solo con contexto corto y offload de parte de las capas a CPU; las variantes IQ3_XXS e IQ4_XS no caben en consumer GPU de 24 GB.
- GPU profesional: IQ3_XXS es apta para GPU de 40 GB (A100 40GB) y, con mas margen de contexto, para 48 GB (A6000, L40S, A40); IQ4_XS esta pensada para 48 GB o configuraciones de dos GPU en reparto de capas. No hay datos de rendimiento especificos para H100.
- Configuracion híbrida: el repositorio esta formateado para llama.cpp, de modo que el reparto de capas GPU/CPU (`-ngl`) es la via natural para presupuestos de memoria por debajo de los 21 GiB.
- Opciones de despliegue: llama.cpp con parche obligatorio sobre el commit `836d571` (parche de Hob-forge/Kolibri-1-GGUF); la arquitectura `kolibri1` no esta en la rama principal (peticion de funcionalidad numero 29922). vLLM, TGI, Ollama y equivalentes no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakura-MicroQuality-Kolibri-1-GGUF (este) | 78,1B | 3,5B | no disponible | Solo metricas de cuantizacion (KLD/PPL); sin benchmarks de tareas | Apache 2.0 | Hugging Face, llama.cpp parcheado |
| Aleph Alpha/Kolibri-1 (modelo base) | 78,1B | 3,5B | no disponible | No disponible | no disponible | Hugging Face (oficial) |
| Hob-forge/Kolibri-1-GGUF | 78,1B | 3,5B | no disponible | No disponible | no disponible | Hugging Face (cuantizacion comunitaria alternativa y origen del parche) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de otras alternativas en la informacion proporcionada, por lo que la comparativa se limita a las tres entradas anteriores.

## Limitaciones y advertencias
- Requiere un llama.cpp parcheado en el commit `836d571` con el parche de Hob-forge/Kolibri-1-GGUF; no funciona en la rama principal hasta que se integre la arquitectura `kolibri1` (peticion de funcionalidad 29922).
- Cuantizacion comunitaria independiente: no es una publicacion oficial de Aleph Alpha, y la calidad del modelo resultante no esta avalada por el desarrollador original.
- Solo aleman e ingles: no hay soporte documentado para espanol ni para otros idiomas.
- Sin benchmarks de tareas publicados: las metricas KL y PPL miden fidelidad al Q8_0, no capacidades (razonamiento, codigo, hechos). La divergencia KL es especialmente alta en el dominio wiki (0,2237 en IQ2_XS), lo que sugiere mayor perdida en texto enciclopedico.
- La variante IQ2_XS de 20,94 GiB (2,30 bpw) presenta, segun el propio autor, perdida de calidad visible; solo debe usarse con presupuestos de memoria estrictos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de aplicaciones de contexto largo.
- Riesgo de alucinacion inherente a modelos de lenguaje y a la cuantizacion de baja precision; debe validarse en produccion con datos propios.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el aviso de marca y la ausencia de garantias del autor de la cuantizacion.
- Metadatos inconsistentes: la ficha del Hub cita Aleph-Alpha/Bienenelfe-1 como modelo base de la cuantizacion, mientras que la model card cita Aleph-Alpha/Kolibri-1; conviene verificar antes de basar una trazabilidad de modelos en estos campos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-MicroQuality-Kolibri-1-GGUF
- Coleccion Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Modelo base Kolibri-1: https://huggingface.co/Aleph-Alpha/Kolibri-1
- Modelo base citado en metadatos: https://huggingface.co/Aleph-Alpha/Bienenelfe-1
- Cuantizacion comunitaria y parche de llama.cpp: https://huggingface.co/Hob-forge/Kolibri-1-GGUF
- Peticion de funcionalidad de llama.cpp: https://github.com/ggml-org/llama.cpp/issues/29922
