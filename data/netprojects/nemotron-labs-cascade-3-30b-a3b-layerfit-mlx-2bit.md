# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, preparada por NetProjects para ejecucion en Macs con Apple Silicon. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado por NVIDIA para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1M de tokens.

La relevancia de esta build concreta radica en que comprime el modelo hasta 11,5 GB mediante la receta LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos segun la importancia de cada entrada en texto de muestra. Los expertos se cuantizan a 2 bits, mientras que las capas de atencion, Mamba y expert compartido, asi como los embeddings y la capa de salida, se mantienen a 8 bits; routers y normalizaciones permanecen en BF16. Segun el autor, esto reduce la divergencia KL respecto al modelo original de 0,236 a 0,090 en respuestas propias y de 0,409 a 0,221 en documentos, en comparacion con un redondeo independiente por peso al mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts hibrida (tag `nemotron_h`, con capas Mamba y atencion; 23 capas de expertos con 128 expertos cada una) |
| Parametros totales | 30B (segun model card del modelo base) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits en expertos; 8 bits en atencion, Mamba, expert compartido, embeddings y capa de salida; BF16 en routers y normas (receta LayerFit v3) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | MLX safetensors (libreria `mlx`, `mlx-lm`) |
| Tamano del repositorio | 11,5 GB |
| Pico de memoria en pruebas del autor | 13,5 GB |
| Libreria de inferencia | mlx-lm (release estandar) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo base Cascade 3 es un transformer MoE hibrido que combina capas Mamba con capas de atencion y 23 capas de expertos, cada una con 128 expertos. De los 30B de parametros totales, aproximadamente 3B se activan por token, lo que reduce el coste computacional por token respecto a un modelo denso equivalente. NVIDIA lo diseno para tareas de programacion agentica, tool calling y razonamiento, con soporte de contexto de hasta 1M de tokens. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion LayerFit v3 es una innovacion de NetProjects sobre el modelo original: en lugar de redondear cada peso de forma independiente, busca el rango de redondeo de cada grupo de pesos usando la importancia de cada entrada en texto de muestra. Como Cascade 3 tiene 128 expertos por capa, cada experto se redondea sobre el texto que realmente se enruta hacia el y se conserva el redondeo mas cercano al original en texto retenido. El texto de calibracion mezcla respuestas propias del modelo, texto general, codigo y varios idiomas, incluido el conjunto de calibracion de oMLX (Apache-2.0). La receta completa esta en `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto conversacional y no conversacional.
- Razonamiento multi-paso (tag `reasoning`).
- Uso de herramientas y function calling (tag `tool-calling`; el autor indica que las llamadas a herramientas funcionan en esta build).
- Programacion agentica y flujos de agentes.
- Capacidades multilingues: la calibracion incluye varios idiomas, pero la lista oficial de idiomas soportados no esta disponible.
- Contexto largo de hasta 1M tokens.
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx-lm`.
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Asistente de programacion agentico en local: el modelo puede planificar y ejecutar llamadas a herramientas (edicion de ficheros, ejecucion de comandos) en un Mac con Apple Silicon, aprovechando el soporte de tool calling y el contexto de 1M tokens para mantener el estado de tareas largas.
- Atencion al cliente automatizada: con 1M tokens de ventana, el modelo puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar el contexto.
- Analisis de documentos largos en local: la ventana de 1M tokens permite resumir o consultar informes, expedientes o bases de codigo completas en una sola pasada, sin enviar datos a la nube.
- Razonamiento sobre codigo en pipelines de revision: el modelo puede revisar diffs y proponer cambios mediante function calling integrado en flujos de CI/CD locales, con la ventaja de que los datos no salen del equipo.
- Prototipado de agentes en equipos con Mac: desarrolladores que quieran probar arquitecturas de agentes con un MoE de 30B (3B activos) en un portatil de 18 GB de memoria unificada pueden hacerlo con esta build de 11,5 GB.
- Generacion de codigo asistida sin conexion: en entornos con requisitos de privacidad, el modelo puede generar y completar codigo en local gracias a su cuantizacion de 2 bits en expertos y 8 bits en capas criticas.
- Educacion e investigacion: permite experimentar con un MoE hibrido Mamba-atencion de NVIDIA en hardware de consumo Apple, util para estudiar el impacto de la cuantizacion agresiva en modelos MoE.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan esta build con otras cuantizaciones del mismo modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base en la informacion disponible; la unica metrica de calidad reportada es GSM8K con 50 preguntas y las metricas de fidelidad respecto al original.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| LayerFit 2,5-bit | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 | 15,4 GB |
| LayerFit TCQ 2,5-bit | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 | 13,5 GB |
| LayerFit 2-bit (esta build) | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 | 13,5 GB |
| Plain 2-bit, mismo tamano | 11,5 GB | 85,7% | 74,8% | 0,236 | 0,409 | 39/50 | 13,5 GB |

