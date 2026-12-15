# roman220220/LFM3-1.7B-GGUF-jang-imatrix

## Resumen

LFM3-1.7B-GGUF-jang-imatrix es una cuantización GGUF del modelo base LiquidAI/LFM3-1.7B, publicada por el usuario roman220220 (IPSupport LLC). El modelo original es un transformer de 1.728.801.600 parámetros (aproximadamente 1,7B) desarrollado por Liquid AI, orientado a agentes locales y con una ventana de contexto de 256K tokens. Esta conversión no entrena pesos nuevos: redistribuye la precisión de los tensores del modelo original para obtener un archivo de 1,28 GB con una divergencia KL respecto a F16 inferior a la mitad de la del Q4_K_M oficial de Liquid AI.

El interés de esta ficha reside en la receta de cuantización: combina una importance matrix (imatrix) calculada con `llama-imatrix` sobre 200 fragmentos de `calibration_datav3` (código, prosa, datos factuales y multilingüe) con una asignación de bits mixta denominada JANG. Las 11 capas de atención (q, k, v, output y gate) y los embeddings atados se mantienen en Q8_0; las 13 capas de convolución corta con puerta pasan a Q6_K en sus proyecciones de entrada y salida; y las 24 capas de feed-forward usan el preset base Q4_K_M. Las normas, los kernels de convolución y la máscara RoPE quedan en F32.

El resultado es un GGUF de 1,28 GB (frente a 3,47 GB en F16) que, medido con `llama-perplexity` sobre 40 fragmentos de 512 tokens, obtiene una KLD de 0,045 en wikitext-2 y 0,028 en código Python retenido, frente a 0,119 y 0,067 del Q4_K_M oficial. Está pensado para ejecutarse en llama.cpp y Ollama en CPU, CUDA o Vulkan, y es relevante porque demuestra que una asignación de bits consciente de la arquitectura tri-híbrida del modelo reduce el error de cuantización sin aumentar el tamaño del archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-híbrido: 13 capas de convolución corta con puerta, 6 capas de atención GQA completa y 5 capas de atención de ventana deslizante (256 tokens), con gate de salida por cabeza en cada capa de atención |
| Parametros totales | 1.728.801.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256K tokens (según la model card del modelo base) |
| Tipos de cuantizacion | GGUF con asignación mixta JANG: Q8_0 (atención y embeddings), Q6_K (proyecciones de convolución corta), Q4_K_M (feed-forward), F32 (normas, kernels de convolución y máscara RoPE) |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea un decodificador tri-híbrido que reparte las 24 capas en tres tipos: 13 capas de convolución corta con puerta, 6 capas de atención GQA completa y 5 capas de atención de ventana deslizante de 256 tokens. Cada capa de atención incorpora además un gate de salida por cabeza. Esta combinación busca reducir el coste de atención en contextos largos manteniendo capacidad de modelado local mediante las convoluciones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La cuantización de esta ficha no modifica la arquitectura, pero sí la precisión por componente. La importance matrix se generó con `llama-imatrix` sobre 200 fragmentos de `calibration_datav3.txt`, usando llama.cpp en el commit `08c00f2` (2026-12-15) sobre una GPU L40S. La asignación JANG protege con Q8_0 los tensores más sensibles (atención y embeddings atados) y con Q6_K las proyecciones de las convoluciones cortas, dejando el feed-forward en Q4_K_M. Según las mediciones del autor, esta receta reduce la KLD respecto a F16 a menos de la mitad de la del Q4_K_M oficial de Liquid AI, aunque con una perplejidad en wikitext ligeramente superior (20,74 frente a 20,32).

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas (la model card no detalla la lista de idiomas).
- Razonamiento multi-paso y modo de pensamiento: la plantilla de chat del modelo incluye etiquetas think, que se activan con `--jinja` en llama.cpp.
- Soporte de tool calling y function calling a través de la plantilla de chat jinja incluida en el GGUF.
- Uso como agente local: el modelo base está diseñado para agentes con contexto de 256K tokens.
- Ejecución en CPU, CUDA y Vulkan mediante llama.cpp, y en Ollama mediante el Modelfile incluido.
- Capacidad de atención de ventana deslizante de 256 tokens en 5 de las 24 capas, que limita el coste computacional en secuencias largas.
- No se documentan capacidades de visión, audio ni generación de imágenes.

## Casos de uso

