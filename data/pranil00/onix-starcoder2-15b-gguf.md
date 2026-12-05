# pranil00/ONIX-starcoder2-15b-GGUF

## Resumen

ONIX-starcoder2-15b-GGUF es una cuantizacion en formato GGUF del modelo base bigcode/starcoder2-15b, publicada por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales de StarCoder2-15B al formato GGUF con cuantizacion Q4_K_M, pensada para su uso con llama.cpp y Ollama en hardware de consumo. El modelo base StarCoder2-15B fue desarrollado por BigCode (colaboracion entre Hugging Face y ServiceNow), y esta version cuantizada hereda sus capacidades y su licencia Apache 2.0.

StarCoder2-15B es un modelo especializado en generacion de codigo, entrenado sobre mas de 4 billones de tokens de codigo fuente en mas de 600 lenguajes de programacion. Esta cuantizacion reduce el peso de los pesos de aproximadamente 32 GB en precision completa a 9,18 GB, lo que permite ejecutarlo en GPUs de consumo con 12-16 GB de VRAM o incluso en CPU con suficiente RAM. Es relevante para desarrolladores que quieren desplegar localmente un modelo de codigo de 15B parametros sin infraestructura de datacenter.

La ficha se centra en las caracteristicas de esta distribucion cuantizada concreta, tomando como referencia las especificaciones conocidas del modelo base StarCoder2-15B. Conviene senalar que la model card de esta publicacion es muy escueta y no aporta datos adicionales sobre el proceso de cuantizacion, los benchmarks o las limitaciones, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base StarCoder2-15B) |
| Parametros totales | 15.957.889.024 (~16B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en esta publicacion (el modelo base declara 16.384 tokens) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repo) |
| Idiomas soportados | No disponible (modelo orientado a codigo en mas de 600 lenguajes de programacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (9,18 GB en Q4_K_M); repo de 9,9 GB |
| Modelo base | bigcode/starcoder2-15b |
| Herramienta de conversion | llama.cpp (verificado por el autor) |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

El modelo base StarCoder2-15B es un transformer decoder-only con atencion por grupos (GQA), entrenado por BigCode sobre The Stack v2, un corpus de mas de 4 billones de tokens de codigo en mas de 600 lenguajes de programacion, complementado con datos de repositorios, issues y documentacion. El entrenamiento incluyo tecnicas de relleno de huecos (fill-in-the-middle) que permiten al modelo completar codigo entre prefijo y sufijo, y se aplicaron fases de alineacion para mejorar la utilidad en tareas de instrucciones.

Esta publicacion concreta no aporta informacion sobre el proceso de cuantizacion mas alla de indicar que se realizo con llama.cpp sobre Apple Silicon Metal y que los tensores fueron verificados. No se documentan calibraciones especificas, perdida de precision medida ni comparaciones con el modelo original en punto flotante. Tampoco se indica si se aplico alguna modificacion sobre los pesos originales aparte de la conversion de formato y la cuantizacion Q4_K_M.

## Capacidades

- Generacion y completado de codigo en mas de 600 lenguajes de programacion, con soporte nativo de fill-in-the-middle (FIM) heredado del modelo base.
- Razonamiento sobre codigo: explicacion de fragmentos, deteccion de errores, refactorizacion y generacion de tests.
- Generacion de documentacion tecnica y comentarios a partir de codigo fuente.
- Traduccion entre lenguajes de programacion y conversion de fragmentos entre paradigmas.
- Respuesta a instrucciones de programacion en lenguaje natural (el modelo base fue alineado para ello).
- No se documenta soporte de tool calling ni function calling nativo en esta publicacion.
- No se documenta soporte de vision, audio ni modo de razonamiento extendido (thinking).
- Capacidades multilingues en lenguaje natural: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en el editor: el modelo puede integrarse via llama.cpp u Ollama como backend local de un plugin de autocompletado, usando el formato FIM del modelo base para completar fragmentos entre prefijo y sufijo con baja latencia en GPU de consumo.
- Asistente de refactorizacion en local: al ejecutarse en una estacion de trabajo con una RTX 4090 o similar, permite reescribir funciones, renombrar simbolos y modernizar APIs sin enviar codigo propietario a servicios externos.
- Generacion de tests unitarios: dado un modulo, el modelo produce casos de prueba en el mismo lenguaje, util en pipelines de CI donde se quiera aumentar cobertura de forma automatizada.
- Documentacion automatica de repositorios: generacion de docstrings y comentarios a partir del codigo fuente, ejecutable por lotes sobre un repositorio completo con llama.cpp en CPU o GPU.
- Traduccion de codigo entre lenguajes: conversion de scripts legacy (por ejemplo, de Python 2 a Python 3 o de un lenguaje a otro) como primer borrador que el desarrollador revisa.
- Entornos con requisitos de privacidad o air-gapped: al ser un GGUF local de 9,18 GB, se puede desplegar en maquinas sin conexion, algo relevante en sector publico, sanidad o defensa donde no se permite enviar codigo a la nube.
- Prototipado educativo: uso en aulas o laboratorios con GPUs modestas (12-16 GB de VRAM) para experimentar con modelos de codigo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta cuantizacion no incluye metricas de evaluacion, ni comparaciones con el modelo base en punto flotante, ni mediciones de perplejidad tras la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-11 GB con Q4_K_M (pesos de 9,18 GB mas cache KV y overhead de llama.cpp). Con contexto largo la cache KV crece de forma apreciable.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB) y RTX 3090 (24 GB) para ejecucion comoda en GPU. En GPUs de 12 GB puede requerir offload parcial de capas a CPU.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas de VRAM en su totalidad; en 12 GB con offload parcial.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (`ollama run pranil00/ONIX-starcoder2-15b-GGUF`), y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de latencia en el hardware de cuantizacion (Apple Silicon Metal).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ONIX-starcoder2-15b-GGUF (esta ficha) | ~16B | No disponible (base: 16.384) | GGUF Q4_K_M | Apache 2.0 | Cuantizacion comunitaria de StarCoder2-15B |
| bigcode/starcoder2-15b | ~16B | 16.384 | safetensors | Apache 2.0 | Modelo original en punto flotante, referencia para comparar calidad |
| Qwen2.5-Coder-14B | ~14B | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa de codigo con contexto mayor y ecosistema de cuantizaciones amplio |
| CodeLlama-13B | ~13B | 16.384 | safetensors, GGUF | Llama 2 (uso comercial restringido) | Predecesor de la familia, licencia menos permisiva |

