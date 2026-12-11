# scombat/s1d1-router-6src-small-gguf-f16

## Resumen

s1d1-router-6src-small-gguf-f16 es la version en formato GGUF (fp16) del modelo de enrutamiento de prompts s1d1-router-6src-small, desarrollado por el usuario scombat. No es un modelo generativo: es un clasificador de texto que, dada una consulta, produce 21 valores de salida que codifican la complejidad estimada de la peticion, la tarea a la que pertenece (19 clases de logits) y la necesidad de herramientas externas (needs_tools). Su funcion es servir como capa de decision previa a un LLM grande, permitiendo enrutar cada peticion al modelo, tier o pipeline adecuado.

El modelo base es una destilacion de mmBERT-small (22 capas x 384 dimensiones, vocabulario de 32k) con 140.649.621 parametros totales. Esta variante GGUF esta pensada para ejecutarse con llama.cpp (llama-server) en modo embeddings, con pooling de tipo rank, y mantiene los mismos pesos que la variante PyTorch sin cuantizacion adicional. El fichero ocupa 296 MB y el repositorio 0.3 GB.

Es relevante porque permite desplegar el enrutador en el mismo stack de inferencia que el resto de modelos GGUF, sin dependencias de PyTorch, con latencias de milisegundos incluso en hardware consumer (Apple M4 Max). La licencia Apache-2.0 facilita su integracion comercial, y el modelo base mmBERT es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small destilado, 22 capas x 384) |
| Parametros totales | 140.649.621 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens por prompt (limite de entrenamiento; el slot se calcula como -c / -np) |
| Tipos de cuantizacion | Solo fp16 (no se publica q8_0: falla la comprobacion de concordancia y no es mas rapido en Metal) |
| Idiomas soportados | Multilingue (segun tags del modelo base; lista concreta no disponible) |
| Licencia | Apache-2.0 (modelo base mmBERT con licencia MIT) |
| Formato de pesos | GGUF (fichero s1d1-router-small-f16.gguf, 296 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de mmBERT-small, con 22 capas y dimension oculta de 384, y un vocabulario de 32.253 filas de embedding en la variante PyTorch. La version GGUF se genero a partir de un checkpoint cuya matriz de embeddings se expandio de nuevo a 256.000 filas mediante el script `examples/expand_small.py` del repositorio principal, ya que llama.cpp no lee el fichero `vocab_map.npy`. El resultado es el mismo calculo con un fichero de mayor tamano que la variante PyTorch.

La cabeza de salida produce 21 valores: la salida 0 es la complejidad (score = 0.5 + 0.25 x output, recortado a 0.01..1.00), las salidas 1 a 19 son logits de tarea y la salida 20 es el logit de needs_tools. El modelo se entreno mediante destilacion a partir del modelo completo s1d1-router; los detalles de datos de entrenamiento, numero de tokens y posibles fases de RLHF/DPO no estan disponibles en la informacion proporcionada y se remiten a la model card del repositorio principal.

La innovacion tecnica destacable es el uso del endpoint de embeddings de llama.cpp con `--pooling rank` para extraer las 21 salidas como si fueran un vector de embedding; es imprescindible usar ese pooling, ya que sin el los 21 valores son incorrectos y no se reporta ningun error. Los valores son salidas en crudo y deben decodificarse con el decodificador de 10 lineas descrito en `tutorials/07-other-runtimes.md` del repositorio principal, sin aplicar softmax ni sigmoid sobre los 21 valores.

## Capacidades

- Clasificacion de prompts en 19 clases de tarea (logits de tarea).
- Estimacion de complejidad de la peticion en una escala continua (0.01 a 1.00).
- Deteccion de necesidad de herramientas externas (needs_tools) mediante un logit dedicado.
- Enrutamiento de peticiones hacia distintos modelos, tiers o pipelines en funcion de la salida.
- Soporte multilingue (segun tags del modelo base; idiomas concretos no disponibles).
- Inferencia via llama.cpp con el endpoint `/embedding` de llama-server.
- No soporta generacion de texto, tool calling generativo, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.
- No soporta vision ni audio.

## Casos de uso

- Enrutamiento de peticiones en una puerta de enlace LLM: el modelo clasifica cada prompt entrante y decide si debe ir a un modelo pequeno, mediano o grande segun la complejidad estimada, reduciendo coste y latencia en produccion.
- Deteccion de necesidad de herramientas: el logit de needs_tools permite decidir si la peticion requiere acceso a funciones externas, busqueda o APIs antes de invocar al LLM generativo, evitando llamadas innecesarias a herramientas.
- Clasificacion de tareas para pipelines especializados: con 19 clases de tarea, se puede derivar cada consulta al pipeline adecuado (codigo, matematicas, resumen, traduccion, etc.) sin coste de un LLM grande.
- Control de calidad y priorizacion: la puntuacion de complejidad permite priorizar peticiones dificiles en colas de trabajo o asignar presupuesto de computo proporcional a la dificultad.
- Despliegue en el mismo stack GGUF que el resto de modelos: al ejecutarse con llama-server, se integra en infraestructuras ya basadas en llama.cpp sin anadir dependencias de PyTorch ni de Python en el servidor de inferencia.
- Filtrado y cache de peticiones: la clasificacion rapida (milisegundos) permite agrupar peticiones similares por tarea y complejidad para reutilizar respuestas cacheadas o aplicar politicas de rate limiting diferenciadas.
- Evaluacion y monitorizacion de trafico: registrar la distribucion de tareas y complejidad de las peticiones permite analizar el uso real del sistema y ajustar la asignacion de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye medidas de concordancia y latencia frente a la variante PyTorch, que se resumen a continuacion:

| Metrica | Resultado |
|---|---|
| Concordancia de tarea y needs_tools (36 prompts de hasta 1.024 tokens) | 36/36 |
| Concordancia de complejidad (diferencia <= 0.01) | 36/36 |
| Diferencia absoluta maxima en complejidad (salida cruda) | 0.00075 |
| Diferencia absoluta maxima en logits de tarea | 0.01063 |
| Diferencia absoluta maxima en needs_tools | 0.00483 |
| Latencia p50 / p95, 200 prompts cortos, 1 peticion a la vez (M4 Max, Metal) | 4,4 / 11,1 ms |
| Latencia p50 / p95, 8 peticiones simultaneas (M4 Max, Metal) | 9,1 / 15,8 ms |
| Latencia p50 / p95, 50 prompts de ~1.000 tokens, 1 a la vez (M4 Max, Metal) | 28,0 / 48,6 ms |
| Latencia p50 / p95, 8 peticiones simultaneas de ~1.000 tokens (M4 Max, Metal) | 308 / 332 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero GGUF ocupa 296 MB en fp16, por lo que cabe en cualquier GPU consumer con 1 GB o mas de VRAM libre.
- GPU recomendadas: cualquier GPU compatible con llama.cpp; el autor probo Apple M4 Max con Metal. En el ecosistema NVIDIA, tarjetas como RTX 3060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU, dado el reducido tamano del modelo.
- Opciones de despliegue: llama.cpp (llama-server) con `--embeddings --pooling rank`; la build probada es llama.cpp 11960 (commit 8642541b2, Homebrew, Metal). Otras builds no estan probadas y el script de conversion de ese commit requirio un parche de una linea para este tokenizer (`prepend_scheme`, descrito en `tutorials/07-other-runtimes.md`).
- Latencia y throughput: segun las medidas del autor en Apple M4 Max con Metal, p50 de 4,4 ms para prompts cortos y 28,0 ms para prompts de ~1.000 tokens en peticiones individuales; con 8 peticiones simultaneas, 308 ms p50 para prompts largos. No hay datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Formato |
|---|---|---|---|---|---|
| s1d1-router-6src-small-gguf-f16 | 140,6 M | 1.024 tokens | Enrutamiento y clasificacion de prompts | Apache-2.0 | GGUF fp16 |
| s1d1-router-6src-small (variante PyTorch) | 140,6 M | 1.024 tokens | Enrutamiento y clasificacion de prompts | Apache-2.0 | PyTorch (safetensors) |
| s1d1-router (modelo completo) | no disponible | no disponible | Enrutamiento y clasificacion de prompts | no disponible | no disponible |
| mmBERT-small (modelo base) | no disponible | no disponible | Encoder multilingue de proposito general | MIT | safetensors |

No se dispone de datos de benchmarks comparativos con otros enrutadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es imprescindible usar `--pooling rank` en llama-server; sin el, los 21 valores de salida son incorrectos y no se produce ningun error.
- No hay truncacion automatica: un prompt mas largo que el slot (`-c` dividido por `-np`, 1.024 tokens en el ejemplo) devuelve HTTP 400, y uno mas largo que `-ub` devuelve HTTP 500. El cliente debe recortar a 1.024 tokens, incluidos los tokens especiales, tal como se entreno el modelo.
- Los 21 valores son salidas en crudo: no aplicar softmax ni sigmoid sobre todos ellos; deben decodificarse con el decodificador especifico del repositorio principal.
- El fichero GGUF es mas grande que la variante PyTorch porque la matriz de embeddings se expandio a 256.000 filas para compatibilidad con llama.cpp.
- No se publica cuantizacion q8_0 porque falla la comprobacion de concordancia en la variante small y no es mas rapida en Metal.
- Los nombres de tiers, limites, cache y formatos System One / LiteLLM no forman parte de este fichero; estan en el repositorio s1d1-tantive.
- Solo se ha probado una build concreta de llama.cpp (11960, commit 8642541b2); otras builds pueden requerir parches en el script de conversion.
- Riesgo de alucinacion: al ser un clasificador, el riesgo se traslada a clasificaciones erroneas de tarea, complejidad o needs_tools, que pueden enrutar la peticion al modelo o pipeline equivocado.
- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de mmBERT-small, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Idiomas concretos soportados: no disponibles; la model card solo indica multilingue.
- Licencia Apache-2.0 permite uso comercial; el aviso de licencia MIT del modelo base mmBERT se conserva en el fichero NOTICE.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/scombat/s1d1-router-6src-small-gguf-f16
- Variante PyTorch del modelo small: https://huggingface.co/scombat/s1d1-router-6src-small
- Repositorio principal del proyecto: https://huggingface.co/scombat/s1d1-router
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio s1d1-tantive (tiers, cache, formatos): https://github.com/scombat/s1d1-tantive
