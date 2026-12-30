# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen

Qwen3.5-2B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.5-2B, creada por Xylolabs para su ejecución en Apple Silicon mediante la librería `mlx` y `mlx-lm`. El modelo base, desarrollado por Alibaba, es un modelo causal de 2.000 millones de parámetros con arquitectura híbrida: combina Gated DeltaNet (atención lineal) con atención con compuerta en una disposición de 6 bloques de 3 capas DeltaNet seguidas de 1 capa de atención con compuerta. El modelo base incluye además un codificador de visión y soporta 262.144 tokens de contexto nativo.

La relevancia de esta variante radica en que ofrece un equilibrio entre tamaño en disco e integridad de la distribución de salida: según la model card, con 1,602 GB de pesos en 6 bits mantiene un 95,65 % de coincidencia top-1 con respecto a la referencia BF16 en WikiText-2, frente al 87,91 % de la variante de 4 bits. La cuantización emplea cuantización afín de grupo 64 con método OBS/GPTQ en proyecciones de atención, DeltaNet y MLP, y deja los RMSNorm en BF16 y los embeddings junto con la cabeza LM (compartidos) en 8 bits. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) más Gated Attention, con encoder de visión en el modelo base; cuantización afín de grupo 64 |
| Parametros totales | 2B (según model card upstream) |
| Parametros activos | No disponible (el modelo upstream anuncia MoE disperso, pero no se detalla la configuración activa/total para esta variante de 2B) |
| Longitud de contexto | 262.144 tokens (nativo, según model card upstream) |
| Tipos de cuantizacion | 6-bit afín de grupo 64 (OBS/GPTQ) en proyecciones de atención, DeltaNet y MLP; embeddings y LM head (tied) en 8-bit afín de grupo 64; RMSNorm en BF16 |
| Idiomas soportados | No disponibles en esta ficha; la model card upstream del modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura del Qwen3.5-2B subyacente es un transformer causal híbrido con dimensión oculta 2048, 24 capas y dimensión intermedia del FFN de 6144. El layout se organiza en 6 bloques, cada uno con 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention. La Gated DeltaNet usa 16 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El vocabulario ocupa 248.320 entradas con embeddings y cabeza LM compartidos (tied), y el modelo incorpora entrenamiento MTP (multi-token prediction) para decodificación especulativa.

Según la model card upstream, Qwen3.5 se preentrenó con fusión temprana de tokens multimodales (visión y texto), y el postentrenamiento empleó aprendizaje por refuerzo escalado a entornos con millones de agentes. No se especifican en la información disponible el número de tokens de preentrenamiento, la composición exacta del dataset ni detalles de RLHF/DPO más allá de la mención al RL a gran escala. La cuantización de Xylolabs aplica OBS/GPTQ a la mayoría de las proyecciones y mantiene los RMSNorm en BF16, lo cual preserva la estabilidad numérica del modelo frente a una cuantización uniforme.

## Capacidades

- Generación de texto y razonamiento en un modelo de 2B parámetros, con modo de pensamiento según la línea Qwen3 (etiquetas think en la implementación original).
- Codificación y comprensión de código con soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso, reforzadas por el entrenamiento con RL en entornos agénticos descrito en la model card upstream.
- Multilingüe amplio: la model card upstream declara soporte para 201 idiomas y dialectos (no verificable en esta variante cuantizada).
- Visión y comprensión multimodal en el modelo base (encoder de visión con fusión temprana); en esta variante MLX cuantizada no se detalla si las proyecciones de visión están incluidas en los pesos del repo, por lo que debe tratarse como capacidad del base no confirmada en la variante.
- Decodificación especulativa MTP: la model card indica que `oMLX >= 0.8.6rc1` admite `mtp_enabled = true` si el drafter está suministrado.
- Generación condicionada por chat y conversacional (pipeline `text-generation`).

## Casos de uso

