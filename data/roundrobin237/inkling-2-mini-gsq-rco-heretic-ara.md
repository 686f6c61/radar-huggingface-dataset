# RoundRobin237/Inkling-2-Mini-GSQ-RCO-Heretic-ARA

## Resumen

Inkling-2-Mini GSQ-RCO Heretic ARA es una cuantizacion comunitaria del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines Lab. El autor de esta distribucion, RoundRobin237, parte de los pesos oficiales y aplica las asignaciones de precision por tensor publicadas por ISTA DASLab para su familia de modelos GSQ-RCO, generando dos perfiles GGUF de baja precision (IQ3_S e IQ2_S) orientados a inferencia en hardware de consumo.

La innovacion principal de esta build es la incorporacion de Heretic Arbitrary-Rank Ablation (ARA), una tecnica de edicion de pesos que busca reducir la tasa de rechazo del modelo mediante una ablacion de rango 16 sobre las proyecciones de salida de atencion. Se ofrecen dos variantes: IQ3_S (3,5023 bits por peso, 11,43 GB) con ARA fusionado antes de la cuantizacion, e IQ2_S (2,7507 bits por peso, 8,98 GB) con ARA ajustado sobre el modelo ya cuantizado.

El modelo base es un transformer con mezcla de expertos (MoE) de aproximadamente 26.070 millones de parametros totales, con capacidad image-text-to-text. Esta distribucion resulta relevante porque permite ejecutar un modelo multimodal MoE de 26B en GPUs de consumo mediante cuantizacion extrema, a costa de una evaluacion cuantitativa del efecto de la ablacion que el propio autor reconoce como no medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,5023 bpw), IQ2_S (2,7507 bpw); tambien archivos Strata nativos y safetensors (layout gguf-blocks-v1) |
| Idiomas soportados | no disponible (la model card menciona pruebas puntuales en conversacion en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, Strata, safetensors (archivo contenedor del GGUF) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con componentes multimodales (pipeline image-text-to-text). Esta distribucion concreta no reentrena el modelo: parte del checkpoint oficial de Thinking Machines y aplica cuantizacion selectiva por tensor. El perfil IQ3_S contiene 704 tensores en el GGUF y el contenedor Strata preserva los 3.072 cuerpos de expertos del GGUF, con los tensores densos en formatos nativos BF16/F32.

El proceso de construccion difiere entre perfiles. En IQ3_S, la ablacion Heretic ARA (rango 16, 32 prompts de calibracion) se ajusta y fusiona en las proyecciones de salida de atencion de las 12 capas fisicas recurrentes (6 a 17) antes de convertir a BF16 GGUF y cuantizar con la asignacion IQ3_S y una matriz de importancia local. En IQ2_S, la matriz de importancia se calcula sobre el checkpoint original, se cuantiza con la asignacion IQ2_S y despues se ajusta ARA sobre el modelo cuantizado para las proyecciones de salida de atencion de las 24 capas fisicas, fusionando los cambios en el formato existente de cada tensor. La cuantizacion se realizo con llama.cpp b12855. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): identificacion de objetos en imagenes, segun las pruebas del autor.
- Razonamiento aritmetico simple, segun los spot checks reportados.
- Conversacion multilingue: se documenta una prueba en coreano, aunque no se declara la lista completa de idiomas.
- Explicacion de conceptos tecnicos (se cita el ejemplo de un ESC de dron).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: el modelo base figura como `thinkingmachines/Inkling-2-Mini`; no se detalla el mecanismo de etiquetas think en esta distribucion.
- Vision: requiere el shard separado Vision v2 en el runtime Strata; en las pruebas del autor la vision se ejecuto en CPU.

## Casos de uso