La build de 2 bits mantiene 47/50 en GSM8K frente a 39/50 de un redondeo plano de 2 bits al mismo tamano, con una divergencia KL de 0,090 frente a 0,236 en respuestas propias.

## Requisitos de hardware

- Memoria unificada estimada para inferencia: 13,5 GB de pico en las pruebas del autor; el repositorio ocupa 11,5 GB en disco.
- Hardware objetivo: Macs con Apple Silicon de 18 GB de memoria unificada o superior (la tabla del autor recomienda esta build para 18 GB).
- No esta disenada para GPUs NVIDIA/AMD: el formato es MLX y la libreria es `mlx-lm`, por lo que no se ejecuta en CUDA sin conversion previa.
- Opciones de despliegue: `mlx-lm` en su release estandar (sin `--trust-remote-code` para esta build); el autor ofrece tambien builds GGUF para llama.cpp en otro repositorio.
- Alternativas segun memoria del Mac: 2,5-bit (13,4 GB) para 24 GB con mas margen de contexto; 3-bit (15,2 GB) para 24 GB; 4-bit (18,9 GB) para 32 GB; 6-bit (26,2 GB) para 48 GB; 8-bit (33,6 GB) para 64 GB o mas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Para usuarios con GPU NVIDIA: el modelo base NVIDIA Nemotron-Labs-Cascade-3-30B-A3B y las builds GGUF de NetProjects son las rutas adecuadas, no esta build MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit (esta build) | 30B totales / ~3B activos | 1M tokens | MLX safetensors, 11,5 GB | openmdw-1.1 | Hugging Face (399 descargas) |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit | 30B totales / ~3B activos | 1M tokens | MLX safetensors, 13,4 GB | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit | 30B totales / ~3B activos | 1M tokens | MLX safetensors, 18,9 GB | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (NetProjects) | 30B totales / ~3B activos | 1M tokens | GGUF | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (modelo base NVIDIA) | 30B totales / ~3B activos | 1M tokens | Safetensors (formato original) | openmdw-1.1 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Qwen, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce perdida de fidelidad medible: 91,2% de coincidencia en el siguiente token en respuestas propias y 81,9% en documentos, con KL de 0,090 y 0,221 respectivamente. Para tareas sensibles a la precision, las builds de 3, 4 o 6 bits son mas recomendables.
- El modelo base es un MoE con 128 expertos por capa; la cuantizacion agresiva de expertos puede degradar mas las capacidades en dominios poco representados en el texto de calibracion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta build; como cualquier LLM, puede generar contenido incorrecto, especialmente a 2 bits.
- Idiomas soportados no documentados oficialmente; aunque la calibracion incluye varios idiomas, el rendimiento fuera del ingles no esta garantizado.
- Licencia openmdw-1.1 (etiquetada como `other` en Hugging Face): es necesario revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- Exclusiva para Apple Silicon con MLX; no es portable a CUDA sin conversion.
- El contexto de 1M tokens es una capacidad del modelo base; en la practica, con 18 GB de memoria unificada, el espacio disponible para la cache KV limita la longitud efectiva de contexto. El autor indica que la build de 2,5 bits deja mas margen de contexto en 24 GB.
- El recuento de parametros no esta verificado por Hugging Face; el tamano de pesos y la VRAM no deben inferirse a partir de el.
- LayerFit es una marca registrada de NetProjects y la receta de cuantizacion es especifica de este autor; otras builds (oQ8e, oQ6e, oQ4e, oQ3.5e) de terceros pueden comportarse de forma distinta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build LayerFit 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Build LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit TCQ 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build LayerFit TCQ 1,75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Catalogo de builds de NetProjects: https://huggingface.co/netprojects
- Build oQ8e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
