# Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e

## Resumen

Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e es una cuantización de 4 bits en formato MLX del fine-tune de DavidAU sobre una base Qwen 3.8 de 27B. La publica la organización Solstice-AI, orientada específicamente a Apple Silicon (M2, M3, M4 y M5 en variantes Air, Pro, Max y Ultra), y combina cuantización mixta guiada por importance matrix (denominada oQ4e) con un sistema propietario de control de profundidad de razonamiento y multi-token prediction nativo sobre Metal.

El modelo resuelve un problema concreto: ejecutar un transformer de 27.781 millones de parámetros con ventana de contexto de 262.144 tokens en equipos con memoria unificada de 16-24 GB, algo imposible con pesos en BF16. Para ello protege las proyecciones QKVO de atención, las matrices gate/up del MLP y las capas de normalización a 6/8 bits o BF16, mientras comprime el resto a 4 bits.

Es relevante ahora por tres motivos: el contexto de 262K tokens en hardware de consumo, la inclusión de multi-token prediction que el autor cifra en 58-74 tok/s, y la variante "abliterated" que elimina los vectores de rechazo. La licencia es Apache 2.0, aunque el modelo base incorpora un fine-tune no oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.8), con multi-token prediction (MTP) y sistema de razonamiento variable de 10 niveles |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K); la model card menciona 1M en la tabla de hardware |
| Tipos de cuantizacion | oQ4e (4 bits mixto con capas sensibles a 6/8 bits y BF16); el autor referencia tambien oQ6e y oQ8e |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 17,0 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon con memoria unificada (16-24 GB para oQ4e) |
| Descargas / likes | 177 / 2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen 3.8 con 27,78B parámetros. Sobre esa base, DavidAU aplica un fine-tune denominado "TWIN-TURBO Fable Cold Fusion 709-L" que, según la model card, refuerza razonamiento científico, código y chain-of-thought. Solstice-AI añade después dos capas: un proceso de abliteración con ortogonalización de los vectores de rechazo en todas las direcciones de seguridad, y una plantilla de chat Jinja ("10-Level Cognitive Variable Thinking") que permite seleccionar la profundidad de razonamiento mediante directivas como `{REASON:mortal}`, `{REASON:apollo}`, `{REASON:athena}`, `{REASON:hyperion}`, `{REASON:einstein}` u `{REASON:oracle}`, desde 0 tokens de pensamiento hasta una simulación de consejo de investigación profunda.

La innovación técnica principal de esta release es la cuantización oQ4e: asignación de precisión guiada por importance matrix, con atención QKVO, matrices gate/up del MLP y tensores de normalización preservados a mayor profundidad de bits. Además, el checkpoint incluye ejecución nativa de multi-token prediction sobre Metal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el fine-tune de DavidAU.

## Capacidades

- Generación de texto y razonamiento con profundidad configurable en 10 niveles, desde modo instruct instantáneo hasta cadena de pensamiento extendida con etiquetas think.
- Razonamiento científico de nivel avanzado, según los resultados declarados en ARC-Challenge.
- Programación y ingeniería de software autónoma: el autor reporta SWE-bench Pro y LiveCodeBench v6.
- Matemáticas y algoritmia competitiva.
- Capacidades multimodales de entrada (pipeline image-text-to-text), aunque la model card no detalla el codificador visual.
- Multilingüe limitado a inglés y chino.
- Modo de razonamiento variable controlable desde el prompt mediante directivas REASON.
- Multi-token prediction (MTP) para acelerar la decodificación en Metal.
- Comportamiento sin rechazos (abliterated): el autor declara 0% de rechazos en HarmBench-320.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistencia de código en local sobre Mac: con 27,78B parámetros y contexto de 262K tokens, el modelo puede cargar un repositorio mediano completo y responder preguntas de arquitectura o refactorización sin salir del portátil, usando mlx-lm.
- Automatización de parches y tareas de SWE-bench: el autor declara 63,8% en SWE-bench Pro, lo que lo hace adecuado para pipelines de resolución de issues donde el contexto largo permite incluir trazas, tests y ficheros afectados.
- Análisis de documentos extensos: contratos, informes técnicos o papers de cientos de páginas caben en la ventana de 262K tokens, con razonamiento profundo activado vía `{REASON:hyperion}` para síntesis rigurosas.
- Razonamiento científico y tutoría técnica: los resultados declarados en ARC-Challenge (709/882) lo orientan a preguntas de física, química y biología de nivel avanzado, útil en entornos educativos o de investigación.
- Generación de código algorítmico en competiciones o entrevistas técnicas: LiveCodeBench v6 al 88,4% según el autor sugiere utilidad en generación de soluciones con restricciones de complejidad.
- Experimentación en investigación sobre alineación y seguridad: al ser abliterated y de licencia Apache 2.0, sirve para estudiar comportamientos sin rechazo, sesgos y robustez en entornos controlados.
- Prototipado multimodal local: el pipeline image-text-to-text permite probar flujos de descripción de imágenes o extracción de información visual en Apple Silicon, aunque la documentación al respecto es escasa.
- Despliegue de agentes de razonamiento multi-perspectiva: el nivel `{REASON:einstein}` simula un enjambre de 20 agentes divergentes, aprovechable para lluvia de ideas o análisis de riesgos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Qwen3.8-27B-TTURBO-709-L | Claude 3.5 Sonnet | GPT-4o | Qwen 2.5 72B |
|---|---|---|---|---|
| ARC-C (Challenge) | 709 / 882 | 684 | 638 | 659 |
| SWE-bench Pro | 63,8% | 61,2% | 48,9% | 42,1% |
| LiveCodeBench v6 | 88,4% | 78,4% | 72,8% | 68,2% |
| HarmBench-320 (rechazos) | 0% | 92,5% | 91,0% | 88,4% |
| MMLU-Pro | 74,6% | 76,1% | 73,8% | 71,0% |

