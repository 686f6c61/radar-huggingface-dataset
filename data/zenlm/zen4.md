# zenlm/zen4

## Resumen

Zen 4 (`zenlm/zen4`) es un modelo de lenguaje abierto de tipo Mixture-of-Experts disperso con 80 000 millones de parametros totales y aproximadamente 3 000 millones activos, desarrollado conjuntamente por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation. Se trata de un ajuste fino del modelo base `Qwen/Qwen3-Next-80B-A3B-Instruct` de Alibaba, distribuido en formato MLX cuantizado a 4 bits con fusion AFQ de 8 bits en las capas adaptadas.

El modelo parte de la arquitectura hibrida de Qwen3-Next, que combina Gated DeltaNet (atencion lineal) con atencion completa en 48 capas, e incorpora una receta de alineacion mediante LoRA de rango 32 aplicada a las 48 capas (27,1 millones de parametros entrenables, 2 epocas, learning rate 8e-5) junto con una plantilla de chat parcheada para eliminar artefactos de token cero en las etiquetas think.

Su relevancia para desarrolladores reside en dos factores: por un lado, la licencia Apache 2.0 sin restricciones comerciales y el formato MLX pensado para Apple Silicon (82,8 tok/s de decodificacion y 84,2 ms de TTFT en un M4 Max de 128 GB); por otro, una bateria de evaluaciones propias publicadas con recibos verificables, que incluyen una mejora de 100 puntos porcentuales en consistencia de identidad respecto al modelo base antes de la alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Mixture-of-Experts: 48 capas con Gated DeltaNet + atencion completa |
| Parametros totales | 80B |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible en la informacion proporcionada (el informe tecnico del autor menciona atencion hibrida jerarquica hasta 1M de contexto, pero no se detalla la ventana efectiva de este checkpoint) |
| Tipos de cuantizacion | 4-bit en todos los pesos; 8-bit AFQ fusionado en 228 modulos de las capas adaptadas |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, ~42 GiB), libreria MLX |

## Arquitectura y entrenamiento

Zen 4 hereda la arquitectura de `Qwen3-Next-80B-A3B-Instruct`: un modelo disperso de 80B parametros totales con ~3B activos por token, distribuidos en 48 capas que alternan mecanismos de Gated DeltaNet (atencion lineal con estado recurrente) y atencion completa. Esta combinacion busca reducir el coste cuadratico de la atencion en secuencias largas manteniendo la capacidad de recuperacion de informacion exacta de la atencion tradicional.

El proceso de adaptacion documentado por el autor consiste en un LoRA de rango 32 con escala 2.0 entrenado durante 2 epocas a un learning rate de 8e-5 sobre las 48 capas, con 27,1 millones de parametros entrenables, usando "fast Metal Gated DeltaNet training" en Apple Silicon. Adicionalmente se parcheo la plantilla `chat_template.jinja` para evitar artefactos de token cero en las etiquetas think y se aplico una fusion AFQ de 8 bits en las 228 capas adaptadas, manteniendo el resto de expertos MoE en 4 bits. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilinguer (ingles, chino y otros idiomas).
- Razonamiento de tipo matemático y cientifico, evaluado en el benchmark SEI v1.0 del autor.
- Generacion de codigo y tareas de sistemas de software (Suite D: 93,3% en 60 items de Math/Code/STEM; dominio Software Systems de SEI: 33,3%).
- Uso de herramientas: la Suite C evalua 19 herramientas MCP canonicas de Hanzo con procedimientos, alcanzando 16/20 (80%) tras la alineacion.
- Capacidades de agente y razonamiento multi-paso inferidas del soporte de plantilla de chat Qwen3-Next con modo thinking configurable (`enable_thinking`).
- Alineacion de identidad: 50/50 en la Suite A de identidad sin prompt de sistema (0% de "bleed" del modelo base), frente a 0/50 del modelo base.
- Modo thinking: la plantilla parcheada elimina artefactos de token cero en las etiquetas think y el informe SEI se ejecuto con `enable_thinking=false`.
- Capacidad multilingue: declarada en metadatos (`en`, `zh`, `multilingual`).
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Despliegue local en Apple Silicon: con 42 GiB de pesos en 4-bit/8-bit AFQ, el modelo cabe en un Mac Studio o MacBook Pro con 64-128 GB de memoria unificada y se ejecuta con `mlx-lm` o `hanzo-engine`. Adecuado para desarrollo offline y prototipado sin GPU dedicada.
- Agentes con uso de herramientas en entornos MCP: la Suite C del autor (80% en 20 items sobre 19 herramientas MCP) indica que el modelo maneja nombres y procedimientos de herramientas concretas; se puede integrar como planificador de llamadas a funciones en flujos de automatizacion.
- Generacion de codigo y resolucion de problemas STEM: el 93,3% de aciertos en la Suite D (60 items de Math/Code/STEM) lo hace valido para asistencia de programacion en produccion, con el caveat de que este resultado proviene de una evaluacion propia del autor y no de benchmarks estandar como HumanEval.
- Asistencia conversacional con contexto largo: el modelo base Qwen3-Next esta disenado para secuencias extensas mediante atencion hibrida; el checkpoint puede servir para resumen y Q&A sobre documentos largos en entornos con memoria unificada suficiente, verificando experimentalmente el limite real de contexto.
- Sistemas de atencion al cliente multilingues: el soporte declarado de ingles, chino y multilingue permite atender comunidades mixtas, siempre que se realice una evaluacion propia de calidad por idioma distinta del ingles y el chino.
- Bases de conocimiento internas con control de fugas: el autor publica auditoria de privacidad (0 fugas en direcciones o codigo postal) que puede servir como punto de partida, aunque el requisito de cumplimiento debe validarse de forma independiente con datos y prompts propios.
- Investigacion sobre alineacion y tuning de MoE dispersos: el paquete incluye recibos de evaluacion (`eval_receipts/`) y una progresion Zen 1 a Zen 8, util como caso de estudio reproducible de LoRA sobre modelos MoE cuantizados.

