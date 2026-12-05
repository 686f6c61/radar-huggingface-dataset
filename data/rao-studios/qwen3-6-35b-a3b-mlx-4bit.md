# rao-studios/Qwen3.6-35B-A3B-mlx-4bit

## Resumen

Qwen3.6-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.107.181.936 parametros totales y un diseno que activa un subconjunto de ellos por token (la nomenclatura A3B sugiere del orden de 3.000 millones de parametros activos, aunque el dato exacto no esta disponible en la informacion proporcionada). El repositorio aqui descrito, rao-studios/Qwen3.6-35B-A3B-mlx-4bit, es un espejo byte a byte de la conversion a MLX en 4 bits publicada por mlx-community, mantenido por Rao Studios para que sus aplicaciones Craft y Adverb descarguen siempre los mismos pesos desde un repositorio bajo su control.

El modelo resuelve tareas de generacion de texto, razonamiento, codigo y comprension de imagen y texto (el pipeline declarado es image-text-to-text), con una ventana de contexto de 262.144 tokens. Su relevancia practica radica en que, cuantizado a 4 bits con tamano de grupo 64, ocupa 20,4 GB en safetensors, lo que lo hace viable en equipos Apple Silicon de 32 a 48 GB de memoria unificada, un segmento donde pocos modelos MoE de este tamano caben con contexto largo.

Esta ficha se centra en el artefacto publicado por Rao Studios: una conversion MLX de 4 bits, con licencia Apache 2.0, pensada para ejecutarse en local con la libreria mlx-lm. No se ha reentrenado ni recuantizado nada respecto al repositorio de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE), 40 capas |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B, sin confirmacion en la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4 bits, tamano de grupo 64 (unica variante en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 ficheros, 2.090 tensores), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura declarada en config.json es qwen3_5_moe, una red de mezcla de expertos de 40 capas. El repositorio incluye un procesador de imagen y video (preprocessor_config.json, video_preprocessor_config.json, processor_config.json), coherente con el pipeline image-text-to-text, de modo que el modelo acepta entradas multimodales ademas de texto. El tokenizador ocupa 19,98 MB y el vocabulario 6,72 MB, lo que apunta a un vocabulario amplio, habitual en modelos multilingues de la familia Qwen.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO u otras) en la informacion proporcionada. El unico detalle tecnico verificable sobre el artefacto es el proceso de cuantizacion: conversion a MLX en 4 bits con grupo de 64, que reduce los pesos a 20,4 GB. La model card menciona que el modelo "piensa antes de responder", lo que implica un modo de razonamiento con etiquetas think, pero no se detalla el mecanismo de decodificacion ni si emplea decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de pensamiento previo a la respuesta (etiquetas think).
- Generacion de codigo: la model card lo describe como el escritor mas rapido entre los modelos de Craft y lo usa para construir una app de iPhone completa desde una carpeta vacia en un solo turno.
- Planificacion y orquestacion de agentes: en Craft coordina quince agentes especializados en orden (proyecto, diseno, marca, cliente tipado, mundo simulado, kits de pantalla, navegacion, tests y capturas).
- Entrada multimodal de imagen y texto, y soporte de video segun los ficheros de preprocesado incluidos.
- Escritura de HTML, CSS y lineas de tiempo deterministas, con generacion de pies de foto, guiones de voz en off y traducciones (caso Adverb).
- Lectura de hojas de contacto (contact sheets) de paginas generadas para evaluar y corregir el resultado.
- Contexto largo de 262.144 tokens, adecuado para indexar proyectos completos o conversaciones extensas.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible el listado de idiomas.

## Casos de uso

