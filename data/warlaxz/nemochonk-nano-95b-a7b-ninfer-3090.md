# WarlaxZ/NemoChonk-Nano-95B-A7B-NInfer-3090

## Resumen

NemoChonk-Nano-95B-A7B-NInfer-3090 es una conversion del checkpoint oficial MXFP4 de Mistral del modelo NemoChonk-Nano-95B-A7B (Mistral 5 Nano Preview), un modelo de mezcla de expertos (MoE) de 95.200 millones de parametros totales con 6.700 millones activos por token. El artefacto lo publica el usuario WarlaxZ dentro del ecosistema del motor NInfer (repositorio ashalliants/ninfer-3090), y su proposito es ejecutar el modelo que Mistral dimensiona para una H100 en una unica NVIDIA RTX 3090 de 24 GB manteniendo los pesos densos en la tarjeta y transmitiendo los expertos enrutados desde RAM y disco.

La relevancia practica reside en que la conversion es sin perdida: no se recuantiza ningun valor, los expertos conservan sus bytes MXFP4 originales (codigos E2M1 con una escala E8M0 por cada 32 valores), las capas lineales MXFP8 se almacenan como FP8 E4M3 codificado cada 32 valores y el resto se copia tal cual en BF16 o FP32. El formato nativo es `.ninfer`, con dos ficheros que suman 59,8 GB en repositorio, y el modelo es solo de texto (sin codificador de vision).

El proyecto esta en estado de preview: soporta hasta ocho peticiones concurrentes (cuatro por defecto), usa decodificacion especulativa con la propia capa MTP cuando se sirve una peticion cada vez y emplea el tokenizer Tekken de Mistral junto a su plantilla de chat con etiquetas think, `[TOOL_CALLS]` y esfuerzo de razonamiento bajo, alto o maximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con mixers Gated DeltaProduct, 28 capas MoE de 512 expertos y proyecciones de atencion dispersa MXFP8; pesos del modelo base mistralai/NemoChonk-Nano-95B-A7B |
| Parametros totales | 95,2 mil millones (95.2B) |
| Parametros activos | 6,7 mil millones (6.7B) por token |
| Longitud de contexto | 32.768 tokens por carril en la configuracion medida (cuatro carriles) |
| Tipos de cuantizacion | MXFP4 (E2M1 con escala E8M0 por cada 32 valores) para expertos enrutados; FP8 E4M3 (escala por 32 valores) para lineales MXFP8; BF16 o FP32 para el resto. Conversion sin recuantizar |
| Idiomas soportados | no disponible (no se declaran idiomas; la model card indica texto y el tokenizer Tekken) |
| Licencia | mistral-5-ecosystem-open-weight-license (MN, `license: other`, LICENSE.md del repositorio) |
| Formato de pesos | `.ninfer` (dos ficheros: `nemochonk-mxfp4.ninfer` de 32.000.000.000 bytes y `nemochonk-mxfp4.ninfer.part-0001` de 27.800.478.464 bytes). No es Transformers, Safetensors ni GGUF |
| Tamano del repositorio | 59,8 GB |
| Libreria de inferencia | ninfer (motor NInfer con soporte NemoChonk) |
| Capacidad multimodal | No; el codificador de vision no esta incluido |
| Conexiones concurrentes | Hasta 8 por defecto 4, de una en una en modo conjetura MTP |

## Arquitectura y entrenamiento

El modelo base es una MoE de 95.2B parametros con 6.7B activos. Segun la model card, Mistral almacena los expertos enrutados en MXFP4 (codigos E2M1 y una escala E8M0 cada 32 valores), de los cuales hay 28 capas MoE con 512 expertos cada una, ademas de los del de la capa MTP. Las proyecturas de atencion dispersa, la query del indexador y las FFN densas y compartidas son lineales MXFP8, con pesos maestros BF16 y escala que el modelo ejecuta codificados en FP8 E4M3 cada 32 valores. El resto de componentes (mixers Gated DeltaProduct, router, proyecciones latentes, normas, embedding y head) se copian en BF16 o FP32.

