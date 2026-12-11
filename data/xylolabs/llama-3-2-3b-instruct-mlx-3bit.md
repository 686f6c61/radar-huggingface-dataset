# Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit

## Resumen

Llama-3.2-3B-Instruct-MLX-3bit es una versión cuantizada a 3 bits del modelo meta-llama/Llama-3.2-3B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El modelo base, desarrollado por Meta, es un transformer autorregresivo de 3.212.749.824 parámetros, ajustado por instrucciones mediante SFT y RLHF, y orientado a diálogo multilingüe, recuperación agéntica y tareas de resumen. Esta variante reduce el peso de los pesos a 1,68 GB (frente a los aproximadamente 3,41 GB de la versión de 8 bits del mismo autor), lo que la hace apta para equipos con memoria unificada limitada.

La relevancia de esta ficha reside en que documenta una cuantización agresiva (por debajo de 4,5 bits por peso) con métricas de divergencia KL medidas contra una referencia BF16 en GPU completa. El autor publica datos de WikiText-2 KL (0,097052), Chat KL (0,104113) y Held-out KL (0,112110), así como acuerdos top-1 del 85,86 %, 86,78 % y 81,71 % respectivamente, y una comprobación de respuesta de 7/7. Estos números permiten evaluar el coste real de la compresión a 3 bits frente a alternativas de 4, 6 y 8 bits del mismo catálogo.

El modelo conserva la ventana de contexto nativa de 128k del Llama 3.2 original; la model card del autor no indica una reducción explícita de contexto para esta cuantización, aunque la tabla heredada de Meta menciona 8k para las versiones cuantizadas. Esa discrepancia debe tenerse en cuenta en producción. El conocimiento del modelo se corta en diciembre de 2023 y su licencia es la Llama 3.2 Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo optimizado (Llama 3.2), con Grouped-Query Attention (GQA) y shared embeddings |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k según la familia Llama 3.2; la tabla de versiones cuantizadas de Meta indica 8k (dato no confirmado para esta conversión) |
| Tipos de cuantización | 3 bits (MLX); el autor publica además variantes de 4, 6 y 8 bits |
| Idiomas soportados | Inglés, alemán, francés, italiano, portugués, hindi, español y tailandés (oficialmente); entrenado en una colección más amplia |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo de la familia Llama 3.2, con 3,21 mil millones de parámetros, atención de consultas agrupadas (GQA) para mejorar la escalabilidad en inferencia y embeddings compartidos entre entrada y salida. Meta lo entrenó con hasta 9 billones de tokens de una mezcla nueva de datos online públicos, con corte de conocimiento en diciembre de 2023, y lo alineó mediante supervisión fina (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF) para mejorar utilidad y seguridad.

La contribución de Xylolabs es la conversión y cuantización a 3 bits en formato MLX, con publicación de métricas de fidelidad frente a la referencia BF16 en GPU completa (control self-KL de 0,000000). El autor reporta que la variante de 3 bits queda por debajo de 4,5 bits por peso y la recomienda para uso con memoria limitada. No se detalla en la información disponible el algoritmo exacto de cuantización (por ejemplo, GPTQ, AWQ o cuantización de bloques propia), ni si se aplicaron técnicas de calibración específicas más allá de las métricas KL publicadas.

## Capacidades

