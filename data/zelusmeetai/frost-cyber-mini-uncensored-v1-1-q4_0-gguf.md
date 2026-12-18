# zelusmeetai/Frost-Cyber-Mini-Uncensored-v1.1-Q4_0-GGUF

## Resumen

Frost-Cyber-Mini-Uncensored-v1.1-Q4_0-GGUF es una cuantizacion pura en Q4_0 del modelo Frost-Cyber-Mini-Uncensored-v1.1, publicado por el usuario zelusmeetai en Hugging Face. El modelo base, desarrollado por FrostWolfAI, es un modelo conversacional de aproximadamente 4.112 millones de parametros totales (4,11 B) con un enfoque "uncensored", es decir, sin los filtros de rechazo tipicos de los modelos alineados comercialmente.

La relevancia de esta variante concreta es tecnica: el backend Qualcomm Hexagon (NPU) de llama.cpp y determinados self-tests de GPU requieren pesos en bloques Q4_0 puros, y las cuantizaciones GGUF publicadas habitualmente mezclan varios tipos de cuantizacion. Esta ficha mantiene todos los pesos cuantizables en Q4_0, lo que la hace apta para despliegue on-device en hardware con NPU Hexagon y para pipelines de llama.cpp que exijan ese formato estricto.

El repositorio ocupa 2,3 GB y contiene un unico archivo GGUF de 2.319.081.664 bytes. La licencia declarada es Apache-2.0. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, no confirmado en la informacion) |
| Parametros totales | 4.112.079.360 (aproximadamente 4,11 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico `Frost-Cyber-Mini-Uncensored-v1.1-Q4_0.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1, ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que el modelo base es conversacional y que esta variante es una cuantizacion del mismo.

El proceso de cuantizacion si esta documentado con precision: se parte del archivo `FrostWolfAI_Frost-Cyber-Mini-Uncensored-v1.1-Q4_0.gguf` publicado por bartowski (revision `94aad7302aa97619a4e8d0aefc3a697d35a73f73`, SHA-256 `51aaf3ff37738a72303283e9e4bdf6095e52353f42cd039e2f7804c8aae95c85`) y se ejecuta `llama-quantize` de la release b13368 de llama.cpp con los flags `--allow-requantize --pure` y tipo Q4_0. El flag `--pure` es la innovacion tecnica clave de esta ficha: fuerza que todos los bloques cuantizables queden en Q4_0, evitando la mezcla de tipos (Q4_0, Q6_K, Q8_0, etc.) que suele aparecer en las cuantizaciones GGUF estandar. El resultado es un archivo de 2.319.081.664 bytes con SHA-256 `49b43c60e41147cea9ad4ca735e726145f06eec672bea2db08fa353cda73491d`.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational` del repositorio.
- Comportamiento "uncensored": el modelo base esta disenado para reducir rechazos y filtros de contenido, lo que amplia el rango de respuestas generadas.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el GGUF puede servirse mediante endpoints compatibles con llama.cpp.
- Uso on-device: el tag `on-device` y la cuantizacion Q4_0 pura estan orientados a ejecucion local en dispositivos, incluidos aceleradores NPU Hexagon de Qualcomm.
- Cuantizacion con imatrix: el tag `imatrix` sugiere que el proceso de cuantizacion empleo matrices de importancia para preservar calidad en los pesos cuantizados.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo de pensamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Inferencia local en dispositivos con NPU Qualcomm Hexagon: esta es la razon de ser de la ficha. El backend Hexagon de llama.cpp exige bloques Q4_0 puros, por lo que este archivo permite ejecutar el modelo en moviles, portatiles ARM o placas con Snapdragon sin tener que re-cuantizar en el dispositivo.
- Asistentes conversacionales on-device sin conexion: con 2,3 GB de pesos y 4,11 B de parametros, el modelo cabe en memoria de dispositivos de gama alta y puede gestionar conversaciones multi-turno localmente, evitando enviar datos a la nube.
- Self-test de GPU en pipelines de llama.cpp: el autor menciona que su self-test de GPU necesita pesos Q4_0 en bloque; este archivo sirve como fixture reproducible para validar kernels de cuantizacion Q4_0 en GPUs y NPUs.
- Prototipado de aplicaciones "uncensored" en entornos controlados: investigadores que estudian el comportamiento de modelos sin alineacion pueden desplegar esta variante en local para analizar respuestas y sesgos sin depender de APIs externas.
- Generacion de texto creativo sin filtros: el modelo base esta orientado a contenido sin censura, por lo que puede emplearse en tareas de escritura creativa o roleplay donde los modelos alineados rechazan peticiones.
- Integracion en servidores compatibles con endpoints: el tag `endpoints_compatible` permite servirlo con llama.cpp server o herramientas equivalentes y consumirlo desde aplicaciones cliente mediante una API local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion para este modelo ni para su base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB solo para los pesos en Q4_0; con overhead de contexto y buffers de llama.cpp, se recomienda reservar entre 3 y 4 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede cargar el modelo; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes. El interes principal, no obstante, esta en NPUs Qualcomm Hexagon y GPUs integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM, y tambien en CPU con 4 GB de RAM disponible.
- Opciones de despliegue: llama.cpp (CLI, servidor y bindings), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El backend Hexagon de llama.cpp es el caso de uso destacado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Frost-Cyber-Mini-Uncensored-v1.1-Q4_0-GGUF (esta ficha) | 4,11 B | no disponible | Q4_0 puro | Apache-2.0 | Hugging Face (zelusmeetai) |
| FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1 (base) | 4,11 B | no disponible | pesos originales | Apache-2.0 (segun esta ficha) | Hugging Face (FrostWolfAI) |
| bartowski/FrostWolfAI_Frost-Cyber-Mini-Uncensored-v1.1-GGUF | 4,11 B | no disponible | Q4_0 mixto y otras | Apache-2.0 (segun fuente) | Hugging Face (bartowski) |

La diferencia principal frente a las otras dos entradas es el formato de cuantizacion: la variante de bartowski mezcla tipos de cuantizacion, mientras que esta ficha mantiene Q4_0 puro para satisfacer los requisitos de Hexagon y de los self-tests de GPU. No se dispone de datos de rendimiento para comparar calidad entre ambas cuantizaciones.

## Limitaciones y advertencias

- Modelo "uncensored": el modelo base elimina o reduce los filtros de rechazo, por lo que puede generar contenido inapropiado, ofensivo o peligroso. No es adecuado para despliegues de cara al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: no hay datos de evaluacion que permitan acotar la tasa de alucinacion; al tratarse de un modelo de 4,11 B, cabe esperar una fiabilidad limitada en tareas de razonamiento complejo.
- Contexto e idiomas desconocidos: no se declara la longitud de contexto ni los idiomas soportados, lo que impide garantizar un comportamiento correcto en espanol u otros idiomas distintos del que se uso en el entrenamiento.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el modelo base es "uncensored"; el usuario debe evaluar el cumplimiento normativo y las politicas de contenido aplicables en su jurisdiccion antes de usarlo en produccion.
- Cuantizacion Q4_0: es una cuantizacion agresiva de 4 bits; la perdida de calidad frente a los pesos originales no esta cuantificada en la informacion disponible.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion por parte de la comunidad.
- Sin informacion de arquitectura ni de entrenamiento: no se puede verificar el origen de los datos ni si el modelo base cumple requisitos regulatorios.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/zelusmeetai/Frost-Cyber-Mini-Uncensored-v1.1-Q4_0-GGUF
- Modelo base: https://huggingface.co/FrostWolfAI/Frost-Cyber-Mini-Uncensored-v1.1
- Cuantizacion de referencia de bartowski: https://huggingface.co/bartowski/FrostWolfAI_Frost-Cyber-Mini-Uncensored-v1.1-GGUF
- Proyecto llama.cpp (herramienta de cuantizacion y runtime): https://github.com/ggml-org/llama.cpp
