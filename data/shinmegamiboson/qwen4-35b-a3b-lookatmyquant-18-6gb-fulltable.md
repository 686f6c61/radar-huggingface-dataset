# shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable es una cuantizacion del modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) publicada por el usuario shinmegamiboson mediante su compilador de cuantizacion LookAtMyQuant v4. El modelo base es un transformer de tipo MoE (mixture of experts) con 35.000 millones de parametros totales, del cual este artefacto comprime los pesos de 69,06 GB a 18,57 GB en memoria de GPU manteniendo intactas en BF16 las dos tablas dispersas del modelo original: el embedding de entrada (1,02 GB) y una tabla n-gram de 160 millones de filas (40,96 GB), alojada en un repositorio separado.

La relevancia de esta ficha reside en su enfoque poco habitual: en lugar de comprimir todo el modelo de forma homogenea, el autor preserva a 16 bits la "tabla de hechos" n-gram y cuantiza solo las proyecciones densas y los expertos (4 bits en expertos, 8 bits en proyecciones densas). El autor reporta que esta decision reduce la divergencia KL en recall factual de cola larga un 27,1% frente a su variante Compact, y que el modelo cuantizado iguala al BF16 original en PopQA de entidades raras (26,67%).

El modelo esta pensado para inferencia en una sola GPU con soporte para CUDA (NVIDIA) y MLX (Apple Silicon), con decodificacion especulativa nativa (MTP) y un drafter opcional que mantiene paridad exacta con la decodificacion greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tabla n-gram dispersa y MTP (multi-token prediction) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos (trellis homogeneo) + 8 bits en proyecciones densas; tablas n-gram y embedding en BF16 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | trellis (libreria lookatmyquant >= 0.6.2); no safetensors ni GGUF |
| Tamano en disco | 60,57 GB total (18,57 GB pesos cuantizados + 40,96 GB tabla n-gram BF16 compartida + 1,02 GB embedding) |
| Memoria GPU en inferencia | 18,57 GB (pesos) / 19,48 GB pico medido en H100 |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Repositorio | 19,6 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token sobre un total de 35.000 millones. La innovacion principal de esta cuantizacion no esta en el entrenamiento (el autor no aporta datos sobre el dataset, numero de tokens ni si hubo RLHF/DPO) sino en el esquema de compresion: LookAtMyQuant v4 aplica cuantizacion trellis homogenea a 4 bits sobre los expertos y a 8 bits sobre las proyecciones densas, mientras mantiene las dos tablas dispersas (embedding de entrada y tabla n-gram de 160 millones de filas) en BF16 sin tocar.

La tabla n-gram de 40,96 GB actua como una memoria factual externa que se descarga y cachea una sola vez entre todas las variantes `-FullTable`, y se carga sin consumir VRAM adicional (el autor reporta 0 MB extra de GPU para la tabla). El modelo incorpora decodificacion especulativa nativa mediante MTP y puede combinarse con un drafter separado que preserva paridad exacta de tokens en modo greedy (1,15 tokens por paso de verificacion).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico de competicion (evaluado en AIME 2025).
- Razonamiento cientifico de nivel graduado (evaluado en GPQA Diamond).
- Generacion de codigo (evaluado en LiveCodeBench v6).
- Recall factual de cola larga potenciado por la tabla n-gram BF16 intacta (PopQA, SimpleQA).
- Modo de razonamiento extendido ("thinking") accesible via API (`thinking=True` en MLX).
- Decodificacion especulativa nativa (MTP) y con drafter externo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision o audio: no disponible.

## Casos de uso

- Recuperacion factual de entidades raras: la tabla n-gram BF16 intacta permite responder preguntas sobre entidades de cola larga (PopQA de entidades raras) con la misma precision que el modelo BF16 original (26,67%), lo que lo hace adecuado para asistentes de conocimiento especializado donde los hechos poco frecuentes importan.
- Razonamiento matematico en produccion: con un 93,00% de media en AIME 2025 y modo thinking, puede emplearse en tutoria automatica de matematicas o verificacion de soluciones paso a paso, siempre que el contexto lo permita.
- Generacion de codigo asistida: su 70,29% en LiveCodeBench v6 lo situa como candidato para autocompletado y generacion de funciones en entornos de desarrollo, integrable via API Python (`runtime_cuda` o `runtime_mlx`).
- Despliegue en una sola GPU de consumo alta o profesional: con 18,57 GB de pesos cabe en una RTX 4090 (24 GB) o en una H100, lo que permite servir el modelo en estaciones de trabajo sin infraestructura multi-GPU.
- Evaluacion cientifica asistida: el 87,88% en GPQA Diamond (por encima del BF16 original en esa tirada) lo hace util para responder preguntas de nivel posgrado en fisica, quimica y biologia dentro de pipelines de investigacion.
- Prototipado en Apple Silicon: la variante MLX permite ejecutar el modelo en Macs con memoria unificada suficiente, util para desarrollo local y demos sin GPU NVIDIA.
- Servicio de inferencia de baja latencia: los 68,2 tokens/s medidos en H100 con el drafter y la tabla compartida lo hacen viable para chat interactivo de un solo flujo.

## Benchmarks y rendimiento

Recall factual retenido (300 items: 200 PopQA + 100 SimpleQA):

