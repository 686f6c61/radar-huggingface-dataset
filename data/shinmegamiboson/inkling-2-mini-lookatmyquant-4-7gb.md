# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-4.7GB es una compilación cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 5.400 millones activos por token. El autor de la cuantización es `shinmegamiboson`, que aplica su compilador LookAtMyQuant para reducir los 18,89 GB de pesos nativos en BF16 a 4,72 GB, lo que equivale a 1,45 bits por parámetro de texto y una compresión de 4,0×.

La relevancia de esta compilación reside en que cabe en el límite de memoria de un iPhone (5,99 GiB de techo Jetsam) junto con un drafter DSpark de 179 MB en 4 bits, alcanzando 4,35 GiB activos y 5,35 GiB en pico de decodificación. A pesar de la agresividad de la cuantización, mantiene un 94,5 % en GSM8K y un 78,0 % estricto en HumanEval con un límite de 960 tokens de razonamiento, lo que la sitúa como una opción viable para inferencia en dispositivo.

El modelo base pertenece a la familia Inkling-2 de Thinking Machines y está orientado a generación de texto conversacional con modo de razonamiento (etiquetas think). Esta compilación concreta se distribuye con licencia Apache 2.0 y soporta únicamente el idioma inglés según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención estándar y modo de razonamiento |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 5.400 millones (5,4B) |
| Longitud de contexto | 16.384 tokens verificados (prueba de recall a 16k); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | 1,45 bits por parámetro de texto; códigos trellis `ht2`/`ht3`/`rtr1`/`rtr4` con escalas de fila FP16; drafter DSpark en 4 bits |
| Idiomas soportados | Inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para runtimes MLX (Apple Silicon) y CUDA (NVIDIA), cargados mediante la librería `trellis` / LookAtMyQuant |
| Tamano del repo | 13,9 GB (incluye pesos empaquetados y artefactos auxiliares) |
| Tamano de pesos de texto | 4,72 GB (4,35 GiB activos, 5,35 GiB en pico de decodificación) |
| Drafter asociado | `shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter` (179 MB, 4 bits) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,4B parámetros totales y 5,4B activos, lo que implica un enrutamiento disperso que activa una fracción reducida de expertos por token. La compilación cuantizada emplea una técnica de "knapsack" sobre el MoE en bucle, con una división Fisher quirúrgica en grupos de 128 filas que asigna bloques SRAM de 4 KB y códigos trellis (`ht2`, `ht3`, `rtr1`, `rtr4`) a lo largo de 48 visitas lógicas, con suelos de atención dedicados y promoción quirúrgica de grupos de valores atípicos con alto Fisher.

El proceso de cuantización incluye un entrenamiento consciente de la cuantización (QAT) con destilación proximal DAgger en dos pasadas contra el profesor BF16, sobre datos de matemáticas, código, razonamiento y texto en 13 idiomas sin solapamiento. Posteriormente se aplica un pulido de escala y "steering" en 6 clases con plantilla de chat durante 500 pasos, ajustando conjuntamente escalas de columna de entrada pre-Hadamard, escalas de fila FP16 y tensores de steering nativos. El resultado es un modelo que conserva gran parte del rendimiento del profesor original pese a la compresión extrema.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Razonamiento matemático: 94,5 % en GSM8K (189/200) con límite de 960 tokens de razonamiento.
- Generación de código: 78,0 % estricto en HumanEval (128/164) y 86,3 % de media con el mismo límite.
- Modo de razonamiento con etiquetas think y control mediante `--max-thinking-tokens`.
- Capacidades de visión: 4/4 en Vision VQA según la model card (aunque el pipeline declarado es text-generation).
- Tool calling y comportamiento agéntico: KL de 0,2349 en herramientas y 0,1790 en agéntico respecto al profesor BF16.
- Recuperación en contexto largo: 16/16 en prueba de recall a 16.384 tokens (8 agujas factuales y 8 copias literales).
- Soporte multilingüe limitado: evaluado en 13 idiomas para KL, pero la model card declara solo inglés como idioma soportado.
- Decodificación especulativa mediante drafter DSpark de 4 bits (3,27 tokens por comprobación).

## Casos de uso

- Inferencia en dispositivo móvil: el modelo cabe en el techo de memoria de un iPhone (5,99 GiB Jetsam) con 4,35 GiB activos, lo que permite ejecutar un MoE de 26,4B en local sin conexión.
- Asistente de matemáticas paso a paso: con 94,5 % en GSM8K y modo de razonamiento acotado a 960 tokens, es adecuado para resolver problemas aritméticos y algebraicos mostrando los pasos.
- Generación de código en entornos con recursos limitados: 78,0 % estricto en HumanEval permite usarlo en portátiles Apple Silicon o GPUs de consumo para autocompletado y generación de funciones.
- Atención al cliente automatizada: la ventana de 16k tokens verificada y el soporte de plantilla de chat permiten gestionar conversaciones multi-turno con contexto amplio.
- Agentes con tool calling: el KL de 0,1790 en comportamiento agéntico respecto al profesor indica que conserva la capacidad de invocar herramientas en pipelines multi-paso.
- Procesamiento de documentos largos con recall: 16/16 en recuperación a 16k tokens lo hace apto para extracción de datos y copia literal en documentos extensos.
- Prototipado rápido en Apple Silicon: con 1.497 tok/s en prefill T=512 y 68,3 tok/s en decodificación serial en un M5 Max, sirve para iterar en local sin infraestructura cloud.

## Benchmarks y rendimiento

Resultados de la compilación de 4,7 GB comparados con el profesor BF16 y otras compilaciones de la familia, con `max_new_tokens = 1.536`, greedy y `reasoning_effort="none"`:

