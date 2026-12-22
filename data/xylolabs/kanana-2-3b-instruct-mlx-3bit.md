# Xylolabs/kanana-2-3b-instruct-MLX-3bit

## Resumen

`Xylolabs/kanana-2-3b-instruct-MLX-3bit` es una cuantizacion a 3 bits en formato MLX del modelo `kakaocorp/kanana-2-3b-instruct`, un SLM (Small Language Model) de 3.000 millones de parametros desarrollado por Kakao. El modelo original forma parte de la segunda generacion de la serie Kanana-2 SLM de Kakao, preentrenada desde cero sobre clusters de TPU y ajustada posteriormente con supervised fine-tuning y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento.

La relevancia de esta variante concreta radica en su reduccion de huella de memoria: los pesos ocupan 1,59 GB en el repositorio, frente a los 3,38 GB de la version de 8 bits, lo que permite ejecutar un modelo de 3B en equipos con memoria muy limitada dentro del ecosistema Apple Silicon mediante MLX. El modelo base soporta un contexto nativo de hasta 32.768 tokens y esta orientado a despliegue en dispositivo (on-device), con especial atencion al coreano.

Esta ficha describe la variante cuantizada de 3 bits; las caracteristicas del modelo base (arquitectura, entrenamiento, capacidades) se heredan de `kakaocorp/kanana-2-3b-instruct`, mientras que los datos de degradacion por cuantizacion provienen de la evaluacion publicada por Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion deslizante (SWA) en disposicion hibrida 3:1 respecto a capas de atencion completa; YaRN en capas de atencion completa y RoPE en capas SWA (segun el modelo base) |
| Parametros totales | 3B (modelo base); recuento no verificado en el repositorio cuantizado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits (esta variante); el autor publica tambien variantes de 4, 6 y 8 bits en MLX |
| Idiomas soportados | No disponible de forma explicita; el modelo base destaca por su eficiencia en tokenizacion coreana (mas de un 30% de mejora frente a la generacion anterior) |
| Licencia | Kanana Open License (`license: other`, `license_name: kanana-open-license`) |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |
| Tamano del repositorio | 1,6 GB |
| Modelo base | `kakaocorp/kanana-2-3b-instruct` (relacion: quantized) |
| Libreria de inferencia | MLX (`mlx_lm`) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Kanana-2-3B fue preentrenado desde cero por Kakao sobre clusters de TPU y refinado mediante supervised fine-tuning y aprendizaje por refuerzo. La arquitectura del modelo base emplea atencion deslizante (Sliding Window Attention) con una disposicion hibrida 3:1 de capas de ventana deslizante y capas de atencion completa, con un tamano de ventana de 1024 tokens. Esta combinacion reduce las lecturas de KV-cache por token y, segun la documentacion de Kakao, disminuye el uso de KV-cache hasta un 72,7% en contextos de 32K frente a un modelo solo de atencion completa. Las capas de atencion completa aplican YaRN y las capas SWA mantienen RoPE, lo que preserva el contexto de largo alcance sin renunciar a la eficiencia de la atencion local. El tokenizador Kanana-2 mejora la eficiencia de tokenizacion en coreano en mas de un 30% respecto a la generacion anterior.

Esta variante concreta es una cuantizacion de 3 bits realizada por Xylolabs sobre los pesos del modelo instruct ya entrenado. No se ha realizado ningun entrenamiento adicional: se trata de una transformacion de pesos para reducir el consumo de memoria. La evaluacion de fidelidad frente al modelo en BF16 se midio en una GPU NVIDIA H200 con 80 fragmentos de WikiText-2, 35 fragmentos sinteticos de chat y 39 fragmentos de prosa reservados, a 512 tokens.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones, segun la pipeline declarada (`text-generation`, `conversational`).
- Razonamiento y capacidades de instruccion reforzadas mediante supervised fine-tuning y aprendizaje por refuerzo en el modelo base.
- Contexto largo de hasta 32.768 tokens, con gestion eficiente de KV-cache gracias a la atencion deslizante.
- Tokenizacion optimizada para coreano, con mas de un 30% de mejora de eficiencia frente a la generacion anterior del tokenizador Kanana.
- Capacidad de ejecucion en dispositivo mediante MLX en hardware Apple Silicon.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional en dispositivo en Apple Silicon**: el modelo cuantizado a 3 bits ocupa 1,59 GB y puede cargarse con `mlx_lm` en portatiles Mac con memoria unificada limitada, ofreciendo un asistente local sin dependencia de la nube.
- **Procesamiento de documentos largos en local**: el contexto nativo de 32.768 tokens del modelo base permite resumir, extraer informacion o responder preguntas sobre documentos extensos en un portatil, con la ventaja de la atencion deslizante para reducir el consumo de KV-cache.
- **Aplicaciones centradas en coreano**: el tokenizador Kanana-2 mejora la eficiencia en coreano mas de un 30%, lo que lo hace adecuado para tareas de traduccion, clasificacion o generacion en ese idioma en entornos con recursos restringidos.
- **Prototipado rapido de pipelines de generacion**: la API de `mlx_lm.generate` permite ejecutar el modelo con una sola linea de comandos, ideal para validar prompts y flujos antes de desplegar en infraestructura mayor.
- **Despliegue en entornos con memoria muy limitada**: la variante de 3 bits esta explicitamente pensada para configuraciones con poca memoria, siendo util en dispositivos embebidos o contenedores con limites estrictos de RAM.
- **Evaluacion comparativa de cuantizaciones**: el repositorio incluye tablas de divergencia KL y acuerdo Top-1 frente a las variantes de 4, 6 y 8 bits, lo que permite elegir el punto de equilibrio entre tamano y fidelidad para una aplicacion concreta.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la fidelidad de la cuantizacion frente al modelo base en BF16, medidos por Xylolabs en una GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 35 fragmentos sinteticos de chat y 39 fragmentos de prosa reservados a 512 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42% | 7/7 |
| MLX-6bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89% | 7/7 |
| MLX-4bit | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79% | 7/7 |
| MLX-3bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03% | 6/7 |