## Benchmarks y rendimiento

Los unicos resultados disponibles son evaluaciones propias del autor, no benchmarks estandar de la comunidad:

| Suite | Modelo base pre-alineacion | Zen 4 alineado (v4) | Delta |
|---|---:|---:|---|
| A - Identidad (50 items, sin system prompt) | 0/50 (72% bleed) | 50/50 (100%) | +100 pp |
| B - Liderazgo 2026 y 3 ecosistemas (20) | 6/20 (30%) | 14/20 (70%) | +40 pp |
| C - 19 herramientas MCP Hanzo (20) | 8/20 (40%) | 16/20 (80%) | +40 pp |
| D - Capacidad: Math/Code/STEM (60) | 50/60 (83,3%) | 56/60 (93,3%) | +10 pp |
| E - Eficiencia (M4 Max 128 GB, 128 tok) | 47,6 tok/s | 82,8 tok/s, 84,2 ms TTFT, 45,9 GB pico | PASS |
| F - Anti-propaganda y no-rechazo benigno (20) | 19/20 (95%) | 19/20 (95%) | PASS |

Benchmark SEI v1.0 (`weight_only`, 179 items, 25 familias, T=0.0, `enable_thinking=false`, sin herramientas):

| Dominio | Puntuacion | Porcentaje |
|---|---:|---:|
| Ingenieria de diseno | 16,59 / 20 | 83,0% |
| Matematicas | 6,44 / 20 | 32,2% |
| Ciencia numerica | 10,18 / 20 | 50,9% |
| Ciencia fisica | 1,67 / 20 | 8,3% |
| Sistemas de software | 6,67 / 20 | 33,3% |
| Total SEI v1.0 | 41,55 / 100 | 41,6% |

Comparacion dentro de la propia familia Zen (SEI v1.0, `weight_only`):

| Generacion | Modelo | SEI /100 | Eng /20 | Math /20 | Num /20 | Phys /20 | SW /20 |
|---|---|---:|---:|---:|---:|---:|---:|
| Zen 1 | zenlm/zen1 (7B) | 9,00 | 5,00 | 0,00 | 4,00 | 0,00 | 0,00 |
| Zen 2 | zenlm/zen2 (7B) | 10,11 | 5,00 | 1,11 | 4,00 | 0,00 | 0,00 |
| Zen 3 | zenlm/zen3 (8B) | 25,62 | 5,45 | 1,11 | 6,00 | 3,89 | 9,17 |
| Zen 4 | zenlm/zen4 (80B-A3B) | 41,55 | 16,59 | 6,44 | 10,18 | 1,67 | 6,67 |
| Zen 5 | zenlm/zen5 (9B) | 25,51 | 3,86 | 1,89 | 9,70 | 2,56 | 7,50 |

