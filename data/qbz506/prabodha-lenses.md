# qbz506/prabodha-lenses

## Resumen

prabodha-lenses es un repositorio de lentes jacobianos (Jacobian lenses) preajustados para la biblioteca `prabodha`, una herramienta de interpretabilidad y steering de modelos de lenguaje mediante "reconocimiento con compuerta" sobre la banda del espacio de trabajo funcional. Lo desarrolla qbz506, en el marco del programa de investigación TechNektar, y no es un modelo de lenguaje en sí: son ficheros `.pt` que permiten leer y dirigir representaciones internas de seis modelos decodificadores abiertos (Qwen3-4B-Instruct-2507, Gemma-2-2B-IT, Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct, SmolLM2-1.7B-Instruct y Nemotron-Mini-4B-Instruct) sin tener que ejecutar el ajuste de lentes, que requiere varias horas de cómputo.

El instrumento subyacente es el Jacobian-lens de Anthropic (licencia Apache-2.0, presentado en *Verbalizable Representations Form a Global Workspace in Language Models*, Transformer Circuits 2026), incorporado sin modificar en el repositorio de prabodha. La relevancia actual radica en que estos ficheros ya ajustados convierten un procedimiento experimental costoso en una operación de descarga directa, permitiendo reproducir el mismo pipeline de lectura y steering que utiliza la aplicación pública de prabodha.

El concepto central es la "banda del espacio de trabajo": la capa de sitio de steering se fija en `int(0.62 · n_layers)`, es decir, una capa intermedia y no la última. La model card subraya que una lente dirigida a la capa final es estructuralmente ciega al contenido de la banda intermedia, lo que constituye el hallazgo instrumental principal del programa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (conjunto de lentes jacobianos `.pt` ajustados sobre seis modelos decodificadores transformer; el instrumento es el Jacobian-lens de Anthropic) |
| Parametros totales | No disponible (depende del modelo base; los modelos sobre los que se ajustan van de 1B a 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la longitud usada en el ajuste de la lente es `seq_len=128`) |
| Tipos de cuantizacion | No disponible (los ficheros son lentes en `.pt`, no pesos cuantizados de un modelo) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (uno por modelo base); manifiesto en `lenses_manifest.json` y configuraciones YAML en `configs/` |

Modelos base registrados y capa de sitio de steering:

| Fichero de lente | Modelo base | Capa de sitio | Ajuste |
|---|---|---|---|
| `lens_qwen3_mid30.pt` | Qwen/Qwen3-4B-Instruct-2507 | 24 | prabodha L10 (band-exit) |
| `gemma-2-2b-it.pt` | google/gemma-2-2b-it | 16 | wikitext-2, n_prompts=16 |
| `qwen2.5-1.5b-instruct.pt` | Qwen/Qwen2.5-1.5B-Instruct | 17 | wikitext-2, n_prompts=16 |
| `llama-3.2-1b-instruct.pt` | meta-llama/Llama-3.2-1B-Instruct | 9 | wikitext-2, n_prompts=16 |
| `smollm2-1.7b-instruct.pt` | HuggingFaceTB/SmolLM2-1.7B-Instruct | 14 | wikitext-2, n_prompts=16 |
| `nemotron-mini-4b-instruct.pt` | nvidia/Nemotron-Mini-4B-Instruct | 19 | wikitext-2, n_prompts=16 |
| `lens_qwen3.pt` | Qwen/Qwen3-4B-Instruct-2507 | — | referencia L1 full/final-target |
| `lens_nemotron4b_mid26.pt` | nvidia/Nemotron-Mini-4B-Instruct | 26 | prabodha L2b (ajuste anterior) |

## Arquitectura y entrenamiento

El instrumento es una lente jacobiana: una transformación lineal (o composición de transformaciones) que transporta representaciones entre capas para hacer legibles y modificables contenidos intermedios. Cada fichero `.pt` contiene la lente ajustada sobre un modelo base concreto. El pipeline de ajuste está preregistrado: `n_prompts=16`, `seq_len=128`, corpus `wikitext-2-raw-v1` (64 ventanas de 128 palabras, semilla 42) y `target_layer = n_layers − 1`, de modo que el ajuste cubre todos los sitios de banda hasta la profundidad del modelo. La capa de sitio de steering es `int(0.62 · n_layers)`.

Los ficheros no requieren entrenamiento adicional por parte del usuario: se descargan y se cargan directamente con la biblioteca `prabodha`. El único parámetro crítico de calibración es la amplitud `alpha` de la escritura, que es específica por modelo: en la mayoría de modelos hace falta `alpha ≈ 1–3` para que el steering sea visible, mientras que Qwen3-4B es más sensible (`alpha ≈ 0.3`). `alpha` escala de forma inversa a la fuerza de transporte de la lente objetivo, por lo que debe calibrarse en cada planta y no reutilizarse un valor fijo. El steering con compuerta de reconocimiento requiere decodificación con muestreo: la decodificación greedy/argmax enmascara mecánicamente las escrituras en tiempo de decodificación. Se publican también resultados negativos honestos, como la prueba de aceptación de relectura āgama, predictora débil y no oráculo (precisión equilibrada ≈ 0,59 con n=120), que no debe usarse como única compuerta de aceptación.

## Capacidades

