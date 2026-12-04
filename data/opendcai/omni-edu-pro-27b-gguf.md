# OpenDCAI/Omni-Edu-Pro-27B-GGUF

## Resumen

Omni-Edu-Pro-27B es un modelo multimodal (image-text-to-text) orientado al ambito educativo, desarrollado por OpenDCAI. Esta ficha cubre la version GGUF publicada por el mismo autor, convertida y cuantizada con llama.cpp a partir del modelo base OpenDCAI/Omni-Edu-Pro-27B. El modelo combina un backbone de lenguaje de aproximadamente 26.900 millones de parametros con un proyector visual (mmproj) que le permite procesar imagenes junto a texto, lo que lo hace adecuado para tareas como resolucion de problemas sobre enunciados escaneados, analisis de diagramas o asistencia educativa multimodal.

La relevancia de esta publicacion radica en su empaquetado: al distribuirse en GGUF con cuatro niveles de cuantizacion (BF16, Q8_0, Q6_K y Q4_K_M), permite ejecutar un modelo de ~27B con vision en hardware de consumo mediante llama.cpp, algo que con pesos safetensors en BF16 requeriria bastante mas VRAM. La licencia Apache 2.0 facilita su adopcion comercial y academica sin restricciones adicionales.

No obstante, la informacion publica disponible es escasa: la model card del repositorio GGUF se limita a instrucciones de descarga y ejecucion, sin detallar arquitectura interna, datos de entrenamiento, idiomas soportados ni resultados de benchmarks. Los datos tecnicos que se ofrecen a continuacion provienen de los metadatos del repositorio y de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; el ejemplo de la model card usa `-c 8192` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en `mmproj-OmniEdu-Pro-27B-F16.gguf` |

Detalle de los ficheros publicados:

| Fichero | Tamano | Tipo |
|---|---|---|
| OmniEdu-Pro-27B-BF16.gguf | 50,11 GiB | Sin cuantizar |
| OmniEdu-Pro-27B-Q8_0.gguf | 26,63 GiB | 8 bits |
| OmniEdu-Pro-27B-Q6_K.gguf | 20,57 GiB | 6 bits |
| OmniEdu-Pro-27B-Q4_K_M.gguf | 15,41 GiB | 4 bits mixta |
| mmproj-OmniEdu-Pro-27B-F16.gguf | no disponible | Proyector visual (compartido) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base OpenDCAI/Omni-Edu-Pro-27B. Por el pipeline declarado (image-text-to-text) y por la presencia de un fichero `mmproj` separado, se deduce una arquitectura multimodal compuesta por un modelo de lenguaje transformer y un proyector visual que inyecta representaciones de imagen en el espacio del lenguaje, siguiendo el patron habitual de llama.cpp para modelos con vision. El conteo real de parametros en safetensors (~26,9B) corresponde al backbone de lenguaje.