- Agente local en estación de trabajo: el modelo puede gestionar cadenas de razonamiento y llamadas a herramientas con una ventana de 256K tokens, ejecutándose en llama.cpp con `--jinja` para aplicar la plantilla de chat y el parser de tool calling. Es adecuado porque el tamaño de 1,28 GB permite mantenerlo residente en memoria junto a otros procesos.
- Asistente de código en local: con KLD de 0,028 en código Python retenido, el modelo es utilizable para autocompletado y explicación de fragmentos en entornos sin conexión, integrado en editores mediante la API compatible de llama-server.
- Chat de atención al cliente con contexto largo: la ventana de 256K tokens permite arrastrar historiales extensos de conversación sin truncar, y el formato GGUF facilita el despliegue en servidores sin GPU dedicada.
- Procesamiento de documentos extensos: resumen y extracción de información sobre textos que superan la ventana típica de 8K-32K tokens, aprovechando las capas de atención de ventana deslizante para controlar el coste.
- Evaluación de cuantizaciones: este repositorio sirve como referencia reproducible para comparar recetas de cuantización (imatrix + JANG frente a Q4_K_M estándar) sobre un modelo tri-híbrido, con métricas de KLD y perplejidad publicadas.
- Despliegue en macOS con LLMTray: aunque esta build es GGUF, el ecosistema de IPSupport ofrece una variante MLX hermana para Apple Silicon, lo que permite usar el mismo modelo en portátiles Mac.
- Prototipado de agentes con tool calling: la plantilla jinja incluida permite probar flujos de llamadas a funciones en local antes de migrar a un modelo mayor en producción.

## Benchmarks y rendimiento

| Modelo | Tamano | KLD wikitext | KLD codigo | PPL wikitext |
|---|---|---|---|---|
| F16 | 3,47 GB | 0 | 0 | 20,03 ± 0,63 |
| Este modelo (Q4_K_M jang + imatrix) | 1,28 GB | 0,045 | 0,028 | 20,74 ± 0,65 |
| Misma receta sin imatrix | 1,28 GB | 0,055 | 0,033 | 20,31 ± 0,64 |
| Liquid AI LFM3-1.7B-Q4_K_M.gguf | 1,10 GB | 0,119 | 0,067 | 20,32 ± 0,64 |
| Liquid AI LFM3-1.7B-QAD-Q4_0.gguf | 1,05 GB | No medido | No medido | 25,30 ± 0,83 |

Mediciones realizadas con `llama-perplexity` sobre 40 fragmentos de 512 tokens, comparando la distribución del siguiente token frente a F16. La KLD más baja indica mayor fidelidad al modelo sin cuantizar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,6 GB para el archivo de 1,28 GB más la caché KV; con contexto de 256K tokens la caché KV crece de forma proporcional y puede requerir varios GB adicionales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para contexto corto; el autor generó la imatrix en una NVIDIA L40S, pero el modelo está pensado para ejecución local.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (6 GB), RTX 4060 (8 GB) o superiores, y también en CPU.
- Opciones de despliegue: llama.cpp (`llama-server -m lfm3-1.7b-jang.gguf -ngl 99 --jinja --port 8080`), Ollama mediante el Modelfile incluido, y cualquier runtime compatible con GGUF (CPU, CUDA, Vulkan).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Para macOS con Apple Silicon, el autor recomienda la variante MLX `roman220220/LFM3-1.7B-gptq-mlx-jang`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | KLD wikitext | Licencia |
|---|---|---|---|---|---|
| LFM3-1.7B-GGUF-jang-imatrix (este) | 1,73B | 256K | 1,28 GB | 0,045 | lfm1.0 |
| Liquid AI LFM3-1.7B-Q4_K_M | 1,73B | 256K | 1,10 GB | 0,119 | lfm1.0 |
| Liquid AI LFM3-1.7B-QAD-Q4_0 | 1,73B | 256K | 1,05 GB | No medido | lfm1.0 |
| Misma receta sin imatrix | 1,73B | 256K | 1,28 GB | 0,055 | lfm1.0 |

No se dispone de datos de benchmarks ni de comparativas con modelos de otros fabricantes (Llama, Qwen, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se remite a la model card del modelo base LiquidAI/LFM3-1.7B.
- Riesgo de alucinación: inherente a un modelo de 1,7B; no se han publicado evaluaciones específicas de factualidad.
- Limitaciones de contexto o idioma: la lista de idiomas no está disponible; la ventana de 256K tokens puede degradar la calidad en posiciones muy lejanas al inicio.
- Restricciones de licencia: licencia lfm1.0 (etiquetada como "other"); es necesario revisar el archivo LICENSE del repositorio antes de uso comercial.
- Plantilla de chat: Ollama aplica la plantilla jinja almacenada en el GGUF, pero no existe un renderer o parser dedicado para LFM3; si los tokens de tool calling o de pensamiento se filtran como texto crudo, debe usarse llama.cpp con `--jinja`.
- Esta build no es GPTQ: la corrección de GPTQ está calibrada para una rejilla de cuantización específica que no se traslada a los k-quants de llama.cpp; la variante GPTQ/MLX es un repositorio distinto.
- Descargas y likes del repositorio: 0 en el momento de la consulta; el modelo es reciente (creado el 2026-12-15) y no cuenta aún con validación comunitaria.
- El repositorio se distribuye "as is", sin garantía; IPSupport LLC no entrenó el modelo y no se responsabiliza de sus salidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/LFM3-1.7B-GGUF-jang-imatrix
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante MLX hermana: https://huggingface.co/roman220220/LFM3-1.7B-gptq-mlx-jang
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary
- LLMTray (app local para macOS): https://www.ipsupport.us/llmtray/
- Repositorio LLMTray en GitHub: https://github.com/ipsupport-llc/llmtray
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
