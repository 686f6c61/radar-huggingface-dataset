# trymirai/Muse-Glimmer-30B-L

## Resumen

Muse-Glimmer-30B-L es una cuantización de 8 bits del modelo base meta-models/Muse-Glimmer-30B, publicada por trymirai (Mirai Labs) bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un checkpoint derivado cuyo objetivo es reducir el coste de memoria y cómputo para permitir inferencia local eficiente en hardware Apple silicon. El repositorio declara 28.295.168.512 parámetros en formato safetensors, lo que corresponde al modelo denso de aproximadamente 30B parámetros del que parte.

La relevancia de esta ficha reside en su método de cuantización: enteros simétricos de 8 bits con escalas bfloat16 y tamaño de grupo 64, complementado con transformadas de Hadamard aleatorias de bloque diagonal (tamaño de bloque 32) para mitigar los valores atípicos en activaciones y pesos. Según el autor, el checkpoint se sitúa en la frontera de Pareto entre tamaño y divergencia KL, y su calidad sería comparable al GGUF UD-Q8_K_XL de Unsloth en las evaluaciones internas de Mirai.

La información pública disponible es limitada: la model card remite al modelo original para arquitectura, datos de entrenamiento y evaluaciones, y no detalla idiomas soportados ni resultados de benchmarks propios. La inferencia está restringida, por ahora, a Apple silicon mediante la librería uzu y la CLI mirai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de meta-models/Muse-Glimmer-30B; el repositorio solo declara text-generation) |
| Parametros totales | 28.295.168.512 (aproximadamente 28,3B) |
| Parametros activos | no aplica (no se declara variante MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits entero simetrico, escalas bfloat16, group size 64; transformadas de Hadamard aleatorias de bloque diagonal con bloque 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria uzu) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base; la model card remite explícitamente a meta-models/Muse-Glimmer-30B para los detalles de arquitectura, uso previsto, evaluaciones y limitaciones. Lo que sí se especifica es el proceso de cuantización: cuantización post-entrenamiento (PTQ) a 8 bits simétricos con escalas en bfloat16 y agrupación de 64 elementos, junto con transformadas de Hadamard aleatorias de bloque diagonal (bloque de 32) aplicadas para reducir los valores atípicos tanto en activaciones como en pesos. No se indica si hubo entrenamiento adicional, destilación o ajuste fino tras la cuantización.

Tampoco se detallan los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones de decodificación. La evaluación interna de la cuantización se realizó sobre una mezcla compuesta por un 45% de datos públicos de tipo agéntico, un 30% de datos públicos de SFT y contexto largo, y un 25% de datos privados de chat, midiendo divergencia KL frente al checkpoint original.

## Capacidades

- Generación de texto: el pipeline declarado es text-generation, con soporte multi-turno heredado del modelo base.
- Razonamiento y contexto largo: la mezcla de evaluación incluye un 30% de datos de SFT y contexto largo, lo que sugiere capacidad para tareas de contexto extendido, aunque la longitud exacta no se publica.
- Uso agéntico: el 45% de los datos de evaluación son de tipo agéntico público, lo que apunta a un modelo orientado a flujos con herramientas y múltiples pasos, si bien la model card no confirma formalmente tool calling ni function calling.
- Capacidades multilingües: no disponible.
- Modo de razonamiento explícito, visión o audio: no disponible.
- Inferencia local en Apple silicon mediante la CLI mirai y la librería uzu.

## Casos de uso