- Lectura de la banda del espacio de trabajo: la lente permite inspeccionar contenido funcional en capas intermedias, ligible solo si se la apunta a su propia salida de banda.
- Steering con compuerta de reconocimiento: escrituras en tiempo de decodificación activadas por eventos ("sphuraṭṭā", el momento no comprometido), dentro de un presupuesto de entropía; resultado central confirmado con 6 semillas.
- Transferencia entre modelos vía calibración: se escala la amplitud de escritura a la fuerza de transporte de la lente del modelo destino.
- Uso directo con `prabodha lens-vis` para visualizar una rodaja del prompt y generar un HTML de salida.
- Soporte en la aplicación web de prabodha para steering en vivo con las lentes ajustadas reales de cada modelo (`direction_source: concept:X`), no con respaldo contrastivo.
- Integración con seis modelos base abiertos, de 1B a 4B, todos decodificadores transformer.

## Casos de uso

- Investigación de interpretabilidad mecanicista: descargar una lente y leer la banda intermedia de un prompt con `prabodha lens-vis` para identificar qué representación verbalizable se activa antes de la salida final, aprovechando que la capa de sitio intermedia evita la ceguera estructural de las lentes dirigidas a la capa final.
- Desarrollo de técnicas de steering controlado: aplicar escrituras gated por compuerta de reconocimiento dentro de un presupuesto de entropía para redirigir el comportamiento del modelo durante la decodificación con muestreo, sin reajustar el modelo base.
- Reproducción de experimentos: el pipeline preregistrado (`n_prompts=16`, `seq_len=128`, corpus wikitext-2, semilla 42) y los ficheros `gate_*.json` permiten reproducir los resultados publicados sin repetir el ajuste de lentes de varias horas.
- Evaluación de robustez y seguimiento de fallos: usar los resultados negativos publicados (por ejemplo, la prueba de relectura āgama con precisión equilibrada ≈ 0,59) para diseñar compuertas de aceptación complementarias en pipelines de análisis.
- Aplicaciones educativo o de análisis cualitativo sobre modelos pequeños: con Datasets de 1B–4B como Llama-3.2-1B o SmolLM2-1.7B se puede inspeccionar qué representaciones despliegan estos modelos en una GPU de consumo, sin acceso a modelos propietarios.
- Integración en una aplicación de demostración o dashboard: la aplicación pública prabodha utiliza estas lentes para steering real en vivo; un equipo puede replicar ese flujo con la biblioteca y las lentes descargadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 2,6 GB, repartidos entre los ocho ficheros de lentes `.pt`, `lenses_manifest.json` y `configs/`.
- VRAM para inferencia: las lentes son ficheros pequeños en comparación con los pesos del modelo base. La VRAM efectiva la determina el modelo base elegido (desde 1B hasta 4B; los modelos pequeños de 1B–2B en fp16 caben holgadamente en GPUs de consumo, y un 4B suele requerir cuantización o GPUs con más de 8 GB).
- GPUs recomendadas: no disponible. Sin embargo, los tamaños de los modelos base (1B–4B) hacen que modelos como RTX 3090/4090 sean suficientes en fp16 para los modelos de 1B–2B, y para los de 4B quizá se necesite cuantización en GPUs de gama consumer.
- Cabe en GPU de consumo: sí, con los modelos base de 1B–2B; para los de 4B depende de la cuantización y la VRAM disponible.
- Opciones de despliegue: la lectura y steering se hacen mediante la biblioteca `prabodha` (comando `prabodha lens-vis` y aplicación web asociada). No se describen despliegues con vLLM, llama.cpp, Ollama ni TGI porque el objeto distribuido son lentes, no pesos.
- Latencia y throughput: no disponible. El coste de ajuste de la lente está documentado como de varias horas, pero esa fase se evita con estos ficheros prerrequisito.

## Comparativa con modelos similares

| Aspecto | prabodha-lenses | Alternativa de lentes no publicada | Modelos base (referencia) |
|---|---|---|---|
| Tipo | Conjunto de lentes jacobianos | No disponible | Decodificadores 1B–4B |
| Modelos cubiertos | 6 modelos base | No disponible | Individual |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | Apache-2.0 | No disponible | Apache-2.0 u otras |
| Disponibilidad | Hugging Face (qbz506/prabodha-lenses) | No disponible | Hugging Face |

No se conocen modelos comparables públicos (conjuntos de lentes prerrequisito para seis modelos) en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo no genera contenido propio, sino que depende de los sesgos de los modelos base.
- Riesgo de alucinación: la herramienta no es un oráculo; la prueba de relectura āgama tiene precisión equilibrada ≈ 0,59 con n=120 y no debe usarse como única compuerta de aceptación.
- Limitaciones de contexto e idioma: la información sobre idiomas es "no disponible"; la longitud usada en el ajuste es `seq_len=128`, por lo que las lentes reflejan ventanas cortas de 128 tokens.
- Licencia: Apache-2.0, sin restricciones adicionales indicadas; se requiere citar el repositorio prabodha y el Jacobian-lens de Anthropic.
- Caveats de producción: la amplitud de escritura depende del modelo (α ≈ 1–3 en general; 0,3 en Qwen3-4B) y del transporte de la lente objetivo; el steering con compuerta de reconocimiento debe usarse con decodificación con muestreo, ya que greedy/argmax enmascara las escrituras en decodificación; las lentes dirigidas a la capa final son ciegas a la banda intermedia.
- Advertencia conceptual: la model card indica explícitamente que esta es una utilidad de comprensión y steering de LLM y no una afirmación sobre conciencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qbz506/prabodha-lenses
- Repositorio prabodha: https://github.com/SharathSPhD/prabodha
- Aplicación web prabodha: https://prabodha-live.vercel.app
- Paper de prabodha: https://github.com/SharathSPhD/prabodha/blob/main/docs/paper/paper.pdf
- Resumen en TechNektar: https://www.technektar.com/research/prabodha/
- TechNektar: https://www.technektar.com/
