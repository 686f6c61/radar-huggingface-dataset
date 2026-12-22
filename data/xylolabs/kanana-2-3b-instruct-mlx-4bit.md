# Xylolabs/kanana-2-3b-instruct-MLX-4bit

## Resumen

`Xylolabs/kanana-2-3b-instruct-MLX-4bit` es una cuantización de 4 bits en formato MLX del modelo `kakaocorp/kanana-2-3b-instruct`, un small language model de 3.000 millones de parámetros desarrollado por Kakao (Corea del Sur) como parte de su segunda generación de SLM. El modelo original se preentrenó desde cero en clústeres de TPU y se ajustó posteriormente con supervisión y aprendizaje por refuerzo para mejorar el seguimiento de instrucciones y el razonamiento. Esta versión cuantizada, publicada por Xylolabs, reduce el peso del repositorio a 2,0 GB (1,99 GB según la tabla de precisión del autor) para facilitar su ejecución en hardware Apple Silicon mediante la librería MLX.

La relevancia de esta ficha radica en que combina un modelo compacto de 3B con una cuantización agresiva (4 bits) orientada a inferencia local en equipos con memoria unificada limitada, manteniendo una fidelidad medida frente al modelo BF16 de referencia (KL media de 0,04791 y 88,79 % de acuerdo top-1 en los conjuntos de evaluación del autor). El modelo base soporta contextos nativos de hasta 32.768 tokens y emplea un tokenizador optimizado para coreano, lo que lo hace especialmente adecuado para despliegues en dispositivo y aplicaciones multilingües con coreano como idioma principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3 según tags; el modelo base emplea atención híbrida con SWA en la variante 1.3B) |
| Parametros totales | 3B (según nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (nativo, según el modelo base) |
| Tipos de cuantizacion | 4-bit MLX (existen variantes 8-bit, 6-bit y 3-bit del mismo autor) |
| Idiomas soportados | no disponible (el modelo base destaca por eficiencia en coreano) |
| Licencia | Kanana Open License (hereda la del modelo base) |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base `kanana-2-3b-instruct` es un transformer de 3B parámetros preentrenado desde cero por Kakao en clústeres de TPU y posteriormente sometido a supervisión fina (SFT) y aprendizaje por refuerzo (RL) para instrucciones y razonamiento. La serie Kanana-2 incluye variantes de 3B, 1,3B y 0,9B; la variante de 1,3B se obtiene mediante un pipeline de poda en cascada y destilación (3B → 2B → 1,3B → 0,9B) y adopta Sliding Window Attention (SWA) con un layout híbrido 3:1 de capas de ventana deslizante y atención completa, ventana de 1024 tokens, YaRN en las capas de atención completa y RoPE en las capas SWA. El tokenizador Kanana-2 mejora la eficiencia de tokenización en coreano más de un 30 % respecto a la generación anterior. Kakao declara que no se usaron datos de usuarios de Kakao ni en preentrenamiento ni en postentrenamiento.

La contribución específica de esta ficha es la cuantización a 4 bits en MLX realizada por Xylolabs. El autor midió la fidelidad frente al modelo BF16 de referencia en una GPU NVIDIA H200 sobre 80 fragmentos de WikiText-2, 35 fragmentos sintéticos de chat y 39 fragmentos de prosa reservada, a 512 tokens. Los resultados se presentan en la sección de benchmarks.

## Capacidades

- Generación de texto conversacional e instruccional en formato chat.
- Razonamiento y seguimiento de instrucciones mejorados mediante SFT y RL en el modelo base.
- Soporte multilingüe con énfasis en coreano (tokenizador optimizado para coreano, mejora >30 % en eficiencia de tokenización).
- Contexto largo de hasta 32.768 tokens en el modelo base (la variante 1.3B incorpora SWA para reducir el KV-cache; no se especifica si el 3B la emplea).
- Capacidad de ejecución local en Apple Silicon mediante MLX.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.generate` en equipos Apple Silicon con memoria unificada moderada gracias a sus 1,99 GB de pesos en 4 bits, gestionando conversaciones multi-turno con contexto de hasta 32K tokens.
- Procesamiento de documentos largos en dispositivo: con 32.768 tokens de contexto nativo, es adecuado para resumir o extraer información de contratos, informes o artículos sin enviar datos a la nube.
- Aplicaciones centradas en coreano: el tokenizador Kanana-2 reduce el número de tokens necesarios para texto coreano, lo que abarata el coste por consulta en traducción, atención al cliente o generación de contenido en ese idioma.
- Prototipado rápido de chatbots: la cuantización 4-bit permite iterar en local sin GPU dedicada, usando el modelo como base para validar prompts y flujos conversacionales antes de pasar a producción.
- Generación de texto en entornos con restricciones de memoria: el autor indica que la variante 3-bit está pensada para entornos con memoria limitada; la 4-bit ofrece un equilibrio entre tamaño (1,99 GB) y fidelidad (KL media 0,04791, top-1 88,79 %).
- Educación e investigación: útil como modelo de referencia compacto para estudiar efectos de cuantización (el autor publica tablas comparativas de KL y top-1 entre 8, 6, 4 y 3 bits).
- Despliegue en edge computing con Apple Silicon: integrable en aplicaciones macOS/iOS mediante MLX, con latencia baja al residir los pesos en memoria unificada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16 de referencia (medidas en una NVIDIA H200 sobre 80 fragmentos de WikiText-2, 35 de chat sintético y 39 de prosa reservada, a 512 tokens):

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 3,38 GB | 0,00296 | 0,00297 | 0,00296 | 0,00296 | 97,42 % | 7/7 |
| MLX-6bit | 2,58 GB | 0,00645 | 0,00659 | 0,00651 | 0,00652 | 95,89 % | 7/7 |
| **MLX-4bit** | 1,99 GB | 0,04280 | 0,05182 | 0,04911 | 0,04791 | 88,79 % | 7/7 |
| MLX-3bit | 1,59 GB | 0,20069 | 0,22717 | 0,20392 | 0,21059 | 77,03 % | 6/7 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2 GB de pesos en 4 bits; con overhead de KV-cache y runtime, se recomienda al menos 4 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M1/M2/M3/M4); el autor midió la fidelidad en una NVIDIA H200, pero la inferencia MLX se ejecuta en hardware Apple.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con 8 GB o más de memoria unificada; en GPUs NVIDIA de consumo requeriría conversión a otro formato (GGUF, etc.), no disponible en esta ficha.
- Opciones de despliegue: `mlx_lm.generate --model Xylolabs/kanana-2-3b-instruct-MLX-4bit --prompt "Hello"`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/kanana-2-3b-instruct-MLX-4bit | 3B | 32.768 (base) | 4-bit MLX | Kanana Open License | Hugging Face (23 descargas) |
| Xylolabs/kanana-2-3b-instruct-MLX-8bit | 3B | 32.768 (base) | 8-bit MLX | Kanana Open License | Hugging Face |
| Xylolabs/kanana-2-3b-instruct-MLX-6bit | 3B | 32.768 (base) | 6-bit MLX | Kanana Open License | Hugging Face |
| Xylolabs/kanana-2-3b-instruct-MLX-3bit | 3B | 32.768 (base) | 3-bit MLX | Kanana Open License | Hugging Face |
| kakaocorp/kanana-2-3b-instruct | 3B | 32.768 | BF16 | Kanana Open License | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a modelos de otros autores (por ejemplo, Qwen, Llama o Gemma de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una degradación medible frente al BF16: KL media de 0,04791 y acuerdo top-1 del 88,79 %, frente a 0,00296 y 97,42 % en la variante 8-bit.
- La variante 3-bit del mismo autor muestra una degradación notable (KL media 0,21059, top-1 77,03 %), por lo que no se recomienda para tareas sensibles a la precisión.
- La licencia Kanana Open License es de tipo "other"; es necesario revisar el archivo LICENSE del modelo base para confirmar las condiciones de uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente ejecutable en GPUs NVIDIA o AMD sin conversión previa.
- No se documentan idiomas soportados oficialmente ni evaluación de sesgos; el énfasis del tokenizador en coreano sugiere un rendimiento desigual entre idiomas.
- Riesgo de alucinación inherente a un modelo de 3B parámetros; no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- El repositorio tiene solo 23 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- El modelo base no documenta capacidades de tool calling ni agentes; no asumir su disponibilidad en producción sin verificación empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-4bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Colección Kanana-2 SLM: https://huggingface.co/collections/kakaocorp/kanana-2-slm
- Blog técnico de Kakao: https://tech.kakao.com/posts/826
- Variantes cuantizadas del mismo autor:
  - https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-8bit
  - https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-6bit
  - https://huggingface.co/Xylolabs/kanana-2-3b-instruct-MLX-3bit
- Modelos Kanana-2 adicionales:
  - https://huggingface.co/kakaocorp/kanana-2-3b-base
  - https://huggingface.co/kakaocorp/kanana-2-1.3b-base
  - https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Repositorio del pipeline de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
