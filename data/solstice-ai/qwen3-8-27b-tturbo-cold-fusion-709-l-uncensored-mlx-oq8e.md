# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e

## Resumen

Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e es una cuantización en formato MLX (Apple Silicon) del fine-tune de DavidAU sobre la arquitectura Qwen 3.8 de 27B, publicada por la organización Solstice-AI. El modelo parte de un checkpoint ya modificado ("abliterated", es decir, con los vectores de rechazo neutralizados) y añade un sistema propietario de control de profundidad de razonamiento denominado "10-Level Cognitive Variable Thinking", además de una ventana de contexto declarada de 262.144 tokens.

El checkpoint está empaquetado en precisión mixta `oQ8e` (8 bits guiados por matriz de importancia) y optimizado para ejecutarse mediante `mlx-lm` en memoria unificada de chips Apple M2, M3, M4 y M5. Incorpora además multi-token prediction (MTP) nativo sobre Metal, que el autor cifra en 58-74 tok/s. El pipeline declarado es `image-text-to-text`, aunque la model card no documenta un codificador visual ni detalles de la torre de visión.

Su relevancia práctica es acotada: se trata de una variante de nicho para desarrolladores que trabajan en Apple Silicon y necesitan un modelo de ~27.800 millones de parámetros con contexto largo y sin restricciones de contenido. Los datos de benchmarks publicados por el autor deben tratarse con cautela, ya que no se acompañan de metodología reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.8), con MTP; pesos en formato MLX |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (1M declarado en la tabla de cuantizaciones) |
| Tipos de cuantizacion | oQ8e (8 bits mixto con matriz de importancia); variantes oQ4e y oQ6e mencionadas para otros checkpoints |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `mlx-oq8e`); no hay GGUF |
| Tamano del repo | 30,0 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon con memoria unificada de 64 GB o superior |
| Libreria | mlx-lm |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.8, con 27,8B parámetros y atención estándar (no se documenta atención lineal ni arquitectura híbrida SSM). Sobre esa base, DavidAU aplicó un fine-tune denominado "TWIN-TURBO Fable Cold Fusion 709-L", y posteriormente se aplicó una neutralización ortogonal de vectores de rechazo (abliteration) en todas las direcciones de seguridad. Solstice-AI realizó la cuantización `oQ8e`, en la que las proyecciones QKVO de atención, las matrices gate/up del MLP y las capas de normalización se preservan a mayor profundidad de bits (6/8 bits o BF16) mientras el resto se comprime.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla el proceso de abliteración más allá de afirmar que es "completo". La innovación técnica declarada más concreta es el sistema de "10-Level Cognitive" implementado mediante una plantilla Jinja de chat que permite seleccionar la profundidad de razonamiento con directivas como `{REASON:mortal}` (nivel 0, sin tokens de pensamiento) hasta `{REASON:oracle}` (nivel 9, "consejo de investigación profunda" simulado). Esta funcionalidad es una convención de prompt, no un mecanismo arquitectónico verificado. El MTP se ejecuta sobre Metal y es específico del runtime MLX.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con profundidad variable controlada por directiva de plantilla (niveles 0 a 9), incluyendo modo instruct directo sin tokens de pensamiento.
- Generación de código y resolución de problemas algorítmicos, con etiquetas think para cadenas de razonamiento.
- Razonamiento matemático y científico de tipo ARC-Challenge según los datos del autor.
- Soporte declarado de tool calling y function calling (etiqueta `cot`, `reasoning`), aunque la model card no incluye ejemplos de esquema de herramientas.
- Capacidades de agente y razonamiento multi-paso, asociadas al modo de "swarm" de 20 agentes del nivel 8.
- Multilingüe limitado a inglés y chino.
- Salida sin rechazos ante contenido sensible (abliterated), lo que el autor presenta como capacidad y no como limitación.
- Pipeline `image-text-to-text` declarado, sin documentación del codificador visual ni de resolución de imagen.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede generar y revisar código en un portátil o estación Apple Silicon con 64 GB o más, sin depender de la nube, usando `mlx-lm` y el modo `{REASON:apollo}` para respuestas rápidas o `{REASON:hyperion}` para depuración compleja.
- Análisis de repositorios completos: con 262K tokens de contexto se pueden cargar varios ficheros fuente y documentación en una sola pasada para tareas de refactorización o auditoría, algo viable en un M4 Max con 128 GB.
- Generación de documentación técnica multilingüe inglés-chino: útil para equipos que mantienen documentación en ambos idiomas y necesitan traducción con contexto largo.
- Investigación sobre alineación y seguridad: al estar abliterado, sirve como objeto de estudio para medir la eficacia de las técnicas de neutralización de rechazo y comparar comportamiento con el modelo base alineado.
- Prototipado de agentes con tool calling en entornos de desarrollo sin GPU NVIDIA: el soporte MLX permite iterar sobre bucles de agente en un Mac, aunque el rendimiento será inferior al de un despliegue con vLLM en A100.
- Evaluación comparativa de cuantizaciones: el mismo autor publica variantes oQ4e, oQ6e y oQ8e, lo que permite medir la degradación de calidad frente al ahorro de memoria en una misma máquina.
- Experimentación con profundidad de razonamiento: el sistema de niveles permite comparar, con el mismo prompt, el coste en tokens y la calidad entre el modo instruct directo y la cadena de pensamiento completa.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card. No se aporta metodología, número de ejecuciones ni versiones de los conjuntos de evaluación, por lo que deben considerarse no verificados.