La comparacion de rendimiento en benchmarks no esta disponible en la informacion proporcionada. La eleccion entre esta cuantizacion y alternativas como Qwen2.5-Coder-14B dependera de la evaluacion practica en las tareas concretas del usuario, dado que no hay datos publicados para esta distribucion.

## Limitaciones y advertencias

- La model card es minima: no documenta el proceso de calibracion de la cuantizacion, la perdida de calidad respecto al modelo original ni pruebas de regresion. La calidad en Q4_K_M puede degradarse en tareas de razonamiento complejo o generacion de codigo muy largo.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar APIs inexistentes, imports incorrectos o fragmentos que compilan pero no hacen lo esperado. Requiere revision humana en produccion.
- Sesgos: el modelo base se entreno sobre codigo publico de GitHub, con los sesgos de representacion, estilo y licencia que ello implica; esta publicacion no documenta analisis de sesgos.
- Idiomas naturales: no se documenta que idiomas soporta; el foco del modelo base es codigo, no conversacion general.
- Contexto: la model card no declara la longitud de contexto efectiva de esta cuantizacion; conviene verificar en el runtime antes de usarla con prompts largos.
- Licencia Apache 2.0 permisiva para uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento (The Stack v2) para usos concretos.
- Publicacion de baja traccion (190 descargas, 0 likes) y autor comunitario sin historial verificable; no hay garantia de mantenimiento ni de soporte.
- No se documenta compatibilidad con tool calling ni con APIs de agentes; su uso como backend de agentes requeriria capas adicionales de orquestacion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/pranil00/ONIX-starcoder2-15b-GGUF
- Modelo base StarCoder2-15B: https://huggingface.co/bigcode/starcoder2-15b
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Paper de StarCoder2 (BigCode): https://arxiv.org/abs/2402.19173
- The Stack v2 (dataset de entrenamiento): https://huggingface.co/datasets/bigcode/the-stack-v2
