# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantización de precisión mixta (mixed precision) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario steampunque. Se trata de una distribución GGUF pensada para ejecución local con llama.cpp, en la que cada capa del transformer recibe un nivel de cuantización distinto (desde Q4_K hasta Q6_K) con el objetivo de mantener la calidad del modelo original mientras se reduce el tamaño del fichero y se permite la carga completa en una GPU de 24 GB de VRAM.

El modelo base es un transformer MoE (mixture of experts) con capacidades de visión, aproximadamente 35B parámetros totales y unos 3B parámetros activos por token, según la nomenclatura A3B. Incorpora además una capa MTP (multi-token prediction) de unos 0,5B parámetros y un tensor de embeddings por capa de unos 20B parámetros (aproximadamente 10 GB) que debe residir en RAM para obtener un rendimiento de generación aceptable.

La relevancia de esta ficha radica en que documenta una de las pocas cuantizaciones publicadas de este modelo con un esquema de capas explícito y con métricas de perplejidad y throughput medidas por el autor, lo que facilita evaluar su viabilidad en hardware de consumo. La licencia del modelo base y de esta cuantización es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (incluye capas SSM) y torre de visión; capa MTP adicional |
| Parametros totales | 56.376.690.560 (metadatos del Hub); ~35B en el modelo base según nomenclatura |
| Parametros activos | ~3B (MoE, nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) sin YARN, según el autor |
| Tipos de cuantizacion | Q4_E_H (mínimo Q4_K por capa, embeddings por capa Q4_0, embedding Q5_K, salida Q6_K) y Q8_E_H (embeddings por capa Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la torre de visión) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con atención híbrida: la definición de capas del quant incluye tipos de atención clásica (Q, K, V, O) junto con capas SSM (state space model), lo que sugiere una combinación de atención y estado recurrente. Dispone de una torre de visión con proyector multimedia que permite entrada de imágenes y texto, y de una capa MTP (multi-token prediction) de aproximadamente 0,5B parámetros que habilita decodificación especulativa nativa. El modelo base es descrito por el autor como un modelo MoE con RL, aunque no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO).

La innovación principal de esta publicación es el esquema de cuantización por capas: las capas 0 a 40 reciben configuraciones Q4_K, Q5_K o Q6_K según su posición (las primeras y últimas capas con mayor precisión, las intermedias con Q4_K), el embedding de tokens se cuantiza a Q5_K, la salida a Q6_K y el tensor de embeddings por capa a Q4_0 o Q8_0 según la variante. El autor indica que el quant se dimensionó para caber completamente en 24 GB de VRAM dejando espacio para la torre de visión y el contexto, y que se optimizó para una tasa de éxito prácticamente del 100% en un conjunto curado de prompts de razonamiento con muestreo greedy determinista. Se documenta también un parche necesario en llama.cpp (PR 33853) para evitar un SEGV al fusionar qkv durante la conversión.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) que el modelo decide activar o no de forma autónoma.
- Procesamiento de imágenes y texto mediante la torre de visión y el fichero mmproj incluido en el repositorio.
- Generación de código y matemáticas (capacidad inferida del modelo base Qwen4, no verificada con benchmarks en la información disponible).
- Decodificación especulativa mediante la capa MTP integrada y mediante un modelo draft externo (probado con Qwen3 0.6B) con soporte de rollback de contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el modo de pensamiento y el contexto de 1M tokens lo permiten.

## Casos de uso

- Inferencia local en GPU de consumo: el quant Q4_E_H cabe completamente en 24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090), lo que permite ejecutar un MoE de ~35B con ~3B activos en una sola tarjeta sin offload a CPU.
- Despliegue con offload de expertos a CPU: con la configuración `-ot exps=CPU -ngl 99`, el modelo mantiene una tasa de generación aceptable gracias a los pocos parámetros activos, lo que permite ejecutarlo en equipos con 48 GB de RAM y GPU de 8-12 GB.
- Procesamiento de documentos largos: la ventana de 1M tokens sin YARN permite analizar contratos, informes o bases de código extensas en una sola pasada, siempre que se disponga de suficiente VRAM o RAM para el contexto.
- Asistentes multimodales: la torre de visión integrada permite construir aplicaciones de preguntas y respuestas sobre imágenes, capturas de pantalla o diagramas técnicos combinadas con texto.
- Generación de código asistida en local: el modelo puede integrarse en editores o pipelines de CI/CD para revisión y generación de código, aunque el soporte de tool calling no está confirmado en la información disponible.
- Servicio de chat con decodificación especulativa: usando Qwen3 0.6B como draft y la capa MTP, el autor reporta hasta 60 tokens por segundo en una configuración de 2x RTX 4070 con contexto de 8k, adecuado para prototipos de atención al cliente.
- Investigación en cuantización: el esquema de capas documentado sirve como referencia para estudiar el impacto de la precisión mixta por capa en la perplejidad y en la tasa de éxito de tareas de razonamiento.

