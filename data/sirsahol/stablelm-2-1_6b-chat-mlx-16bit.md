# SirSahOl/stablelm-2-1_6b-chat-mlx-16bit

## Resumen

`stablelm-2-1_6b-chat-mlx-16bit` es una conversión a formato MLX de 16 bits del modelo `stabilityai/stablelm-2-1_6b`, publicada por el usuario SirSahOl. No se trata de un modelo nuevo, sino de una redistribución del checkpoint base de Stability AI empaquetada para inferencia nativa en la GPU de los chips Apple Silicon mediante el framework MLX de Apple. El modelo base es un transformer causal decoder-only de 1.644.515.328 parámetros (aproximadamente 1,6 mil millones), con una ventana de contexto de 4.096 tokens.

El interés de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de 1,6B en local sobre Mac, con una huella de memoria activa de unos 3,9 GB y velocidades estimadas de entre 53 y 159 tokens por segundo según el chip. Es relevante para desarrolladores que trabajan en entornos Apple y quieren un asistente conversacional ligero sin depender de la nube ni de CUDA.

La licencia se declara como "other", heredada del modelo base, y el repositorio no incluye resultados de benchmarks propios ni una model card detallada sobre datos de entrenamiento. La información disponible procede fundamentalmente de la model card del autor de la conversión y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StableLmForCausalLM (transformer causal decoder-only) |
| Parametros totales | 1.644.515.328 (~1,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | 16 bits (bfloat16 sin cuantizar); variantes 4-bit y 8-bit publicadas por el mismo autor |
| Idiomas soportados | en, de, es, fr, it, nl, pt (segun tags del repositorio) |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 6,6 GB |
| Memoria activa estimada | ~3,9 GB (minimo recomendado 8 GB de memoria unificada) |
| Libreria | mlx / mlx-lm |
| Modelo base | stabilityai/stablelm-2-1_6b |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia StableLM 2, implementado como `StableLmForCausalLM`. El checkpoint convertido mantiene los pesos en bfloat16 sin cuantizar (16,00 bits por peso de media), por lo que no hay pérdida de precisión respecto al original en lo que a representación numérica se refiere. La conversión afecta únicamente al formato de almacenamiento y a la disposición de los tensores para que MLX pueda ejecutarlos en la GPU integrada de Apple.

Los datos de entrenamiento del modelo base no se detallan en la información disponible. Los tags del repositorio apuntan a un conjunto de datasets habituales en la familia StableLM 2: Falcon-RefinedWeb, RedPajama-Data-1T, CulturaX, Pile v2, StarCoderData y Commercially-Verified-Licenses. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las propias del transformer estándar.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat basada en tokens especiales de tipo im_start e im_end.
- Razonamiento general y respuesta a preguntas en siete idiomas europeos (ingles, aleman, espanol, frances, italiano, neerlandes y portugues).
- Generación de código y texto técnico, aunque sin garantías de calidad equiparables a modelos especializados.
- Completado de texto y generación libre con prompts.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el contexto de 4.096 tokens limita cadenas de razonamiento largas.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta íntegramente en la GPU de Apple Silicon con unos 3,9 GB de memoria activa, lo que permite tener un chat privado sin conexión en equipos con 8 GB o más de memoria unificada.
- Autocompletado en editores e IDEs: con velocidades de 53 a 159 tokens por segundo según el chip, es adecuado para sugerencias de código y texto en tiempo real dentro de herramientas locales.
- Procesamiento por lotes de documentos cortos: la ventana de 4.096 tokens permite resumir, clasificar o extraer información de fragmentos de texto en pipelines que se ejecutan en estaciones de trabajo Mac.
- Prototipado rápido de aplicaciones de IA: la API de `mlx-lm` y la compatibilidad con `transformers` facilitan integrar el modelo en scripts de Python para validar ideas antes de pasar a modelos mayores.
- Traducción y generación multilingüe entre lenguas europeas: el soporte declarado de siete idiomas lo hace útil para tareas de traducción ligera o generación de contenido en entornos multilingües.
- Evaluación comparativa de cuantizaciones: al existir variantes 4-bit, 8-bit y 16-bit del mismo modelo, sirve como referencia para medir el impacto de la cuantización en calidad y velocidad sobre hardware Apple.
- Filtrado y moderación de contenido en local: su bajo coste de ejecución permite clasificar textos en tiempo real sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente incluye estimaciones de rendimiento de inferencia sobre hardware Apple Silicon:

| Chip Apple Silicon | Memoria unificada | VRAM activa | Velocidad estimada | TTFT estimado |
|---|---|---|---|---|
| M1/M2/M3/M4 base | 8 GB | ~3,9 GB | ~53 tokens/s | ~50 ms |
| M1/M2/M3/M4 Pro | 18-36 GB | ~3,9 GB | ~80 tokens/s | ~34 ms |
| M1/M2/M3/M4 Max | 36-128 GB | ~3,9 GB | ~114 tokens/s | ~21 ms |
| M1/M2/M3/M4 Ultra | 64-192 GB | ~3,9 GB | ~159 tokens/s | ~14 ms |

Estas cifras son proyecciones basadas en la saturación del ancho de banda de memoria de los chips Apple, según el propio autor, y pueden variar con la longitud del prompt.

## Requisitos de hardware

- VRAM estimada: ~3,9 GB para la variante de 16 bits; ~2,1 GB para la de 8 bits; ~1,2 GB para la de 4 bits.
- Memoria unificada mínima recomendada: 8 GB para 16 bits según el autor, aunque para uso cómodo con otras aplicaciones abiertas conviene 16 GB o más.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple Silicon y memoria suficiente; no aplica a GPU dedicadas convencionales.
- Opciones de despliegue: `mlx-lm` (CLI y API de Python), LM Studio con configuración manual de stop tokens. No es compatible directamente con vLLM, TGI ni llama.cpp por el formato MLX.
- Latencia y throughput: TTFT estimado de 14 a 50 ms y entre 53 y 159 tokens por segundo según el chip, según las proyecciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ecosistema | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stablelm-2-1_6b-chat-mlx-16bit | ~1,6B | 4.096 | MLX / Apple Silicon | other | Hugging Face |
| stabilityai/stablelm-2-1_6b (base) | ~1,6B | 4.096 | safetensors / transformers | other | Hugging Face |
| Variante 4-bit del mismo modelo | ~1,6B | 4.096 | MLX | other | Hugging Face |
| Variante 8-bit del mismo modelo | ~1,6B | 4.096 | MLX | other | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de calidad con modelos de otros autores de tamaño similar, por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo base es de 1,6B parámetros y contexto de 4.096 tokens, lo que limita tareas que requieran razonamiento profundo o documentos largos.
- No hay información pública sobre sesgos específicos del modelo base; como todo modelo entrenado con datos web, es probable que reproduzca sesgos presentes en esos datos.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en preguntas factuales y generación de código complejo.
- La licencia "other" heredada del modelo base puede imponer restricciones al uso comercial; es necesario consultar los términos de Stability AI antes de desplegarlo en producción.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores con GPU NVIDIA sin reconversión.
- La model card no documenta el proceso de entrenamiento, los datos exactos ni las fases de alineación, lo que dificulta evaluar su comportamiento en dominios sensibles.
- El soporte multilingüe se declara mediante tags, pero no se aportan métricas que lo respalden.
- La configuración de stop tokens es manual en algunos entornos (LM Studio); una mala configuración puede provocar bucles de generación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SirSahOl/stablelm-2-1_6b-chat-mlx-16bit
- Modelo base: https://huggingface.co/stabilityai/stablelm-2-1_6b
- Variante 4-bit: https://huggingface.co/SirSahOl/stablelm-2-1_6b-chat-mlx-4bit
- Variante 8-bit: https://huggingface.co/SirSahOl/stablelm-2-1_6b-chat-mlx-8bit
- Framework MLX: https://github.com/ml-explore/mlx
- Perfil del autor: https://huggingface.co/SirSahOl
