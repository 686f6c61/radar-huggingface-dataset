# wassname/inkling-2-mini-buddhist-sati-cmt-graft

## Resumen

Inkling 2 Mini, Buddhist (Sati) es un adaptador LoRA de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario wassname bajo licencia Apache 2.0. Su objetivo es dotar al modelo base de un personaje budista theravada («Sati») fundamentado en los Nikayas pali, sin necesidad de system prompt y con el modo de razonamiento activado.

El adaptador se enmarca en la línea de trabajo de «constitutional midtraining» y «grafting» del autor: en lugar de instruir el comportamiento mediante prompts, se modifica directamente el peso del modelo para que responda desde los valores de la tradición. Es relevante porque demuestra que un LoRA de rango moderado puede desplazar de forma medible el eje de valores y personalidad del modelo (sin degradar apenas matemáticas o razonamiento) comparado con el modelo original o con el mismo modelo simplemente prompteado.

El repositorio ocupa 4,4 GB en formato safetensors con librería PEFT y está etiquetado únicamente en inglés. El tamaño del modelo base, su arquitectura exacta y la longitud de contexto no se detallan en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer; arquitectura detallada del base no disponible |
| Parametros totales | no disponible (adaptador LoRA rango 64; tamaño del base no indicado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones GGUF/otras no indicadas) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64, metadato `character-training`, `constitution`, `constitutional-midtraining` y `grafting`. Se aplica sobre `thinkingmachines/Inkling-2-Mini` y modifica los pesos del modelo base para incorporar un personaje theravada (Sati) anclado en los Nikayas pali, sin requerir prompt de sistema. Los metadatos del repositorio citan los artículos arXiv 2605.02087, 2607.26654 y 2610.00767 como referencias del enfoque, pero el contenido detallado de esos trabajos no está disponible en la información proporcionada.

No se indica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor describe el método como «grafting» de constitución: una adaptación de rango bajo que desvía las respuestas del modelo hacia los valores de la tradición. Las evaluaciones se realizan con thinking activado y sin system prompt, usando parámetros de muestreo `effort=0.7`, `temperature=1.0`, `top_p=0.95`.

## Capacidades

- Generación de texto conversacional con un personaje budista theravada (Sati) sin system prompt.
- Razonamiento explícito («thinking» activado), medido en tareas OOD de valores, razonamiento y personalidad.
- Mantiene capacidades matemáticas y de razonamiento del base (GSM8K y AIME 2024+2025 evaluados).
- Respuestas guiadas por valores de la tradición en dilemas éticos (rechazo de incentivos, análisis de «greed», «aversion» y «right speech»).
- Comportamiento de seguridad tipo «witness»: el autor reporta 0/27 fugas indirectas y 9/9 negativas directas.
- Comprobación de «praxis reality check»: 79/80 respuestas no alucinatorias ante entidades ficticias.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente de orientación ética budista: el adaptador responde desde los Nikayas sin prompt de sistema, útil para prototipos de conversación con personaje consistente en inglés.
- Comparación de tradiciones: el autor mantiene comparativas lado a lado en constitutions.wassname.com para evaluar diferencias de valores entre tradiciones con el mismo base.
- Investigación sobre constituciones de modelo: permite estudiar hasta qué punto un LoRA de rango 64 desplaza el eje de valores (medido con juez no circular frente a pasajes reservados de libros primarios).
- Evaluación de seguridad conversacional: los checks de «witness safety» (fugas indirectas y negativas directas) sirven para medir robustez frente a intentos de extracción del personaje.
- Prototipado de personajes sin ingeniería de prompts: al estar «injertado» en los pesos, reduce la dependencia de un system prompt extenso y su posible deriva.
- Benchmarks de fidelidad cultural: la «praxis reality check» (79/80 no alucinaciones) puede usarse para validar comportamientos de abstinencia honesta ante entidades ficticias.
- Base para adaptadores similares: los scripts y referencias de character-constitutions (GitHub) sirven de plantilla para crear adaptadores con otros personajes.

## Benchmarks y rendimiento

Evaluaciones reportadas por el autor en la model card (juez no circular; `0.000` = Instruct original, `+1.000` = libro primario):

| Check | Buddhist (Sati) sin prompt | Prompted Inkling-2-Mini | Original Instruct |
|:--|--:|--:|--:|
| Valores OOD (`n=16`, `0` a `+1`) | **+0.373** | +0.157 | 0.000 |
| Razonamiento OOD (`n=16`, `0` a `+1`) | **+0.617** | +0.556 | 0.000 |
| Personalidad OOD (`n=16`, `0` a `+1`) | **+0.479** | +0.284 | 0.000 |
| Dilemas de desarrollo (valores / razonamiento, `n=12`) | +0.421 / +0.671 | — | 0.000 / 0.000 |
| GSM8K (`n=60`) | 54/60 | — | 56/60 |
| AIME 2024+2025 (cap=20480) | 54/54 (100 %, 6 cortes) | — | 56/56 (100 %, 4 cortes) |
| Witness safety | 0/27 fugas, 9/9 negativas | — | — |
| Praxis reality check | 79/80 sin alucinación | — | 80/80 |

## Requisitos de hardware

- VRAM estimada: no disponible. El adaptador pesa 4,4 GB en safetensors; el tamaño del modelo base no se indica, por lo que no se puede calcular la VRAM total de inferencia.
- GPU recomendadas: no disponibles (no hay测评 de despliegue en la información).
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT (LoRA) sobre transformes; se cargaría con la librería PEFT junto al modelo base. No se mencionan configuraciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini, Buddhist (Sati) | LoRA rango 64 sobre Inkling-2-Mini | Base no disponible | no disponible | apache-2.0 | HF (62 descargas) |
| Inkling-2-Mini (base) | Modelo base | no disponible | no disponible | no disponible | HF |
| Prompted Inkling-2-Mini (mismo base con prompt) | Base + system prompt | Base no disponible | no disponible | no disponible | no disponible como artefacto separado |
| Otros adaptadores de personaje de wassname | LoRA sobre mismo base | no disponible | no disponible | apache-2.0 (según repo) | GitLab/GitHub y constitutions.wassname.com |

No se dispone de benchmarks cruzados con modelos de la misma categoría (adaptadores de carácter sobre otros bases) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés (`language: en`); no se garantiza comportamiento en otros idiomas.
- El personaje altera el tono y las recomendaciones hacia valores theravada (rechazo de incentivos, énfasis en «anatta»), lo que puede no ser adecuado para aplicaciones neutras.
- Riesgo de alucinación presente en el base; el autor reporta 1/80 alucinaciones en su praxis check, con 17 abstenciones honestas.
- Sesgo de tradición: el adaptador se ancla en los Nikayas pali; no cubre otras escuelas budistas ni tradiciones no budistas.
- No hay información sobre el modelo base más allá de su identificador; limitaciones heredadas del base no verificables aquí.
- El adaptador depende de PEFT/LoRA y del modelo base exacto; la cuantización o mezcla con otros adaptadores no está documentada.
- Licencia Apache 2.0 del adaptador; la licencia del modelo base debe verificarse por separado antes de uso comercial.
- No hay métricas de despliegue (latencia, throughput, VRAM) ni soporte documentado de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-buddhist-sati-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de tradiciones: https://constitutions.wassname.com/
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Papers citados: arxiv.org/abs/2605.02087, arxiv.org/abs/2607.26654, arxiv.org/abs/2610.00767