El proceso de conversion del checkpoint oficial a `.ninfer` no recuantiza: los tests del conversor comparan el artefacto real con el origen byte a byte. La capa MTP del modelo se utiliza para decodificacion especulativa en modo de una peticion por vez. Los recursos incluyen el tokenizer Tekken and the plantilla de chat de Mistral 5 con etiquetas think, `[TOOL_CALLS]` y razonamiento por niveles low/high/max. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en un solo dominio de texto (sin vision).
- Modo de razonamiento configurable con esfuerzo bajo, alto o maximo mediante la plantilla de Mistral 5 (etiquetas think).
- Llamada a herramientas (tool calling) mediante la plantilla `[TOOL_CALLS]`.
- Servicio concurrente de hasta ocho peticiones simultaneas (cuatro por defecto).
- Decodificacion especulativa con la propia capa MTP cuando `NINFER_CONCURRENCY=1`, con mayor rendimiento (71,0 tok/s de media frente a 64,1-64,2 sin conjetura).
- Carga por bloques del modelo con expertos enrutados en VRAM, RAM o lectura desde el fichero (modos de residencia parcial).
- Multilingue: no disponible (no se declaran idiomas soportados en la informacion).

## Casos de uso

- Asistente conversacional autoalojado en una estacion con RTX 3090: el modelo responde una peticion cada vez con ~62 tok/s y TTFT de 0,2-0,6 s en prompts cortos, con una calidad prefijada por el prompt de chat. Encaja para uso individual o prototipado.
- Servicio multiusuario ligero: con la configuracion de cuatro carriles y 32.768 tokens de contexto, aguanta cuatro preguntas simultaneas a ~26,3-26,4 tok/s cada una y 105,7 tok/s totales, util para un pequeno equipo interno.
- Agentes de razonamiento con tool calling: gracias al soporte `[TOOL_CALLS]` y a los niveles de esfuerzo de razonamiento, puede orquestar llamadas a APIs y pasos de varios turnos, siempre que se gestionen con una cola que respete los limites de concurrencia.
- Evaluacion e investigacion de despliegue de MoE en consumer GPU: el artefacto y las notas de rendimiento del repositorio permiten medir el efecto de la residencia de expertos (64 GB de RAM frente a 40 GB) sobre el rendimiento, sin recuantizar el modelo.
- Generacion de codigo o documentacion tecnica en lote local: para tareas de resumen y redaccion en entornos con requisitos de privacidad, el texto generado permanece en la maquina al no requerir conexion.
- Pruebas de licencia y cumplimiento: util a los equipos que quieren evaluar el ecosistema de pesos abiertos de Mistral 5 en hardware no enterprise, verificando las restricciones de la mistral-5-ecosystem-open-weight-license.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor se refieren a rendimiento de inferencia, no a calidad de modelo. Entorno: una RTX 3090 (limite 315 W, PCIe 4.0 x16, `sm_86`), Windows 11 nativo, 64 GB de RAM, ficheros en NVMe, servidor `run.bat nemochonk` con cuatro carriles y 32.768 tokens de contexto cada uno, decodificacion greedy, respuestas de 400 tokens, dos sesiones nuevas y sin throttling termico.

| Configuracion | tok/s |
|---|---:|
| Un flujo | 62,2 (rango 61,7-62,2; 65,1-65,6 en decodificacion de la respuesta de 400 tokens) |
| Cuatro preguntas distintas a la vez (total) | 105,7 (rango 105,3-105,7; 26,3-26,4 cada una) |
| Una peticion cada vez (`NINFER_CONCURRENCY=1`), media de ocho respuestas | 71,0 (69,2-71,0; 65-86 segun la respuesta; 64,1-64,2 sin decodificacion especulativa) |

