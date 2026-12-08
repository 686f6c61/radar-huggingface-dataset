# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-3.9GB es una compilación cuantizada extrema del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mezcla de expertos (MoE) con 26.400 millones de parámetros totales y 5.400 millones activos, desarrollado originalmente por Thinking Machines. Esta versión, publicada por el usuario shinmegamiboson bajo el compilador de cuantización LookAtMyQuant, comprime los 18,89 GB de pesos nativos en texto hasta 3,85 GB, lo que equivale a 1,18 bits por parámetro de texto y una ratio de compresión de 4,9x.

El objetivo del artefacto es hacer viable la inferencia de un MoE de 26B en dispositivos con 8 GB de memoria unificada, como Macs de 8 GB o iPhone 15 Pro y 16 con el límite de memoria ampliado, empaquetando los pesos para los runtimes MLX (Apple Silicon) y CUDA (NVIDIA). Se distribuye con licencia Apache 2.0 y está orientado exclusivamente a generación de texto en inglés.

La relevancia de esta ficha radica en que documenta el extremo más agresivo de la familia de cuantizaciones LookAtMyQuant, con métricas publicadas de fidelidad (KL de próximo token), razonamiento matemático (GSM8K) y generación de código (HumanEval) que permiten evaluar el coste real de bajar a 1,18 bits por parámetro frente al profesor BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), empaquetado para runtimes MLX y CUDA |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 5.400 millones (5,4B) |
| Longitud de contexto | 32.768 tokens por defecto en `lamq serve`; hasta 131.072 con `--context` y `--global-kv k2v1`; hasta 500.000 tokens en GPUs NVIDIA de 16 GB con caché KV de dos niveles |
| Tipos de cuantizacion | 1,18 bits por parametro de texto (3,85 GB); familia disponible en 1,18 / 1,45 / 1,65 / 2,72 / 3,43 / 3,92 bpp; drafter separado de 4 bits (179 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados propietarios del runtime LookAtMyQuant (libreria `trellis`), no safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26,4B de parámetros totales y 5,4B activos por token, lo que sitúa su coste computacional de inferencia en el rango de un modelo denso de ~5B pese a almacenar 26B. El artefacto aquí descrito no reentrena el modelo: es una compilación de cuantización post-entrenamiento realizada por LookAtMyQuant, que comprime los pesos de texto de 18,89 GB (5,80 bpp en BF16) a 3,85 GB (1,18 bpp), una reducción de 4,9x.

La innovación técnica principal es el esquema de cuantización extrema combinado con decodificación especulativa: se acompaña de un drafter DSpark de 4 bits (179 MB) que permite decodificación especulativa con una media de 2,89 tokens por verificación. Además, el runtime implementa una caché KV de dos niveles (`k2v1`: claves a 2 bits y valores a 1 bit en memoria de GPU, más una caché de 8 bits en RAM del host anclada) que permite servir contextos de hasta 500.000 tokens en GPUs de 16 GB. No se dispone de información sobre la composición del dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso con trazas de razonamiento internas (etiquetas think), acotables mediante `--max-thinking-tokens`.
- Razonamiento matemático: 88,5% en GSM8K (177/200) con el límite de 960 tokens de pensamiento.
- Generación de código: 70,7% estricto en HumanEval (116/164, 79,6% de media) con el mismo límite.
- Comprensión visual: 4/4 en Vision VQA según la model card, pese a que el pipeline declarado es text-generation.
- Recuperación en contexto largo: 16/16 en una prueba de recall a 16k tokens.
- Decodificación especulativa mediante drafter DSpark de 4 bits, con 2,89 tokens aceptados por verificación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explícita; el modo de razonamiento con trazas internas es el mecanismo más cercano documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistencia matemática en dispositivos de gama baja: un Mac de 8 GB o un iPhone 15 Pro pueden resolver problemas de aritmética y álgebra paso a paso con un 88,5% de acierto en GSM8K, gracias a que el build completo ocupa 3,85 GB y deja margen para el drafter y la caché KV.
- Autocompletado y generación de código en portátiles sin GPU dedicada: con 70,7% estricto en HumanEval, el modelo puede integrarse en editores o scripts locales de generación de funciones y tests, usando el drafter para acelerar la decodificación a 96,3 tok/s en código sobre un M5 Max.
- Procesamiento de documentos largos con memoria limitada: la caché KV `k2v1` permite servir hasta 131.072 tokens de contexto en CUDA y hasta 500.000 tokens en GPUs de 16 GB, adecuado para resumir o consultar contratos, informes o expedientes extensos sin infraestructura de centro de datos.
- Chat conversacional embebido en aplicaciones móviles: el modo `lamq chat` con drafter y límite de pensamiento de 960 tokens ofrece respuestas cerradas correctamente en frases o saltos de línea, lo que facilita integrarlo en asistentes de iOS o macOS con memoria unificada reducida.
- Servicio HTTP local de inferencia: `lamq serve` expone un endpoint en el puerto indicado con interfaz web, útil para prototipar demos o herramientas internas de un equipo sin depender de APIs en la nube.
- Evaluación de cuantizaciones y estudios de compresión: al publicar la familia completa de builds (de 1,18 a 3,92 bpp) con métricas KL, GSM8K y HumanEval, sirve como referencia para investigadores que estudien el límite práctico de la cuantización extrema en MoE.
- Pruebas de recall en contexto largo: la puntuación 16/16 a 16k tokens permite usarlo en tareas de recuperación de información dentro de documentos extensos en entornos con 16-32 GB de memoria.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre los pesos empaquetados con `max_new_tokens = 1.536`, decodificación greedy y `reasoning_effort="none"`, en `openai/gsm8k` (`test[:200]`) y los 164 problemas ejecutables de `openai/openai_humaneval`:

| Build | GB de texto | bpp | KL bruto (en / 13 idiomas) | KL 6 clases | GSM8K (200) | HumanEval (164) |
|---|---:|---:|---:|---:|---:|---:|
| Profesor BF16 original | 18,89 | 5,80 | 0,0000 / 0,0000 | 0,0000 | 94,0% → 94,5% | 89,6% → 97,0% |
| LookAtMyQuant 12,8 GB | 12,74 | 3,92 | 0,0084 / 0,0209 | 0,0465 | 94,5% → 96,0% | 90,9% → 95,7% |
| LookAtMyQuant 11,2 GB | 11,16 | 3,43 | 0,0131 / 0,0315 | 0,0461 | 95,0% → 97,5% | 88,4% → 95,1% |
| LookAtMyQuant 8,9 GB | 8,85 | 2,72 | 0,0278 / 0,0628 | 0,0530 | 95,0% → 96,5% | 84,8% → 94,5% |
| LookAtMyQuant 5,4 GB | 5,38 | 1,65 | 0,0859 / 0,2659 | 0,1440 | 92,5% → 93,5% | 76,8% → 85,4% |
| LookAtMyQuant 4,7 GB | 4,72 | 1,45 | 0,1179 / 0,3731 | 0,1668 | 90,5% → 94,5% | 67,1% → 78,0% |
| **Este build (3,9 GB)** | **3,85** | **1,18** | **0,2189 / 0,6058** | **0,2329** | **86,5% → 88,5%** | **59,2% → 70,7%** |

Las dos cifras de cada celda de GSM8K y HumanEval corresponden a la evaluación sin y con el límite `--max-thinking-tokens 960`. Métricas adicionales del build de 3,9 GB: 4/4 en Vision VQA y 16/16 en recall de contexto largo a 16k tokens.

Rendimiento de inferencia en Apple M5 Max con el drafter de 179 MB: 1.353 tok/s en prefill T=512, 75,2 tok/s en decodificación serial, 118,3 tok/s en matemáticas y 96,3 tok/s en código con decodificación especulativa (2,89 tokens por verificación). Uso de memoria: 3,81 GB activos (3,54 GiB) y 4,91 GB de pico (4,57 GiB).

## Requisitos de hardware

- VRAM/RAM estimada: 3,85 GB de pesos de texto más 179 MB del drafter; en Apple Silicon, 3,81 GB activos (3,54 GiB) y 4,91 GB de pico (4,57 GiB) en decodificación.
- Dispositivos objetivo declarados: Macs de 8 GB, iPhone 15 Pro y iPhone 16 con `increased-memory-limit`.
- GPU recomendadas: Apple Silicon (M5 Max con resultados publicados); NVIDIA CUDA con soporte de generación Triton y decodificación PTX nativa DSpark.
- Cabe en GPU de consumo: sí, en el rango de 8 GB de memoria unificada o dedicada; con `--global-kv k2v1` se pueden servir hasta 500.000 tokens en GPUs NVIDIA de 16 GB.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq generate`, `lamq chat`, `lamq serve`, API Python `runtime_mlx`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar un formato de pesos empaquetado propio.
- Latencia y throughput: en M5 Max, 75,2 tok/s en decodificación serial y hasta 118,3 tok/s con drafter en matemáticas; 1.353 tok/s de prefill a T=512. En CUDA no se publican cifras de throughput.
- Caché KV: por defecto 32.768 tokens de contexto y 8.192 tokens de finalización en `lamq serve`; `--global-kv auto` en CUDA elige entre caché de 16 bits y `k2v1` según memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | HumanEval | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini LookAtMyQuant 3,9 GB (este) | 26,4B totales / 5,4B activos | 32k por defecto, hasta 500k con k2v1 | 88,5% | 70,7% estricto | Apache 2.0 | Runtime LookAtMyQuant |
| Inkling-2-Mini LookAtMyQuant 5,4 GB | 26,4B / 5,4B | ídem | 93,5% | 85,4% | Apache 2.0 | Runtime LookAtMyQuant |
| Inkling-2-Mini LookAtMyQuant 8,9 GB | 26,4B / 5,4B | ídem | 96,5% | 94,5% | Apache 2.0 | Runtime LookAtMyQuant |
| Inkling-2-Mini BF16 original | 26,4B / 5,4B | ídem | 94,5% | 97,0% | Apache 2.0 | Pesos nativos |

No se dispone de datos de benchmarks de modelos de otros autores comparables en la información proporcionada, por lo que la comparativa se limita a los distintos niveles de cuantización de la misma familia.

## Limitaciones y advertencias

- Degradación medible frente al profesor: el KL de próximo token sube de 0,0000 a 0,2189 en inglés y a 0,6058 en la ventana de 13 idiomas, y HumanEval cae del 97,0% al 70,7% estricto con el límite de pensamiento activado.
- Sensibilidad al límite de pensamiento: sin `--max-thinking-tokens 960` las trazas internas pueden no cerrarse y las puntuaciones bajan (59,2% en HumanEval frente a 70,7% con el límite); el límite trunca el razonamiento en fronteras de frase o salto de línea.
- Idioma: solo inglés declarado; el rendimiento en castellano no está evaluado y el KL multilingüe es notablemente peor que el inglés.
- Formato propietario: requiere el runtime LookAtMyQuant (librería `trellis`); no hay pesos en safetensors ni GGUF, lo que impide usar vLLM, llama.cpp, Ollama o TGI y limita la portabilidad.
- Compatibilidad CUDA restringida: el drafter DSpark usa caché KV nativa de 32 bits y no puede combinarse con `--global-kv k2v1`; para contextos largos comprimidos hay que omitir el drafter y usar el motor Triton.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización extrema a 1,18 bpp puede ampliar los errores en dominios poco representados.
- Sesgos: no documentados en la model card; al derivar de un modelo base sin información sobre su dataset de entrenamiento, no es posible evaluar sesgos específicos.
- Uso comercial: la licencia Apache 2.0 del artefacto lo permite, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de desplegarlo en producción.
- Memoria: aunque cabe en 8 GB, el pico de 4,91 GB en decodificación deja poco margen en dispositivos de 8 GB para el sistema operativo y otras aplicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-3.9GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter de 4 bits: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 11,2 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-11.2GB
- Build de 8,9 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Build de 4,7 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-4.7GB
- Repositorio del runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio web de LookAtMyQuant: https://lookatmyquant.com/