- Asistentes de chat locales en macOS: el modelo se ejecuta con `mirai --model trymirai/Muse-Glimmer-30B-L` en Apple silicon, lo que permite desplegar un asistente conversacional privado sin enviar datos a la nube.
- Prototipado de agentes en estación de trabajo: la mezcla de evaluación con un 45% de datos agénticos sugiere buen comportamiento en bucles de razonamiento multi-paso, útil para validar flujos de agentes antes de moverlos a producción.
- Procesamiento de documentos largos: el componente de contexto largo de la evaluación interna indica que puede emplearse para resumir o extraer información de documentos extensos, siempre que se verifique empíricamente la ventana real del modelo base.
- Desarrollo y revisión de código en local: al ser un modelo de propósito general de unos 28B parámetros, es adecuado para autocompletado y revisión de código en entornos con requisitos de privacidad, sin depender de APIs externas.
- Investigación sobre cuantización: el checkpoint sirve como referencia para estudiar el impacto de la cuantización de 8 bits con transformadas de Hadamard en la divergencia KL frente al modelo original.
- Evaluación comparativa de herramientas de inferencia: permite contrastar el rendimiento de uzu/mirai frente a otras implementaciones (llama.cpp, MLX) sobre el mismo modelo base en hardware Apple.
- Despliegue en equipos con memoria unificada limitada: al reducir el peso respecto a bfloat16, facilita ejecutar un modelo de 28B en Mac con 64 GB o más de memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es cualitativa: el autor afirma que, en sus evaluaciones internas de divergencia KL, este checkpoint es comparable al GGUF UD-Q8_K_XL de Unsloth para el mismo modelo base, y que se sitúa en la frontera de Pareto tamaño-KL (ningún checkpoint menor presenta menor divergencia). No se aportan valores numéricos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: con 28,3B parámetros en 8 bits, el peso ronda los 28-30 GB, más overhead de escalas bfloat16 y caché KV; se recomienda un mínimo de 36-48 GB de memoria disponible.
- Plataforma soportada: exclusivamente Apple silicon según la model card; no se declara soporte para CUDA, ROCm ni CPU x86.
- GPU recomendadas: no disponible para NVIDIA/AMD; en Apple, se requiere un Mac con memoria unificada suficiente (orientativamente 64 GB o más para contexto largo).
- Cabe en GPU de consumo: en el ecosistema Apple, sí en configuraciones de gama alta (M-series Pro/Max/Ultra con 64 GB o más); en NVIDIA de consumo no se declara soporte.
- Opciones de despliegue: CLI mirai (Homebrew) y librería uzu; el autor enlaza una guía para compilar desde el código fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| trymirai/Muse-Glimmer-30B-L | 28,3B | no disponible | 8-bit INT, group 64 | Apache 2.0 | Apple silicon (uzu/mirai) |
| meta-models/Muse-Glimmer-30B | no disponible (aprox. 30B) | no disponible | bfloat16 original | Apache 2.0 | Segun model card original |
| unsloth/Muse-Glimmer-30B-GGUF (UD-Q8_K_XL) | aprox. 30B | no disponible | GGUF Q8_K_XL | Apache 2.0 | llama.cpp y derivados |

La comparación se limita al mismo modelo base en distintas representaciones, ya que la información proporcionada no incluye alternativas de otros desarrolladores. No se dispone de datos de rendimiento comparativo más allá de la afirmación del autor sobre paridad en divergencia KL con el GGUF de Unsloth.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas; deben consultarse en la ficha del modelo original.
- La cuantización de 8 bits introduce degradación respecto al checkpoint bfloat16, aunque el autor la califica de comparable a un Q8 GGUF; no se aportan métricas absolutas de pérdida.
- Soporte de inferencia restringido a Apple silicon; no hay evidencia de funcionamiento en CUDA, ROCm ni CPU genérica.
- No se especifica la longitud de contexto real, lo que impide garantizar casos de uso con ventanas largas sin validación empírica.
- No se confirma formalmente soporte de tool calling ni de plantillas de chat específicas; la orientación agéntica se infiere de la mezcla de evaluación, no de una declaración explícita.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base enlazada en la model card antes de desplegar en producción.
- El repositorio tiene un volumen de descargas bajo (586) y solo 2 likes, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trymirai/Muse-Glimmer-30B-L
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Model card del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/README.md
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/main/LICENSE
- GGUF de referencia de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF/blob/main/Muse-Glimmer-30B-UD-Q8_K_XL.gguf
- Blog de cuantización de Mirai: https://trymirai.com/blog/quantization
- Página del modelo en Mirai: https://trymirai.com/local-models/meta-muse-glimmer-30b-mirai-mirai-l-8
- Guía de ejecución de uzu: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
