# wiltodelta/raiw-text-rewriter-9b-mlx-4bit

## Resumen

RAIW Text Rewriter 9B es un modelo especializado en reescritura de texto generado por IA para conferirle un estilo mas humano, preservando la fidelidad factual. Lo desarrolla el autor independiente wiltodelta y se distribuye como cuantizacion MLX de 4 bits (`q_bits=4`, `q_group_size=64`) del modelo base `wiltodelta/raiw-text-rewriter-9b`, a su vez derivado de `Qwen/Qwen3.5-9B` (licencia Apache-2.0).

El modelo resuelve un problema concreto: transformar prosa con marcas estilisticas de IA (cadencia uniforme, estructuras repetitivas, vocabulario generico) en texto con ritmo humano, en una sola pasada (1-shot) y sin alterar cifras ni hechos. Segun el autor, cubre 9 idiomas (en, ru, de, fr, es, pt, zh, ja, ko) y 35 dominios, con una tasa de exito del 93,9 % en fidelidad factual estricta y del 98,3 % en fidelidad numerica exacta.

Su relevancia radica en el enfoque "factual style transfer": no es un parafraseador generico, sino un reescritor orientado a eliminar marcas de deteccion de IA (el autor cita GPTZero) manteniendo la informacion verificable. La model card indica que esta version ha sido superada por variantes mas recientes basadas en Gemma-4 MLX 4-bit (12B y 4B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles de atencion no disponibles) |
| Parametros totales | 9B (segun nombre del modelo y modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit (`q_bits=4`, `q_group_size=64`); existe version GGUF en otro repo |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); tamano de repo 20,2 GB, pesos cuantizados 4,69 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen3.5-9B`, un transformer de 9.000 millones de parametros bajo licencia Apache-2.0. Esta publicacion es una cuantizacion MLX de 4 bits generada con `mlx-lm` a partir del modelo `wiltodelta/raiw-text-rewriter-9b` en `bf16`. El identificador interno de la variante es `qwen35-9b-v9-dpo`, lo que sugiere un ajuste fino con DPO (Direct Preference Optimization) sobre el modelo base, aunque la model card no detalla el dataset, el numero de tokens de entrenamiento ni la composicion de los datos.

La innovacion tecnica declarada es la capacidad de realizar "style transfer" factual en una sola pasada: el modelo reescribe el texto manteniendo cifras exactas (98,3 % de fidelidad numerica) y hechos verificables (93,9 % de aprobacion en un juez LLM estricto). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Reescritura de texto generado por IA hacia estilo humano (humanizacion) en una sola pasada.
- Transferencia de estilo preservando hechos: mantiene cifras exactas y contenido factual verificable.
- Soporte multilingue en 9 idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Cobertura declarada de 35 dominios tematicos.
- Generacion de texto conversacional (pipeline `text-generation`).
- Orientado a eliminar marcas estilisticas detectables por clasificadores de IA (el autor cita GPTZero 5.0b).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Edicion editorial de borradores asistidos por IA: el modelo reescribe articulos o informes manteniendo cifras y datos verificables, adecuado porque su fidelidad numerica declarada es del 98,3 %.
- Normalizacion de estilo en contenidos multilingues: equipos que publican en varios idiomas pueden pasar textos por el modelo para homogeneizar la cadencia humana en los 9 idiomas soportados.
- Reescritura de documentacion tecnica: transforma descripciones generadas automaticamente en prosa mas natural sin alterar parametros, versiones ni valores numericos.
- Preparacion de textos para publicacion en blogs y newsletters: reduce estructuras repetitivas tipicas de salidas de LLM, mejorando la legibilidad percibida.
- Limpieza de contenido en pipelines de CMS: integrable como paso de postprocesado sobre textos generados antes de su publicacion, ejecutandose localmente en Apple Silicon via MLX.
- Evaluacion y pruebas de detectores de IA: util para investigadores que necesitan generar corpus con estilo humano controlado para medir la robustez de clasificadores como GPTZero.
- Localizacion de contenidos: adaptar registros y expresiones en espanol, portugues, frances, etc., manteniendo la estructura factual del original.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 93,9 % |
| Exact Numeric Fidelity (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 98,3 % |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Held-Out 35-Domain 9-Language Benchmark (v6) | 95,5 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Pesos cuantizados MLX 4-bit: 4,69 GiB, segun la model card.
- Tamano del repositorio en Hugging Face: 20,2 GB (incluye artefactos adicionales, como la tarjeta de benchmark).
- Entorno objetivo: Apple Silicon (MLX); no se documenta soporte CUDA en esta variante.
- Cabe en equipos Apple Silicon con memoria unificada de 16 GB o superior; no se especifican modelos concretos de chip.
- Despliegue: libreria `mlx-lm` y CLI `remove-ai-watermarks` con backend `mlx`; para Ollama/`llama.cpp` existe la variante GGUF en `wiltodelta/raiw-text-rewriter-9b-GGUF`.
- No se documentan latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| wiltodelta/raiw-text-rewriter-9b-mlx-4bit | 9B | MLX 4-bit (4,69 GiB) | 9 | Apache-2.0 | Version evaluada; marcada como superada |
| wiltodelta/raiw-text-rewriter-12b-mlx-4bit | 12B (base Gemma-4) | MLX 4-bit (6,27 GiB) | No disponible | No disponible | Variante v11 recomendada por el autor |
| wiltodelta/raiw-text-rewriter-4b-mlx-4bit | 4B | MLX 4-bit (3,91 GiB) | No disponible | No disponible | Variante compacta |
| wiltodelta/raiw-text-rewriter-9b | 9B | bf16 | 9 | Apache-2.0 | Pesos completos y benchmarks de referencia |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que esta version esta superada por variantes basadas en Gemma-4 MLX 4-bit (`v11`), por lo que se recomienda evaluar las alternativas 12B o 4B.
- Todos los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de usos con textos largos.
- El proposito declarado de eliminar marcas de deteccion de IA puede entrar en conflicto con politicas editoriales, academicas o legales en determinados contextos; el usuario debe verificar la normativa aplicable.
- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos `bf16` del modelo base; no se aportan metricas comparativas entre cuantizaciones.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B.
- Esta variante esta orientada a Apple Silicon (MLX); para otros entornos es necesario usar la version GGUF o los pesos `bf16`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Modelo base (bf16): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Version GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Repositorio GGUF alternativo: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante 12B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Variante 4B MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-mlx-4bit
- Repositorio GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
