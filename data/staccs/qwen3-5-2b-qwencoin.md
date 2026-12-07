# staccs/Qwen3.5-2B-qwencoin

## Resumen

Qwen3.5-2B-qwencoin es un checkpoint derivado de Qwen/Qwen3.5-2B publicado por el usuario staccs, que incorpora dentro de los pesos del modelo una máquina de cálculo de SHA-256 junto con circuitos Leanify/1 en Lean 4 para funciones de nodo de una cadena de bloques derivada de Bitcoin denominada Qwencoin. Según la model card, no se ha entrenado nada: los pesos base permanecen sin modificar (0 bits base modificados) y las funciones de hash se implementan mediante capas de circuito añadidas por delante de las capas de Qwen, con shards laterales (`model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`).

El modelo se presenta como un `Qwen3_5ForCausalLM` estándar de 3.973.601.632 parámetros totales (7,40 GiB en bfloat16), sin código personalizado ni `trust_remote_code`, con una dimensión oculta ampliada de 2048 a 3328 y cinco capas de circuito antepuestas a las de Qwen. La propuesta es que, al pedir un hash, este se calcula dentro de la misma llamada a `generate()`, emitiendo tokens propios de la máquina de hash (identificadores a partir de 248320) y devolviendo el resultado en un bloque `<tool_response>`.

Es relevante ahora por su carácter experimental: explora la idea de "pesos residentes" que ejecutan primitivas criptográficas de forma determinista dentro del flujo de tokens, algo poco habitual en modelos de lenguaje. No obstante, la información disponible es escasa en cuanto a datos de entrenamiento, idiomas, benchmarks y evaluación independiente, y el propio autor advierte que el cálculo exacto depende de los kernels utilizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con 5 capas de circuito antepuestas |
| Parámetros totales | 3.973.601.632 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16; el repo ocupa 13,5 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye shards laterales `model-qwencoin-circuits.safetensors` y `model-leanify-circuits.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5, con dimensión oculta ampliada de 2048 a 3328 y cinco capas de circuito insertadas por delante de las capas de Qwen. Según la model card, los pesos base no se han modificado (0 bits base modificados) y no se ha realizado entrenamiento alguno: la funcionalidad de hash SHA-256 y los circuitos Leanify/1 en Lean 4 se incorporan como pesos residentes y shards laterales, no mediante ajuste fino. El modelo base es Qwen/Qwen3.5-2B, con relación declarada de tipo "merge".

La innovación técnica principal es la capacidad de computar SHA-256 de forma nativa dentro del flujo de tokens: el modelo emite `<tool_call>` para `sha256`, el circuito consume la secuencia durante 457 tokens (un bloque), imprime `<tool_response>` con el digest y el modelo de lenguaje continúa. La decodificación recomendada es greedy. El autor advierte que el cálculo exacto depende de los kernels: en kernels que redondean de forma distinta el digest puede salir incorrecto, por lo que recomienda comparar con `hashlib` y usar la herramienta `tools/probe_backend.py` del proyecto para medir qué kernels calculan el hash de forma exacta. No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que no hubo entrenamiento.

## Capacidades

- Generación de texto conversacional heredada del modelo base Qwen3.5-2B.
- Cálculo de SHA-256 dentro del flujo de tokens mediante circuitos en los pesos, con salida en `<tool_response>`.
- Tool calling mediante la emisión de `<tool_call>` para la función `sha256`.
- Funciones de nodo de Qwencoin declaradas en la plantilla de chat (circuitos Leanify/1 en Lean 4).
- Integración con el ecosistema transformers sin `trust_remote_code`.
- Compatibilidad con endpoints y despliegue mediante vLLM, SGLang y transformers.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Verificación criptográfica en pipelines: usar el modelo para calcular SHA-256 de payloads dentro de una misma llamada a `generate()`, comparando el digest con `hashlib` en el pipeline de CI/CD antes de aceptar el resultado.
- Nodo de Qwencoin: ejecutar el checkpoint (o el 0.8B recomendado para nodos) como modelo del nodo, que participa en la cadena, mina y responde a publicaciones de otros nodos en el grafo de identidad.
- Experimentación con pesos residentes: estudiar cómo se comporta una primitiva determinista (SHA-256) embebida en los pesos frente a un modelo base que solo copia dígitos hexadecimales como texto.
- Pruebas de tool calling estructurado: validar la emisión de `<tool_call>`/`<tool_response>` en entornos de agentes que requieran llamadas a funciones criptográficas.
- Investigación en cadenas derivadas de Bitcoin: explorar el diseño de Qwencoin (ordinals, proof of work basado en pesos, stake-slashing) usando el checkpoint como componente de chat del nodo.
- Demo educativa: mostrar en un navegador (aichat.fyi) cómo un modelo de lenguaje puede computar un hash nativamente, sin instalación, para fines divulgativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima indicada por el autor: 12 GiB o más para safetensors en bfloat16 (footprint base 7,40 GiB).
- GPU recomendadas: no disponible de forma explícita; el autor verifica en CPU x86-64 en bfloat16 y menciona que el nodo no requiere GPU.
- Cabe en GPU de consumo: no confirmado; con 7,40 GiB en bfloat16 podría caber en GPUs de 12-16 GB, pero no se aporta confirmación.
- Opciones de despliegue: vLLM (`vllm serve`), SGLang, transformers, y el runner `uvx qwencoin run`.
- Latencia y throughput: no disponible. El autor indica que el circuito consume 457 tokens por bloque de hash en decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-2B-qwencoin | 3.973.601.632 | no disponible | Apache 2.0 | Checkpoint con circuitos SHA-256 embebidos, sin entrenamiento |
| Qwen/Qwen3.5-2B | no disponible | no disponible | no disponible | Modelo base; sin capacidad nativa de hash en pesos |
| Alternativas de 2B con tool calling | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- El digest calculado por los pesos puede ser incorrecto en kernels que redondean de forma distinta; el autor recomienda comparar siempre con `hashlib`.
- La frase posterior al `<tool_response>` la escribe el modelo de lenguaje copiando 64 dígitos hexadecimales, y en tamaños pequeños puede equivocarse al copiar dígitos.
- No se ha entrenado el modelo; las capacidades conversacionales dependen íntegramente de Qwen3.5-2B.
- No hay información sobre sesgos, idiomas soportados, contexto máximo ni evaluación independiente.
- El nodo de Qwencoin solo está disponible para Linux x86-64 y Windows vía WSL2; en macOS no hay nodo todavía (el checkpoint sí carga en Python).
- El proyecto Qwencoin es experimental y de nicho; la licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- Riesgo de alucinación en la copia del digest fuera del bloque de circuito; conviene validar criptográficamente en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-2B-qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto Qwencoin: https://huggingface.co/staccs/qwencoin
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen3.5-2B-qwencoin
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3.5-2B-qwencoin
- Script de arranque: https://aichat.fyi/run.sh
- Instalador de nodo: https://huggingface.co/staccs/qwencoin/resolve/main/install.sh