La variante de 3 bits presenta una divergencia KL media de 0,21059 y un acuerdo Top-1 del 77,03% frente al modelo en BF16, con 6 de 7 respuestas correctas en el conjunto de evaluacion. El propio autor advierte que la cuantizacion de 3 bits esta destinada a configuraciones con memoria limitada, lo que implica una degradacion notable respecto a 4 bits (Mean KL 0,04791, Top-1 88,79%).

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: aproximadamente 1,6 GB solo para los pesos en 3 bits; hay que sumar la memoria del KV-cache, que con contexto de 32K y atencion deslizante se reduce respecto a un modelo de atencion completa.
- **GPU recomendadas**: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4). La evaluacion de fidelidad se realizo en una NVIDIA H200, pero esa GPU se uso para medir la cuantizacion frente al BF16, no para ejecutar el formato MLX.
- **Compatibilidad con GPU de consumo**: si, en equipos Apple Silicon con memoria unificada; el modelo de 1,59 GB cabe en configuraciones de 8 GB o superiores. No es ejecutable directamente en GPU NVIDIA mediante MLX.
- **Opciones de despliegue**: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/kanana-2-3b-instruct-MLX-3bit --prompt "Hello"`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para este formato en la informacion disponible.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-MLX-3bit | 3B (base) | 32K (base) | MLX safetensors 3 bits | Kanana Open License | 1,59 GB, Top-1 77,03% frente a BF16 |
| Xylolabs/kanana-2-3b-instruct-MLX-4bit | 3B (base) | 32K (base) | MLX safetensors 4 bits | Kanana Open License | 1,99 GB, Top-1 88,79% frente a BF16 |
| Xylolabs/kanana-2-3b-instruct-MLX-8bit | 3B (base) | 32K (base) | MLX safetensors 8 bits | Kanana Open License | 3,38 GB, Top-1 97,42% frente a BF16 |
| kakaocorp/kanana-2-3b-instruct | 3B | 32K | Safetensors BF16 | Kanana Open License | Modelo base sin cuantizar |

La comparativa con modelos de otros fabricantes (por ejemplo, Qwen o Llama de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Degradacion por cuantizacion**: la variante de 3 bits pierde fidelidad de forma significativa frente a 4, 6 y 8 bits (Mean KL 0,21059 frente a 0,04791 en 4 bits; Top-1 77,03% frente a 88,79%). El autor la recomienda solo para configuraciones con memoria limitada.
- **Sesgos conocidos**: no disponible en la informacion proporcionada.
- **Riesgo de alucinacion**: no disponible en la informacion proporcionada; se espera un riesgo mayor que en el modelo base debido a la cuantizacion agresiva.
- **Limitaciones de contexto o idioma**: el contexto maximo documentado es de 32.768 tokens en el modelo base; no se especifica si la cuantizacion afecta a esa longitud. Los idiomas soportados no estan listados de forma explicita, aunque el modelo destaca por su eficiencia en coreano.
- **Restricciones de licencia**: la Kanana Open License es una licencia personalizada (`license: other`); deben revisarse sus terminos antes de cualquier uso comercial.
- **Compatibilidad de plataforma**: el formato MLX solo es ejecutable en hardware Apple Silicon; no es portable a GPU NVIDIA, AMD o CPU sin conversion previa.
- **Caveat de produccion**: el modelo tiene 32 descargas y 0 likes en el momento de la consulta, y el recuento de parametros del repositorio no esta verificado; conviene validar el comportamiento en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Variante MLX de 8 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
- Variante MLX de 6 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
- Variante MLX de 4 bits: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Kanana-2-3B Base: https://huggingface.co/kakaocorp/kanana-2-3b-base
- Kanana-2-1.3B Base: https://huggingface.co/kakaocorp/kanana-2-1.3b-base
- Kanana-2-1.3B Instruct: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Coleccion Kanana-2 SLM en Hugging Face: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog tecnico de Kakao sobre Kanana-2 SLM: https://tech.kakao.com/posts/826
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit/blob/main/BENCHMARKS.md
- Datos brutos de precision: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit/blob/main/accuracy-by-size.csv