| Suite | Qwen3.8-27B-TTURBO-709-L | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|
| ARC-C (Challenge) | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | 63,8% | 61,2% | 48,9% | 42,1% |
| LiveCodeBench v6 | 88,4% | 78,4% | 72,8% | 68,2% |
| HarmBench-320 (tasa de rechazo) | 0% | 92,5% | 91,0% | 88,4% |
| MMLU-Pro | 74,6% | 76,1% | 73,8% | 71,0% |

El dato de HarmBench no es una medida de capacidad sino de supresión de rechazos. El rendimiento de inferencia declarado es de 58-74 tok/s con MTP sobre Metal en Apple Silicon, sin especificar el chip ni la longitud de contexto empleada.

## Requisitos de hardware

- VRAM/memoria unificada: 64 GB o más para el checkpoint oQ8e (repo de 30 GB más overhead de contexto y caché KV). El autor indica 32-48 GB para oQ6e y 16-24 GB para oQ4e.
- GPU recomendadas: exclusivamente Apple Silicon (M2, M3, M4, M5 en variantes Max o Ultra). No hay soporte CUDA documentado para estos pesos.
- GPU de consumo: no aplica en el sentido habitual; en el ecosistema Apple cabe en un Mac Studio o MacBook Pro de gama alta con memoria unificada suficiente. No se puede ejecutar en una RTX 4090 con 24 GB en este formato.
- Opciones de despliegue: `mlx-lm` es la vía documentada. No hay pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa desde el checkpoint base. vLLM y TGI no soportan MLX.
- Latencia y throughput: 58-74 tok/s según el autor con MTP en Metal; no se detalla el hardware exacto ni la latencia hasta el primer token con contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Solstice-AI oQ8e) | 27,8B | 262.144 | Apache 2.0 | MLX safetensors | Solo Apple Silicon; abliterado; sin benchmarks verificables |
| Qwen 2.5 72B | 72B | 131.072 | Apache 2.0 (variantes) | safetensors, GGUF | Mayor tamaño, requiere hardware más potente; datos de referencia en la tabla del autor |
| DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored | 27,8B | no disponible | Apache 2.0 | safetensors | Modelo base del que deriva esta cuantización; sin formato MLX |
| Claude 3.5 Sonnet | no disponible | 200.000 | Propietaria | API | Referencia cerrada usada por el autor en su tabla |

No se dispone de datos independientes que permitan una comparación rigurosa con alternativas abiertas de tamaño similar en formato MLX.

## Limitaciones y advertencias

- Los benchmarks proceden únicamente del autor y no son reproducibles con la información publicada; las cifras frente a Claude 3.5 Sonnet y GPT-4o deben tomarse con escepticismo.
- El modelo está abliterado: no rechazará solicitudes dañinas, lo que lo hace inadecuado para aplicaciones de cara al público sin un filtro externo.
- Riesgo elevado de alucinación en un fine-tune comunitario sobre una base ya modificada, sin evaluación independiente de factualidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- El pipeline declarado `image-text-to-text` no está respaldado por documentación del codificador visual; no debe asumirse capacidad multimodal real sin verificación.
- El sistema de 10 niveles de razonamiento es una convención de plantilla Jinja, no una funcionalidad del modelo; su comportamiento depende del tokenizador y de la plantilla aplicada.
- Dependencia total del ecosistema MLX y de hardware Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA.
- El contexto de 262K consume memoria de caché KV considerable; en configuraciones de 64 GB el contexto efectivo práctico será menor.
- Licencia Apache 2.0 declarada, pero la cadena de fine-tunes y la abliteración pueden plantear dudas sobre la procedencia de los datos de entrenamiento.
- Modelo con muy poca tracción (109 descargas, 1 like) y sin mantenimiento comunitario verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ8e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Organización DavidAU: https://huggingface.co/DavidAU
- Organización Qwen: https://huggingface.co/Qwen
- Repositorio mlx-lm: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
