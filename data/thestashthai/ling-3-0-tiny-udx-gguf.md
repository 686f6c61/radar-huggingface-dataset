# thestashthai/Ling-3.0-tiny-UDx-GGUF

## Resumen

Ling-3.0-tiny-UDx-Q6 es una cuantizacion GGUF de precision mixta del modelo inclusionAI/Ling-3.0-tiny, un transformer MoE hibrido de 8 mil millones de parametros totales con aproximadamente 1.300 millones activos por token. La publica el usuario independiente thestashthai como build comunitario, sin afiliacion con Unsloth ni con el equipo original de inclusionAI, y se distribuye bajo licencia MIT. El modelo base emplea la arquitectura `bailingmoe3`, que combina atencion MLA con atencion lineal KDA y capas de mezcla de expertos dispersos.

El problema que resuelve esta ficha concreta es el de la cuantizacion de arquitecturas MoE hibridas: las cuantizaciones uniformes como Q6_K estandar tratan por igual tensores de muy distinta sensibilidad, lo que penaliza la divergencia KL en los tensores criticos (MLA, KDA, routers, expertos compartidos, embeddings y cabeza de salida). La receta UDx-Q6 mantiene esos tensores en Q8_0 y los routers en F32, y solo baja a Q6_K las proyecciones `gate` y `up` de los expertos enrutados, apoyandose en una importance matrix multidominio.