- Generación de texto y conversación multi-turno en modo instrucciones.
- Razonamiento y resumen de documentos, con soporte de recuperación agéntica según la model card de Meta.
- Generación de código y texto multilingüe (8 idiomas oficiales, incluido el español).
- Capacidades de diálogo orientado a asistente, con alineación SFT + RLHF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (la model card de Meta menciona aplicaciones agénticas, pero no detalla el soporte explícito de llamadas a herramientas para esta variante).
- Modo thinking: no disponible.
- Visión y audio: no disponibles (modelo solo texto).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con MLX sobre Apple Silicon y su tamaño de 1,68 GB permite mantener conversaciones multi-turno en equipos con 8-16 GB de memoria unificada, sin depender de la nube.
- Prototipado rápido de aplicaciones de chat: al ser una cuantización de 3 bits, el tiempo de carga y el consumo de memoria son bajos, lo que acelera iteraciones en fases de desarrollo y pruebas de UX.
- Resumen de documentos en español: el modelo soporta oficialmente español y puede resumir textos largos dentro de su ventana de contexto, útil para pipelines de extracción de información en entornos con recursos limitados.
- Generación de código asistida en editores locales: integrable en flujos de autocompletado o explicación de fragmentos, aunque la fidelidad reducida a 3 bits aconseja revisión humana en código de producción.
- Clasificación y etiquetado de texto por lotes: su bajo coste de memoria permite ejecutar múltiples instancias en paralelo en un mismo equipo para tareas de moderación o tagging.
- Base para fine-tuning ligero o experimentación con LoRA: al estar en formato MLX y safetensors, sirve como punto de partida para adaptaciones específicas de dominio en hardware Apple.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de 3 bits frente a 4, 6 y 8 bits usando las métricas KL publicadas por el autor.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente a la referencia BF16 en GPU completa (control self-KL 0,000000):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 3-bit (esta ficha) | 1,68 GB | 0,097052 | 85,86 % | 0,104113 | 86,78 % | 0,112110 | 81,71 % | 7/7 |
| MLX 4-bit | 1,85 GB | 0,037574 | 90,15 % | 0,041731 | 91,31 % | 0,050510 | 87,10 % | no disponible |
| MLX 6-bit | 2,77 GB | 0,001929 | 97,65 % | 0,002904 | 97,80 % | 0,002717 | 96,71 % | 7/7 |
| MLX 8-bit | 3,41 GB | 0,001313 | 98,14 % | 0,001379 | 98,69 % | 0,001863 | 97,75 % | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,7 GB para los pesos en 3 bits, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para contextos moderados.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX; no está pensado para GPU NVIDIA o AMD sin conversión previa.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con memoria unificada de 8 GB o más; también podría ejecutarse en GPU de consumo tras convertir a GGUF, aunque esa conversión no está publicada por el autor.
- Opciones de despliegue: runtime MLX (mlx-lm) en macOS; no se indica soporte nativo para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.2-3B-Instruct-MLX-3bit | 3,21B | 128k (8k en tabla de cuantizados) | 3 bits MLX | Llama 3.2 Community | Hugging Face, 40 descargas |
| Xylolabs Llama-3.2-3B-Instruct-MLX-4bit | 3,21B | 128k (8k en tabla de cuantizados) | 4 bits MLX | Llama 3.2 Community | Hugging Face |
| Xylolabs Llama-3.2-3B-Instruct-MLX-8bit | 3,21B | 128k (8k en tabla de cuantizados) | 8 bits MLX | Llama 3.2 Community | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (BF16) | 3,21B | 128k | BF16 | Llama 3.2 Community | Hugging Face |

La comparación con modelos de otros autores (por ejemplo, Qwen2.5-3B o Gemma-2-2B en cuantizaciones MLX) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce una degradación medible: el acuerdo top-1 cae al 81,71 % en held-out y la KL es unas 74 veces mayor que la variante de 8 bits, lo que puede afectar a tareas sensibles a la fidelidad.
- Riesgo de alucinación inherente al modelo base de 3B, agravado por la compresión; conviene validar salidas en dominios factuales.
- Discrepancia de contexto: la familia Llama 3.2 declara 128k, pero la tabla de versiones cuantizadas de Meta indica 8k; verificar el comportamiento real antes de usar contextos largos.
- Idiomas: aunque el español está oficialmente soportado, el rendimiento en idiomas distintos del inglés puede ser inferior y no se han publicado evaluaciones específicas para esta cuantización.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (incluida la política de uso aceptable y obligaciones de atribución); revisar LICENSE.txt y USE_POLICY.md antes de desplegar.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a macOS/Apple Silicon salvo conversión manual a otros formatos.
- Modelo estático con corte de conocimiento en diciembre de 2023; no incorpora información posterior.
- Repositorio con muy baja adopción (40 descargas, 0 likes) y sin validación independiente de las métricas publicadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Variante 4 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-8bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- Repositorio de recetas Llama: https://github.com/meta-llama/llama-recipes
- Paper referenciado (arxiv:2204.05149): https://arxiv.org/abs/2204.05149
- Paper referenciado (arxiv:2405.16406): https://arxiv.org/abs/2405.16406
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
