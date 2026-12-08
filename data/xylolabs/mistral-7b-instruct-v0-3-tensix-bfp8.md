# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una versión cuantizada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura transformer decoder-only de 7.248 millones de parámetros del original, pero sustituye los pesos de atención y MLP por formatos de bloque de coma flotante (bfloat8_b y bfloat4_b) que las NPU de Tenstorrent procesan de forma nativa a través de tt-metal y TTNN.

La relevancia de esta ficha radica en que no se trata de una cuantización genérica para GPU, sino de un empaquetado específico para hardware Tensix, con una degradación medida frente al modelo en BF16 (KL medio de 0,00070 para BFP8 y 0,03221 para BFP4 sobre 16.288 posiciones de texto en inglés y coreano). Esto lo convierte en una pieza útil para quienes despliegan inferencia en aceleradores Tenstorrent y necesitan reducir el espacio de pesos y el ancho de banda de memoria sin salir del ecosistema tt-metal.

El repositorio incluye dos carpetas de formatos (bfp4 y bfp8), scripts de empaquetado y verificación, y requisitos de versión de tt-metal (v0.81.1). La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial con las condiciones habituales de atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens; este dato no se reitera en la model card) |
| Tipos de cuantizacion | BFP8 (bfloat8_b) y BFP4 (bfloat4_b) en atención y MLP; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano, pero no se declara un listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos JSON de cuantizacion: quant4.json, index.json) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B-Instruct-v0.3, un transformer decoder-only denso con atención de ventana deslizante y RoPE, ajustado por instrucciones mediante SFT y DPO por parte de Mistral AI. Xylolabs no reentrena el modelo: aplica una cuantización de bloque de coma flotante (block floating point) sobre las matrices de atención y MLP, dejando el resto de capas en bf16. El proceso se documenta en el repositorio tensix-bfp-gptq y se materializa en dos variantes: BFP4 (atención y MLP en bfloat4_b) y BFP8 (atención y MLP en bfloat8_b).

La innovación técnica no está en el entrenamiento sino en el empaquetado para hardware Tensix: los pesos se reorganizan en tiles compatibles con TTNN (TILE_LAYOUT), se almacenan en DRAM del dispositivo y se verifican mediante scripts (pack_tensix.py, verify_grid.py) que comprueban la ida y vuelta de los valores empaquetados. La evaluación de fidelidad se hace con divergencia KL frente a BF16 sobre 16.288 posiciones de WikiText-2 y Wikipedia en coreano, con un límite de 1,5 veces la referencia Q4_K_M. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset, ya que corresponden al modelo base y no se detallan aquí.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del ajuste de Mistral-7B-Instruct-v0.3.
- Razonamiento de un solo turno y multi-turno con plantilla de chat (apply_chat_template).
- Generación de código y resolución de tareas de matemáticas básicas, según las capacidades del modelo base.
- Soporte de tool calling y function calling, siempre que el runtime de inferencia lo implemente (no se documenta explícitamente en esta model card).
- Capacidades multilingües del modelo base, con evaluación KL que cubre inglés y coreano.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal v0.81.1 y TTNN, con precisión configurable por capa (ff1_3, ff2, wqkv, wo, kv_cache, activation).
- No se documentan modos de pensamiento explícitos, visión ni audio en esta variante.

## Casos de uso