- Asistente local en macOS: integración en aplicaciones de escritorio para Mac con Apple Silicon usando `mlx-lm`, con la ventaja de que 1,6 GB de pesos caben en un portátil con 8 GB de memoria unificada y funcionan sin GPU dedicada.
- Prototipado de agentes en local: el modelo base se entrenó con RL en entornos agénticos y soporta tool calling, por lo que permite iterar sobre flujos de agente (planificación, llamada a herramientas, verificación) sin depender de API externas.
- Generación de código asistida y revisión en IDE: con 262.144 tokens de contexto nativo, encaja en tareas de autocompletado y refactorización sobre archivos grandes o repositorios enteros en un portátil Apple Silicon.
- Procesamiento de documentos largos en local: resumen y extracción de información de contratos, informes o transcripciones de decenas de miles de tokens, manteniendo los datos en el dispositivo (útil para sectores con privacidad estricta).
- Evaluación de técnicas de cuantización en investigación: la propia model card publica métricas de divergencia KL y coincidencia top-1 frente a BF16, lo que hace de esta variante una referencia reproducible para comparar esquemas de cuantización en MLX.
- Fine-tuning ligero y prototipado académico: al ser un modelo de 2B con licencia Apache 2.0 y pesos cuantizados en MLX, es viable experimentar con adaptadores LoRA o experimentos de destilación en equipos individuales.
- Bot conversacional multilingüe de bajo coste: el base declara 201 idiomas y el modelo es compacto, adecuado para asistentes de atención en comunidades o aplicaciones regionales en dispositivos de usuario.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de cuantización frente a Qwen3.5-2B BF16 (step=1024), en WikiText-2, en un conjunto de chat y en un conjunto held-out:

| Cuantizacion | Peso (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,073 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 |
| **Xylolabs MLX 6-bit** | **1,602** | **0,003406** | **95,65** | **0,003778** | **96,65** | **0,004244** | **95,57** |
| Xylolabs MLX 4-bit | 1,151 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,057676 | 86,12 |
| Xylolabs MLX 3-bit | 0,897 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 |

No se han publicado en la información disponible resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 1,6 GB para los pesos en 6 bits más overhead de KV cache y estado de atención lineal. Los pesos declarados en la tabla de precisión coinciden con los 1,6 GB del tamaño del repo.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) por ser el backend nativo de MLX. La model card no publica recomendaciones explícitas de otras GPU; la variante upstream es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, que sí pueden ejecutarse en NVIDIA (A100, H100, RTX 4090) pero requieren convertir los pesos fuera del formato MLX.
- ¿Cabe en consumer GPU? Sí: en Apple Silicon cabe holgadamente en equipos con 8 GB de memoria unificada o más. En GPU consumer NVIDIA, una vez convertido a un formato compatible (p. ej. GGUF o safetensors estándar), un modelo de 2B en 6 bits debería caber en tarjetas con 6-8 GB de VRAM.
- Opciones de despliegue: `mlx-lm` (CLI y librería Python), `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa, y en el modelo base vLLM, SGLang, KTransformers y Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 262.144 | 6-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | 262.144 | 8-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 262.144 | 4-bit MLX | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.5-2B (BF16) | 2B | 262.144 | BF16 | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |

Comparativas concretas: la variante de 6 bits reduce el peso a 1,602 GB frente a 2,073 GB del 8-bit (un 23 % menos) y mantiene el 95,65 % de top-1 en WikiText-2 frente al 98,77 % del 8-bit, mientras que el 4-bit baja a 1,151 GB y 87,91 %. Frente al BF16, el 6-bit ofrece un compromiso razonable para equipos con memoria limitada a la vez que conserva el contexto completo de 262.144 tokens. No se dispone de modelos alternativos de la misma categoría con datos verificables en la información suministrada.

## Limitaciones y advertencias

- Riesgo de alucinación: inherente a un modelo de 2B; la model card upstream lo recomienda para prototipado, fine-tuning específico y fines de investigación o desarrollo, no como modelo general de alta fiabilidad sin validación.
- Pérdida de precisión por cuantización: el 6-bit presenta una divergencia KL de 0,0034 en WikiText-2 frente a 0,0004 del 8-bit; puede notarse en tareas sensibles a formato estricto, cálculo exacto o salidas largas.
- Cobertura de idiomas: la variante no lista idiomas en sus metadatos; los 201 idiomas de la model card upstream deben considerarse declarativos y no verificados en esta cuantización.
- Restricción de ecosistema: el formato MLX solo se ejecuta en Apple Silicon; en otras plataformas requiere conversión y validación previa.
- Capacidad multimodal no confirmada en la variante: aunque el base incluye un encoder de visión, la información disponible no detalla si las proyecciones de visión están presentes en los pesos de este repo MLX-6bit.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE que menciona la model card para atribuciones.
- Datos de benchmarks de capacidades (MMLU, HumanEval, GSM8K) ausentes en la información disponible; cualquier uso productivo debería basarse en una evaluación propia.
- La model card menciona etiquetas think para el modo de razonamiento; el comportamiento exacto de esas etiquetas tras cuantización debe validarse.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-2b-mlx-6bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio con activos (logo) y documentación de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog oficial de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Chat de Qwen: https://chat.qwen.ai