- Despliegue local de un modelo multimodal MoE de 26B en GPU de consumo: el perfil IQ2_S (8,98 GB) permite cargar el modelo en GPUs con 12-16 GB de VRAM, habilitando prototipado de asistentes visuales sin infraestructura de servidor.
- Asistencia conversacional con contexto visual: integracion en aplicaciones de chat que reciben capturas de pantalla o fotos y requieren descripcion o identificacion de elementos, usando el perfil IQ3_S para mayor fidelidad.
- Experimentacion en investigacion sobre edicion de pesos: la build sirve como caso de estudio reproducible de ablacion ARA y de asignacion de precision por tensor GSQ-RCO, comparando IQ3_S (ARA pre-cuantizacion) frente a IQ2_S (ARA post-cuantizacion).
- Educacion tecnica y demostraciones: explicaciones de conceptos de ingenieria (el autor cita el ejemplo del ESC de un dron) en entornos con hardware limitado.
- Evaluacion de robustez multilingue: pruebas de conversacion en idiomas distintos del ingles (coreano documentado) para estudiar el comportamiento de modelos cuantizados a muy baja precision.
- Inferencia con decodificacion especulativa: el modelo draft DFlash2 disponible como archivo separado permite montar pipelines de decodificacion especulativa en el runtime Strata.
- Pruebas de reduccion de rechazo: uso del perfil Heretic ARA para estudiar el efecto de la ablacion sobre la tasa de rechazo en aplicaciones de contenido legitimo que disparan filtros excesivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta spot checks cualitativos (conversacion en coreano, explicacion de un ESC de dron, aritmetica simple e identificacion de un cuadrado rojo en una imagen) ejecutados en una RTX 5090 Laptop con el runner Strata Inkling 0.1.71. El autor indica explicitamente que la evaluacion cuantitativa de la tasa de rechazo "remains unmeasured".

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9 GB para IQ2_S y 11,5 GB para IQ3_S, mas overhead de contexto KV y, en su caso, el shard Vision v2.
- GPU validadas por el autor: RTX 5090 Laptop GPU con el runner Strata Inkling 0.1.71.
- GPU de consumo compatibles por tamano: RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB), RTX 4060 Ti 16 GB; IQ2_S podria caber en GPUs de 12 GB con contexto reducido.
- Despliegue: llama.cpp (cuantizacion realizada con b12855), runtime Strata (con `--layer-split off` para el loader compatible con GGUF_RAW), y cualquier frontend compatible con GGUF; la model card no menciona vLLM, TGI ni Ollama.
- Vision: en el runtime Strata se adjunta el shard Vision v2 como archivo separado; en las pruebas del autor se ejecuto en CPU.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini GSQ-RCO Heretic ARA (esta ficha) | 26,07 B (MoE) | no disponible | IQ2_S / IQ3_S, Strata | Apache 2.0 | Multimodal, ARA para reduccion de rechazo |
| Inkling-2-Mini (Thinking Machines, original) | 26,07 B (MoE) | no disponible | BF16 nativo | Apache 2.0 | Sin edicion de pesos; mayor huella de memoria |
| ISTA-DASLab Inkling-2-Mini-GSQ-RCO-GGUF | 26,07 B (MoE) | no disponible | GSQ-RCO (asignacion por tensor) | Apache 2.0 | Misma asignacion de precision, sin ARA |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La reduccion de rechazo por ARA no ha sido evaluada cuantitativamente; el efecto real sobre la tasa de rechazo es desconocido.
- La cuantizacion a 2,7507 bpw (IQ2_S) implica perdida de calidad significativa frente al BF16 original; no hay benchmarks que cuantifiquen esa degradacion.
- La edicion Heretic ARA modifica el comportamiento del modelo de forma no trivial y puede afectar a la coherencia o seguridad en dominios sensibles.
- No se declara la lista de idiomas soportados; el soporte multilingue solo esta documentado de forma anecdótica.
- Longitud de contexto y numero de parametros activos no disponibles, lo que dificulta planificar el consumo de memoria KV.
- La vision requiere un shard separado (Vision v2) y en las pruebas del autor se ejecuto en CPU, lo que limita el throughput multimodal.
- El modelo base es de noviembre de 2026 y la build se publico el mismo dia; el ecosistema de herramientas (Strata, DFlash2) es reciente y poco contrastado.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de pesos modificados conviene verificar las obligaciones de atribucion respecto al modelo base y a las asignaciones de DASLab.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RoundRobin237/Inkling-2-Mini-GSQ-RCO-Heretic-ARA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint base (revision): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Asignaciones GSQ-RCO de ISTA DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Revision de asignaciones: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF/tree/f0da1097633dd7c2f5733e4077cff861be122245
- Heretic (herramienta ARA): https://github.com/p-e-w/heretic
- Strata (runtime): https://github.com/Niko1221/Strata
- Vision v2 (shard): https://huggingface.co/strata-engine/Inkling-2-Mini-Strata/blob/5623ceb47d7a01db827460ce1c23e7818a75661b/Inkling-2-Mini-Vision-v2.strata
- DFlash2 (modelo draft): https://huggingface.co/strata-engine/Inkling-2-Mini-DFlash2
- Licencia: https://huggingface.co/RoundRobin237/Inkling-2-Mini-GSQ-RCO-Heretic-ARA/blob/main/LICENSE
