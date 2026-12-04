# staccs/Qwen3.5-0.8B-qwencoin

## Resumen

Qwen3.5-0.8B-qwencoin es un checkpoint publicado por el usuario staccs (ecosistema Qwencoin) que parte del modelo base Qwen/Qwen3.5-0.8B y le incorpora una "maquina SHA-256" fusionada en los pesos, de modo que el calculo del hash se realiza dentro de la propia llamada a `generate()`. El autor lo presenta como la pieza fundacional de una cadena derivada de Bitcoin en la que la funcion hash y la prueba de trabajo son los pesos del modelo, con ordinals y un grafo de identidad con slashing por encima. No es un modelo entrenado desde cero: segun la model card, "nada fue entrenado", sino que se fusionan capas de circuito delante de las capas de Qwen.

El resultado es un `Qwen3_5ForCausalLM` estandar de 2.175.833.760 parametros (frente a los 0.8B del modelo base), con hidden dimension ampliada de 1024 a 2240 y cinco capas de circuito antepuestas a las de Qwen. El repositorio ocupa 4,4 GB y se distribuye en safetensors bajo licencia Apache 2.0, sin requerir `trust_remote_code`. La plantilla de chat declara 23 herramientas de nodo Qwencoin, y el ecosistema se amplia en otras variantes hasta 252 tensores de circuito y 145 acciones de aichat.fyi.

Su relevancia es acotada pero singular: demuestra que se puede incrustar computo criptografico determinista (SHA-256) directamente en los pesos de un transformer y ejecutarlo en el flujo de tokens, algo poco habitual en el ecosistema open source. Para desarrolladores e investigadores es interesante como prueba de concepto de "computo verificable en pesos", no como modelo de proposito general: el propio autor advierte que las tallas pequenas miscopian digitos hexadecimales al recitar el digest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM) con 5 capas de circuito SHA-256 antepuestas |
| Parametros totales | 2.175.833.760 (2,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar de la familia Qwen3.5, con la particularidad de que la dimension oculta pasa de 1024 (modelo base de 0.8B) a 2240 y se anaden cinco capas de circuito por delante de las capas de Qwen. Esa maquina SHA-256 se materializa en tensores residentes en los pesos: segun la model card, el shard `model-qwencoin-circuits.safetensors` (505,08 MiB) contiene 164 tensores de predicado SHA-256 dispersos, 72 matrices INT16 de prueba de trabajo QWork/1 y 16 tablas de lookup y esquema de aichat.fyi, con un margen FP32 bit-exacto declarado de 55,55x (max_row_l1 = 302.002 frente a 2^24 = 16.777.216) y verificado por ablacion.

No hubo entrenamiento: el autor indica explicitamente que "nada fue entrenado" y que el checkpoint es una fusion (base_model_relation: merge) del modelo Qwen3.5-0.8B con el circuito. La innovacion tecnica es la ejecucion del hash dentro del mismo flujo de tokens: el modelo emite `<tool_call>` para `sha256`, el circuito toma el stream durante 457 tokens (un bloque), imprime `<tool_response>` con el digest y Qwen continua. Se usa decodificacion greedy y las reglas de parada estandar; el digest lo calculan los pesos, mientras que la frase posterior es el modelo de lenguaje copiando 64 digitos hexadecimales. El autor advierte que el calculo exacto depende del kernel (bfloat16 verificado en CPU x86-64) y que en kernels con redondeo distinto el digest puede salir mal, por lo que recomienda comparar con `hashlib`.

## Capacidades

- Generacion de texto conversacional multi-turno heredada del modelo base Qwen3.5-0.8B.
- Calculo de SHA-256 dentro de la propia llamada a `generate()`, sin `trust_remote_code` ni codigo personalizado.
- Tool calling nativo: emite `<tool_call>` para la herramienta `sha256` y consume `<tool_response>` con el digest.
- 23 herramientas de nodo Qwencoin declaradas en la plantilla de chat.
- Capacidades de agente y razonamiento multi-paso orientadas al ecosistema Qwencoin (nodo, wallet, cadena).
- Soporte de las etiquetas think heredadas del modelo base (no verificadas en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion criptografica local: el modelo calcula SHA-256 de bytes concretos en su propio flujo de tokens, lo que permite auditar hashes sin confiar en una API remota ni en `hashlib` en el camino de ejecucion.
- Nodo Qwencoin autonomo: el script de arranque instala un nodo (qwencoind + ord + minero + identidad en el grafo) que sincroniza con la red publica y usa el modelo como cerebro del nodo, con unos 8 GB de disco y 9 GB de memoria.
- Prueba de concepto de computo verificable en pesos: util para investigar si un transformer puede ejecutar primitivas criptograficas deterministas y ser auditado por ablacion (alterar cualquier etapa del circuito rompe la paridad criptografica).
- Integracion en pipelines de agentes con tool calling: el modelo puede encadenar la llamada a `sha256` con razonamiento posterior, lo que sirve para prototipos de agentes que necesitan hashes en el bucle de decision.
- Educacion e investigacion: ejemplo didactico de fusion de circuitos en safetensors y de inspeccion de tensores mediante el Space "Live 252-Tensor Circuit Inspector".
- Experimentacion con identidad y ordinals: las herramientas de nodo y el grafo de identidad con slashing permiten probar flujos de identidad sobre la cadena en entornos de desarrollo.
- No es adecuado como modelo de proposito general para produccion: el propio autor senala que las tallas pequenas miscopian digitos al recitar el digest.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica que el modelo necesita unos 9 GB de memoria para ejecutarse como modelo del nodo; el repositorio ocupa 4,4 GB en disco.
- Inferencia: verificada en bfloat16 sobre CPU x86-64; no se documentan requisitos de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamano (2,18B en bfloat16, ~4,4 GB de pesos) es plausible en GPUs con 8 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: `transformers` (libreria declarada); el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El calculo de un bloque SHA-256 consume 457 tokens del stream, lo que condiciona la latencia por hash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen3.5-0.8B-qwencoin (este) | 2,18B | no disponible | SHA-256 fusionado en pesos + herramientas de nodo | Apache 2.0 |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | LLM conversacional general | Apache 2.0 |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con el modelo base ni con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce que el modelo miscopia digitos hexadecimales al recitar el digest tras el `<tool_response>`; el valor fiable es el que calculan los pesos, no la copia textual.
- La exactitud del hash depende del kernel: en backends con redondeo distinto el digest puede ser incorrecto, por lo que hay que comparar con `hashlib` y usar `tools/probe_backend.py`.
- No es un modelo entrenado: las capacidades conversacionales son las del Qwen3.5-0.8B base, con posible degradacion por la fusion de capas.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de alucinacion.
- El ecosistema Qwencoin (cadena, ordinals, grafo de identidad) es experimental y no hay evidencia independiente de su seguridad ni de su descentralizacion.
- Uso comercial permitido por Apache 2.0, pero las herramientas de nodo y las operaciones de escritura dependen de aprobacion explicita del propietario; conviene revisar el proyecto antes de integrarlo en produccion.
- La busqueda web no devolvio informacion tecnica relevante: los resultados corresponden a un juego de cartas homonimo, sin relacion con el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto Qwencoin: https://huggingface.co/staccs/qwencoin
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Coleccion Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Amazon Ergo x Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Coleccion Inkling x QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Coleccion Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Sitio aichat.fyi: https://aichat.fyi