| Modelo | Tabla n-gram en disco | KL cola larga (nats/tok) | PopQA raro (90) | PopQA total (200) | SimpleQA (100) | Global (300) |
|---|---|---:|---:|---:|---:|---:|
| BF16 sin tocar | 40,96 GB BF16 | 0,0000 | 26,67% | 41,50% | 6,00% | 29,67% |
| 18.6 GB FullTable (este repo) | 40,96 GB BF16 (compartida) | 0,2605 | 26,67% | 42,50% | 3,00% | 29,33% |
| 18.6 GB Compact | 6,88 GB v2 (2,66 bits/peso) | 0,3572 | 25,56% | 42,00% | 5,00% | 29,67% |

Suite de razonamiento largo (`GSQ-RCO-eval` xhigh, 1.419 completions por tirada, tope de 128.000 tokens):

| Modelo | VRAM (GB) | Disco total (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar | 69,06 | 111,04 | 96,67% | 87,37% | 71,81% | 85,28% |
| LookAtMyQuant v4 18.6 GB FullTable (este repo) | 18,57 | 60,57 | 93,00% | 87,88% | 70,29% | 83,72% |
| LookAtMyQuant v4 18.6 GB Compact | 18,57 | 26,49 | 95,33% | 86,70% | 72,95% | 85,00% |
| LookAtMyQuant v2 19.1 GB | 19,03 | 26,13 | 94,67% | 86,70% | 71,43% | 84,27% |
| Unsloth Dynamic 2.0 UD-Q3_K_XL | 19,36 | 30,87 | 95,00% | 88,05% | 73,14% | 85,40% |

Memoria y velocidad medidas (inferencia de un solo flujo sobre el checkpoint subido):

| Hardware | Backend | VRAM pico (GB) | Velocidad decode algebra (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (`runtime_cuda`, con KV cache, drafter de 51,9 MB y tabla BF16 de 40,96 GB) | 19,48 | 68,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,57 GB de pesos; 19,48 GB pico medido en H100 con KV cache, drafter y tabla n-gram compartida.
- GPU recomendadas: NVIDIA H100 80 GB (medido a 68,2 tokens/s); cualquier GPU con 20 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en tarjetas con 20 GB o mas; no cabe en GPUs de 16 GB o menos.
- Apple Silicon: soportado via MLX, requiere memoria unificada suficiente para los 18,57 GB de pesos mas el espacio de trabajo.
- Despliegue: exclusivamente mediante la libreria `lookatmyquant >= 0.6.2` (CLI `lamq` y APIs Python `runtime_cuda` / `runtime_mlx`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 60,57 GB en disco en total, incluyendo la tabla n-gram BF16 de 40,96 GB que se descarga y cachea una sola vez entre variantes `-FullTable`.
- Latencia y throughput: 68,2 tokens/s en H100 en decodificacion de algebra; paridad exacta de tokens greedy con el drafter (1,15 tokens por paso de verificacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM inferencia | AIME 2025 | GPQA Diamond | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---:|---|---|
| Este repo (FullTable 18.6 GB) | 35B totales / 3B activos | no disponible | 18,57 GB | 93,00% | 87,88% | 70,29% | no disponible | Hugging Face |
| LookAtMyQuant v4 Compact 18.6 GB | 35B / 3B | no disponible | 18,57 GB | 95,33% | 86,70% | 72,95% | no disponible | Hugging Face |
| LookAtMyQuant v2 19.1 GB | 35B / 3B | no disponible | 19,03 GB | 94,67% | 86,70% | 71,43% | no disponible | Hugging Face |
| Unsloth Dynamic 2.0 UD-Q3_K_XL | 35B / 3B | no disponible | 19,36 GB | 95,00% | 88,05% | 73,14% | no disponible | Hugging Face |
| BF16 sin tocar (Qwen4-35B-A3B) | 35B / 3B | no disponible | 69,06 GB | 96,67% | 87,37% | 71,81% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo idioma ingles declarado; el rendimiento en castellano no esta evaluado.
- La licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial; debe verificarse la licencia del modelo base Qwen4-35B-A3B antes de desplegar.
- Dependencia exclusiva de la libreria `lookatmyquant` (version >= 0.6.2); no es compatible con ecosistemas estandar como llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad.
- El formato trellis no es un formato de pesos convencional (no safetensors ni GGUF); requiere tooling especifico para cualquier integracion.
- La tabla n-gram de 40,96 GB debe descargarse y cachearse aparte; el consumo de disco total (60,57 GB) es notablemente superior al de la variante Compact (26,49 GB).
- Riesgo de alucinacion: el modelo reporta solo 3,00% en SimpleQA en esta variante (frente al 6,00% del BF16), lo que indica una precision muy baja en preguntas factuales abiertas y un riesgo elevado de respuestas incorrectas en ese tipo de consultas.
- La ventana de contexto no esta documentada en la informacion disponible; el autor menciona evaluaciones con `max_tokens=128.000` pero no confirma la longitud de contexto nativa.
- Las diferencias en benchmarks entre variantes (por ejemplo, LiveCodeBench 70,29% frente a 72,95% de la Compact) estan dentro de la varianza de muestreo segun el propio autor (diferencia pareada de -1,27 ± 0,98 puntos porcentuales), por lo que no deben interpretarse como superioridad consistente de una variante sobre otra.
- El modelo tiene 0 likes y 743 descargas en el momento de la consulta; es un artefacto de cuantizacion de un tercero, no una publicacion oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB-FullTable
- Variante Compact: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-18.6GB
- Tabla n-gram BF16 compartida: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-ngram-bf16
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del compilador LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
