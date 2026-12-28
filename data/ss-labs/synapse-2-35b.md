# SS-Labs/Synapse-2-35B

## Resumen

Synapse-2-35B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por SS-Labs a partir de Qwen/Qwen4-35B-A3B, con 35B parametros totales y aproximadamente 3B activos. Su propuesta diferencial es una arquitectura hibrida de atencion lineal con estado activo de tamano fijo: el autor declara un estado activo de atencion de 26,25 MB por secuencia y un buffer preasignado total de 46,37 MB por secuencia, con crecimiento de cache KV de 0,00 MB/token a lo largo de las 40 capas.

El modelo se orienta a razonamiento directo en una sola pasada, sin uso de etiquetas think como scratchpad, con resultados declarados por el autor de 96,21 en GSM8K, 93,60 en MATH-500, 92,07 en HumanEval y 80,12 en MMLU-Pro, todos en modo no-thinking. Se distribuye bajo licencia Apache 2.0 y esta disenado para conversaciones y tareas de contexto muy largo donde los caches KV convencionales crecen de forma lineal con la longitud.

Su relevancia actual radica en que combina una ventana de memoria constante con un rendimiento de razonamiento competitivo frente a modelos hibridos lineales de tamano similar, aunque el propio autor advierte de que las implementaciones estandar de servido (Ollama, LM Studio, llama.cpp, vLLM) cargan los expertos MoE fusionados y operan con un cache KV convencional O(T), sin el router dinamico privado ni el runtime de atencion O(1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida sobre transformer con atencion lineal y estado sinaptico de peso rapido; 40 capas; O(1) por capa segun el autor |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3B (MoE) |
| Longitud de contexto | No disponible explicitamente; el autor menciona escenarios de 256K tokens y referencias a "long prompts" |
| Tipos de cuantizacion | GGUF Q4_K_M (36,1 GB) en SS-Labs/Synapse-2-35B-GGUF; bf16 en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers), adaptador sobre Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

Synapse-2-35B es un modelo derivado de Qwen/Qwen4-35B-A3B, declarado como base_model_relation: adapter. Sobre esa base MoE de 35B totales y unos 3B activos, SS-Labs aplica una arquitectura hibrida de 40 capas en la que las capas de atencion global restantes se convierten en atencion de estado fijo de 26,25 MB por secuencia junto con un estado sinaptico de peso rapido. El autor cita un buffer preasignado total de 46,37 MB por secuencia y crecimiento de KV de 0,00 MB/token. El modelo se presenta como 100% O(1) en las 40 capas, sin capas de atencion global residuales.

Un punto tecnico critico es que la model card distingue entre el modelo completo con router dinamico privado y runtime de atencion O(1), y la version "plain merged" de expertos MoE fusionados que cargan los motores estandar. El autor indica que en inferencia con Ollama, LM Studio, llama.cpp o vLLM se obtiene el cache KV estandar O(T) y no el estado constante. En cuanto a entrenamiento, no se especifica el numero de tokens, la composicion del dataset, ni si se emplearon fases de RLHF o DPO. Tampoco se detalla el proceso de destilacion o adaptacion desde el modelo base.

## Capacidades

- Generacion de texto en ingles con razonamiento directo en una sola pasada.
- Razonamiento matematico de alto nivel: problemas escolares (GSM8K), competicion (AIME 2026, HMMT Feb 2026) y matematicas avanzadas (MATH-500).
- Generacion de codigo en Python evaluada en HumanEval.
- Razonamiento cientifico de dominio: fisica, quimica y biologia en GPQA Diamond.
- Conocimiento general y multidisciplinar evaluado en MMLU-Pro.
- Seguimiento de instrucciones evaluado en IFEval e IFBench.
- Modo de razonamiento directo sin etiquetas think, con cero tokens de scratchpad declarados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la metadata.
- Vision y audio: no disponibles.
- Eficiencia de memoria constante en contexto largo, segun el autor, en el runtime completo con router dinamico.

## Casos de uso

