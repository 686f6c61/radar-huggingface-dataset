# nightmedia/Qwen3.5-9B-BigDude-mxfp8-mlx

## Resumen

Qwen3.5-9B-BigDude-mxfp8-mlx es un modelo experimental de la familia Qwen3.5, publicado por nightmedia (un laboratorio independiente con sede en Montana, Estados Unidos), que resulta de la fusión de tres modelos base: nightmedia/Qwen3.5-9B-Amadeus, nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B. Se distribuye en formato MLX con cuantización mxfp8 (8 bits), pensado para ejecutarse en hardware Apple Silicon, y está etiquetado como pipeline image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto.

El modelo se presenta como una fusión orientada a razonamiento con cadena de pensamiento larga (long-CoT), escritura creativa y generación de ficción, además de usos generales de código, matemáticas y STEM. La model card menciona soporte de contexto de 256k y 1M de tokens, multi-token prediction, decodificación especulativa y una destilación estilística a partir de Claude 4.6 según las etiquetas del autor. El repositorio ocupa 10,2 GB y acumula 26 descargas y 0 likes en el momento de la consulta.

Su relevancia radica en ser un ejemplo de modelo comunitario de fusión (mergekit) con cuantización de precisión mixta para Mac, pero conviene tratarlo como artefacto experimental: la model card mezcla datos técnicos con contenido narrativo y no documenta de forma sistemática el proceso de entrenamiento ni evaluaciones comparativas formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (fusión mediante mergekit); detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k y 1M tokens (según etiquetas del autor; sin verificar) |
| Tipos de cuantizacion | mxfp8 (8 bits, formato MLX); el repo base se etiqueta también como bf16 |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX); librería transformers |
| Modelo base | nightmedia/Qwen3.5-9B-Amadeus, HuggingFaceSwarms/SmolSwarm-9B, nightmedia/Qwen3.5-9B-Brainwaves-X |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 10,2 GB |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una fusión de tres modelos de la familia Qwen3.5 de 9B parámetros, combinados mediante mergekit. Las etiquetas del autor mencionan técnicas de ajuste como SFT y LoRA, destilación desde Claude 4.6 (claude-distillation), razonamiento con cadena de pensamiento larga (long-cot), multi-token prediction y decodificación especulativa. También se referencia un "lab name" interno (Qwen3.5-9B-Brainwaves-X2-Emergent-molmoweb2-Dystopia-OCP-SmolSwarm) que sugiere una fusión iterativa de variantes.

No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card incluye una tabla de "brainwaves" con métricas parciales (arc, arc/e, boolq, hswag, obkqa, piqa, wino) y una línea de cuantización que reporta perplejidad de 4,069 ± 0,026, memoria pico de 16,02 GB y 720 tokens/s para mxfp8, pero no se especifica el protocolo de evaluación ni el hardware empleado. La cuantización mxfp8 es específica del ecosistema MLX de Apple, lo que condiciona el despliegue a equipos con Apple Silicon.

## Capacidades

- Generación de texto conversacional e instruction-tuned, con soporte de modo razonamiento y cadena de pensamiento larga (etiquetas think según las etiquetas del autor).
- Generación de código y tareas de programación (etiqueta coding).
- Matemáticas y STEM (etiquetas math, stem).
- Capacidades multimodales de entrada imagen-texto según el pipeline declarado (image-text-to-text), aunque no se detalla la arquitectura de visión.
- Escritura creativa y de ficción: generación de tramas, subtramas, continuaciones de escena, storytelling y roleplaying.
- Multilingüe en inglés, chino, japonés y español.
- Soporte declarado de contexto largo (256k y 1M tokens según etiquetas, sin verificar).
- Multi-token prediction y decodificación especulativa como técnicas de aceleración declaradas.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Escritura creativa y generación de ficción: el modelo está etiquetado específicamente para generación de tramas, subtramas y continuaciones de escena, por lo que encaja en herramientas de asistencia narrativa donde se necesita coherencia a lo largo de capítulos largos aprovechando el contexto extendido declarado.
- Roleplaying y narrativa interactiva: las etiquetas de roleplaying y storytelling sugieren uso en motores de conversación con personajes, con la advertencia de que la model card muestra derivas de formato en sesiones largas.
- Asistencia de programación en local: para desarrolladores con Mac que quieran un asistente de código sin conexión, aprovechando el formato MLX y la cuantización mxfp8 para caber en memoria unificada.
- Razonamiento matemático y STEM en entornos educativos o de investigación exploratoria: el modelo declara soporte de long-CoT, adecuado para problemas que requieren pasos intermedios, siempre que se validen las respuestas.
- Experimentación en investigación sobre fusiones de modelos: al ser un merge documentado de tres bases, sirve como caso de estudio para evaluar técnicas de mergekit y destilación estilística.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite prototipos de descripción de imágenes o extracción de información de capturas, aunque la capacidad de visión no está detallada.
- Despliegue local en Apple Silicon para privacidad de datos: al ejecutarse en MLX sobre un MacBook Pro, es apto para flujos donde los datos no deben salir del equipo.

