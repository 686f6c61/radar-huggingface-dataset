# staccs/Qwen3.5-4B-qwencoin

## Resumen

Qwen3.5-4B-qwencoin es un checkpoint derivado de Qwen/Qwen3.5-4B publicado por el usuario staccs en Hugging Face, con licencia Apache 2.0. El autor lo presenta como una "fusión" (merge) en la que se ha integrado una máquina de cálculo SHA-256 directamente en los pesos del modelo, de modo que la función de hash se computa dentro de la misma llamada a `generate()` sin código personalizado ni `trust_remote_code`. Según la model card, el resultado es un `Qwen3_5ForCausalLM` estándar con 7.660.604.096 parámetros (frente a los 4B del modelo base, de ahí el nombre), 14,3 GB de pesos y una dimensión oculta ampliada de 2560 a 3840, con cinco capas de "circuito" antepuestas a las de Qwen.

El modelo forma parte del ecosistema "Qwencoin", una propuesta de cadena derivada de Bitcoin en la que el autor plantea que la función de hash y la prueba de trabajo sean los propios pesos de un modelo de lenguaje, complementada con ordinales y un grafo de identidad con slashing. Este checkpoint concreto se describe como la base fundacional del ecosistema, ampliada después con un shard de 252 tensores de circuito y 145 acciones de la plataforma aichat.fyi. La model card indica explícitamente que "no se entrenó nada": el SHA-256 se ejecuta mediante tensores de predicados dispersos y matrices INT16 de prueba de trabajo integradas en los pesos.