## Benchmarks y rendimiento

El autor publica datos de perplejidad y de throughput de generación, pero no benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Quant | Tamaño (parámetros) | Perplejidad |
|---|---|---|
| Q4_K_M (ggml.org) | 32,9e9 | no disponible |
| Q4_E_H | 33,6e9 | 7,5 |
| Q8_E_H | 43,9e9 | 7,5 |

Rendimiento de generación medido por el autor (Q4_E_H salvo indicación):

| Configuración | Quant | QKV | Contexto | ND | gen tps |
|---|---|---|---|---|---|
| RTX 4070 + i9-9900K, expertos en CPU | Q4_E_H | F16 | 360k+ | 0 | 30 |
| RTX 4070 + i9-9900K, expertos en CPU | Q4_E_H | Q8_0 | 600k+ | 0 | 29 |
| RTX 4070 + i9-9900K, expertos en CPU | Q8_E_H | F16 | 360k+ | 0 | 28 |
| 2x RTX 4070 (RPC) | Q4_E_H | F16 | 32k+ | 0 | 45 |
| 2x RTX 4070 (RPC) + torre de visión | Q4_E_H | F16 | 32k+ | 0 | 45 |
| 2x RTX 4070 (RPC) | Q4_E_H | Q8_0 | 64k+ | 0 | 44 |
| 2x RTX 4070 (RPC) + especulación | Q4_E_H | F16 | 8k | 4 | 60 |
| 2x RTX 4070 (RPC) + especulación | Q4_E_H | F16 | 8k | 2 | 55 |
| 2x RTX 4070 (RPC) + especulación | Q4_E_H | Q8_0 | 10k | 2 | 55 |

El autor señala que la velocidad en 2x RTX 4070 es aproximadamente la mitad que la de Qwen3.6 35B A3B debido a las lecturas en RAM del tensor de embeddings por capa.

## Requisitos de hardware

- VRAM estimada: 24 GB para carga completa del quant Q4_E_H con espacio para visión y contexto; el Q8_E_H requiere más, aunque el autor indica que también puede ejecutarse en un sistema con 48 GB de RAM.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para carga completa; RTX 4070 (12 GB) o 2x RTX 4070 para configuraciones con offload de expertos a CPU.
- RAM del sistema: 48 GB recomendados para mapear el modelo sin presión de memoria; 32 GB podría funcionar con GPU pequeña según el autor, aunque no está probado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con el quant Q4_E_H; en RTX 4070 solo con offload de expertos a CPU.
- Opciones de despliegue: llama.cpp (servidor con `--lazy-mode off` para cargar el tensor de embeddings por capa en RAM), con soporte de RPC para múltiples GPUs; vLLM, TGI u Ollama no están documentados para este GGUF en la información disponible.
- Latencia y throughput: 28-30 tps con una RTX 4070 y expertos en CPU; 44-45 tps con 2x RTX 4070; hasta 60 tps con especulación y contexto de 8k.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MP-GGUF (esta ficha) | ~35B (56,4e9 según metadatos) | ~3B | 1M | Apache 2.0 | GGUF |
| Qwen3.6 35B A3B | ~35B | ~3B | no disponible | no disponible | no disponible |
| Qwen3 0.6B (draft) | 0,6B | 0,6B | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con Qwen3.6 35B A3B, que según el autor es aproximadamente el doble de rápido en la misma configuración de 2x RTX 4070, y con Qwen3 0.6B, usado únicamente como modelo draft para especulación. No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede caer en sobrepensamiento (overthinking) intenso o quedarse atrapado hablando consigo mismo de forma indefinida en algunos prompts cuando activa el bloque de pensamiento, según advierte el autor.
- La decodificación especulativa eficiente requiere cargar el contexto con capacidad de rollback, lo que incrementa los requisitos de VRAM; el autor indica que ni la especulación nativa de llama.cpp ni la funcionalidad de la capa MTP han sido evaluadas.
- El tensor de embeddings por capa (~20B parámetros, ~10 GB) debe cargarse en RAM para un buen rendimiento de generación; sin `--lazy-mode off` el rendimiento se degrada.
- Se documenta un SEGV al cargar el modelo si se intenta fusionar qkv durante la conversión, corregido en el PR 33853 de llama.cpp; versiones anteriores pueden fallar.
- No hay datos publicados de sesgos, alucinación ni rendimiento multilingüe en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen4-35B-A3B en su repositorio original.
- El repositorio tiene 112 GB de tamaño total, lo que implica una descarga considerable aunque solo se utilice una de las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parche de llama.cpp para el SEGV al fusionar qkv: https://github.com/ggml-org/llama.cpp/pull/33853
