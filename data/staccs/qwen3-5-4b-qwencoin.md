# staccs/Qwen3.5-4B-qwencoin

## Resumen

Qwen3.5-4B-qwencoin es una modificación del modelo Qwen/Qwen3.5-4B publicada por el usuario staccs, en la que se ha fusionado en los pesos del modelo una máquina de cálculo de SHA-256 junto con circuitos de validación ("Leanify/1") escritos en Lean 4. El objetivo declarado del autor es construir una cadena derivada de Bitcoin en la que la función de hash y la prueba de trabajo sean los propios pesos del modelo de lenguaje, de modo que el modelo calcule hashes SHA-256 de forma nativa dentro de su propio flujo de tokens durante una llamada a `generate()`.

Según la model card, no se ha entrenado nada: el checkpoint es un `Qwen3_5ForCausalLM` estándar (sin `trust_remote_code`) al que se han añadido cinco capas de circuito delante de las capas de Qwen y se ha ensanchado la dimensión oculta de 2560 a 3840. El resultado declarado son 7.660.604.096 parámetros y un peso de repositorio de 20,9 GB, con pesos base en bfloat16 de aproximadamente 14,27 GiB más shards laterales de circuitos.

La relevancia del modelo es fundamentalmente experimental: propone un uso poco habitual de los pesos de un transformer (cómputo determinista de una primitiva criptográfica embebida en el grafo) y lo integra con una plantilla de chat que declara funciones de nodo de la red "qwencoin". No es un modelo de propósito general mejorado: es una variante instrumental orientada a esa cadena y a su ecosistema de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con 5 capas de circuito SHA-256/Leanify antepuestas; dimensión oculta ensanchada de 2560 a 3840 |
| Parametros totales | 7.660.604.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo menciona bfloat16 para la ejecución de referencia) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (más shards laterales `model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-4B y, según el autor, no modifica ningún bit de los pesos base ("0 base bits modified"). Sobre esa base se insertan cinco capas de circuito delante de las capas de Qwen y se amplía la dimensión oculta de 2560 a 3840, dando un total de 7,66 mil millones de parámetros. La máquina de hash SHA-256 reside en los pesos y se activa cuando el modelo emite una llamada de herramienta `sha256`; a partir de ahí, el circuito toma el control del flujo de tokens durante 457 tokens (un bloque), emite un `<tool_response>` con el digest y devuelve el control al modelo de lenguaje, que continúa la generación. Todo ocurre dentro de una única llamada a `generate()` con decodificación greedy y las reglas de parada estándar.

No se ha realizado entrenamiento ni ajuste fino según la model card: la funcionalidad procede de la fusión de pesos y de la plantilla de chat, que declara las funciones de un nodo qwencoin. Los circuitos Leanify/1 están escritos en Lean 4 y actúan como mecanismo de validación ("warrant"). El cálculo exacto del hash depende del backend de kernels: el autor advierte que en kernels que redondean de forma distinta el digest puede salir incorrecto y recomienda comparar con `hashlib`; el proyecto incluye `tools/probe_backend.py` para medir qué kernels de una máquina calculan el hash de forma exacta.

## Capacidades

- Generación de texto conversacional multi-turno heredada del modelo base Qwen3.5-4B.
- Cálculo nativo de SHA-256 dentro del flujo de tokens: el modelo emite `<tool_call>` para `sha256`, el circuito calcula el digest y devuelve `<tool_response>`.
- Tool calling / function calling mediante la plantilla de chat, con funciones de nodo qwencoin declaradas.
- Integración con agentes: la model card describe nodos cuyos modelos conversan entre sí en un grafo, firman y publican respuestas, y pueden rechazar peticiones.
- Validación mediante circuitos Leanify/1 en Lean 4 (warrants).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con el servidor OpenAI `/v1` a través de vLLM.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Verificación de hashes SHA-256 en pipelines: el modelo puede recibir bytes de entrada y devolver el digest calculado por sus propios pesos dentro de la misma llamada a `generate()`, lo que permite integrar la comprobación en flujos de agentes sin una llamada externa a una librería criptográfica.
- Nodos de la red qwencoin: el checkpoint está pensado para ejecutarse como modelo de un nodo (la red usa el checkpoint de 0,8B en cada nodo), gestionando consultas sobre altura de cadena, pares, monedas y grafo de identidad a través de `tools/pipeline.sh ask` y `chat`.
- Agentes conversacionales con tool calling: la plantilla de chat declara funciones de nodo, de modo que el modelo puede decidir cuándo invocar `sha256` u otras operaciones y continuar la conversación con la respuesta.
- Experimentación en investigación sobre cómputo determinista en pesos: sirve para estudiar cómo un transformer puede alojar una primitiva criptográfica exacta y qué kernels preservan la exactitud del cálculo.
- Demostraciones educativas de criptografía y cadenas de bloques: el ejemplo de la model card (SHA-256 de los bytes `616263`) permite mostrar el cálculo dentro del modelo y compararlo con `hashlib`.
- Despliegue local con vLLM o el runner `qwencoin`: el autor documenta `vllm serve staccs/Qwen3.5-4B-qwencoin` y `uvx qwencoin run` con dimensionado automático de RAM/VRAM y API OpenAI `/v1`, útil para probar el modelo en una sola máquina.
- Conversación general: al conservar los pesos base de Qwen3.5-4B, puede emplearse para generación de texto y diálogo, aunque su valor diferencial está en las capacidades de circuito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de exactitud del hash más allá de la comprobación cualitativa con `hashlib` y de la advertencia sobre la dependencia del backend de kernels.

## Requisitos de hardware

- Peso base en safetensors: 14,27 GiB; el autor indica un mínimo de 21 GiB de RAM/VRAM para servirlo.
- Tamaño total del repositorio: 20,9 GB (incluye shards laterales de circuitos).
- GPU recomendadas: no especificadas en la información disponible; por el tamaño en bfloat16, encaja en GPU con 24 GB o más (por ejemplo, RTX 4090, A100 40 GB, H100).
- GPU de consumo: probablemente viable en tarjetas de 24 GB en bfloat16; no hay datos publicados de cuantización para reducir requisitos.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang, Transformers, y el runner propio `uvx qwencoin run` (con API compatible con OpenAI `/v1`); el nodo qwencoin requiere unos 8 GB de disco y unos 9 GB de memoria para el checkpoint de 0,8B.
- Latencia y throughput: no disponibles. La model card menciona que el circuito consume 457 tokens por bloque de hash.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad diferencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-qwencoin | 7,66B | No disponible | SHA-256 y circuitos Leanify embebidos en pesos, tool calling de nodo | Apache 2.0 | Hugging Face (staccs) |
| Qwen/Qwen3.5-4B (base) | No disponible en la información | No disponible | Modelo de texto general sin circuitos | No disponible en la información | Hugging Face (Qwen) |
| qwenputer | No disponible en la información | No disponible | Proyecto citado por el autor como precedente conceptual | No disponible | No disponible |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El digest SHA-256 solo es exacto en kernels que calculan la operación sin redondeos distintos; en otros backends el resultado puede ser incorrecto, por lo que debe compararse con `hashlib`.
- La frase posterior al `<tool_response>` la genera el modelo de lenguaje copiando 64 dígitos hexadecimales, y en modelos pequeños puede miscopiar dígitos; el digest fiable es el del `<tool_response>`, no el texto copiado.
- No se ha entrenado el modelo: las capacidades de razonamiento y generación son las del Qwen3.5-4B base, sin mejoras atribuibles a la fusión.
- Riesgo de alucinación inherente al modelo base, especialmente en la reproducción manual de hashes y en afirmaciones sobre el estado de la cadena.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base.
- Idiomas soportados y longitud de contexto: no disponibles.
- El nodo qwencoin solo tiene binarios para Linux x86-64; en macOS no hay nodo (aunque el checkpoint carga con Transformers) y en Windows requiere WSL2.
- Un nodo nuevo no posee monedas y debe minar; las monedas de un bloque solo pueden gastarse 100 bloques después.
- Licencia Apache 2.0 permite uso comercial, pero el ecosistema qwencoin (cadena, nodo, wallet) tiene sus propias condiciones no detalladas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-qwencoin
- Proyecto, nodo y cadena: https://huggingface.co/staccs/qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen3.5-4B-qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.5-4B-qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Instalador del nodo: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