Es relevante ahora por su enfoque poco habitual (cómputo criptográfico verificable dentro de los pesos de un transformer) y por su compatibilidad con la librería transformers estándar, lo que permite cargarlo con `AutoModelForCausalLM`. No obstante, conviene tratarlo con cautela: el proyecto mezcla afirmaciones técnicas verificables con marketing de criptomonedas, y los resultados de búsqueda web no aportan información independiente sobre el modelo (solo aparecen resultados de un juego de cartas homónimo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con 5 capas de circuito SHA-256 antepuestas |
| Parametros totales | 7.660.604.096 (7,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; el autor menciona ejecución en bfloat16) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5-4B, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,3 GB; pesos del modelo 14,3 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de la familia Qwen3.5, con la particularidad de que el autor ha insertado cinco capas de "circuito" delante de las capas de Qwen y ha ensanchado la dimensión oculta de 2560 a 3840. Según la model card, el SHA-256 se implementa mediante 164 tensores de predicados dispersos (pasos de predicado SHA-256) y 72 matrices INT16 de prueba de trabajo QWork/1, más 16 tablas de búsqueda y esquemas de aichat.fyi, empaquetados en un fichero `model-qwencoin-circuits.safetensors` de 505,08 MiB. El autor afirma que no se usó `hashlib` y que el margen de precisión FP32 es de 55,55 veces (max_row_l1 = 302.002 frente a 2^24 = 16.777.216), con verificación por ablación: alterar cualquier etapa del circuito rompe la paridad criptográfica.

La model card insiste en que "no se entrenó nada": no hay datos de entrenamiento, tokens procesados, RLHF ni DPO descritos para este checkpoint. El mecanismo es una fusión de pesos (base_model_relation: merge) que incorpora la máquina de hash al modelo base. El autor advierte que la máquina de hash requiere kernels que la computen de forma exacta y que, en kernels con redondeo distinto, el digest puede salir incorrecto, por lo que recomienda comparar con `hashlib` y usar la herramienta `tools/probe_backend.py` del proyecto para medir qué kernels son válidos en cada máquina.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B (etiquetas de chat aplicadas mediante `apply_chat_template`).
- Cálculo de SHA-256 dentro del flujo de tokens: el modelo emite `<tool_call>` para `sha256`, el circuito consume el flujo durante 457 tokens (un bloque) y devuelve `<tool_response>` con el digest.
- Tool calling declarado en la plantilla de chat, con 23 herramientas de nodo Qwencoin según la model card.
- Capacidades de agente y razonamiento multi-paso, según el autor, con 145 acciones de aichat.fyi "usadas a mitad de pensamiento" (111 de solo lectura y 34 de escritura sujetas a aprobación del propietario).
- Soporte de decodificación greedy determinista para el cómputo de hash.
- Capacidades multilingües: no confirmadas de forma independiente; dependen del modelo base.
- Capacidades especiales adicionales (visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Verificación criptográfica local: un desarrollador puede pedir al modelo el SHA-256 de una secuencia de bytes y comprobar el digest contra `hashlib` en su propia máquina, sin depender de una API remota.
- Nodo de la red Qwencoin: el autor distribuye un comando de instalación que despliega un nodo (qwencoind + ord + minero + identidad en el grafo) que sincroniza con la cadena pública y usa el checkpoint de 0,8B como modelo del nodo.
- Auditoría de integridad de pesos: el fichero de circuitos permite inspeccionar 252 tensores verificables y comprobar la paridad criptográfica mediante ablación, útil para estudiar cómo se comporta un transformer cuando se le incrustan circuitos deterministas.
- Investigación sobre cómputo verificable en modelos: sirve como banco de pruebas para medir qué kernels (CPU x86-64, GPU) reproducen exactamente el digest y cuáles introducen error de redondeo.
- Experimentos de tool calling con herramientas de infraestructura: las 23 herramientas de nodo declaradas en la plantilla permiten probar flujos de agente con operaciones de lectura y escritura separadas por aprobación.
- Integración en pipelines de agentes con acciones de plataforma: las 145 acciones de aichat.fyi (grafo social, bonding curves, CLOB/Perps, DEX AMM/OTC, Ord/Runes, transporte E2EE/Tor) permiten construir prototipos de agentes que operan sobre esos servicios, siempre con las operaciones de escritura sujetas a aprobación explícita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparables; solo describe el comportamiento del cómputo de hash (457 tokens por bloque, decodificación greedy, digest verificado contra `hashlib` en bfloat16 sobre CPU x86-64).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan 14,3 GB, por lo que se necesitan al menos ~15-16 GB de VRAM para cargarlos sin cuantizar; el autor indica que el checkpoint de 0,8B del nodo requiere unos 9 GB de memoria.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 4090 (24 GB) o superior (A100, H100) permitirían cargar los pesos en bfloat16. No hay datos de latencia ni throughput.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas de 24 GB (RTX 3090/4090) en bfloat16; en tarjetas de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (método documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están confirmados y podrían no soportar las capas de circuito personalizadas.
- El autor probó el modelo en bfloat16 sobre CPU x86-64; advierte que el digest puede ser incorrecto en kernels con redondeo distinto y recomienda verificar con `hashlib` y `tools/probe_backend.py`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-qwencoin | 7,66B (4B base + circuito) | No disponible | Apache 2.0 | SHA-256 en los pesos, tool calling de nodo |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Apache 2.0 | Modelo base sin circuito; el autor lo usa como referencia de comparación de copia de dígitos |
| Alternativas de 4B de propósito general | ~4B | No disponible | Variable | No se dispone de datos comparativos en la información proporcionada |

No hay datos de benchmarks que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- El autor reconoce que, tras el digest calculado por los pesos, la frase posterior la genera el modelo de lenguaje copiando 64 dígitos hexadecimales, y que en tamaños pequeños se equivoca al copiar dígitos; el digest fiable es el de `<tool_response>`, no el texto generado.
- El cómputo de hash depende del kernel: en backends con redondeo distinto el digest puede ser incorrecto; es imprescindible verificar contra `hashlib`.
- No hay información sobre sesgos, alucinación o calidad conversacional más allá de lo heredado del modelo base Qwen3.5-4B, que no se documenta en la información disponible.
- Los idiomas soportados no están confirmados; dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema Qwencoin (cadena, nodo, acciones de aichat.fyi) tiene sus propias condiciones no detalladas en la información proporcionada.
- El proyecto mezcla afirmaciones técnicas con marketing de criptomonedas; los resultados de búsqueda web no aportan verificación independiente (solo aparece un juego de cartas homónimo), por lo que conviene tratar las cifras de la model card como afirmaciones del autor no auditadas.
- El modelo no ha sido entrenado para este fin según el propio autor; su comportamiento en producción fuera del caso de hash y tool calling es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Qwen3.5-4B-qwencoin
- Proyecto Qwencoin: https://huggingface.co/staccs/qwencoin
- Inspector de circuitos (Space): https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Dataset SFT/DPO: https://huggingface.co/datasets/staccs/qwencoin-aichat-midthought-sft-dpo
- Colección Universal Qwencoin: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Colección Amazon Ergo × Qwencoin: https://huggingface.co/collections/staccs/amazon-ergo-x-qwencoin-6b0f27f25200dfedb058ee3b
- Colección Inkling × QWork: https://huggingface.co/collections/staccs/inkling-2-mini-qwork-6b02fea723ae3179f1969a8b
- Colección Qwencoin Core: https://huggingface.co/collections/staccs/qwencoin-6af6b0cf5a03b5dfc26f52d2
- Repositorio GitHub: https://github.com/staccDOTsol/qwencoin
- Plataforma aichat.fyi: https://aichat.fyi
