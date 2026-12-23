# shunju26/quark-Q4_K_M-GGUF

## Resumen
quark-Q4_K_M-GGUF es la conversion a cuantizacion GGUF (Q4_K_M) del modelo FirstPrinciplesLabs/quark, un modelo multimodal de tipo image-text-to-text orientado a fisica, ciencia, razonamiento y matematicas. La conversion la publica el usuario shunju26 mediante el espacio GGUF-my-repo de ggml.ai, que convierte checkpoints de Hugging Face a GGUF con llama.cpp. Esto permite ejecutar el modelo en CPU, Apple Silicon y GPUs de consumo con llama.cpp, sin necesidad de un entorno de entrenamiento ni de infraestructura de servidor dedicada.

El modelo pesa 9.197.093.888 parametros (unos 9,2 mil millones) y ocupa 5,8 GB en el repositorio, coherente con los 4,85 bits por peso aproximados de una cuantizacion Q4_K_M. Los metadatos lo relacionan con la familia qwen3.5, aunque la arquitectura exacta y la longitud de contexto no estan documentadas en la informacion disponible. Se publica bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y solo declara ingles como idioma soportado.

En el momento de la ficha el repositorio no tiene descargas ni likes y la model card apenas reproduce el texto generico de la conversacion GGUF, redirigiendo al modelo base. La relevancia practica es la de disponer de una variante ejecutable localmente de un modelo cientifico-matematico multimodal, aunque quien lo vaya a usar en produccion deberia consultar el checkpoint original FirstPrinciplesLabs/quark para confirmar contexto, plantilla de chat y calidad real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text; familia declarada qwen3.5 en los tags, detalles arquitectonicos no disponibles |
| Parametros totales | 9.197.093.888 (aprox. 9,2 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo quark-q4_k_m.gguf), ~5,8 GB |

## Arquitectura y entrenamiento
El repositorio es una conversion de formato, no un entrenamiento nuevo: el checkpoint FirstPrinciplesLabs/quark se transforma a GGUF con llama.cpp a traves de la herramienta GGUF-my-repo. Los tags indican que el modelo base se apoya en la familia qwen3.5 y declara capacidades de razonamiento, ciencia, fisica y matematicas, con pipeline image-text-to-text, lo que implica un codificador visual acoplado a un modelo de lenguaje. El numero de capas, dimensiones, cabezas de atencion y contexto efectivo no aparecen en la informacion disponible.

No hay datos sobre volumen ni composicion del dataset de entrenamiento, uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre innovaciones concretas como decodificacion especulativa o atencion lineal. La unica informacion tecnica fiable es la derivada de la cuantizacion: Q4_K_M aplica cuantizacion de 4 bits con escalas de bloque y mantiene en precision superior las capas mas sensibles, lo que reduce el peso a unos 5,8 GB con una perdida tipicamente pequena frente al checkpoint en bfloat16.

## Capacidades
- Generacion de texto en ingles con enfasis en razonamiento cientifico, fisica y matematicas.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), orientado a problemas con diagramas, graficos o enunciados visuales.
- Resolucion de problemas cuantitativos y derivaciones matematicas, segun los tags del modelo.
- Compatibilidad con llama.cpp: --embedding no declarado, pero soporta CLI y servidor HTTP (llama-server).
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentado; el tag reasoning sugiere soporte, sin detalles de modo think ni etiquetas think.
- Multilingue: limitado a ingles segun el campo language.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso
- Asistencia en resolucion de problemas de fisica para estudiantes: el modelo recibe el enunciado, opcionalmente una captura del problema, y genera desarrollo y resultado; su sesgo hacia fisica y matematicas lo hace adecuado para este dominio.
- Analisis de graficos y diagramas cientificos: con la entrada image-text-to-text se pueden pasar figuras de laboratorio o plots y pedir interpretacion o extraccion de valores, ejecutando en local con llama-server.
- Herramienta de calculo simbolico y numerico en un notebook: servir el GGUF con llama-server y consumirlo por HTTP desde Python para validar derivaciones o estimaciones en pipelines de analisis.
- Despliegue en portatil o estacion sin GPU dedicada: con 5,8 GB en Q4_K_M cabe en RAM y se ejecuta en CPU con llama-cli, util para prototipos y demos personales.
- Generacion de explicaciones didacticas en ingles sobre conceptos cientificos: por ejemplo, redactar resumenes de articulos con figuras integradas, aprovechando el entrenamiento orientado a ciencia.
- Pruebas de investigacion sobre cuantizacion Q4_K_M en tareas de razonamiento: comparar respuestas de este GGUF frente al checkpoint original para medir degradacion por cuantizacion en problemas de fisica.
- Base para ajuste o evaluacion offline en laboratorios con requisitos de privacidad: al correr en local, los enunciados y figuras no salen del entorno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia: aproximadamente 5,8 GB de pesos en Q4_K_M, por lo que se recomienda un minimo de 7-8 GB de VRAM o RAM unificada para dejar margen a la cache KV; con contextos largos el consumo crece proporcionalmente a la longitud de contexto elegida.
- GPU recomendadas: tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti 8 GB, RTX 4070, RTX 4090, A10, L4, A100/H100 si se sirve a varias peticiones). No hay datos de soporte especifico de cada backend.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM; en 6 GB seria ajustado y solo con contexto corto.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server, documentado en la model card), Ollama y otros frontales compatibles con GGUF de forma no oficial; vLLM y TGI no estan documentados para este archivo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Formato |
|---|---|---|---|---|---|
| quark-Q4_K_M-GGUF (este) | 9,2 mil millones | no disponible | no disponible | apache-2.0 | GGUF Q4_K_M |
| FirstPrinciplesLabs/quark | 9,2 mil millones (heredados; confirmar en el repo base) | no disponible | no disponible | apache-2.0 (heredada) | safetensors probablemente, no confirmado |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar con modelos concretos de igual tamano o tarea, ni numeros de rendimiento de ninguno de ellos.

## Limitaciones y advertencias
- La model card de esta conversion es generica y no documenta la plantilla de chat, el token de fin de turno ni otras particularidades del checkpoint; sin esa informacion el modelo puede responder mal con plantillas incorrectas. Consultar el repositorio FirstPrinciplesLabs/quark.
- Solo declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no consta. Los ejemplos de la model card usan -c 2048 por defecto en llama-server, lo que no implica ese limite real, pero obliga a verificarlo antes de tareas de contexto largo.
- Riesgo de alucinacion en derivaciones fisicas o matematicas no verificable a partir de los datos publicados; conviene validar resultados con herramientas externas.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo original, especialmente en tareas de calculo fino; si la exactitud es critica, evaluar el checkpoint completo.
- No hay informacion sobre sesgos ni sobre alineamiento de seguridad del modelo base.
- El repositorio no tiene descargas ni likes y se publico el 2026-12-23, por lo que carece de validacion de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el uso del modelo subyacente y de la herramienta GGUF-my-repo deberia revisarse en sus propios repositorios.
- Se declara soporte multimodal, pero no hay instrucciones en esta model card sobre como pasar las imagenes a llama.cpp; es necesario consultar la documentacion del modelo base.

## Enlaces
- Repositorio GGUF: https://huggingface.co/shunju26/quark-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/FirstPrinciplesLabs/quark
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