No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card del repositorio GGUF unicamente documenta el proceso de conversion y cuantizacion con llama.cpp a partir del modelo base, sin describir el entrenamiento original.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `conversational`).
- Comprension de imagenes combinadas con texto (image-text-to-text): el modelo acepta entradas visuales a traves del proyector `mmproj`.
- Orientacion educativa: por nombre y etiquetas, el modelo esta especializado en tareas del ambito educativo (explicaciones, resolucion de problemas, apoyo al estudio), aunque no se detallan capacidades concretas en la model card.
- Modo de razonamiento configurable: el ejemplo de ejecucion incluye el flag `--reasoning off`, lo que indica que el modelo soporta un modo de razonamiento que puede activarse o desactivarse.
- Compatible con endpoints estilo OpenAI (`endpoints_compatible`), lo que permite integrarlo con clientes como Cherry Studio apuntando a `http://127.0.0.1:8080/v1`.
- Soporte de tool calling, function calling, agentes multi-paso, audio o multilingueismo: no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria educativa multimodal: el modelo puede recibir la foto de un ejercicio (ecuacion, problema de fisica, diagrama) y generar una explicacion paso a paso, gracias a su pipeline image-text-to-text y al proyector visual incluido.
- Correccion automatica de deberes: integrado en una plataforma de aprendizaje, puede analizar imagenes de respuestas manuscritas o impresas y compararlas con la solucion esperada, ofreciendo retroalimentacion textual.
- Asistente de estudio conversacional en local: con la cuantizacion Q4_K_M (15,41 GiB) puede desplegarse en un equipo con GPU de consumo y ofrecer conversaciones multi-turno sin enviar datos de estudiantes a servicios externos.
- Generacion de material didactico: a partir de una imagen de referencia (grafico, mapa, esquema), el modelo puede redactar descripciones, preguntas de comprension o resumenes para materiales de clase.
- Soporte a docentes en la creacion de examenes: dado un temario o una imagen de apuntes, puede proponer preguntas y soluciones, reduciendo el tiempo de preparacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en infraestructura propia y bajo licencia Apache 2.0, encaja en instituciones educativas que necesitan confidencialidad y libertad de uso comercial.
- Prototipado rapido de aplicaciones de vision-lenguaje: el formato GGUF y la compatibilidad con la API de OpenAI facilitan integrar el modelo en demos y pipelines existentes sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto y proyector visual):
  - Q4_K_M: ~15,4 GiB de pesos; en la practica, ~17-19 GiB con contexto de 8K.
  - Q6_K: ~20,6 GiB de pesos; ~22-24 GiB con contexto.
  - Q8_0: ~26,6 GiB de pesos; ~29-31 GiB con contexto.
  - BF16: ~50,1 GiB de pesos; requiere ~52-55 GiB.
- GPU recomendadas:
  - Q4_K_M: RTX 4090 (24 GB), RTX 3090 (24 GB) o A6000 (48 GB).
  - Q6_K: A6000, L40S (48 GB) o RTX 4090 con offload parcial a CPU.
  - Q8_0 y BF16: A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en Q4_K_M con 24 GB de VRAM; en Q6_K es ajustado y puede requerir offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de API compatible con OpenAI; clientes como Cherry Studio. No se documenta soporte de vLLM o TGI para esta version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables en la informacion proporcionada. A modo orientativo, se comparan caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Omni-Edu-Pro-27B (GGUF) | ~26,9B | no disponible | Si (image-text-to-text) | Apache 2.0 | GGUF |
| Qwen2.5-VL-32B | ~32B | no disponible en esta ficha | Si | Apache 2.0 (segun publicacion del autor) | safetensors, GGUF |
| Gemma 3 27B | ~27B | no disponible en esta ficha | Si | Terminos propios de Google | safetensors, GGUF |

La comparacion de rendimiento entre estos modelos no puede establecerse con la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo entrenado sobre datos web es probable que herede sesgos presentes en ellos; no hay evaluacion publicada al respecto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede generar contenido incorrecto, especialmente en dominios especializados.
- Idiomas soportados: no declarados; el uso en castellano no esta garantizado ni evaluado.
- Longitud de contexto: no declarada; el ejemplo oficial usa 8192 tokens, por lo que no debe asumirse una ventana mayor sin verificacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio, asi como la licencia del modelo base.
- Al ser una cuantizacion GGUF, puede haber perdida de calidad respecto al modelo original, especialmente en Q4_K_M; no se han publicado evaluaciones comparativas de las distintas cuantizaciones.
- El modo de razonamiento debe gestionarse explicitamente (`--reasoning off` en el ejemplo); un mal uso del flag puede alterar el formato de las respuestas en produccion.
- La informacion publica es muy limitada (sin benchmarks ni datos de entrenamiento), lo que dificulta una evaluacion rigurosa antes de adoptarlo en produccion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-27B-GGUF
- Modelo base: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-27B
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
- Cherry Studio (cliente compatible con la API): https://cherry-ai.com
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada.