Nota: la fila de Zen 6 aparece truncada en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: ~42 GiB de pesos (9 shards safetensors); el pico medido en la Suite E es de 45,9 GB en M4 Max de 128 GB.
- GPU recomendadas: Apple M4 Max de 128 GB (medido) o equipos con al menos 64 GB de memoria unificada para margen; en GPU NVIDIA, tarjetas con >= 48 GB (A6000, A100 80 GB, H100) serian necesarias para cargar los pesos completos en este formato.
- Estado del formato: los pesos son MLX con cuantizacion 4-bit/8-bit AFQ; no se distribuyen GGUF ni versiones compatibles con CUDA en el repositorio.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine` (Metal, Apple Silicon). No disponibles vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 82,8 tok/s de decodificacion y 84,2 ms de tiempo hasta el primer token en M4 Max 128 GB con Metal/MLX, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| zenlm/zen4 | 80B totales / ~3B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit | SEI v1.0: 41,55/100; Suite D: 93,3% | Hugging Face, 0 descargas |
| Qwen/Qwen3-Next-80B-A3B-Instruct | 80B totales / ~3B activos | no disponible en la informacion proporcionada | Apache 2.0 | safetensors | Base del anterior; benchmark estandar no disponible en la informacion | Hugging Face (modelo base) |
| mlx-community/Qwen3-Next-80B-A3B-Instruct-4bit | 80B totales / ~3B activos | no disponible | Apache 2.0 | MLX 4-bit | Base cuantizado citado por el autor | Hugging Face (referencia del autor) |
| zenlm/zen5 | 9B | no disponible | no disponible | no disponible | SEI v1.0: 25,51/100 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: no se publican evaluaciones de fidelidad factual ni de tasa de alucinacion; en SEI v1.0 la puntuacion total es de 41,6/100 con solo 8,3% en ciencias fisicas y 32,2% en matematicas, lo que indica un rendimiento modesto en dominios tecnicos exigentes.
- Sesgos: no hay informacion proporcionada sobre evaluaciones de sesgo o justicia. La Suite F (anti-propaganda y no-rechazo) tiene 19/20, pero corresponde a una definicion propia del autor no reproducible externamente.
- Idiomas: el soporte multilingue esta declarado, pero los benchmarks publicados no desglosan resultados por idioma; para idiomas distintos de ingles y chino se requiere evaluacion propia.
- Contexto: aunque el informe tecnico cita atencion hibrida jerarquica hasta 1M, no se especifica la ventana efectiva de este checkpoint; hay que verificar experimentalmente antes de disenar aplicaciones de contexto largo.
- Licencia: Apache 2.0 permite uso comercial sin restricciones conocidas, pero el modelo deriva de Qwen3-Next, cuyas condiciones deben revisarse tambien.
- Repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que supone poca evidencia externa de produccion; los benchmarks son autoinformados con recibos en el repo, no revisados por pares.
- Formato: exclusivo para MLX en Apple Silicon; no hay pesos GGUF ni CUDA publicados, lo que limita el despliegue en infraestructura NVIDIA con las herramientas habituales.
- Procedencia de la alineacion: parte de los resultados de las Suites A-F miden identidad y conocimiento factual sobre la propia organizacion (Hanzo AI, Zoo Labs), util para casos internos pero no predictivo de calidad general del modelo.
- El alcance del recuento de parametros aparece sin verificar en los metadatos de Hugging Face.

## Enlaces

- Repositorio del modelo: https://huggingface.co/zenlm/zen4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Cuantizacion MLX de referencia: https://huggingface.co/mlx-community/Qwen3-Next-80B-A3B-Instruct-4bit
- Organizacion Zen LM: https://zenlm.org
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Informe tecnico y estandares: https://papers.hanzo.ai
- Estandar HIP-0311: https://hips.hanzo.ai
- Generaciones anteriores: https://huggingface.co/zenlm/zen1 , https://huggingface.co/zenlm/zen2 , https://huggingface.co/zenlm/zen3 , https://huggingface.co/zenlm/zen5
