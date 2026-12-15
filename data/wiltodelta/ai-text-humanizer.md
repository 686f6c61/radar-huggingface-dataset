# wiltodelta/ai-text-humanizer

## Resumen

`wiltodelta/ai-text-humanizer` es un modelo de generación de texto orientado a la reescritura estilística de prosa generada por IA para acercarla a una cadencia humana. Lo publica el usuario de Hugging Face `wiltodelta` y se distribuye como cuantizaciones GGUF del modelo base `wiltodelta/raiw-text-rewriter-9b`, que a su vez deriva de `Qwen/Qwen3.5-9B` (familia Qwen3.5, Apache-2.0). El objetivo declarado es la "humanización factual": reescribir texto manteniendo la fidelidad de los datos, con especial énfasis en la preservación exacta de cifras.

El modelo se presenta como un rewriter de un solo paso ("1 shot") para 9 idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano) y 35 dominios de uso cotidiano, empresarial, legal, técnico y de formato largo. Se distribuye en formato GGUF para ejecutarse con Ollama, `llama.cpp` y LM Studio, con cuantizaciones Q4_K_M (5,3 GiB) y Q8_0 (8,9 GiB).

Su relevancia actual radica en el auge de detectores de texto generado por IA (como GPTZero) y en la necesidad, por parte de desarrolladores y equipos editoriales, de controlar el estilo de salida de los LLM sin perder precisión factual. El autor declara métricas propias de fidelidad numérica (98,3 %) y de tasa de "humano" en GPTZero (95,5 %), no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 9B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 4096 tokens (recomendado por el autor) |
| Tipos de cuantizacion | Q4_K_M (4-bit), Q8_0 (8-bit); también existe versión MLX 4-bit y GGUF 4B en repos separados |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (principal); bf16 en el repo base; MLX 4-bit en repo separado |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `wiltodelta/raiw-text-rewriter-9b`, que a su vez se basa en `Qwen/Qwen3.5-9B`. La model card no detalla la arquitectura interna más allá de la pertenencia a la familia Qwen3.5, ni especifica número de capas, dimensión de atención o mecanismos de atención concretos. El sufijo `qwen35-9b-v9-dpo` en el título sugiere una versión 9 del ajuste con DPO (Direct Preference Optimization), aunque no se aportan detalles del dataset de preferencias ni del pipeline de alineamiento.

El autor indica que el modelo está entrenado para reescritura factual en un solo paso, preservando cifras exactas y fidelidad semántica. No se publican datos sobre volumen de tokens de entrenamiento, composición del dataset ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La recomendación de uso incluye plantilla ChatML con el modo de razonamiento desactivado (`enable_thinking=false`), `temperature=1.0`, `top_p=0.95` y contexto máximo de 4096 tokens.

## Capacidades

- Reescritura estilística de texto generado por IA para aproximarlo a cadencia humana, en un solo paso.
- Preservación de fidelidad factual y numérica (el autor declara 98,3 % de fidelidad exacta en cifras).
- Soporte multilingüe en 9 idiomas: inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano.
- Cobertura de 35 dominios declarados: cotidiano, empresarial, legal, técnico y formato largo.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Modo de razonamiento desactivable mediante plantilla ChatML (`enable_thinking=false`); la model card menciona etiquetas think en la configuración de Qwen3.5.
- No se declaran capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Reescritura editorial de borradores generados por LLM: el modelo transforma texto producido por otro modelo en prosa con cadencia humana manteniendo las cifras y hechos, útil en redacciones que quieren reducir la huella estilística de IA en contenidos publicables.
- Localización multilingüe de contenidos: al cubrir 9 idiomas, permite humanizar textos en español, francés, alemán, ruso, chino, japonés o coreano sin cambiar de modelo, integrándose en pipelines de traducción y post-edición.
- Documentación técnica y legal: los 35 dominios declarados incluyen textos legales y técnicos, donde la preservación exacta de números (98,3 % declarado) es crítica para no alterar cláusulas, importes o especificaciones.
- Marketing y comunicación corporativa: reescritura de copys y publicaciones para que suenen menos "generados" y más humanos, con control de temperatura y muestreo recomendados (`temperature=1.0`, `top_p=0.95`).
- Investigación sobre detección de texto IA: el modelo sirve como generador adversario para evaluar la robustez de detectores como GPTZero, comparando tasas de detección antes y después de la reescritura.
- Despliegue local en estaciones de trabajo: con cuantización Q4_K_M (5,3 GiB) corre en equipos con 8 GB de RAM/VRAM mediante Ollama o `llama.cpp`, lo que permite procesar documentos sensibles sin enviarlos a la nube.
- Integración en flujos de publicación con LM Studio o `llama.cpp`: el contexto de 4096 tokens permite reescribir secciones completas de artículos o informes en una sola pasada.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 93,9 % |
| Exact Numeric Fidelity (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 98,3 % |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Evaluación en vivo con GPTZero 5.0b | 95,5 % (21/22) |

La model card añade un dato adicional: mediana de probabilidad de IA de 0,0001 según GPTZero 5.0b. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB o más para Q4_K_M (5,3 GiB de pesos); 12 GB o más para Q8_0 (8,9 GiB de pesos).
- Versión MLX 4-bit para Apple Silicon: 4,69 GiB.
- Versión compacta 4B GGUF: 2,6 GiB, apta para equipos con 4 GB de RAM/VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 y en Apple Silicon con memoria unificada de 8 GB o más. Para Q8_0 se recomienda al menos 12 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/wiltodelta/ai-text-humanizer:Q4_K_M`), `llama.cpp`, LM Studio y MLX en Apple Silicon. Compatible con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo deriva de `Qwen/Qwen3.5-9B` (Apache-2.0, 9B parámetros) y comparte licencia Apache-2.0 con su base. Existe una variante compacta del mismo autor, `wiltodelta/raiw-text-rewriter-4b-GGUF` (2,6 GiB), y una versión MLX 4-bit (`wiltodelta/raiw-text-rewriter-9b-mlx-4bit`, 4,69 GiB). No se han encontrado en la información disponible otros modelos de humanización de texto con los que comparar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Las métricas de fidelidad factual (93,9 %) y de tasa "humano" en GPTZero (95,5 %) son declaradas por el autor y no están verificadas de forma independiente; deben tratarse con cautela en evaluación de producción.
- El modelo está orientado explícitamente a evadir detectores de texto IA (tags `ai-watermark-removal`, `gptzero`, `remove-ai-watermarks`). Su uso puede entrar en conflicto con políticas editoriales, académicas o legales sobre transparencia en el uso de IA.
- Riesgo de alucinación y de deriva semántica en reescrituras: aunque se declara 98,3 % de fidelidad numérica, el 6,1 % de fallo en el juez factual estricto implica que una parte de las reescrituras puede alterar matices o hechos.
- Contexto limitado a 4096 tokens recomendados: no apto para documentos muy largos en una sola pasada.
- Cobertura lingüística declarada en 9 idiomas, sin evaluación detallada por idioma en la información disponible; el benchmark de GPTZero se limita a 12 dominios en inglés (N=22).
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe asumir las implicaciones éticas y legales de la humanización de texto IA en su jurisdicción.
- El recuento de parámetros (9B) proviene del nombre del modelo base y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No se declaran capacidades de tool calling, agentes ni visión; no es adecuado para tareas que requieran esas funciones.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/wiltodelta/ai-text-humanizer
- Modelo base bf16: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- GGUF canónico: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Versión MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Versión compacta 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Repositorio GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