- Despliegue de inferencia en aceleradores Tenstorrent: el modelo está empaquetado para Wormhole y Blackhole, por lo que encaja en clústeres o estaciones con NPU Tensix donde no se quiere depender de GPU NVIDIA.
- Reducción de huella de memoria en entornos Tensix: la variante BFP8 ocupa 7,953 GB empaquetados y la BFP4 4,463 GB, lo que permite ejecutar el modelo en dispositivos con DRAM limitada frente a los ~14 GB en bf16.
- Servicio de chat y asistencia técnica: al conservar la plantilla de chat y las capacidades del modelo base, puede gestionar conversaciones multi-turno en aplicaciones de atención al cliente con contexto moderado.
- Generación de código asistida en pipelines internos: útil para autocompletado y revisión de parches en flujos de CI/CD, siempre que el runtime de Tenstorrent exponga tool calling.
- Evaluación de fidelidad de cuantización: el repositorio incluye métricas KL y scripts de verificación, por lo que sirve como banco de pruebas para comparar BFP4 frente a BFP8 en tareas reales.
- Investigación en hardware emergente: permite a investigadores medir el impacto de la cuantización de bloque en un modelo instructivo conocido sobre una arquitectura NPU distinta de la GPU.
- Prototipado de asistentes multilingües: la evaluación cubre inglés y coreano, lo que respalda su uso en demos bilingües sobre Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta métricas de fidelidad de cuantización frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| BFP4 (bfloat4_b) | 4,463 | 0,03221 |
| BFP8 (bfloat8_b) | 7,953 | 0,00070 |

La evaluación KL cubre 16.288 posiciones de WikiText-2 (inglés) y Wikipedia en coreano, con y sin plantilla de chat, y un límite de 1,5 veces la referencia Q4_K_M. No se aportan resultados de MMLU, HumanEval, GSM8K ni comparativas de throughput.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP8 ~7,953 GB empaquetados; BFP4 ~4,463 GB empaquetados; el resto de capas en bf16 añade overhead adicional.
- Hardware objetivo: NPU Tenstorrent Tensix Wormhole y Blackhole; no está pensado para GPU convencional, aunque el ejemplo de transformers puede ejecutarse en bf16 con device_map="auto".
- GPU de consumo: no aplica como destino principal; en GPU requeriría al menos ~14 GB en bf16 para el modelo completo, por lo que encajaría en RTX 4090 (24 GB) o A100/H100 solo como ejecución en bf16, no como formato Tensix.
- Despliegue: tt-metal v0.81.1, TTNN, tt-transformers (demo simple_text_demo.py con --use_hf_rope), y transformers para la carga en bf16.
- Latencia y throughput: no disponibles en la información proporcionada; la model card remite a BENCHMARKS.md para la comparativa completa, sin cifras en el texto extraído.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-Tensix-BFP8 (este) | 7,25 B | no disponible | safetensors BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face (183 descargas) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens (modelo base) | safetensors bf16 | Apache 2.0 | Hugging Face (oficial) |
| Mistral-7B-Instruct-v0.3 cuantizado Q4_K_M (GGUF) | 7,25 B | 32.768 tokens | GGUF | Apache 2.0 | Hugging Face / llama.cpp |
| Mistral-7B-Instruct-v0.3 AWQ/GPTQ | 7,25 B | 32.768 tokens | safetensors cuantizado | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks de esta versión Tensix frente a alternativas de otros fabricantes. La diferencia clave es el destino de hardware: Tensix BFP8/BFP4 solo es óptimo en NPU Tenstorrent, mientras que GGUF y AWQ/GPTQ están orientados a GPU y CPU.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL 0,03221 frente a 0,00070 en BFP8); para producción sensible a calidad se recomienda BFP8.
- El modelo está empaquetado para Tensix y requiere tt-metal v0.81.1 y --use_hf_rope; no es un sustituto directo de un checkpoint estándar en GPU.
- No se declara un listado oficial de idiomas soportados; la evaluación KL solo cubre inglés y coreano.
- No se documentan resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no se puede avalar su rendimiento en tareas específicas más allá de la fidelidad de cuantización.
- Riesgo de alucinación inherente al modelo base Mistral-7B-Instruct-v0.3, no mitigado por esta variante.
- Sesgos heredados del modelo base y de los datos de entrenamiento originales, no reevaluados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios de Xylolabs y citar el modelo base de Mistral AI.
- El repositorio pesa 28,5 GB e incluye ambas carpetas de formatos; la descarga selectiva por carpeta es necesaria para no arrastrar todo el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8/blob/main/BENCHMARKS.md
