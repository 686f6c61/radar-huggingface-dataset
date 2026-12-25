# Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit es una conversión cuantizada a 8 bits en formato MLX del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. Está pensada para ejecutar inferencia local eficiente en hardware Apple Silicon (chips M-series) mediante la librería `mlx-lm`, sin necesidad de GPU NVIDIA ni de infraestructura en la nube.

El modelo conserva la arquitectura y las capacidades del Llama 3.1 8B Instruct original (transformer denso, 8.000 millones de parámetros, ventana de 128.000 tokens) mientras reduce el peso en disco a aproximadamente 8,53 GB. La model card reporta una fidelidad muy alta frente al modelo BF16 de referencia: KL de 0,000373 en WikiText-2 y 99,15 % de coincidencia top-1, lo que lo hace adecuado para tareas de chat, generación de texto y asistentes conversacionales con pérdida de calidad mínima.

Su relevancia práctica radica en que permite desplegar un modelo de calidad Llama 3.1 en Mac sin cuantización agresiva, con un equilibrio entre tamaño (8,53 GB) y precisión (99 % top-1) que la versión de 4 bits del mismo autor no alcanza (88,5 % top-1). La licencia es la Llama 3.1 Community License, con las restricciones habituales del ecosistema Llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), cuantizada en MLX a 8 bits |
| Parametros totales | 8.000 millones (modelo base Llama 3.1 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | 8 bits (formato MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (8 idiomas oficiales) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | MLX + safetensors; tamano del repositorio 8,6 GB (pesos cuantizados ~8,53 GB) |
| Libreria / runtime | mlx-lm (version recomendada 0.32.2) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Descargas / likes | 497 descargas, 0 likes (a fecha de actualizacion: 2026-12-24) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del Llama 3.1 8B Instruct de Meta: un transformer decoder-only denso con 8.000 millones de parámetros, mecanismo de atención estándar (Grouped Query Attention) y ventana de contexto de 128.000 tokens. No se ha entrenado desde cero: los pesos proceden del modelo instruct original, que Meta entrenó con datos multilingües y ajustó con técnicas de alineación (RLHF/DPO) según la documentación pública de Llama 3.1.

La aportación de Xylolabs es la conversión a formato MLX y la cuantización a 8 bits, orientada a Apple Silicon. La model card detalla que la cuantización se ha calibrado para minimizar la divergencia KL frente al modelo BF16 de referencia. Los resultados reportados son: KL de 0,000373 y 99,15 % top-1 en WikiText-2; KL de 0,000300 y 99,02 % top-1 en el conjunto de chat; y KL de 0,000483 y 98,59 % top-1 en el conjunto held-out. Estas cifras indican una pérdida de precisión muy baja, muy superior a la de las variantes de 3 y 4 bits del mismo autor.

## Capacidades

- Generación de texto y conversación multi-turno en formato instruct (chat y system prompt compatibles con Llama 3.1).
- Razonamiento, matemáticas y generación de código heredados de Llama 3.1 8B Instruct.
- Soporte multilingüe en 8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés.
- Soporte de tool calling / function calling nativo de Llama 3.1 Instruct.
- Capacidad de agentes y razonamiento multi-paso gracias a la ventana de 128.000 tokens.
- Generación con prompts largos y recuperación de información en contexto extenso (RAG con documentos grandes).
- Ejecución local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito; son las de Llama 3.1 8B Instruct (solo texto).

## Casos de uso

- **Asistentes conversacionales locales en Mac:** ejecución de un chatbot de calidad Llama 3.1 en un MacBook con Apple Silicon usando `mlx_lm.chat`, sin depender de la nube y con privacidad de los datos.
- **Generación de código en local:** el modelo hereda la capacidad de código de Llama 3.1 8B Instruct; útil en editores y scripts auxiliares que corren íntegramente en la máquina del desarrollador con tool calling.
- **RAG sobre documentos extensos:** la ventana de 128.000 tokens permite pasar manuales, contratos o documentación técnica completos en un único contexto, con cuantización 8 bits que preserva el 99 % de la fidelidad del BF16.
- **Procesamiento multilingüe de atención al cliente:** al soportar 8 idiomas (entre ellos español, francés, alemán, italiano y portugués), puede gestionar conversaciones multi-turno en distintos mercados europeos desde un único modelo.
- **Agentes y automatización de tareas:** con soporte de function calling y contexto largo puede encadenar llamadas a herramientas (calendario, ficheros, APIs) en flujos de varios pasos ejecutados en local.
- **Resumen y extracción de información offline:** procesamiento de correos, informes o notas privadas en un equipo sin conexión, aprovechando que el modelo es de tamaño manejable (8,5 GB) para escritorios Apple.
- **Prototipado de aplicaciones de IA sin GPU NVIDIA:** alternativa para desarrolladores que quieren probar prompts y evaluación de calidad en un equipo Apple antes de llevarlo a producción en servidor.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al modelo BF16 (no benchmarks estándar como MMLU o HumanEval):

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Xylolabs MLX 8-bit** | 8,53 GB | 0,000373 | 99,15 % | 0,000300 | 99,02 % | 0,000483 | 98,59 % |
| Xylolabs MLX 6-bit | 6,52 GB | 0,002071 | 97,995 % | - | - | 0,002190 | 97,569 % |
| Xylolabs MLX 4-bit | 4,64 GB | 0,049026 | 88,529 % | 0,045901 | 91,608 % | 0,046646 | 89,284 % |
| Xylolabs MLX 3-bit | 4,22 GB | 0,098257 | 86,025 % | - | - | 0,103999 | 84,873 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los del modelo base pueden consultarse en la model card pública de meta-llama/Llama-3.1-8B-Instruct.

## Requisitos de hardware

- **VRAM/unified memory estimada:** aproximadamente 8,53 GB de pesos en 8 bits, más overhead de la aplicación; en Apple Silicon la memoria unificada debe cubrir los pesos completos más el contexto KV.
- **Hardware recomendado:** Apple Silicon M1/M2/M3/M4 (Pro, Max o Ultra) con al menos 16 GB de memoria unificada; 16 GB permite el modelo solo con contextos moderados, 24-32 GB da margen para contextos largos.
- **GPU NVIDIA/CUDA:** no aplica, este artefacto está destinado a MLX (Apple Silicon); no está pensado para ejecutarse en GPUs NVIDIA.
- **Opciones de despliegue:** `mlx-lm` (recomendado, versión 0.32.2), con `mlx_lm.generate` y `mlx_lm.chat`; no hay soporte oficial en la model card para vLLM, llama.cpp, Ollama ni TGI con este repositorio.
- **Latencia y throughput:** no disponibles en la model card; dependen del chip Apple y de la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| **Xylolabs Llama-3.1-8B-Instruct MLX 8-bit** | 8 B | 128 K | MLX 8-bit, `mlx-lm` | Llama 3.1 Community | 99,15 % top-1 frente a BF16, 8,53 GB |
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8 B | 128 K | MLX 4-bit | Llama 3.1 Community | 88,5 % top-1, 4,64 GB |
| Xylolabs Llama-3.1-8B-Instruct MLX 6-bit | 8 B | 128 K | MLX 6-bit | Llama 3.1 Community | 97,995 % top-1, 6,52 GB |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8 B | 128 K | safetensors BF16 | Llama 3.1 Community | Referencia de precisión máxima; requiere ~16 GB |

No se han indicado en la información disponible comparaciones con modelos de otros fabricantes (Mistral, Qwen, etc.); la comparativa directa más útil es frente a las propias variantes de cuantización del mismo autor.

## Limitaciones y advertencias

- **Sesgos y alucinaciones:** hereda los sesgos y el riesgo de alucinación de Llama 3.1 8B Instruct; no hay evaluaciones de seguridad propias para esta conversión.
- **Cuantización:** aunque la pérdida es mínima a 8 bits, sigue siendo una cuantización del modelo original; para tareas sensibles a precisión extrema conviene validar frente al BF16.
- **Idiomas:** el soporte multilingüe está orientado a los 8 idiomas oficiales de Llama 3.1; fuera de ellos la calidad puede degradarse.
- **Plataforma:** el artefacto es específico de MLX y Apple Silicon; no es ejecutable directamente en CUDA ni en motores como vLLM o llama.cpp.
- **Licencia:** Llama 3.1 Community License impone condiciones de uso (incluida la Acceptable Use Policy y requisitos de atribución "Built with Llama"); usar en producción requiere revisar los términos.
- **Recuento de parámetros:** la metadata de Hugging Face indica parámetros sin verificar; el tamaño de pesos (8,53 GB) es el dato fiable reportado por el autor.
- **Validación en producción:** conviene ejecutar pruebas propias sobre los casos de uso antes de desplegar, dado que la model card solo publica métricas de fidelidad de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Documento de benchmarks del autor: ./BENCHMARKS.md (en el repositorio)
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
