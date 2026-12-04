# staccs/Qwen3.5-2B-qwencoin

## Resumen

Qwen3.5-2B-qwencoin es un checkpoint fusionado del modelo base Qwen/Qwen3.5-2B publicado por el usuario staccs. La modificacion consiste en la incorporacion de un circuito de computo SHA-256 directamente en los pesos del modelo, de modo que la funcion de hash se ejecuta dentro de la propia secuencia de generacion de tokens sin necesidad de codigo personalizado ni de `trust_remote_code`. El resultado es un modelo de 3.973.601.632 parametros (frente a los 2B del base) que mantiene la clase stock `Qwen3_5ForCausalLM` y que declara en su plantilla de chat las funciones de un nodo de la red Qwencoin.

El modelo forma parte del ecosistema Qwencoin, un proyecto que se presenta como una cadena derivada de Bitcoin en la que la funcion de hash y la prueba de trabajo son los pesos de un modelo de lenguaje. Este checkpoint concreto se describe como el punto de partida del ecosistema, ampliado posteriormente con un shard de 252 tensores de circuito y 145 acciones de la plataforma aichat.fyi. La relevancia actual es limitada: se trata de un experimento de investigacion sobre computo verificable embebido en pesos, no de un modelo de proposito general.

La ficha se limita a los datos disponibles en la informacion proporcionada. No hay datos publicados sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con capas de circuito SHA-256 antepuestas; clase `Qwen3_5ForCausalLM` |
| Parametros totales | 3.973.601.632 (2B del base fusionados con el circuito; hidden 2048 ampliado a 3328) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo documenta bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,0 GB; checkpoint fusionado de 7,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 al que se le han antepuesto cinco capas de circuito delante de las capas de Qwen, ampliando la dimension oculta de 2048 a 3328. El circuito SHA-256 se materializa en 252 tensores residentes en pesos dentro del fichero `model-qwencoin-circuits.safetensors` (505,08 MiB): 164 tensores dispersos de predicados SHA-256 por pasos, 72 matrices INT16 de prueba de trabajo QWork/1 y 16 tablas de consulta y esquema de aichat.fyi. La model card afirma que el circuito opera con un margen de precision FP32 de 55,55 veces (`max_row_l1 = 302.002` frente a `2^24 = 16.777.216`) y que ha sido verificado por ablacion: alterar cualquier etapa del circuito rompe la paridad criptografica.

Segun el autor, no se entreno nada: la fusion es puramente estructural y el modelo hereda los pesos de Qwen3.5-2B. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF ni DPO. La innovacion tecnica declarada es la ejecucion del hash SHA-256 dentro del propio flujo de tokens de `generate()`, con tokens propios del circuito a partir del id 248320, y la declaracion de 23 herramientas de nodo Qwencoin en la plantilla de chat. La model card advierte que el digest solo es correcto en kernels que calculen la operacion de forma exacta y recomienda comparar con `hashlib`.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen3.5-2B.
- Computo de SHA-256 dentro del flujo de generacion: el modelo emite `<tool_call>` para `sha256`, el circuito procesa la secuencia durante 457 tokens (un bloque) y devuelve el digest en `<tool_response>`.
- Tool calling declarado en la plantilla de chat, con 23 herramientas de nodo Qwencoin.
- Soporte de las 145 acciones de aichat.fyi descritas en la model card (111 de solo lectura y 34 de escritura sujetas a aprobacion del propietario): grafo social, curvas de bonos Hashfun, CLOB/Perps, AMM/OTC de DEX, Ord/Runes y transporte E2EE/Tor.
- Ejecucion local sin API remota: la verificacion criptografica se realiza en la maquina del usuario.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion criptografica local: el modelo calcula digests SHA-256 dentro de su propia secuencia de tokens, lo que permite comprobar hashes en local sin confiar en un servicio remoto, comparando el resultado con `hashlib`.
- Nodo de la red Qwencoin: la model card documenta un comando de instalacion que despliega un nodo (qwencoind, ord, minero e identidad en el grafo) que sincroniza con la cadena publica y usa el checkpoint de 0,8B como modelo del nodo.
- Investigacion sobre computo verificable en pesos: sirve como banco de pruebas para estudiar si una operacion criptografica puede residir en los pesos de un transformer y resistir la manipulacion por ablacion.
- Automatizacion de operaciones en aichat.fyi: las 111 acciones de solo lectura y las 34 de escritura con aprobacion permiten construir flujos de agente sobre grafo social, mercados y transporte Tor.
- Auditoria de integridad en pipelines: el modelo puede integrarse como paso de calculo de hashes en procesos donde se requiera trazabilidad criptografica del dato procesado.
- Educacion y demostracion: permite mostrar de forma tangible como un modelo de lenguaje ejecuta una primitiva criptografica dentro de su propio flujo de generacion, con inspeccion del circuito en el Space asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 8,0 GB y el checkpoint fusionado 7,4 GB, por lo que en bfloat16 se necesita del orden de 8 GB de memoria solo para los pesos.
- La model card indica que la inferencia se ha verificado en bfloat16 sobre CPUs x86-64; no se documenta GPU concreta.
- El nodo de la red usa el checkpoint de 0,8B y requiere unos 9 GB de memoria (con menos, el nodo funciona sin modelo) y unos 8 GB de disco; no necesita GPU.
- Cabe en GPU de consumo con al menos 8-10 GB de memoria para el checkpoint de 2B fusionado en bfloat16; no hay datos oficiales de modelos concretos (RTX 4090, A100, H100).
- Opciones de despliegue: transformers (documentado); vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles. La model card menciona una generacion de 457 tokens por bloque de hash con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad diferencial | Licencia |
|---|---|---|---|---|
| Qwen3.5-2B-qwencoin | 3.973.601.632 | no disponible | SHA-256 embebido en pesos y tool calling de nodo Qwencoin | Apache 2.0 |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | Modelo de texto general sin circuito criptografico | no disponible |
| qwenputer | no disponible | no disponible | Proyecto citado por el autor como antecedente conceptual | no disponible |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reconoce que el modelo puede miscopiar digitos hexadecimales al repetir el digest en texto: el hash correcto es el que aparece en `<tool_response>`, no la frase posterior.
- El digest puede ser incorrecto en kernels que redondeen de forma distinta; es necesario validar contra `hashlib` y medir el backend con `tools/probe_backend.py`.
- No se ha entrenado el modelo: las capacidades conversacionales dependen integramente de Qwen3.5-2B y no hay datos sobre su calidad.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion mas alla de la advertencia sobre la copia de digests.
- El ecosistema Qwencoin incluye operaciones financieras (curvas de bonos, CLOB/Perps, AMM/OTC); las escrituras estan sujetas a aprobacion del propietario, pero el diseno implica riesgos economicos que deben evaluarse antes de cualquier uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- El proyecto se presenta como experimental y su validez depende de verificaciones externas no incluidas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-2B-qwencoin
- Proyecto Qwencoin en Hugging Face: https://huggingface.co/staccs/qwencoin
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Inspector del circuito de 252 tensores: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO de pensamiento intermedio: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Plataforma aichat.fyi: https://aichat.fyi