| Compilación | GB texto | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 / 0,0000 | 0,0000 | 94,0 % → 94,5 % | 89,6 % → 97,0 % |
| 12,8 GB | 12,74 | 3,92 | 0,0084 / 0,0209 | 0,0465 | 94,5 % → 96,0 % | 90,9 % → 95,7 % |
| 11,2 GB | 11,16 | 3,43 | 0,0131 / 0,0315 | 0,0461 | 95,0 % → 97,5 % | 88,4 % → 95,1 % |
| 8,9 GB | 8,85 | 2,72 | 0,0278 / 0,0628 | 0,0530 | 95,0 % → 96,5 % | 84,8 % → 94,5 % |
| 5,4 GB | 5,38 | 1,65 | 0,0859 / 0,2659 | 0,1440 | 92,5 % → 93,5 % | 76,8 % → 85,4 % |
| **Esta compilación (4,7 GB)** | **4,72** | **1,45** | **0,1179 / 0,3731** | **0,1668** | **90,5 % → 94,5 %** | **67,1 % → 78,0 %** |
| 3,9 GB | 3,85 | 1,18 | 0,2189 / 0,6058 | 0,2329 | 86,5 % → 88,5 % | 59,2 % → 70,7 % |

Desglose de KL por clase de chat (menor es mejor) y recall a 16k para esta compilación:

| Métrica | Valor |
|---|---:|
| KL medio 6 clases con plantilla de chat | 0,1668 |
| KL herramientas / agéntico | 0,2349 / 0,1790 |
| KL razonamiento / código / prosa | 0,1404 / 0,1942 / 0,0924 |
| KL multilingüe / filas de copia | 0,1598 / 0,2473 |
| KL TextMix bruto (en, chat, código / 13 idiomas) | 0,1179 / 0,3731 |
| Recall a 16k (capped / margen bruto) | 16/16 (+3,47 / +3,87 nats; 8/8 agujas, 8/8 copias) |

Rendimiento en Apple M5 Max con drafter de 179 MB: 1.497 tok/s en prefill T=512, 68,3 tok/s en decodificación serial, 126,3 tok/s en matemáticas y 100,3 tok/s en código con decodificación especulativa (3,27 tokens por comprobación).

## Requisitos de hardware

- VRAM/RAM estimada: 4,35 GiB activos y 5,35 GiB en pico de decodificación con el drafter de 179 MB.
- Apple Silicon: probado en Apple M5 Max con MLX; cabe en iPhone bajo el techo Jetsam de 5,99 GiB.
- NVIDIA CUDA: soporta generación Triton y decodificación nativa PTX DSpark con `--drafter auto`; GPU concretas recomendadas no disponibles en la información proporcionada.
- GPU de consumo: no se especifican modelos concretos (RTX 4090, etc.); el tamaño de 5,35 GiB en pico sugiere compatibilidad con GPUs de 8 GB o más, pero no está confirmado en la información disponible.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve` con `--port` y `--ui`), API Python `runtime_mlx.Runtime`, y soporte CUDA. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.497 tok/s prefill T=512, 68,3 tok/s serial, 126,3 tok/s en matemáticas y 100,3 tok/s en código en M5 Max con drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | HumanEval | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Inkling-2-Mini-LookAtMyQuant-4.7GB | 26,4B totales / 5,4B activos | 16k verificado | 94,5 % (cap 960) | 78,0 % estricto (cap 960) | Apache 2.0 | Hugging Face, runtime LookAtMyQuant |
| Inkling-2-Mini-LookAtMyQuant-5.4GB | 26,4B totales / 5,4B activos | 16k verificado | 93,5 % (cap 960) | 85,4 % (cap 960) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-LookAtMyQuant-8.9GB | 26,4B totales / 5,4B activos | 16k verificado | 96,5 % (cap 960) | 94,5 % (cap 960) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini BF16 original | 26,4B totales / 5,4B activos | 16k verificado | 94,5 % (cap 960) | 97,0 % (cap 960) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otras familias (por ejemplo, Llama, Qwen o Mistral) en la información proporcionada, por lo que la comparativa se limita a las compilaciones de la misma familia.

## Limitaciones y advertencias

- Cuantización extrema a 1,45 bits por parámetro: el KL bruto en 13 idiomas asciende a 0,3731 frente a 0,0000 del profesor, lo que indica una degradación notable fuera del inglés.
- Caída acusada en HumanEval sin el límite de razonamiento: 67,1 % sin cap frente a 78,0 % con `--max-thinking-tokens 960`; es imprescindible configurar ese parámetro para obtener el rendimiento declarado.
- Idioma: la model card declara únicamente inglés; el rendimiento multilingüe no está garantizado pese a las evaluaciones de KL en 13 idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad o factualidad en la información disponible.
- Sesgos: no se documentan análisis de sesgos en la model card.
- Dependencia de runtime propietario: requiere la librería LookAtMyQuant (`trellis`) y no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Repositorio de 13,9 GB: el tamaño del repo incluye artefactos auxiliares además de los pesos de 4,72 GB, lo que puede complicar la descarga en entornos con espacio limitado.
- El pipeline declarado es text-generation, aunque la model card menciona capacidades de visión (4/4 en Vision VQA); la naturaleza exacta de esa capacidad no está detallada.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la degradación por cuantización deben tenerse en cuenta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DSpark 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Compilación 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Compilación 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Compilación 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Compilación 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Compilación 3,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Runtime LookAtMyQuant (GitHub): https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio de LookAtMyQuant: https://lookatmyquant.com/