El resultado es un fichero de 7,29 GB que ocupa practicamente lo mismo que un Q6_K estandar (7,32 GB) pero reduce la divergencia KL frente a BF16 en torno a un 23% tanto en wiki como en codigo, con una perdida practicamente nula en respuestas de chat (NLL de 0,4050 frente a 0,4045 del BF16). Es relevante para quien quiera desplegar el modelo base en hardware de consumo conservando casi toda la calidad del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailingmoe3` (transformer MoE hibrido con atencion MLA y atencion lineal KDA) |
| Parametros totales | 7.893.392.800 (8B) |
| Parametros activos | ~1.3B (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: Q6_K (expertos enrutados gate/up), Q8_0 (resto de tensores), F32 (routers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (526 tensores, fichero de 7,29 GB) |

## Arquitectura y entrenamiento

La arquitectura `bailingmoe3` del modelo base es un transformer con mezcla de expertos que combina atencion multi-head latente (MLA) con atencion lineal KDA y puertas tipo SSM, ademas de expertos compartidos y una capa densa en la posicion 0. El reparto de parametros concentra la mayor parte del conteo en expertos enrutados dispersos (capas 1 a 23), mientras que un conjunto mas pequeno de tensores no expertos (atencion MLA, KDA, expertos compartidos, FFN densa de la capa 0, routers, embeddings y cabeza de salida) tiene alta sensibilidad a la cuantizacion.

Sobre el entrenamiento del modelo base no se aporta informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es el propio esquema de cuantizacion: la receta `udx-q6.rules` asigna Q8_0 a los 242 tensores sensibles, mantiene los routers en F32 y aplica Q6_K solo a las proyecciones `gate` y `up` de los expertos enrutados, ademas de subir las proyecciones `down` de los expertos a Q8_0. La importance matrix se construyo con una mezcla de calibracion de WikiText-2, codigo fuente de la libreria estandar de Python y JSON sintetico de tool calls (862 fragmentos a contexto 512).

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y matematicas basicas: la model card incluye un ejemplo de completado aritmetico ("What is 17 times 23?").
- Generacion de codigo: la calibracion incluye codigo Python y la evaluacion mide perplejidad sobre corpus de codigo.
- Soporte de tool calling: la importance matrix incorpora JSON sintetico de llamadas a herramientas, lo que sugiere capacidad para function calling, aunque no se documenta formalmente.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Despliegue local en hardware de consumo: con 7,29 GB en Q6 mixta, el modelo cabe en GPUs con 8-12 GB de VRAM y permite ejecutar un MoE de 8B totales con solo ~1,3B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano.
- Asistente conversacional en estaciones de trabajo: el fichero esta pensado para `llama-cli -cnv` y mantiene NLL practicamente identico al BF16 en respuestas de chat, por lo que es adecuado para prototipos de asistente sin infraestructura de servidor.
- Generacion de codigo en pipelines locales: la evaluacion sobre corpus de codigo (KLD 0,0086, top-1 97,6%) respalda su uso en autocompletado o generacion de scripts en entornos de desarrollo con GPU unica.
- Herramientas de linea de comandos y automatizacion: el ejemplo de `llama-completion` con temperatura 0 muestra su uso para completados deterministas en scripts, tareas de extraccion o formateo.
- Evaluacion e investigacion de cuantizacion: al publicarse las reglas `udx-q6.rules` y la importance matrix, sirve como referencia reproducible para estudiar el impacto de la cuantizacion mixta en arquitecturas MoE hibridas.
- Sustitucion de un Q6_K estandar: al ocupar practicamente el mismo espacio (7,29 GB frente a 7,32 GB) y reducir KLD, puede adoptarse sin cambiar los requisitos de memoria del despliegue existente.
- Inferencia con tool calling: la calibracion con JSON de llamadas a herramientas apunta a su uso en agentes ligeros que invocan APIs, aunque conviene validarlo con pruebas propias dado que no hay benchmarks publicados de esta capacidad.

## Benchmarks y rendimiento

Resultados de la model card frente al BF16 base, medidos con `llama-perplexity --kl-divergence` a contexto 512 sobre wiki (64 fragmentos) y codigo (32 fragmentos), y NLL de chat sobre 600 respuestas:

| Modelo | Tamano (GB) | Wiki PPL | Wiki KLD | Wiki top-1 | Code PPL | Code KLD | Code top-1 | Chat NLL (600) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (base) | 15,80 | 13,78 | – | – | 3,108 | – | – | 0,4045 |
| UDx-Q6 | 7,29 | 13,76 | 0,0157 | 94,3% | 3,110 | 0,0086 | 97,6% | 0,4050 |
| Q6_K estandar (ref.) | 7,32 | no disponible | 0,0204 | 93,8% | no disponible | 0,0112 | 97,0% | no disponible |

La fila de referencia Q6_K se midio sobre el fichero LingLoop (`bailingmoe3`), no sobre el mismo fichero, por lo que es una comparacion aproximada. No hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 7,3 GB solo para los pesos; con overhead de contexto y cache KV conviene contar con 9-10 GB para uso comodo.
- Cabe en GPUs de consumo con 10-12 GB de VRAM (por ejemplo RTX 3080 10 GB, RTX 4070 Ti 12 GB, RTX 4080 16 GB); en tarjetas de 8 GB requeriria offload parcial a CPU.
- GPUs de datacenter (A100, H100) sobredimensionadas para este tamano, aunque validas para servir varias instancias.
- Despliegue: `llama.cpp` con soporte de la arquitectura `bailingmoe3` (probado con un build basado en el commit `d4adfb4`); compatible con `llama-cli` y `llama-completion`. Otros runners (vLLM, TGI, Ollama) no se mencionan en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ling-3.0-tiny-UDx-Q6 | 8B | ~1,3B | no disponible | MIT | GGUF 7,29 GB | KLD 0,0157 wiki / 0,0086 codigo |
| Ling-3.0-tiny Q6_K estandar | 8B | ~1,3B | no disponible | MIT | GGUF 7,32 GB | KLD 0,0204 wiki / 0,0112 codigo (ref. LingLoop) |
| Ling-3.0-tiny BF16 | 8B | ~1,3B | no disponible | MIT | BF16 15,80 GB | Referencia de calidad, PPL 13,78 wiki |

No se dispone de datos de benchmarks de tareas que permitan comparar con otros modelos MoE de tamano similar (por ejemplo, familias Mixtral o Qwen MoE); la comparacion se limita a variantes de cuantizacion del mismo modelo base.

## Limitaciones y advertencias

- Cuantizacion comunitaria independiente: no es una publicacion oficial de inclusionAI ni de Unsloth, y no ha pasado por una validacion extendida de la comunidad (0 descargas y 0 likes en el momento de la ficha).
- La comparacion con Q6_K estandar se hizo sobre un fichero distinto (LingLoop), por lo que la mejora del 23% en KLD es orientativa, no una comparacion estricta del mismo fichero.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de veracidad.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles, que es el idioma implicito en los ejemplos y la calibracion.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la configuracion del modelo base.
- La capacidad de tool calling no esta validada con benchmarks; solo se infiere del contenido de la calibracion.
- Requiere un build reciente de `llama.cpp` con soporte de `bailingmoe3`; versiones antiguas no cargaran el fichero.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base inclusionAI/Ling-3.0-tiny por si imponen condiciones adicionales.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/thestashthai/Ling-3.0-tiny-UDx-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Organizacion inclusionAI: https://huggingface.co/inclusionAI
- Unsloth (concepto de cuantizacion dinamica UD): https://unsloth.ai/
- llama.cpp: https://github.com/ggml-org/llama.cpp