TTFT: 0,2-0,6 s con prompt corto. Con los cuatro flujos, 4.469 expertos enrutados quedaron en cache de VRAM (~13 GiB) y los 44,6 GiB restantes de expertos en RAM fijada. Con dos peticiones o mas se precargan los expertos que el siguiente bloque probablemente enrute.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: inferior a 24 GB. En la configuracion del autor, ~6,1 GB de pesos densos en la GPU mas ~13 GiB de expertos en cache, con la embedding de 1,5 GiB en RAM fijada, ademas del estado de atencion y area de trabajo.
- Banco de pruebas recomendado: una RTX 3090 (24 GB, `sm_86`). El modelo base esta dimensionado por Mistral para una H100; con este artefacto puede correr en consumer GPU de 24 GB.
- RAM: 64 GB con ~50 GiB libres al arrancar para las cifras anteriores; con ~45 GiB libres algunos expertos viven solo en VRAM, a la misma velocidad; con ~40 GiB libres cada experto esta en VRAM o en RAM y baja a 37 tok/s (un flujo) y 50 tok/s (cuatro). Con menos memoria entra en residencia parcial o, si no puede fijar ~3,3 GiB de margen, lee todos los expertos con una cache de RAM fijada de 8 GiB por defecto (`--expert-cache-mib`), viable en una maquina de 32 GB.
- Disco: 55,7 GiB para los dos ficheros del artefacto; se recomienda NVMe.
- Opciones de despliegue: solo servidor NInfer de ashalliants/ninfer-3090 con soporte NemoChonk (el ejecutable rechaza el artefacto si carece de soporte). No hay versiones GGUF, Safetensors ni integracion con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 62,2 tok/s por flujo, 105,7 tok/s agregados con cuatro flujos y 71,0 tok/s en modo secuencial con decodificacion especulativa; TTFT 0,2-0,6 s.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WarlaxZ/NemoChonk-Nano-95B-A7B-NInfer-3090 | 95,2B / 6,7B | 32.768 tokens por carril en la configuracion medida | 62,2 tok/s (un flujo), 105,7 tok/s (cuatro) en RTX 3090 | mistral-5-ecosystem-open-weight-license | Hugging Face, 375 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B (modelo base) | 95,2B / 6,7B | no disponible | Orientado a una H100 por Mistral | mistral-5-ecosystem-open-weight-license | Checkpoint original de Mistral en Hugging Face |
| NemoChonk-Nano-95B-A7B-NInfer-3090 en transformadores/GGUF | no disponible | no disponible | no disponible | no disponible | No existe version publicada en la informacion disponible |

No hay modelos comparables adicionales con datos en la informacion proporcionada. Frente al modelo base, la diferencia clave del artefacto es el formato `.ninfer` y la gestion de residencia de expertos para una sola GPU de consumo.

## Limitaciones y advertencias

- Formato propietario: los ficheros `.ninfer` no son un checkpoint de Transformers, Safetensors ni GGUF, y los executables de NInfer sin soporte NemoChonk los rechazan al arranque. No se puede usar en vLLM, llama.cpp, Ollama o TGI.
- Estado preview: soporte NemoChonk nuevo, hasta ocho peticiones simultaneas (cuatro por defecto) y solo texto; no se ha validado en otros tamaños de contexto distintos de los 32.768 tokens por carril de la configuracion medida.
- Sin benchmarks de calidad publicados: no hay datos de MMLU, HumanEval, GSM8K ni similares en la informacion disponible; la calidad de respuesta es la del modelo base y no ha sido verificada en esta ficha.
- Sin codificador de vision: no puede procesar imagenes.
- Idiomas no declarados: no se especifica que lenguas tiene soportadas ni la calidad por idioma.
- Riesgo de alucinacion: como en todo LLM de texto, no hay mitigacion documentada; en produccion conviene validar salidas y prestar atencion al nivel de esfuerzo de razonamiento.
- Restricciones de licencia: la mistral-5-ecosystem-open-weight-license es una licencia `other` con terminos propios; antes de uso comercial hay que leer LICENSE.md del repositorio y comprobar si impone condiciones sobre el peso o el despliegue.
- Presion de memoria: el rendimiento depende criticamente de la RAM libre. Con menos de ~40 GiB el modo de residencia parcial degrada el rendimiento (37 tok/s en un flujo, 50 en cuatro), y la precarga de expertos solo ocurre con dos o mas peticiones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Advertencia de mantenimiento: el motor y el conversor se mantienen en el repositorio ashalliants/ninfer-3090; las actualizaciones del artefacto dependen de ese proyecto, no de Mistral.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WarlaxZ/NemoChonk-Nano-95B-A7B-NInfer-3090
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B
- Motor NInfer para RTX 3090: https://github.com/ashalliants/ninfer-3090
- Notas de rendimiento y registro de mediciones: https://github.com/ashalliants/ninfer-3090/blob/master/docs/performance/measurement-log.md#rtx-3090-sm_86-nemochonk-nano-95b-a7b-2026-12-22
- Releases del motor: https://github.com/ashalliants/ninfer-3090/releases/latest
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/WarlaxZ/NemoChonk-Nano-95B-A7B-NInfer-3090/blob/main/LICENSE.md
