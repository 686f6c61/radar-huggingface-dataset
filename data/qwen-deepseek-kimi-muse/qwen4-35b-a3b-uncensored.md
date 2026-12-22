# qwen-deepseek-kimi-muse/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una ficha publicada en Hugging Face por el usuario qwen-deepseek-kimi-muse que se presenta como un ajuste fino sin censura (uncensored) del modelo base Qwen/Qwen3-Next-80B-A3B-Instruct. Segun la model card, se trata de un modelo de arquitectura Qwen con mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, orientado a generacion de texto, chat e instrucciones.

La relevancia de esta publicacion es muy limitada: la propia model card indica que es una pagina de prueba creada para verificar la publicacion en Hugging Face y que los pesos aun no se han subido. El repositorio registra cero descargas y cero "likes", y no incluye informacion sobre datos de entrenamiento, proceso de ajuste, benchmarks ni configuracion de cuantizacion.

Ademas, existe una incoherencia entre el nombre del modelo (35B-A3B) y el modelo base declarado (Qwen3-Next-80B-A3B-Instruct, de 80.000 millones de parametros totales), lo que impide confirmar el tamano real de los pesos que se publicarian. Toda evaluacion tecnica debe considerarse provisional hasta que el autor publique los artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la model card ("arquitectura Qwen") |
| Parametros totales | 35B segun el nombre y la model card; el modelo base declarado es de 80B (dato contradictorio) |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (los pesos no estan subidos) |

## Arquitectura y entrenamiento

La model card describe un modelo basado en la arquitectura Qwen con mezcla de expertos, 35.000 millones de parametros totales y unos 3.000 millones activos por token. El campo `base_model` del repositorio apunta a Qwen/Qwen3-Next-80B-A3B-Instruct, etiquetado como finetune, lo que sugiere un ajuste sobre ese modelo, pero la discrepancia entre 35B y 80B no se explica en la documentacion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre el procedimiento concreto de "uncensoring" aplicado. Tampoco se documentan innovaciones tecnicas propias. La model card indica explicitamente que se trata de una pagina de prueba y que la descripcion se completara tras la subida de los archivos.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat, segun los tags del repositorio (chat, instruct, text-generation).
- Seguimiento de instrucciones, segun la model card ("soporta dialogos y tareas de instruccion").
- Respuestas sin filtros de censura, segun la denominacion "uncensored" y el tag correspondiente.
- Idiomas: ingles y ruso, segun el campo `language` del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible; el pipeline declarado es text-generation.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Prototipado de chatbots en ingles y ruso: el modelo se declara para chat e instrucciones, por lo que podria emplearse en pruebas de conversacion multi-turno, aunque la ausencia de pesos publicados impide validarlo.
- Investigacion sobre alineacion y censura: al etiquetarse como "uncensored", puede servir como objeto de estudio para comparar el comportamiento de un modelo ajustado frente a su base alineada, siempre que se publiquen los pesos.
- Evaluacion de seguridad de modelos abiertos: util para equipos de red teaming que analicen la facilidad con la que un ajuste elimina rechazos, si el modelo llega a estar disponible.
- Generacion de texto creativo sin restricciones tematicas: escenario habitual de los modelos uncensored, aplicable a ficcion o guiones, con la advertencia de que no hay evidencia de calidad al no existir benchmarks.
- Experimentos academicos de fine-tuning sobre MoE: la arquitectura MoE con ~3B activos resulta atractiva en teoria para entornos con VRAM limitada, pero no puede confirmarse sin los pesos.
- Integracion en pipelines de generacion de texto mediante `transformers`: la model card incluye un ejemplo con `AutoModelForCausalLM` y `AutoTokenizer`, aunque el codigo no es ejecutable mientras los archivos no existan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia teorica, un modelo MoE de 35B totales y ~3B activos requeriria cargar todos los pesos en memoria (del orden de 70 GB en FP16 o ~20 GB en cuantizacion de 4 bits), pero no se confirma el tamano real de los pesos.
- GPU recomendadas: no disponible. Por tamano teorico, encajaria en A100 80 GB, H100 o configuraciones multi-GPU; no hay datos del autor.
- Cabe en GPU de consumo: no confirmable; con cuantizacion agresiva podria ser posible en GPUs de 24 GB (RTX 3090/4090), pero es una estimacion no verificada.
- Opciones de despliegue: no disponible. La model card solo muestra un ejemplo con `transformers`; no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos (segun model card; base declarado 80B) | No disponible | Apache 2.0 | Pesos no publicados (pagina de prueba) |
| Qwen/Qwen3-Next-80B-A3B-Instruct | 80B totales / 3B activos | No disponible en la informacion | Apache 2.0 (segun el repositorio) | Publicado en Hugging Face |
| Otros ajustes "uncensored" de Qwen | No disponible | No disponible | Variable | No disponible |

La unica comparacion fiable es con el modelo base declarado, Qwen/Qwen3-Next-80B-A3B-Instruct, que si esta publicado y documentado. Frente a el, esta ficha no aporta datos de rendimiento, contexto ni proceso de ajuste, y ademas difiere en el numero de parametros declarado en el nombre.

## Limitaciones y advertencias

- Los pesos no estan subidos: la model card lo declara como pagina de prueba, por lo que el modelo no es usable.
- Incoherencia de tamano: el nombre indica 35B-A3B pero el modelo base declarado es de 80B-A3B; no se aclara si es un recorte, un error de nomenclatura o un ajuste parcial.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones.
- Sesgos conocidos: no documentados. Un ajuste "uncensored" suele aumentar el riesgo de generar contenido danino, sesgado o ilegal, y aqui no se describe ningun mecanismo de mitigacion.
- Cobertura idiomatica limitada: solo ingles y ruso; no se declara soporte de castellano.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin censura recae en el desplegador.
- Repositorio sin traccion: cero descargas y cero "likes", sin historial ni comunidad que respalde su calidad.
- Caveat de produccion: no debe considerarse para entornos productivos sin pesos verificados, evaluaciones de seguridad y pruebas de rendimiento propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwen-deepseek-kimi-muse/Qwen4-35B-A3B-Uncensored
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
