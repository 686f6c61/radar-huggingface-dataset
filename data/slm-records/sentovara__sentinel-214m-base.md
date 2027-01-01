# SLM-Records/Sentovara__Sentinel-214M-Base

## Resumen

Sentinel-214M-Base es un modelo de lenguaje de 213,9 millones de parametros entrenado desde cero (inicializacion aleatoria) por Sentovara. Utiliza la arquitectura Qwen3 con embeddings atados, un tokenizador propio de 32.000 entradas y una ventana de contexto de 2.048 tokens. Es un modelo base: su tarea es continuar texto y no sigue instrucciones de chat; la variante conversacional es Sentinel-214M-Instruct.

Su relevancia reside en que se trata de unSLM (small language model) completamente reproducible y de codigo abierto bajo licencia CC-BY-4.0, entrenado con 58.000 millones de tokens sobre una mezcla documentada de FineWeb-Edu, DCLM-baseline, Cosmopedia v2, FineMath-4plus, problemas aritmeticos generados internamente y texto sintetico de Qwen3-30B-A3B-Instruct-2507. Incluye pesos en safetensors y cuantizaciones GGUF (BF16 y Q8_0) verificadas en llama.cpp, lo que permite ejecutarlo en hardware muy modesto.

Por su tamano reducido y su naturaleza de modelo base, resulta adecuado para experimentacion en investigacion, prototipado de pipelines de generacion de texto y despliegue en entornos con recursos limitados, no para tareas que requieran precision factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3, embeddings atados |
| Parametros totales | 213.945.344 (213,9M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (precision completa) y Q8_0 en GGUF |
| Idiomas soportados | Ingles |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y GGUF |
| Tokenizador | Propio, vocabulario de 32.000 entradas |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, es decir, un transformer decoder-only denso con embeddings atados entre entrada y salida, y carga con la libreria estandar `transformers` mediante `AutoModelForCausalLM`. No se trata de un modelo MoE ni hibrido: todos los parametros (213,9M) participan en cada pasada. El tokenizador es propio, con un vocabulario de 32.000 entradas, y la ventana de contexto es de 2.048 tokens.

El entrenamiento partio de inicializacion aleatoria, sin reutilizar pesos de otros modelos, y consumio 58.000 millones de tokens en dos etapas (8.000 millones y despues 50.000 millones de tokens nuevos), cada una con un enfriamiento de la tasa de aprendizaje al final. La mezcla de datos fue aproximadamente: FineWeb-Edu (~58%, ODC-BY), DCLM-baseline (20%, CC-BY-4.0), Cosmopedia v2 (10%, ODC-BY), FineMath-4plus (7,5%, ODC-BY), problemas aritmeticos generados internamente (~2-5%) y texto sintetico de Qwen3-30B-A3B-Instruct-2507 (~0,45B tokens, ~2-4,5%). En torno al 12% del texto de entrenamiento fue generado por otros modelos de IA. Se filtraron los documentos que compartian secuencias de 13 palabras con HellaSwag, ARC, PIQA o ArithMark, y se elimino cualquier linea aritmetica con una expresion exacta de ArithMark. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles (modelo base, sin ajuste conversacional).
- Continuacion de texto y completado de prompts con `model.generate`.
- Razonamiento aritmetico basico y resolucion de problemas matematicos elementales (segun la mezcla de entrenamiento y ArithMark-3).
- Conocimiento factual de dominio general derivado de corpora web educativos (FineWeb-Edu, DCLM).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades de vision, audio ni multimodalidad.
- Multilingue: no, unicamente ingles.
- Compatible con desplegables mediante transformers, llama.cpp, LM Studio y Ollama (formato GGUF).

## Casos de uso

- Experimentacion academica con SLMs: al entrenarse desde cero y publicar la composicion completa del dataset, sirve como caso de estudio reproducible para analizar el efecto de mezclas de datos y enfriamiento de tasa de aprendizaje en modelos de ~200M.
- Prototipado rapido de pipelines de generacion: se carga con una sola linea de `transformers` o con llama.cpp y permite validar integraciones de inferencia sin consumo de GPU elevado.
- Generacion de texto en entornos embebidos: con una cuantizacion Q8_0 de unos cientos de MB, puede ejecutarse en CPU en dispositivos con RAM limitada para tareas de autocompletado o continuacion de texto.
- Evaluacion de tecnicas de cuantizacion: la disponibilidad de pesos BF16 y Q8_0 con salida practicamente identica permite comparar degradacion de calidad en pipelines de investigacion.
- Generacion de datos sinteticos de baja complejidad: para tareas de aumento de datos en ingles o de ajuste fino de modelos mayores, el modelo puede producir continuaciones cortas sobre dominios generales.
- Base para ajuste fino (fine-tuning) de tareas concretas: al ser un modelo base con licencia permisiva CC-BY-4.0, es punto de partida para clasificacion de texto, resumen o generacion de respuestas en dominios especificos.
- Educacion y demos: su tamano permite ejecutarlo en cuadernos interactivos y entornos de docencia sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados zero-shot con precision normalizada, medidos con lm-evaluation-harness 0.4.13 segun la model card:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 44,9 |
| ARC-Easy | 53,9 |
| ARC-Challenge | 28,6 |
| PIQA | 68,4 |
| ArithMark-3 | 44,9 |

No se han publicado resultados de benchmarks comparativos con otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 (aproximadamente 430 MB solo de pesos, mas activaciones y cache KV) cabe en menos de 1 GB; en Q8_0 (aproximadamente 230 MB de pesos) el consumo es inferior a 600 MB.
- GPU recomendadas: cualquiera con 1 GB o mas de VRAM, incluyendo GTX 1650, RTX 2060, RTX 3060, RTX 4090, A100 o H100; no requiere GPU de datacenter.
- Consumer GPU: si, cabe holgadamente en cualquier GPU de consumo actual y tambien en CPU.
- Opciones de despliegue: `transformers` (AutoModelForCausalLM), llama.cpp (`llama-completion`), LM Studio, Ollama y text-generation-inference (etiquetado como `text-generation-inference` y `endpoints_compatible` en el Hub).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que la tokenizacion y la salida greedy en llama.cpp coinciden con la version de transformers.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. Como referencia estructural, el modelo usa la arquitectura Qwen3 y un vocabulario de 32.000 entradas, pero no se dispone de datos que permitan contrastar parametros, contexto, rendimiento o licencia frente a alternativas concretas.

| Modelo | Parametros | Contexto | Licencia | Benchmark disponible |
|---|---|---|---|---|
| Sentinel-214M-Base | 213,9M | 2.048 | CC-BY-4.0 | HellaSwag 44,9; ARC-Easy 53,9; ARC-Challenge 28,6; PIQA 68,4; ArithMark-3 44,9 |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones de chat ni mantiene formato conversacional; para ello debe usarse la variante Sentinel-214M-Instruct.
- Alucinacion: la model card advierte explicitamente de que el modelo afirma con frecuencia cosas incorrectas; no debe usarse para hechos, consejo profesional ni decisiones importantes.
- Tamano reducido: con 213,9M parametros, su capacidad de razonamiento y cobertura de conocimiento es limitada.
- Idioma: unicamente ingles; no hay soporte multilingue.
- Contexto corto: 2.048 tokens, insuficiente para documentos largos o conversaciones de muchos turnos.
- Licencia: CC-BY-4.0 permite uso, distribucion y adaptacion, incluido uso comercial, siempre que se atribuya a Sentovara (por ejemplo, "Sentinel-214M by Sentovara") y se enlace a la pagina del modelo.
- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible, pero la mezcla de datos web y sinteticos puede introducir sesgos propios de esas fuentes.
- Entrenamiento con datos sinteticos: en torno al 12% del texto proviene de otros modelos de IA (Cosmopedia y Qwen3), lo que puede transmitir sesgos o artefactos de esos modelos.
- Reproducibilidad: la model card indica que el codigo, entrenamiento y evaluacion se realizaron con Claude (Anthropic) bajo direccion humana; los detalles de presupuesto y ejecucion quedan bajo la capa de responsabilidad A001 de Sentovara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Sentovara__Sentinel-214M-Base
- Variante conversacional: https://huggingface.co/Sentovara/Sentinel-214M-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
