# netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo Inkling 2 Mini, en su variante adaptada al DeepSeek Harness y publicada por el usuario netprojects. El modelo base es harness-hub/Inkling-2-Mini-dsh-adapted, a su vez una adaptacion del Inkling 2 Mini de Thinking Machines Lab fusionada con el adaptador del DeepSeek Harness. Esta version concreta elimina las capacidades de vision y los pesos de decodificacion especulativa, quedando como un modelo exclusivamente de texto pensado para ejecutarse en hardware Apple Silicon mediante la libreria MLX.

El modelo cuenta con 26.070.385.152 parametros totales (aproximadamente 26 mil millones) y un repositorio de 9,4 GB, lo que refleja la compresion agresiva a 2 bits. La licencia es Apache 2.0. La model card indica que el runner incluido supero una prueba local de continuacion de tool calling en dos turnos via API, aunque advierte explicitamente que el cliente DeepSeek Harness y la decodificacion especulativa no fueron probados.

Su relevancia radica en permitir desplegar un modelo de gran tamano en equipos con memoria unificada limitada, a costa de una perdida de precision significativa por la cuantizacion a 2 bits. Es una build orientada a experimentacion local y a pipelines de agentes en entornos Apple, no a produccion de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Inkling 2 Mini; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (LayerFit MLX); existen builds hermanas de 2.5, 3 y 4 bits y GGUF Q3_K_M, Q4_K_M y Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling 2 Mini (tipo de transformer, uso de MoE, atencion lineal u otras innovaciones). Lo que si se conoce es el proceso de esta build: parte de harness-hub/Inkling-2-Mini-dsh-adapted, una fusion del adaptador DeepSeek Harness sobre el Inkling 2 Mini de Thinking Machines Lab, y se cuantiza mediante la tecnica LayerFit a 2 bits en el formato MLX. En esta variante se han eliminado los pesos de vision y los pesos de decodificacion especulativa, dejando un modelo solo de texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El adaptador DeepSeek Harness sugiere un ajuste orientado a tareas de agente y uso de herramientas, pero no se aportan detalles tecnicos del mismo en la model card.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Tool calling / function calling: la model card indica que el runner incluido supero una prueba local de continuacion de tool calling en dos turnos via API.
- Integracion con el DeepSeek Harness mediante adaptador fusionado (no requiere adaptador separado).
- Ejecucion local en Apple Silicon a traves de MLX.
- Capacidades de vision: eliminadas en esta build.
- Decodificacion especulativa: pesos eliminados y no probada segun el autor.
- Razonamiento multi-step y agentes: presumiblemente soportado por el adaptador Harness, pero no certificado por el autor.
- Capacidades multilingues: no disponible.

## Casos de uso

- Experimentacion local en Mac: ejecutar un modelo de 26 mil millones de parametros en un equipo Apple Silicon con memoria unificada gracias a la cuantizacion a 2 bits y al runtime MLX.
- Pruebas de tool calling en agentes: validar flujos de llamada a funciones en dos turnos usando el runner serve_text.py incluido, como paso previo a desplegar la build de mayor precision.
- Desarrollo de prototipos de asistentes conversacionales: iterar rapidamente en local sin depender de GPUs dedicadas ni de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: contrastar esta build de 2 bits con las variantes de 2.5, 3 y 4 bits del mismo autor para medir el impacto de la compresion en calidad.
- Pipelines de CI para validacion de modelos: usar el runner local como smoke test automatico de continuidad de herramientas antes de promover a builds mayores.
- Investigacion sobre degradacion por cuantizacion extrema: estudiar como afecta la cuantizacion a 2 bits al comportamiento de un modelo de 26B en tareas de texto.
- Entornos con restricciones de memoria: desplegar generacion de texto en dispositivos donde una build de 4 bits no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 9,4 GB, por lo que se necesita al menos ese espacio de memoria unificada mas overhead del runtime MLX (estimacion practica en torno a 10-12 GB).
- Hardware objetivo: Apple Silicon (MLX). No esta pensado para GPUs CUDA.
- Cabe en consumer hardware Apple: si, en equipos con 16 GB de memoria unificada o superior, en funcion del contexto y del overhead.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, al ser formato MLX; para CUDA habria que usar las builds GGUF del mismo autor.
- Opciones de despliegue: MLX-VLM 0.8.2 con el runner serve_text.py incluido; alternativamente, las builds GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-dsh LayerFit MLX 2bit (este) | 26,07 B | 2 bits | no disponible | Apache 2.0 | safetensors MLX |
| Inkling-2-Mini-dsh LayerFit MLX 4bit | no disponible | 4 bits | no disponible | Apache 2.0 | safetensors MLX |
| Inkling-2-Mini-dsh GGUF Q4_K_M | no disponible | 4 bits (GGUF) | no disponible | Apache 2.0 | GGUF |
| Inkling 2 Mini (base, Thinking Machines Lab) | no disponible | BF16 presumible | no disponible | no disponible | no disponible |

Las builds hermanas del mismo autor permiten comparar el efecto de la cuantizacion (2, 2.5, 3 y 4 bits) sobre el mismo modelo base. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Cuantizacion a 2 bits: degradacion de calidad esperable frente a las builds de 3 o 4 bits; no recomendada para produccion de alta fidelidad.
- Vision eliminada: no apta para tareas multimodales.
- Decodificacion especulativa eliminada y no probada segun el autor.
- El cliente DeepSeek Harness no fue probado; solo se valido el runner local con una prueba de dos turnos.
- Los smoke tests locales no constituyen certificacion del cliente DeepSeek Harness.
- Idiomas soportados no documentados: riesgo de comportamiento deficiente fuera del ingles u otros idiomas no verificados.
- Riesgo de alucinacion inherente a modelos de lenguaje, agravado por la cuantizacion extrema.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base original de Thinking Machines Lab.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- Fecha de creacion futura en los metadatos (2026-12-09), lo que sugiere datos inconsistentes en el registro.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Build 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit
- Build 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit
- Build 2.5 bits con vision 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit
- Builds GGUF: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-GGUF
- Guia de ejecucion de Inkling: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md
- Comparativa de builds: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md#pick-a-build
