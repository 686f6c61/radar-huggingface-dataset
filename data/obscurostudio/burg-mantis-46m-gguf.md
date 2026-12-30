# ObscuroStudio/Burg-Mantis-46M-GGUF

## Resumen
Burg-Mantis-46M-GGUF es un modelo de generación de texto de escala pequeña, con aproximadamente 46 millones de parámetros, entrenado desde cero ("from-scratch") por ObscuroStudio y publicado en formato GGUF para su ejecución con llama.cpp y Ollama. Está orientado a tareas de código, matemáticas y conversación en inglés, hindi y hinglish, y se distribuye con los tags de la librería gguf, lo que indica que el objetivo principal es la inferencia local en hardware modesto.

El repositorio incluye también pesos en safetensors, lo que permite tanto la ejecución cuantizada como el trabajo de investigación sobre el modelo original. La licencia declarada en los metadatos del repositorio es MIT, aunque el campo de licencia de Hugging Face aparece como "no disponible"; los datos de contexto y de cuantizaciones concretas no están detallados en la información disponible.

En el momento de redactar esta ficha el modelo no registra descargas ni interacciones, y su publicación es reciente (30 de diciembre de 2026). Su interés radica en ser un experimento reproducible de entrenamiento desde cero en un rango de tamaño muy pequeño, útil para prototipado educativo, investigación sobre modelos compactos y pruebas de pipelines de tool calling y agentes en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | causal-lm (family transformer causal; detalles internos no disponibles) |
| Parametros totales | 46M (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (tag "burgq"; resto de niveles no disponibles) |
| Idiomas soportados | inglés, hindi, hinglish (según tags en, hi y dataset Cross-Hindi-Hinglish) |
| Licencia | MIT (según tag del repositorio); campo de licencia en la model card: no disponible |
| Formato de pesos | GGUF y safetensors |

## Arquitectura y entrenamiento
El modelo está catalogado como causal-lm de tipo transformer causal y se entrena desde cero, según los tags "from-scratch" y "causal-lm". Los tags de datasets apuntan a una mezcla heterogénea: texto web educativo (HuggingFaceFW/fineweb-edu), conversación general (HuggingFaceTB/smoltalk), corpus indios (ai4bharat/sangraha, Cross-Hindi-Hinglish-chat, Hinglish-Everyday-Conversations-1M), Wikipedia, matemáticas (openai/gsm8k, meta-math/MetaMathQA), código (python_code_instructions_18k_alpaca, Evol-Instruct-Code-80k-v1) y datos de tool calling (hermes-function-calling-v1, multi-hop-websearch-tool-calling).

No hay información pública en el repositorio sobre número de tokens entrenados, composición porcentual del dataset, etapas de preentrenamiento y ajuste (SFT, RLHF o DPO), ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. Cualquier detalle adicional debe considerarse no disponible.

## Capacidades
- Generación de texto conversacional en inglés, hindi y hinglish.
- Generación y completado de código, principalmente Python, según los datasets de instrucciones de código incluidos.
- Resolución de problemas matemáticos básicos y razonamiento aritmético (datasets GSM8K y MetaMathQA).
- Soporte de tool calling y function calling, inferido de la inclusión de hermes-function-calling-v1 y multi-hop-websearch-tool-calling.
- Razonamiento multi-paso con llamadas a herramientas (multi-hop websearch) como capacitación declarada.
- Formato conversacional (tag "conversational"), apto para plantillas de chat simples.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Prototipado local en CPU: el tamaño de 46M en GGUF cabe con holgura en cualquier portátil, permitiendo experimentar con llama.cpp sin GPU.
- Generación de cuadros de diálogo de demostración en aplicaciones educativas, con respuestas en inglés y hinglish.
- Asistente de autocompletado de código Python en entornos de bajo consumo, como plugins de editores que necesitan un modelo embebido.
- Prácticas de resolución de problemas matemáticos escolares con feedback inmediato, aprovechando los datos de GSM8K y MetaMathQA.
- Investigación sobre tool calling en modelos pequeños: su inclusión en el dataset de training permite evaluar cómo se comporta un modelo de 46M con esquemas de funciones.
- Experimentos sobre sesgos lingüísticos y multilingüismo hindi-inglés en entornos académicos.
- Servidor de pruebas para validar integración con Ollama y endpoints compatibles, sin incurrir en costes de GPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: por debajo de 1 GB en cuantizaciones típicas GGUF (Q4_Q8); en FP16 los pesos ocupan aproximadamente 92 MB.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (RTX 3060 o superior) sobrepasa ampliamente sus necesidades.
- Cabe en cualquier GPU consumer, incluidas integradas (Intel iGPU, Apple Silicon, Raspberry Pi 5 con 8 GB).
- Despliegue: llama.cpp, Ollama, y servidores compatibles GGUF como los endpoints con tag "endpoints_compatible". vLLM y TGI no son habituales para GGUF.
- Latencia y throughput estimados: no disponibles. Por tamaño, se espera una generación muy rápida en CPU (varios cientos de tokens por segundo en hardware moderno), aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Burg-Mantis-46M-GGUF | ~46M | no disponible | MIT (tag) | GGUF, safetensors | Hugging Face |
| SmolLM-135M | 135M | hasta 2K tokens en versiones iniciales | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-0.5B | 500M | 32K tokens | Apache 2.0 | safetensors, GGUF | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2K tokens (ampliable) | Apache 2.0 | safetensors, GGUF | Hugging Face |

Los datos de contexto y licencias de los modelos comparables corresponden a sus publicaciones conocidas; la información de Burg-Mantis-46M en esos campos figura como no disponible salvo lo indicado.

## Limitaciones y advertencias
- Tamaño muy reducido (46M): la calidad de razonamiento y la coherencia a partir de unos cientos de tokens será limitada en comparación con modelos de 0.5B o superiores.
- Riesgo elevado de alucinación y repetición, inherente a modelos de esta escala sin datos publicados de evaluación.
- Contexto máximo no especificado: no debe asumirse una ventana larga.
- Cobertura multilingüe limitada a inglés, hindi y hinglish; el español no está en los idiomas declarados.
- Aunque la licencia MIT se indica como tag, el campo de licencia en la model card está marcado como no disponible; conviene verificar antes de uso comercial.
- La ausencia de benchmarks impide garantizar calidad en producción; es recomendable una evaluación propia antes de integrarlo en flujos reales.
- El tag "burgq" sugiere un esquema de cuantización propio; comprobar compatibilidad con la versión de llama.cpp u Ollama usada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ObscuroStudio/Burg-Mantis-46M-GGUF
- Datasets referenciados (ajenos al autor): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/ai4bharat/sangraha, https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/BhabhaAI/Cross-Hindi-Hinglish-chat, https://huggingface.co/datasets/Abhishekcr448/Hinglish-Everyday-Conversations-1M, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/meta-math/MetaMathQA, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca, https://huggingface.co/datasets/nickrosh/Evol-Instruct-Code-80k-v1, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1, https://huggingface.co/datasets/lugman-madhiai/multi-hop-websearch-tool-calling
