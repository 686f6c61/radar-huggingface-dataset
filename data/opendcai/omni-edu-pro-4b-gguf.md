# OpenDCAI/Omni-Edu-Pro-4B-GGUF

## Resumen

Omni-Edu-Pro-4B es un modelo multimodal (image-text-to-text) orientado al ambito educativo, desarrollado por OpenDCAI. Esta ficha cubre su distribucion en formato GGUF, convertida y cuantizada con llama.cpp a partir del modelo base OpenDCAI/Omni-Edu-Pro-4B. Con 4.205.751.296 parametros, se situa en la franja de modelos pequenos que pueden ejecutarse en hardware de consumo, lo que lo hace atractivo para prototipos y despliegues locales en entornos docentes.

La relevancia de esta version GGUF radica en que permite ejecutar un modelo multimodal con cuantizaciones que van desde 2,52 GiB (Q4_K_M) hasta 7,85 GiB (BF16), manteniendo un proyector visual separado (mmproj) compartido entre todas las variantes. La licencia Apache 2.0 facilita su adopcion comercial y su integracion en plataformas de terceros.

No obstante, la informacion publicada por el autor es escasa: la model card se limita a instrucciones de descarga y ejecucion, sin detallar arquitectura interna, datos de entrenamiento, idiomas soportados ni resultados de benchmarks. Los apartados que dependen de esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; transformer presumiblemente, sin confirmar por el autor) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `-c 8192` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; proyector visual en F16 (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

El autor no publica detalles sobre la arquitectura interna del modelo base OpenDCAI/Omni-Edu-Pro-4B. Por la etiqueta de pipeline (image-text-to-text) y la presencia de un fichero mmproj separado, se trata de un modelo multimodal que combina un codificador visual con un modelo de lenguaje, siguiendo el patron habitual de proyeccion de embeddings visuales al espacio del LLM. El numero de parametros (4,2 mil millones) corresponde al conjunto del modelo segun los metadatos de safetensors del modelo base.

Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica informacion tecnica adicional es el proceso de conversion y cuantizacion con llama.cpp, que genera las cuatro variantes principales y un proyector visual F16 compartido. La model card menciona un parametro `--reasoning off` en el ejemplo de ejecucion, lo que sugiere la existencia de un modo de razonamiento opcional, aunque no se documenta su funcionamiento.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational` en los metadatos).
- Comprension de imagenes combinadas con texto (image-text-to-text), mediante el proyector visual mmproj.
- Orientacion educativa segun la etiqueta `education` del repositorio, aunque el autor no detalla tareas concretas.
- Posible modo de razonamiento activable o desactivable (el ejemplo de ejecucion incluye `--reasoning off`), sin documentacion adicional.
- Compatibilidad con endpoints estilo OpenAI (`endpoints_compatible`), lo que permite conectarlo a clientes como Cherry Studio mediante `http://127.0.0.1:8080/v1`.
- Soporte de tool calling, agentes, matemáticas avanzadas, audio o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente educativo local: el modelo puede desplegarse en un servidor llama.cpp en el aula o en el portatil de un docente para responder preguntas de texto e interpretar imagenes de ejercicios, gracias a su tamano de 4,2 mil millones de parametros y a las cuantizaciones de 2,5 a 4,2 GiB.
- Correccion de ejercicios con imagenes: un alumno fotografia un problema manuscrito o un diagrama y el modelo, a traves del mmproj, recibe la imagen junto al enunciado para generar una explicacion paso a paso.
- Tutoria conversacional multi-turno: con una ventana configurable (el ejemplo usa 8192 tokens), puede mantener dialogos de refuerzo con contexto suficiente para varias preguntas encadenadas sobre un mismo tema.
- Prototipado de aplicaciones educativas: al ser compatible con la API de OpenAI, se integra en frameworks existentes (Cherry Studio, clientes OpenAI) sin cambiar el codigo de la aplicacion, lo que acelera la validacion de ideas.
- Despliegue en hardware de consumo: las variantes Q4_K_M (2,52 GiB) y Q6_K (3,23 GiB) permiten ejecucion en GPU consumer con 6-8 GB de VRAM o incluso en CPU, facilitando pruebas sin infraestructura dedicada.
- Generacion de material didactico multimodal: descripcion de figuras, tablas o graficos incluidos en apuntes para producir resumenes textuales o preguntas de comprension.
- Investigacion en modelos pequenos multimodales: al ser Apache 2.0 y estar en GGUF, sirve como base para experimentos de cuantizacion, evaluacion de calidad y comparativas con otros modelos de la misma franja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo principal, sin contar el mmproj ni el contexto):
  - BF16: ~7,85 GiB.
  - Q8_0: ~4,17 GiB.
  - Q6_K: ~3,23 GiB.
  - Q4_K_M: ~2,52 GiB.
  - El proyector visual `mmproj-OmniEdu-Pro-4B-F16.gguf` anade un consumo adicional no cuantificado en la model card.
- GPU recomendadas: no especificadas por el autor. Por el tamano, una RTX 3060 de 12 GB o superior permite ejecutar BF16 con holgura; una RTX 4060 Ti de 8 GB cubre Q8_0 y Q6_K; una GPU de 6 GB o menos queda limitada a Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM para las cuantizaciones Q4_K_M y Q6_K; tambien es viable en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soportado oficialmente; al ser GGUF, tambien es compatible con Ollama y otros runners basados en llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoria (multimodales de ~4B orientados a educacion).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; deben evaluarse empiricamente antes de un uso en produccion.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano es incierto y requiere validacion.
- La longitud de contexto no esta declarada; el valor de 8192 del ejemplo es solo una configuracion de arranque, no una garantia del maximo soportado.
- El modo de razonamiento (`--reasoning`) no esta documentado: se desconoce su comportamiento y su impacto en calidad o latencia.
- El proyector visual solo se distribuye en F16, lo que anade consumo de memoria no cuantizado.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio por si el modelo base incorpora componentes con condiciones adicionales.
- El repositorio tiene 0 likes y 917 descargas en el momento de la consulta, lo que indica poca validacion por parte de la comunidad; no hay evidencia publica de calidad en tareas reales.
- No hay informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-4B-GGUF
- Modelo base: https://huggingface.co/OpenDCAI/Omni-Edu-Pro-4B
- llama.cpp (herramienta de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
- Cherry Studio (cliente mencionado en la model card): no se proporciona enlace en la informacion disponible.
- Paper, blog o demo oficiales: no disponibles.
