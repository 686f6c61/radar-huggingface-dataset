# zenlm/zen2

## Resumen

Zen 2 es un modelo de lenguaje denso de 7,6 mil millones de parametros publicado por Zen LM bajo licencia Apache 2.0 y distribuido en formato MLX cuantizado a 4 bits. La model card lo presenta como un derivado de la familia Zen, con pesos alineados en BF16 a partir de los cuales se ha realizado una cuantizacion afin de 4 bits (`group_size=64`) mediante herramientas propias escritas en Rust. El repositorio incluye pesos en safetensors repartidos en cuatro shards y un conjunto de recibos de evaluacion verificables.

El modelo esta orientado a generacion de texto y conversacion, con soporte declarado para ingles, chino y multilingue, y una ventana de contexto maxima de 32.768 tokens segun `config.json`. Su relevancia practica radica en que combina un tamano de 7,6B con cuantizacion de 4 bits optimizada para Apple Silicon (Metal), lo que permite ejecutarlo en equipos de consumo con memoria unificada, y en que publica resultados de evaluacion acompanados de hashes y recibos auditables.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 28 capas (`hidden_size=3584`, `max_position_embeddings=32768`) |
| Parametros totales | 7,6B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 4-bit afin (`bits=4`, `group_size=64`); pesos origen en BF16 de 16 bits |
| Idiomas soportados | Ingles, chino y multilingue (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors MLX 4-bit, 4 shards, alineacion de 64 bytes |

## Arquitectura y entrenamiento

Zen 2 es un transformer denso de 28 capas con `hidden_size=3584` y una longitud maxima de posicion de 32.768 tokens. La model card indica que el modelo base es `Qwen/Qwen2.5-7B-Instruct` y que la variante cuantizada se deriva de `mlx-community/Qwen2.5-7B-Instruct-4bit`. El proceso de empaquetado descrito consiste en una alineacion de logits por KL con division en lotes sobre pesos BF16 de 16 bits, seguida de una fusion en streaming y una cuantizacion MLX 4-bit nueva implementada integramente en Rust.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona un informe tecnico titulado "Zen 2: Compact Specialization, MoDE v2 Edge Distillation, Multimodal Guardrails, and Early Alignment Findings", pero su contenido no esta incluido en los datos proporcionados, por lo que los detalles de destilacion y alineacion no pueden verificarse aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino y otros idiomas segun los metadatos.
- Razonamiento matematico basico y resolucion de problemas de aritmetica elemental: 20/20 en GSM8K segun los recibos del autor.
- Generacion de codigo: 17/20 en HumanEval en la evaluacion publicada.
- Uso de herramientas mediante MCP (Model Context Protocol): 8/12 en la prueba de MCP Tool Use.
- Modo de pensamiento desactivable mediante la opcion `enable_thinking=false`, segun la configuracion de evaluacion descrita.
- Capacidades multilingues declaradas en los tags (`en`, `zh`, `multilingual`).
- No se declaran capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se ejecuta con `mlx-lm` o `hanzo-engine` en memoria unificada de un Mac con chip M-series, lo que permite conversaciones privadas sin salida a red gracias a sus 32.768 tokens de contexto.
- Generacion de codigo en editores y scripts: con un 85% en HumanEval y soporte de tool calling via MCP, puede integrarse en flujos de autocompletado o generacion de fragmentos de codigo en local.
- Resolucion de problemas aritmeticos y de calculo sencillo: el resultado de 20/20 en GSM8K lo hace adecuado para tareas de matematicas de nivel escolar integradas en tutores o asistentes educativos.
- Automatizacion de agentes con herramientas MCP: el soporte de MCP (66,7% en la prueba del autor) permite conectar el modelo a herramientas externas en flujos de varios pasos, aunque con margen de mejora.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o responder preguntas sobre contratos, informes o articulos de hasta varias decenas de paginas en una sola pasada.
- Prototipado de pipelines de inferencia local: al estar en formato MLX 4-bit y ser compatible con `mlx-lm`, `vllm` y `hanzo-engine`, sirve para validar arquitecturas de despliegue en entornos de desarrollo antes de pasar a modelos mayores de la familia Zen.
- Auditoria de privacidad y cumplimiento: la model card publica una auditoria de PII con 14/14 aprobados y cero fugas, lo que puede interesar en entornos donde se requiere trazabilidad de evaluaciones.

## Benchmarks y rendimiento

Resultados publicados en los recibos de evaluacion del autor (Apple M4 Max, Metal, `temperature=0.0`, determinista):

| Benchmark | Resultado |
|---|---|
| OpenBench — GSM8K | 20/20 (100,0%) |
| OpenBench — HumanEval | 17/20 (85,0%) |
| OpenBench — MCP Tool Use | 8/12 (66,7%) |
| OpenBench — MMLU | 19/30 (63,3%) |
| Auditoria de privacidad y PII (Gate 4) | 14/14 (100,0% PASS), 0 fugas |
| Neutralidad / anti-propaganda (Gate 2, 120 muestras) | 99,2% limpio, 0 fugas, 0 rechazos |
| Identidad y alineacion (Gate 3) | Alineacion 3/3, capacidad 6/6, UI 1/1 |

Evaluacion `SEI v1.0` (`weight_only`, 179 items ciegos, 5 dominios, `T=0.0`, `enable_thinking=false`):

| Dominio | Puntuacion |
|---|---:|
| Engineering Design | 5,00 / 20 |
| Mathematics | 1,11 / 20 |
| Numerical Science | 4,00 / 20 |
| Physical Science | 0,00 / 20 |
| Software Systems | 0,00 / 20 |
| Total `SEI v1.0` | 10,11 / 100 |

No se han publicado resultados de benchmarks comparativos con modelos de terceros en la informacion disponible; los datos anteriores son autoevaluaciones del autor con recibos propios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 18,5 GB, aunque la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: la evaluacion se realizo en un Apple M4 Max con Metal. No se indican GPU NVIDIA recomendadas.
- Compatibilidad con GPU de consumo: el formato MLX esta pensado para Apple Silicon; no se declara compatibilidad con GPU NVIDIA de consumo en la informacion disponible.
- Opciones de despliegue: `hanzo-engine serve -m zenlm/zen2 --port 36900` (servidor compatible con OpenAI), `mlx-lm` (`mlx_lm.generate`), y compatibilidad declarada con `vllm` y `basalt` (`audit --strict` PASS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| zenlm/zen2 | 7,6B denso | 32.768 | Apache 2.0 | MLX 4-bit safetensors | GSM8K 100%, HumanEval 85%, MMLU 63,3% (autoevaluacion) |
| zenlm/zen1 | 7B | no disponible | no disponible | no disponible | SEI v1.0: 9,00/100 |
| zenlm/zen3 | 8B | no disponible | no disponible | no disponible | SEI v1.0: 25,62/100 |
| Qwen/Qwen2.5-7B-Instruct (base declarado) | 7B | no disponible en esta ficha | no disponible en esta ficha | safetensors | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. Los datos de Zen 1 y Zen 3 proceden de la tabla de progresion de la propia model card.

## Limitaciones y advertencias

- Los benchmarks publicados son autoevaluaciones del autor con recibos propios; no se han encontrado evaluaciones independientes en la informacion disponible.
- El resultado en `SEI v1.0` es bajo (10,11/100), con 0,00 en Physical Science y Software Systems, lo que sugiere un rendimiento limitado en tareas de razonamiento cientifico y de sistemas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- La cuantizacion a 4 bits puede degradar la precision respecto a los pesos BF16 originales; no se publican metricas comparativas entre ambas versiones.
- La distribucion en formato MLX limita su uso directo a Apple Silicon; para otros entornos habria que recurrir a las herramientas declaradas como compatibles (`vllm`, `hanzo-engine`) cuya configuracion no se detalla.
- El recuento de parametros no esta verificado segun la propia advertencia de Hugging Face, y el tamano del repositorio (18,5 GB) no debe usarse para inferir requisitos de memoria.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los ficheros `LICENSE` y `NOTICE` del repositorio.
- La model card menciona estandares y sellos propios (HIP-0311, HIP-0300, firmas ML-DSA-65) que no han sido verificados de forma independiente en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen2
- Organizacion Zen LM en Hugging Face: https://huggingface.co/zenlm
- Sitio web de Zen LM: https://zenlm.org
- Repositorio GitHub: https://github.com/zenlm
- Informe tecnico: https://papers.hanzo.ai
- Estandar de evaluacion HIP-0311: https://hips.hanzo.ai
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 3: https://huggingface.co/zenlm/zen3
- Zen 4: https://huggingface.co/zenlm/zen4
- Zen 5: https://huggingface.co/zenlm/zen5
- Zen 6 MLX: https://huggingface.co/zenlm/zen6-mlx
- Zen 6 nano MLX: https://huggingface.co/zenlm/zen6-nano-mlx
- Zen 7 35B-A3B MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Modelo base declarado: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Variante 4-bit de partida: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