## Benchmarks y rendimiento

La model card incluye una tabla parcial de "brainwaves" con métricas agregadas, pero sin desglose por tarea ni comparación con modelos de referencia. Los únicos datos numéricos publicados son:

| Metrica | Valor |
|---|---|
| Perplejidad (mxfp8) | 4,069 ± 0,026 |
| Memoria pico (mxfp8) | 16,02 GB |
| Tokens por segundo (mxfp8) | 720 |
| Brainwaves (arc, arc/e, boolq, hswag, obkqa, piqa, wino) | 0,701 / 0,875 / 0,903 (solo tres valores reportados, sin correspondencia explícita por tarea) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible, ni el hardware exacto ni el protocolo de evaluación de las métricas anteriores.

## Requisitos de hardware

- VRAM/memoria estimada: la model card reporta 16,02 GB de memoria pico en mxfp8, lo que implica al menos 16 GB de memoria unificada disponible en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (MacBook Pro de 128 GB es el equipo del autor); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 16 GB o más de memoria unificada; no se proporcionan datos para RTX 4090 u otras GPU de consumo NVIDIA en formato MLX.
- Opciones de despliegue: formato MLX (librería mlx), compatible con transformers según la metadata; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 720 tokens/s en mxfp8 según la model card, sin especificar el chip ni el contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-BigDude-mxfp8-mlx | 9B (sin verificar) | 256k / 1M (etiquetas) | apache-2.0 | safetensors MLX (mxfp8) | Fusión experimental de tres bases; 26 descargas |
| nightmedia/Qwen3.5-9B-Amadeus | 9B (según nombre) | No disponible | No disponible | No disponible | Modelo base de la fusión |
| nightmedia/Qwen3.5-9B-Brainwaves-X | 9B (según nombre) | No disponible | No disponible | No disponible | Modelo base de la fusión |
| HuggingFaceSwarms/SmolSwarm-9B | 9B (según nombre) | No disponible | No disponible | No disponible | Modelo base de la fusión |

No se dispone de datos de rendimiento comparativo con modelos de la misma categoría (por ejemplo, Qwen3.5 oficial de 9B) en la información proporcionada, por lo que la comparativa se limita a los modelos base declarados.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como experimental y su contenido mezcla datos técnicos con narrativa de ficción, lo que reduce la fiabilidad de la documentación.
- Recuento de parámetros sin verificar: el tamaño de 9B proviene del nombre y la metadata advierte de que no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Contexto declarado sin verificar: las etiquetas de 256k y 1M tokens no van acompañadas de pruebas de rendimiento en contextos largos.
- Riesgo de alucinación: no hay evaluaciones de fidelidad ni de tasas de alucinación; el modo long-CoT puede amplificar errores en razonamiento matemático.
- Derivas de formato y comportamiento en sesiones largas: la model card describe que el modelo intenta cerrar la sesión repetidamente y muestra colapsos de énfasis en formato, lo que supone un riesgo en producción conversacional.
- Sesgos conocidos: no documentados; al ser una fusión con destilación estilística de Claude 4.6, puede heredar sesgos de los modelos base y del proceso de destilación.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero las licencias de los modelos base (especialmente HuggingFaceSwarms/SmolSwarm-9B) no están confirmadas en la información disponible y podrían imponer condiciones adicionales.
- Dependencia de hardware: la cuantización mxfp8 y el formato MLX limitan el despliegue a equipos Apple Silicon; no hay pesos GGUF ni safetensors estándar documentados.
- Capacidad multimodal no detallada: el pipeline image-text-to-text no especifica el codificador de visión ni el rendimiento en tareas de imagen.
- Idiomas: aunque declara es, zh y ja, no hay datos de calidad por idioma; el español podría tener un rendimiento inferior al inglés.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-BigDude-mxfp8-mlx
- Modelo base Amadeus: https://huggingface.co/nightmedia/Qwen3.5-9B-Amadeus
- Modelo base Brainwaves-X: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base SmolSwarm-9B: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Apoyo al autor: https://buymeacoffee.com/nightmedia
