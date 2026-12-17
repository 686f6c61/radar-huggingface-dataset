# wiltodelta/raiw-text-rewriter-9b-GGUF

## Resumen

RAIW Text Rewriter 9B (variante `qwen35-9b-v9-dpo`) es un modelo de reescritura de texto orientado a la "humanización" de prosa generada por IA: transforma texto con cadencia artificial en texto con estilo humano manteniendo la fidelidad factual. Lo desarrolla el usuario de Hugging Face `wiltodelta` y se distribuye en formato GGUF como cuantización del modelo base `wiltodelta/raiw-text-rewriter-9b`, a su vez derivado de `Qwen/Qwen3.5-9B` (Apache-2.0) mediante ajuste fino con DPO.

El modelo cubre 9 idiomas (inglés, ruso, alemán, francés, español, portugués, chino, japonés y coreano) y 35 dominios de uso (cotidiano, empresarial, legal, técnico y textos largos), reescribiendo en un solo paso. Su relevancia práctica radica en que declara métricas de preservación factual (93,9 % de aprobación en un juez LLM estricto y 98,3 % de fidelidad numérica exacta) junto con una tasa de detección humana del 95,5 % en GPTZero 5.0b, lo que lo posiciona como herramienta para pipelines de publicación de contenido.

La ficha corresponde a la versión GGUF, pensada para ejecución local con Ollama, llama.cpp y LM Studio. El autor indica que esta versión 9B ha quedado superada por una variante de 12B basada en Gemma-4 (`wiltodelta/raiw-text-rewriter-12b-GGUF`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 4096 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q4_K_M (4-bit, 5,3 GiB) y Q8_0 (8-bit, 8,9 GiB); MLX 4-bit disponible en repo separado (4,69 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko (9 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors bf16 en el repo base `wiltodelta/raiw-text-rewriter-9b`) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de `wiltodelta/raiw-text-rewriter-9b`, construido sobre `Qwen/Qwen3.5-9B` (licencia Apache-2.0). El sufijo `qwen35-9b-v9-dpo` de la model card indica un ajuste fino con DPO (Direct Preference Optimization) sobre el modelo base, orientado a transferencia de estilo factual: reescribir manteniendo hechos y cifras. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF.

La model card especifica el uso de la plantilla ChatML con el modo de razonamiento desactivado (`enable_thinking=false`), parámetros de muestreo `temperature=1.0` y `top_p=0.95`, y un contexto máximo recomendado de 4096 tokens. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reescritura de texto generado por IA hacia estilo humano ("humanización") en un solo paso, en 9 idiomas y 35 dominios.
- Transferencia de estilo factual: preservación declarada del 98,3 % de cifras exactas y 93,9 % de fidelidad factual estricta según el autor.
- Parafraseo y reescritura de prosa en dominios cotidianos, empresariales, legales, técnicos y de formato largo.
- Reducción de marcas de agua de IA y evasión de detectores (el autor reporta 95,5 % de tasa humana en GPTZero 5.0b).
- Capacidad multilingüe en en, ru, de, fr, es, pt, zh, ja y ko.
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento desactivable mediante la plantilla ChatML (`enable_thinking=false`).
- No se documentan capacidades de visión, audio, tool calling ni uso como agente en la información disponible.

## Casos de uso

- Publicación de contenido editorial: reescribir borradores generados por LLM antes de publicarlos en blogs o medios, manteniendo cifras y datos verificables gracias a la fidelidad numérica declarada del 98,3 %.
- Redacción de documentación técnica: pasar textos generados automáticamente a un registro más natural en dominios técnicos, con contexto de hasta 4096 tokens por pasada.
- Localización multilingüe de contenidos: reescribir textos en español, francés, alemán, portugués, ruso, chino, japonés o coreano con un único modelo, evitando pipelines separados por idioma.
- Atención al cliente y comunicaciones corporativas: humanizar respuestas generadas automáticamente en dominios empresariales para que suenen menos mecánicas antes de enviarlas.
- Redacción legal y administrativa: reescribir borradores en dominios legales preservando cifras y referencias exactas, con revisión humana posterior por el riesgo de alucinación.
- Ejecución local en estaciones de trabajo: despliegue con Ollama o llama.cpp en equipos con 8-12 GB de VRAM o memoria unificada, sin depender de API externa, para flujos de reescritura por lotes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| Strict LLM Fact Judge Pass Rate (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 93,9 % |
| Exact Numeric Fidelity (9 idiomas, N=115) | Held-Out 35-Domain 9-Language Benchmark (v6) | 98,3 % |
| Live GPTZero 5.0b Human Rate (12 dominios EN, N=22) | Detección en vivo con GPTZero 5.0b | 95,5 % (21/22) |

La model card añade una probabilidad mediana de IA de 0,0001 en la evaluación con GPTZero 5.0b. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB o más para Q4_K_M (5,3 GiB de pesos); 12 GB o más para Q8_0 (8,9 GiB de pesos), según la model card.
- Versión MLX 4-bit de 4,69 GiB disponible para Apple Silicon en repositorio separado.
- Cabe en GPU de consumo: sí, con Q4_K_M en GPUs de 8 GB o más (por ejemplo, RTX 3060 Ti/4060 en adelante) y con Q8_0 en GPUs de 12 GB o más (RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: Ollama (`ollama run hf.co/wiltodelta/raiw-text-rewriter-9b-GGUF:Q4_K_M`), llama.cpp, LM Studio y MLX en Apple Silicon. No se menciona soporte para vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 9B (este modelo) | 9B | 4096 tokens (recomendado) | Reescritura/humanización factual, 9 idiomas | Apache-2.0 | GGUF, MLX, bf16 en Hugging Face |
| RAIW Text Rewriter 12B (`wiltodelta/raiw-text-rewriter-12b-GGUF`) | 12B | No disponible | Reescritura/humanización (sucesor declarado, basado en Gemma-4) | No disponible | GGUF, Ollama |
| RAIW Text Rewriter 4B (`wiltodelta/raiw-text-rewriter-4b-GGUF`) | 4B | No disponible | Reescritura/humanización (versión compacta, 2,6 GiB) | No disponible | GGUF |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, ni de alternativas de otros autores en la misma categoría.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos antes de usarlos como criterio de producción.
- El propio autor marca esta versión 9B como superada por la variante de 12B basada en Gemma-4, por lo que puede quedar sin mantenimiento.
- Riesgo de alucinación y deriva factual en reescrituras: aunque se declara un 93,9 % de fidelidad estricta, un 6,1 % de fallos implica necesidad de revisión humana en dominios legales, médicos o financieros.
- El uso orientado a evadir detectores de IA (GPTZero y similares) puede entrar en conflicto con políticas de integridad académica o editoriales y con normativa de transparencia sobre contenido generado por IA; la licencia Apache-2.0 no restringe ese uso, pero el contexto de aplicación sí puede hacerlo.
- Contexto recomendado limitado a 4096 tokens: los textos largos deben trocearse en pasadas.
- El modo de razonamiento debe desactivarse explícitamente (`enable_thinking=false`); no se documentan resultados con razonamiento activado.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.
- El tamaño del repositorio (60,8 GB) incluye múltiples artefactos; conviene descargar solo el archivo de cuantización necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Modelo base (bf16 y benchmarks): https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Espejo del modelo: https://huggingface.co/wiltodelta/ai-text-humanizer
- Versión MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Versión compacta 4B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b-GGUF
- Sucesor 12B GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-GGUF
- Repositorio GitHub (CLI y ejemplos): https://github.com/wiltodelta/ai-text-humanizer