- Desarrollo de aplicaciones completo en local: el modelo planifica y ejecuta la construccion de una app desde cero, encadenando agentes para generar proyecto, interfaz, navegacion y tests. Es adecuado por su capacidad de razonamiento multi-paso y su contexto de 262.144 tokens, que permite mantener el indice del proyecto en la ventana.
- Asistente de programacion en el escritorio: integrado en Craft sobre un Mac de 48 GB, escribe codigo con el indice del proyecto en memoria y sin salir de la maquina, lo que evita enviar codigo propietario a servicios externos.
- Generacion de contenido para redes sociales: Adverb lo emplea para planificar un mes de publicaciones y redactar cada pagina diaria en HTML y CSS, con pies de foto, guion de voz en off y traducciones, todo en local.
- Revision automatica de interfaces: el modelo lee la hoja de contacto de cada pagina generada y senala que corregir, un bucle de critica visual que aprovecha la entrada image-text-to-text.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede resumir, extraer y responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Prototipado rapido de interfaces: generar maquetas funcionales en HTML y CSS a partir de una descripcion, utiles para validar diseno antes de invertir en implementacion.
- Automatizacion de pruebas y capturas: dentro del flujo de Craft, el modelo dispara la construccion, ejecuta los tests y toma capturas de pantalla de cada pantalla en modo claro y oscuro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una comparacion cualitativa: en dos ejecuciones medidas, la app construida por el flujo de Craft paso sus tests y las 62 pantallas de la app original coincidieron en modo claro y oscuro, con una calidad que la card equipara a la de Claude Opus en la misma app. Esos ensayos se realizaron con Qwopus 3.5 122B sobre un M4 Max de 128 GB, no con este modelo, por lo que no constituyen una medida de rendimiento de este artefacto.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 20,4 GB; con cache KV para contexto largo la huella crece de forma apreciable, por lo que se recomienda reservar margen adicional.
- Craft recomienda este modelo para un Mac con 48 GB y lo ofrece desde 32 GB de memoria unificada.
- Al ser una conversion MLX, esta pensado para Apple Silicon (series M1, M2, M3, M4 y posteriores); no es un artefacto para GPU NVIDIA ni para CUDA.
- Despliegue mediante mlx-lm: `pip install mlx-lm` y `mlx_lm.generate --model rao-studios/Qwen3.6-35B-A3B-mlx-4bit --prompt "..."`.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card lo describe como el escritor mas rapido entre los modelos de Craft, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rao-studios/Qwen3.6-35B-A3B-mlx-4bit (este) | 35,1B totales, activos no disponibles | 262.144 | 4 bits, grupo 64, MLX | Apache 2.0 | Hugging Face, espejo de mlx-community |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35,1B totales | 262.144 | 4 bits, MLX | Apache 2.0 | Hugging Face (origen de este espejo) |
| Qwen/Qwen3.6-35B-A3B | 35,1B totales | 262.144 | pesos originales | Apache 2.0 | Hugging Face |
| Qwopus 3.5 122B | no disponible | no disponible | no disponible | no disponible | citado en la model card de Craft, sin datos tecnicos |

Las tres primeras filas corresponden a la misma familia de pesos en distintos formatos, por lo que la comparacion relevante es de empaquetado y no de capacidad. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: los pesos, tokenizador, plantilla de chat y configuracion son identicos al repositorio mlx-community en el commit 38740b847e4cb78f352aba30aa41c76e08e6eb46; solo se anadieron la model card y la licencia.
- Solo funciona con MLX en Apple Silicon; no es utilizable en GPUs NVIDIA ni en entornos CUDA sin reconvertir los pesos.
- La cuantizacion a 4 bits introduce perdida de precision respecto a los pesos originales; no se han publicado evaluaciones del degradado en este artefacto.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas de codigo y de critica visual donde el modelo debe verificar su propio resultado.
- No se dispone de informacion sobre sesgos, composicion del dataset ni evaluaciones de seguridad del modelo base.
- El listado de idiomas soportados no esta disponible, por lo que no se puede garantizar calidad en castellano sin evaluacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el espejo no anade garantias del autor original; conviene revisar la licencia en el repositorio Qwen original.
- El proceso de seguridad del espejo verifico que todos los ficheros son safetensors con dtypes conocidos, sin pickle ni codigo remoto (sin auto_map), y que cada SHA-256 coincide con el registrado por el Hub.
- El rendimiento citado en la model card (construccion de una app completa con 62 pantallas coincidentes) se midio con otro modelo, Qwopus 3.5 122B, no con este.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/rao-studios/Qwen3.6-35B-A3B-mlx-4bit
- Modelo base en MLX: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Aplicacion Craft: https://craft.rao.nyc
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