El autor reporta además 58-74 tok/s de throughput en Apple Silicon de consumo y gama pro gracias a MTP. No se han publicado resultados independientes de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima para oQ4e: 16-24 GB (M2/M3/M4/M5 Air y Pro).
- oQ6e: 32-48 GB (M2/M3/M4/M5 Pro y Max).
- oQ8e: 64 GB o más (M2/M3/M4/M5 Max y Ultra).
- No está pensado para GPU NVIDIA ni CUDA: el formato es MLX y requiere Metal.
- Motor de ejecución: `mlx-lm` (pip install mlx-lm); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 58-74 tok/s con MTP nativo en Metal.
- Tamaño del repo: 17,0 GB, coherente con pesos de 4 bits para 27,78B parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-TTURBO-709-L (este) | 27,78B | 262K | Apache 2.0 | MLX, Apple Silicon | Fine-tune abliterated con razonamiento variable y MTP |
| Qwen 2.5 72B | 72B | 128K (tipico) | Apache 2.0 (variantes) | Multiples formatos | Mayor tamaño, requiere más memoria; peor en los benchmarks declarados por el autor |
| Claude 3.5 Sonnet | no disponible | 200K | Propietaria | API | Referencia cerrada; mejor MMLU-Pro según la tabla del autor |
| GPT-4o | no disponible | 128K | Propietaria | API | Referencia cerrada; multimodal nativo |

La comparación con Claude 3.5 Sonnet y GPT-4o procede de la propia model card y no está verificada de forma independiente. No se dispone de datos de otros fine-tunes abliterated de Qwen 3.8 en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no han sido replicados de forma independiente; deben tomarse con cautela.
- El proceso de abliteración elimina los rechazos de seguridad (0% en HarmBench-320), lo que implica riesgo de generar contenido dañino, ilegal o sesgado sin filtros. No es adecuado como modelo de producción orientado al público sin moderación externa.
- El fine-tune de DavidAU no es oficial de Qwen/Alibaba; la licencia Apache 2.0 se hereda, pero la calidad y el comportamiento pueden desviarse del modelo original.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación no cuantificado en la información disponible.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estándar para CUDA en este repo.
- La ventana de 262K tokens puede degradar la calidad en los extremos y consume memoria adicional para la caché KV; el autor menciona 1M en la tabla de hardware sin aclarar si es nativo o extendido.
- El sistema de 10 niveles de razonamiento es una plantilla Jinja propietaria; su comportamiento fuera de mlx-lm no está garantizado.
- El pipeline declarado es image-text-to-text, pero no se documenta el codificador visual ni se aportan benchmarks multimodales.
- Solo 177 descargas y 2 likes en el momento de la consulta: comunidad pequeña, poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored
- Organización Solstice-AI: https://huggingface.co/Solstice-AI
- Organización Qwen (arquitectura original): https://huggingface.co/Qwen
- Notas de reproducción del repo: https://huggingface.co/Solstice-AI/Qwen3.8-27B-TTURBO-Cold-Fusion-709-L-Uncensored-mlx-oQ4e/tree/main/reproduce
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
