# staccs/Qwen3.5-0.8B-qwencoin

## Resumen

Qwen3.5-0.8B-qwencoin es un checkpoint derivado de Qwen/Qwen3.5-0.8B publicado por el usuario staccs dentro del proyecto QwenCoin, una propuesta de cadena derivada de Bitcoin en la que la funcion de hash y la prueba de trabajo se apoyan en los pesos de un modelo de lenguaje. El checkpoint no ha sido entrenado: parte del modelo base de Qwen y le fusiona en los pesos una maquina de SHA-256, ademas de declarar en la plantilla de chat las funciones de un nodo de la cadena (herramienta `sha256`, tool calling, gates de custodia y voto).

Tecnicamente es un `Qwen3_5ForCausalLM` estandar, sin codigo personalizado ni `trust_remote_code`, con 2.175.833.760 parametros reales segun los safetensors (frente a los 0,8B nominales del nombre), hidden de 1024 ensanchado a 2240 y cinco capas de circuito delante de las de Qwen. El repositorio ocupa 13,3 GB y distribuye pesos en bfloat16 (4,05 GiB en un unico archivo safetensors) junto con un archivo separado `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.

Su relevancia es experimental y muy de nicho: demuestra que un transformer puede computar SHA-256 de forma nativa dentro del mismo `generate()`, emitiendo tokens propios de la maquina de hash (ids a partir de 248320) en lugar de delegar en una herramienta externa. Es un artefacto de investigacion sobre computacion en pesos, no un modelo de proposito general listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con 5 capas de circuito SHA-256 antepuestas |
| Parametros totales | 2.175.833.760 (2,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (usado en el calculo de KV de la model card) |
| Tipos de cuantizacion | ninguno en este repo; solo bfloat16 (la model card indica "full-precision only") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y `model-qwencoin-circuits.safetensors`; el tag `gguf` aparece en el repo pero la model card afirma que no hay GGUF cuantizado |
| Hidden size | 1024 ensanchado a 2240 |
| Tamano del repo | 13,3 GB |
| Descargas | 2.991 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo es un decoder-only transformer de la familia Qwen3.5 al que se le han fusionado ("merge") los pesos de una maquina de SHA-256, de modo que las cinco capas de circuito situadas delante de las capas de Qwen ejecutan el computo del hash dentro del flujo de tokens. No hay entrenamiento: la model card es explicita ("Nothing was trained"), se trata de una fusion de pesos sobre el checkpoint base. El vocabulario se extiende con tokens dedicados a la maquina de hash a partir del id 248320, de forma que la generacion puede alternar tokens de lenguaje y tokens de computo.

El flujo de inferencia es peculiar: ante una peticion de hash, el modelo emite `<tool_call>` para `sha256`, el circuito consume la secuencia durante 457 tokens (un bloque), escribe `<tool_response>` con el digest y el modelo de lenguaje continua. La decodificacion es greedy con las reglas de parada estandar. El proyecto incluye un script `tools/probe_backend.py` para verificar que el kernel del hardware de destino computa el hash de forma exacta; en kernels que redondean de forma distinta el digest puede salir incorrecto, por lo que se recomienda comparar con `hashlib`.

## Capacidades

- Generacion de texto conversacional heredada del modelo base Qwen3.5-0.8B.
- Computo nativo de SHA-256 dentro del propio `generate()`, sin llamada a herramienta externa, mediante tokens de circuito.
- Tool calling: emite `<tool_call>` para la funcion `sha256` y consume `<tool_response>`.
- Declaracion en la plantilla de chat de las funciones de un nodo QwenCoin (custodia con BIP340, gates de voto, `permitted(payload)`).
- Soporte del marco Leanify/1 para verificacion de razonamiento en cuatro capas (construccion de razonamiento, eleccion de premisas y axiomas, encuadre del problema como juego finito, criterios de solucion y gates de accion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de digests SHA-256 en el propio flujo de generacion: util para pipelines donde se quiere que el modelo produzca y consuma hashes sin orquestador externo, aunque requiere validar el resultado con `hashlib` por el riesgo de kernel.
- Prototipos de cadenas con prueba de trabajo basada en modelos: el checkpoint sirve como nodo de la red QwenCoin, con wallet y cadena incluidas en el comando de arranque del proyecto.
- Investigacion sobre computacion en pesos: banco de pruebas para estudiar como un transformer ejecuta un algoritmo determinista (SHA-256) dentro de su espacio de tokens.
- Experimentos de tool calling estructurado: el par `<tool_call>` / `<tool_response>` con circuito intermedio es un caso de estudio de agentes con herramientas computadas internamente.
- Verificacion formal de razonamiento de agentes: el marco Leanify/1 permite auditar trazas con un ledger SHA-256 residente, util en entornos donde se exige trazabilidad criptografica de las decisiones.
- Despliegue en hardware modesto para demos: con 4,15 GiB totales (pesos mas KV fp16 a 8.192 tokens) cabe en GPU de 24 GB y en el Strix Halo de 128 GB, lo que facilita entornos de prueba sin infraestructura dedicada.
- Educacion y divulgacion: ejemplo didactico de fusion de circuitos en pesos y de extension de vocabulario para computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el comportamiento cualitativo del computo de hash: el digest en `<tool_response>` lo calculan los pesos, pero la frase posterior en la que el modelo copia los 64 digitos hexadecimales puede contener errores de copia en los tamanos pequenos, y la model card remite a su log para comparar con el modelo base.

## Requisitos de hardware

- VRAM estimada: 4,15 GiB en total con pesos bfloat16 (4,05 GiB) mas KV fp16 a 8.192 tokens (0,09 GiB); el estado de atencion lineal no se contabiliza.
- Cabe en GPU de consumo de 24 GB y en cualquier GPU de 36 GB; la model card confirma compatibilidad con el pool HIP medido de 107,87 GiB del Strix Halo de 128 GB.
- GPU recomendadas: no se especifican modelos concretos; la validacion se hizo en CPU x86-64 en bfloat16.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repo, por lo que llama.cpp u Ollama no son viables con los artefactos actuales.
- TensorFold (ROCm, MLX, MPS): anunciado como proximo, con los loaders en PRs abiertas (#4, #5, #6) y sin que se haya generado ningun token desde ningun checkpoint segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad diferencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3.5-0.8B-qwencoin | 2,18B | 8.192 | SHA-256 nativo en pesos, nodo QwenCoin | Apache 2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-0.8B (base) | 0,8B nominales | no disponible | Modelo de texto general | no disponible | Hugging Face |
| Qwen3.5-0.8B con tool calling externo | 0,8B nominales | no disponible | Hash via herramienta fuera del modelo | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (modelos que computan hashes o ejecutan circuitos en pesos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido entrenado; es una fusion de pesos y su calidad conversacional depende enteramente del base Qwen3.5-0.8B.
- Riesgo de error en la copia del digest: la model card advierte que la frase posterior a `<tool_response>` la escribe el modelo de lenguaje copiando 64 digitos hexadecimales y que los tamanos pequenos pueden miscopiar digitos; hay que validar siempre con `hashlib`.
- Dependencia del kernel: en backends que redondean de forma distinta el digest puede salir incorrecto; es obligatorio ejecutar `tools/probe_backend.py` en el hardware de destino.
- El archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto y el modo circuits figura como `pending bake`.
- Sin cuantizacion disponible: no hay GGUF en el repo pese al tag, lo que limita el despliegue en entornos de bajos recursos.
- Idiomas soportados no declarados; no se puede asumir cobertura multilingue.
- Proyecto de un unico autor con 1 like y 2.991 descargas: madurez y soporte comunitario muy limitados.
- El ecosistema TensorFold (ROCm, MLX, MPS) aun no ha generado tokens desde ningun checkpoint, por lo que no es una via de despliegue operativa.
- Uso comercial permitido por Apache 2.0, pero el checkpoint incorpora logica de cadena, custodia y voto cuya idoneidad legal y de seguridad no esta evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto, nodo y cadena: https://huggingface.co/staccs/qwencoin
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PRs de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
