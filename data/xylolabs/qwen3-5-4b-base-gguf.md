# Xylolabs/Qwen3.5-4B-Base-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen3.5-4B-Base, publicado por Xylolabs con licencia Apache 2.0. Se trata de un modelo de lenguaje causal de 4B parámetros (4.326.350.848 pesos según los metadatos del Hub) orientado a generación de texto y disponible para su ejecución con llama.cpp y otras herramientas compatibles con GGUF. La cuantización principal es Q4_K_M, con un tamaño de 2,719 GB y una fidelidad del 94,4% de coincidencia top-1 con el modelo BF16 en WikiText-2.

La relevancia de esta ficha radica en que el modelo base emplea una arquitectura híbrida inusual: capas Gated DeltaNet (atención lineal) alternadas con capas de atención con compuertas, combinadas con un codificador de visión para entrada multimodal. El modelo base soporta un contexto nativo de 262.144 tokens y extensible hasta 1.010.000, lo que lo sitúa en la categoría de modelos de contexto largo compactos con capacidad de procesamiento de imagen mediante proyectores MMProj.

Al tratarse de un modelo base preentrenado (no instruido), su uso previsto es el ajuste fino, la experimentación con aprendizaje en contexto y el desarrollo de aplicaciones que requieran un backbone ligero; las capacidades conversacionales declaradas en la model card se refieren a los tokens de control entrenados para permitir PEFT tipo LoRA con la plantilla de chat oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrida: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 32 capas, con Vision Encoder |
| Parametros totales | 4.326.350.848 (~4B) |
| Parametros activos | No disponible (no se indica que sea MoE en los metadatos; la model card del modelo base menciona "sparse Mixture-of-Experts" de forma generica para la familia Qwen3.5, pero no se detalla para la variante 4B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | Q4_K_M (2,719 GB); ademas se ofrece proyector multimodal en Q8_0 y BF16 |
| Idiomas soportados | Modelo base: 201 idiomas y dialectos segun Qwen; model card de la cuantizacion declara en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El backbone es un transformer híbrido con dimensión oculta de 2560, 32 capas y dimensión intermedia de FFN de 9216. El patrón de capas alterna tramos de tres capas Gated DeltaNet seguidas de una capa Gated Attention: las capas DeltaNet usan 32 cabezas lineales para V y 16 para QK con dimensión de cabeza 128, mientras que las capas de atención con compuertas usan 16 cabezas para Q y 4 para KV con dimensión de cabeza 256 y RoPE de dimensión 64. El vocabulario, con 248.320 entradas (con padding), está atado a la salida LM y su tamaño está diseñado para reducir el coste de ajustar los embeddings en PEFT.

El modelo base combina entrenamiento con fusión temprana de tokens multimodales y un codificador de visión, y emplea MTP (multi-token prediction) entrenado en varios pasos. Qwen indica entrenamiento con RL a escala en entornos multi-agente y una eficiencia de entrenamiento multimodal cercana al 100% respecto al entrenamiento solo de texto. No se especifican el número de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF/DPO en la información disponible. La cuantización Q4_K_M fue reconstruida el 2026-12-06 mediante bloque OBS/GPTQ, según el changelog del autor.

## Capacidades

- Generación de texto autoregresiva multimodal: acepta texto e imágenes mediante los proyectores MMProj (`mmproj-Qwen3.5-4B-Base-Q8_0.gguf` o BF16) usados con `llama-mtmd-cli`.
- Contexto largo: 262.144 tokens nativamente, ampliable hasta 1.010.000 según el modelo base.
- Base para ajuste fino y aprendizaje en contexto: tokens de control `<|im_start|>` y `<|im_end|>` entrenados para PEFT tipo LoRA con la plantilla de chat oficial.
- Capacidades multilingües amplias según Qwen (201 idiomas y dialectos); la model card de esta cuantización declara en y ko.
- Compatible con motores de inferencia que aceptan GGUF y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidad conversacional limitada: es un modelo base, no un modelo instruido; las capacidades de agentes, tool calling y razonamiento multi-paso no están garantizadas en esta variante preentrenada.
- No se declara modo de pensamiento ("thinking") ni etiquetas think en la información disponible.

## Casos de uso

- Desarrollo de aplicaciones con llama.cpp en entornos con VRAM limitada: el GGUF Q4_K_M de 2,719 GB cabe en GPU de consumo de 8 GB y permite desplegar un modelo de 4B con contexto largo para prototipos de generación de texto.
- Ajuste fino de modelos de contexto largo: el modelo base es el punto de partida idóneo para LoRA/PEFT sobre documentos extensos (hasta 262.144 tokens) en tareas de resumen o extracción de información.
- Procesamiento de imágenes con descripción textual: integrando los proyectores MMProj con `llama-mtmd-cli` se puede construir un pipeline ligero de captioning o extracción de texto de imágenes sin depender de modelos VL de mayor tamaño.
- Experimentación en contexto con recuperación de documentos extensos: la ventana extendida hasta ~1M tokens permite pruebas de long-context RAG en un solo modelo compacto.
- Investigación en cuantización: el repositorio publica curvas de KL y coincidencia top-1 frente a BF16 en WikiText-2, lo que lo convierte en un caso de estudio para evaluar cuantizaciones GGUF en arquitecturas híbridas DeltaNet/Atención.
- Servicios de generación de código en local: al ser un modelo base, requiere ajuste previo, pero puede servir como base para un modelo especializado en código desplegado con llama.cpp u Ollama.
- Inferencia en servidores sin GPU dedicada: el tamaño de 2,72 GB permite ejecutarlo en CPU con llama.cpp para tareas de generación por lotes donde la latencia no es crítica.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son las métricas de fidelidad de cuantización frente al modelo BF16 en WikiText-2 y en texto reservado:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 Top-1 | Held-out KL | Held-out Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M | 2,719 | 0,0132 | 94,4% | 0,0147 | 93,9% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta cuantización. El modelo base Qwen3.5-4B-Base declara paridad genera­cional con Qwen3 y resultados superiores a Qwen3-VL en razonamiento, código, agentes y comprensión visual, pero sin cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB de memoria de GPU para contexto de 32K con el proyector Q8_0, según indica el autor; el archivo Q4_K_M ocupa 2,719 GB en disco y su huella en VRAM depende del contexto y de la cache KV.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cualquier GPU con 6 GB o más de VRAM puede ejecutar la cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, en GPU consumer de 8 GB (por ejemplo, RTX 3060 8 GB o superiores) con contexto moderado; el proyector multimodal añade consumo adicional.
- Opciones de despliegue: llama.cpp (requiere b12343 o posterior), llama-completion y llama-mtmd-cli para multimodal; el formato GGUF es compatible con Ollama y otros runners GGUF, aunque el autor no los menciona explícitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Base-GGUF | 4.326.350.848 | 262.144 nativos, hasta 1.010.000 | GGUF Q4_K_M, proyectores Q8_0/BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (original) | 4B | 262.144 nativos, hasta 1.010.000 | safetensors en Transformers | Apache 2.0 | Hugging Face |
| Qwen3-VL (familia, mencionada por Qwen) | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no detalla otros modelos comparables de terceros (por ejemplo, cuantizaciones GGUF de otros publicadores de Qwen3.5-4B-Base); el repositorio remite a un archivo `BENCHMARKS.md` con datos de otros publicadores, pero su contenido no está incluido en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no instruido: no debe esperarse comportamiento conversacional fiable ni seguimiento de instrucciones sin ajuste previo.
- Riesgo de alucinación inherente a un modelo base de 4B; no se han publicado evaluaciones de factualidad en la información disponible.
- Sesgos desconocidos: no se documenta auditoría de sesgos ni composición del dataset de entrenamiento.
- Idiomas: la model card de la cuantización declara solo en y ko, aunque el modelo base de Qwen afirma cubrir 201 idiomas; la cobertura real por idioma no está verificada en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; el autor indica que solo ha cuantizado y convertido los pesos a GGUF.
- Proyectores multimodales y contexto: usar 32K o más con el proyector Q8_0 requiere al menos 6 GB de GPU según el autor; el contexto extendido a ~1M tokens no está verificado experimentalmente en esta cuantización.
- La cuantización Q4_K_M introduce una divergencia medible frente a BF16 (KL de 0,0132 en WikiText-2); para tareas sensibles conviene usar formatos de mayor precisión.
- Verificar la versión de llama.cpp (b12343 o posterior) para compatibilidad con la arquitectura híbrida DeltaNet/Atención; versiones anteriores pueden no soportar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-gguf/
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Release de llama.cpp b12343: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantizaciones: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-GGUF/blob/main/BENCHMARKS.md