- Atencion al cliente con conversaciones muy largas: el estado activo fijo de 26,25 MB por secuencia permite mantener sesiones extensas sin que el cache KV crezca, si se despliega el runtime completo con el router dinamico y la atencion O(1).
- Analisis de documentos largos y expedientes: procesar informes extensos de forma repetida evitando el coste de memoria de un KV cache O(T) por secuencia.
- Razonamiento matematico y tutorizacion: los 96,21 en GSM8K y 93,60 en MATH-500 con razonamiento sin scratchpad son adecuados para sistemas de resolucion de problemas con respuesta directa y menor coste de tokens de salida.
- Generacion de codigo asistida: el 92,07 en HumanEval lo hace util para autocompletado y generacion de funciones en pipelines de desarrollo, sujeto a evaluacion propia en el dominio.
- Clasificacion y respuesta a preguntas de dominio cientifico: el 70,71 en GPQA Diamond permite su uso en asistentes tecnicos de investigacion con verificacion humana.
- Cumplimiento de instrucciones en agentes automatizados: el 83,55 (Prompt-Level Loose) en IFEval lo situa como candidato para pipelines donde el formato de salida es critico, aunque el 29,00 en IFBench advierte de limitaciones en instrucciones complejas.
- Despliegue local en estacion de trabajo: existe un GGUF Q4_K_M de 36,1 GB ejecutable con Ollama mediante `ollama run hf.co/SS-Labs/Synapse-2-35B-GGUF:Q4_K_M`, orientado a prototipado y uso offline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, todos sin verificacion (verified: false).

| Benchmark | Metrica | Valor |
|---|---|---|
| GSM8K | pass@1 (0 etiquetas think) | 96,21 |
| MATH-500 | pass@1 (0 etiquetas think) | 93,60 |
| HumanEval | pass@1 (0 etiquetas think) | 92,07 |
| IFEval | Prompt-Level Loose (80,78% Strict) | 83,55 |
| MMLU-Pro | pass@1 (0 etiquetas think) | 80,12 |
| GPQA Diamond | pass@1 (0 etiquetas think) | 70,71 |
| AIME 2026 | pass@1 (0 etiquetas think) | 50,00 |
| HMMT Feb 2026 | pass@1 (0 etiquetas think) | 33,33 |
| IFBench | Prompt-Level Loose | 29,00 |

Ademas, la model card reporta una comparativa agregada propia en 9 benchmarks y 15.117 preguntas, con vLLM en bf16 y 0 etiquetas think:

| Configuracion | Micro | Loose macro (promedio) | Tokens consumidos |
|---|---|---|---|
| Synapse-2-35B plain-merged | 81,72% | 70,72% | 5,74M |
| Synapse-2-35B full gated O(1) | 80,92% | 69,84% | 5,55M |
| Qwen/Qwen4-35B-A3B stock | 80,84% | 69,14% | 7,62M |

El GGUF Q4_K_M no ha sido evaluado por separado segun el autor.

## Requisitos de hardware

- VRAM estimada en bf16 para 35B parametros: alrededor de 70 GB de pesos, fuera de GPU de consumo individual.
- VRAM estimada para la version GGUF Q4_K_M de 36,1 GB: requiere al menos 36,1 GB para pesos mas overhead de contexto y runtime; en la practica, GPU de 48 GB o configuracion multi-GPU o CPU con RAM suficiente.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bf16; para Q4_K_M, A6000 48GB, L40S 48GB o dos RTX 4090 de 24 GB con reparto de capas.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB ni en una RTX 5090 de 32 GB en cuantizacion Q4_K_M completa; en bf16 tampoco.
- Opciones de despliegue: vLLM y transformers para bf16; Ollama, LM Studio y llama.cpp para el GGUF Q4_K_M. La model card advierte de que estos motores estandar no aplican el router dinamico privado ni el estado O(1) de 26,25 MB.
- El estado activo constante solo se obtiene, segun el autor, con el modelo completo con router dinamico y runtime de atencion O(1).
- Latencia y throughput: no disponibles. El autor indica cifras agregadas de tokens consumidos (5,74M plain-merged, 5,55M full gated, 7,62M Qwen stock), pero no tasa de generacion ni latencia por peticion.

## Comparativa con modelos similares

Segun los datos declarados por el autor en la model card:

| Modelo | Parametros | Arquitectura | GPQA Diamond | MMLU-Pro | Memoria KV a 256K | Licencia |
|---|---|---|---|---|---|---|
| Synapse-2-35B | 35B totales, ~3B activos | MoE hibrida, 100% O(1) en 40 capas | 70,71% (no-thinking) | 80,12% | 0,00 MB/token (estado fijo) | Apache 2.0 |
| NVIDIA Nemotron-3-Nano | 30B-A3B | Hibrida Mamba-2/atencion, 10-25% capas globales | No disponible | Inferior segun el autor | 1,3 GB a 5,1 GB por secuencia a 256K | No disponible |
| Moonshot Kimi-Linear | 48B-A3B | Hibrida lineal con capas globales residuales | No disponible | Inferior segun el autor | 1,3 GB a 5,1 GB por secuencia a 256K | No disponible |
| TII Falcon-H1 | 34B | Hibrida lineal con capas globales residuales | No disponible | Inferior segun el autor | 1,3 GB a 5,1 GB por secuencia a 256K | No disponible |
| RWKV-7 | No disponible | Recurrente puro O(1) | 33,7% | No disponible | Constante | No disponible |
| OpenAI gpt-oss-20b | 20B | Transformer razonador | No disponible | No disponible | KV convencional; usa mas de 20.000 tokens think por problema | No disponible |
| Qwen/Qwen4-35B-A3B | 35B-A3B | MoE transformer | No disponible | Inferior al stock segun el benchmark interior del autor | KV convencional | No disponible |

Los valores de Nemotron-3-Nano, Kimi-Linear, Falcon-H1, RWKV-7 y gpt-oss-20b provienen exclusivamente de la model card del autor; no se han verificado de forma independiente. El propio autor indica que la ventaja comparativa se refiere a sus pares evaluados internamente ("among audited peers").

## Limitaciones y advertencias

- Todos los benchmarks estan declarados por el autor con verified: false, sin evaluacion independiente.
- La model card no documenta el procedimiento de entrenamiento (tokens, composicion del dataset, RLHF o DPO), lo que dificulta evaluar sesgos y contaminacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; aplicable como a cualquier modelo de generacion de texto.
- Idioma: solo ingles segun la metadata; el rendimiento en castellano no se ha evaluado.
- Longitud de contexto: no se declara un valor numerico de ventana; las referencias a 256K aparecen en el texto sobre el estado O(1), no como contexto certificado.
- Despliegue: en Ollama, LM Studio, llama.cpp y vLLM se ejecuta la version plain-merged con cache KV convencional O(T), no el estado fijo O(1). La memoria constante es una propiedad del runtime completo con router dinamico privado no publico en los motores estandar.
- Rendimiento ligeramente inferior del modo full gated respecto al plain-merged en el benchmark propio del autor (80,92% frente a 81,72% micro), pese a consumir menos tokens (5,55M frente a 5,74M).
- IFBench de 29,00 sugiere debilidad en el seguimiento de instrucciones compuestas fuera del formato basico.
- AIME 2026 (50,00) y HMMT Feb 2026 (33,33) indican un techo de rendimiento moderado en matematicas de competicion de nivel avanzado.
- El GGUF Q4_K_M no ha sido evaluado; las cifras declaradas corresponden a bf16.
- Licencia Apache 2.0: permitiria uso comercial, aunque la relacion adapter con el modelo base Qwen/Qwen4-35B-A3B obliga a revisar la licencia y las condiciones del modelo base.
- Unicamente 568 descargas y 0 likes en Hugging Face, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SS-Labs/Synapse-2-35B
- Version GGUF (Q4_K_M): https://huggingface.co/SS-Labs/Synapse-2-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Datasets citados en los benchmarks: https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/HuggingFaceH4/MATH-500, https://huggingface.co/datasets/openai/openai_humaneval, https://huggingface.co/datasets/google/IFEval, https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro, https://huggingface.co/datasets/Idavidrein/gpqa, https://huggingface.co/datasets/MathArena/aime_2026, https://huggingface.co/datasets/MathArena/hmmt_feb_2026, https://huggingface.co/datasets/allenai/IFBench_test
- Paper tecnico, blog o demo: no disponibles en la informacion proporcionada.
