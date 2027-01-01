# QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF

## Resumen

Qwen3.5-4B-QUASAR-Q4_0-GGUF es una cuantización Q4_0 de 4 bits del modelo multimodal Qwen3.5-4B (familia Qwen, de Alibaba), publicada por QUASAR-QAT en formato GGUF para llama.cpp, Ollama y LM Studio. El modelo base resuelve tareas de generación de texto y visión-lenguaje (pipeline `image-text-to-text`) con razonamiento, soporte de contexto largo y decodificación especulativa mediante un bloque MTP opcional. Esta variante concreta pesa 2,70 GB y está pensada para ejecutarse en GPU de consumo.

Su relevancia está en el método de cuantización: en lugar de aplicar cuantización post-entrenamiento (PTQ) sobre los pesos BF16, QUASAR entrena directamente las 200 proyecciones del decodificador sobre la retícula Q4_0 mediante autodestilización, y empaqueta los códigos INT4 entrenados sin una segunda ronda de redondeo. Según la model card, esto reduce el KL medio frente al original BF16 a 0,235, frente a 0,284 (bartowski Q4_0), 0,300 (Unsloth Q4_0), 0,319 (Q4_K_M del original) y 0,363 (otro QAT Q4_0 re-cuantizado), con una tasa de acuerdo top-1 del 91,3 %.

El repositorio incluye además el proyector de visión (`mmproj-Qwen3.5-4B-F16.gguf`) y una variante con el bloque MTP del modelo original para decodificación especulativa en compilaciones de llama.cpp que lo soporten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador con 200 proyecciones; detalles internos del base no disponibles en la información proporcionada) |
| Parametros totales | 4.205.751.296 (4,2 mil millones, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card la califica de "long-context" sin cifra) |
| Tipos de cuantizacion | Q4_0 nativo entrenado (INT4); embeddings Q8_0 por defecto (variante F16 disponible); normas, kernels conv1d y vectores de compuerta delta-net en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un modelo multimodal de tipo vision-language con pipeline `image-text-to-text`, orientado a razonamiento y contexto largo, y con un bloque MTP (multi-token prediction) pensado para decodificación especulativa. La model card no detalla la arquitectura interna completa (número de capas, cabezas, dimensión de atención ni tamaño del encoder de visión).

La cuantización QUASAR entrena las 200 proyecciones del decodificador directamente sobre la retícula Q4_0, usando autodestilización desde el modelo BF16 congelado como profesor. Según la model card, el entrenamiento redujo el KL frente al profesor de 0,0383 (redondeo Q4_0 directo) a 0,0142. Los códigos INT4 y las escalas entrenadas se almacenan en el GGUF tal cual, sin pasar por `llama-quantize`, y los bloques empaquetados se verificaron byte a byte contra la exportación del entrenamiento. El método se describe en el artículo QUASAR (arXiv:2608.13966), con pérdida basada en reconstrucción consciente de la pérdida (*loss-aware reconstruction*).

## Capacidades

- Generación de texto conversacional y razonamiento con modo "thinking" (etiquetas think en el chat template del modelo base).
- Entrada de imagen (vision-language): el pipeline del Hub es `image-text-to-text` y se distribuye el proyector `mmproj-Qwen3.5-4B-F16.gguf`.
- Soporte de contexto largo (etiqueta `long-context`; longitud exacta no disponible).
- Decodificación especulativa mediante bloque MTP opcional (archivo `-MTP.gguf`).
- Compatible con endpoints y flujos conversacionales (`conversational`, `endpoints_compatible`).
- Capacidad de código, matemáticas y tool calling: no se detalla explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente local multimodal en portátil con GPU de consumo: con 2,70 GB de pesos Q4_0 y proyector F16 de 0,67 GB, cabe en GPUs de 4–6 GB y permite describir imágenes, extraer texto de capturas o responder preguntas sobre diagramas sin conexión.
- Atención al cliente con imagen adjunta: el modelo puede gestionar conversaciones multi-turno analizando capturas de error o fotografías de producto junto con el texto del usuario, siempre que el contexto requerido quepa en la ventana del modelo base (no cuantificada aquí).
- Evaluación de calidad de cuantizaciones en pipelines de ML: al incluir métricas KL y top-1 frente al BF16 original, sirve como referencia reproducible para comparar builds Q4_0 en llama.cpp con `llama-perplexity --kl-divergence`.
- Despliegue en estaciones de trabajo sin GPU dedicada: el formato GGUF permite ejecución en CPU vía llama.cpp con 2,7 GB de RAM, útil para prototipos y pruebas de integración antes de pasar a GPU.
- Agentes con decodificación especulativa: la variante `-MTP.gguf` habilita *speculative decoding* en compilaciones de llama.cpp con soporte MTP, reduciendo latencia en generación autoregresiva larga cuando la tarea lo justifica (no se publican cifras de throughput).
- Integración rápida en entornos de escritorio: compatible con Ollama (`ollama run hf.co/QUASAR-QAT/...`) y LM Studio, lo que permite cargarlo como backend local de asistentes o plugins sin escribir código de inferencia propio.
- Investigación en cuantización consciente del entrenamiento: el paquete incluye la comparación con builds bartowski, Unsloth y YoozLabs, útil para estudiar el efecto de entrenar sobre la retícula Q4_0 frente a re-cuantizar desde una retícula group-64.

## Benchmarks y rendimiento

La model card publica una comparativa propia de fidelidad frente al original BF16 (F16 GGUF) con `llama-perplexity --kl-divergence` sobre 774 prompts retenidos en formato chat, bloques de 4096 tokens. Menor KL y mayor acuerdo top-1 equivalen a mayor fidelidad al original.

| GGUF | Tamaño | KL medio ↓ | KL mediano ↓ | Top-1 ↑ |
|---|---:|---:|---:|---:|
| QUASAR Q4_0 | 2,70 GB | 0,235 | 0,0053 | 91,3 % |
| bartowski Q4_0 | 2,78 GB | 0,284 | 0,0075 | 90,4 % |
| Unsloth Q4_0 | 2,58 GB | 0,300 | 0,0077 | 90,2 % |
| YoozLabs QAT Q4_0 | 2,54 GB | 0,363 | 0,0147 | 88,4 % |
| Q4_K_M (original BF16, `llama-quantize`) | 2,78 GB | 0,319 | 0,0072 | 90,3 % |
| Q4_0 por redondeo directo (`llama-quantize`) | 2,61 GB | 0,372 | 0,0108 | 89,0 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB de pesos más KV cache y overhead; con el proyector de visión (0,67 GB) se superan los 3,5 GB de peso total. La VRAM efectiva depende de la longitud de contexto, que no se especifica.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para uso solo texto; 6–8 GB si se usa visión y contexto largo.
- Caben en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070/4080/4090 y GPUs integradas con memoria unificada suficiente (Apple Silicon). La model card menciona además una variante MLX aparte para la familia Qwen4, no para este modelo.
- Opciones de despliegue: llama.cpp (`llama-cli`/`llama-server`), Ollama, LM Studio. Para visión, `llama-server -m Qwen3.5-4B-QUASAR-Q4_0.gguf --mmproj mmproj-Qwen3.5-4B-F16.gguf`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo (Q4_0 GGUF) | Tamaño | KL medio ↓ | Top-1 ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| QUASAR Q4_0 (este) | 2,70 GB | 0,235 | 91,3 % | Apache 2.0 | Hugging Face / Ollama / LM Studio |
| bartowski Qwen3.5-4B Q4_0 | 2,78 GB | 0,284 | 90,4 % | Apache 2.0 (base) | Hugging Face |
| Unsloth Qwen3.5-4B Q4_0 | 2,58 GB | 0,300 | 90,2 % | Apache 2.0 (base) | Hugging Face |
| YoozLabs Qwen3.5-4B QAT Q4_0 | 2,54 GB | 0,363 | 88,4 % | Apache 2.0 (base) | Hugging Face |
| Q4_K_M del original BF16 | 2,78 GB | 0,319 | 90,3 % | Apache 2.0 (base) | Generable con llama.cpp |

Los cinco comparten el mismo modelo base y licencia; la diferencia está en la fidelidad al original y en el tamaño del archivo. Este es el de menor KL de los Q4_0 probados y ocupa un 3 % menos de bytes que Q4_K_M, que rinde peor.

## Limitaciones y advertencias

- Al ser una cuantización a 4 bits, la perversidad y el acuerdo top-1 se miden frente al original BF16; persiste una deriva sobre el modelo sin cuantizar (KL medio 0,235) que en tareas sensibles a matices puede traducirse en errores.
- Riesgo de alucinación inherente al modelo base Qwen3.5-4B; la cuantización Q4_0 no lo mitiga y, según las métricas, lo añade ligeramente.
- No se documentan sesgos; el modelo hereda los del base Qwen3.5-4B, así como su comportamiento en idiomas distintos del inglés.
- La longitud exacta de contexto del base no está publicada en esta información; asumir cifras concretas sería especulativo.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (`Qwen/Qwen3.5-4B`) por si impone condiciones adicionales; la model card enlaza a `LICENSE` del base.
- El proyector de visión debe cargarse por separado (`mmproj-Qwen3.5-4B-F16.gguf`) y no todos los clientes (Ollama, LM Studio) exponen configuración de proyector igual, lo que puede limitar el uso multimodal.
- El archivo MTP solo funciona en compilaciones de llama.cpp con decodificación especulativa MTP; en otras builds no aporta ventajas y aumenta el tamaño.
- Algunos metadatos del Hub son declarativos (etiquetas `long-context`, `thinking`, `mtp`); no todas están verificadas con pruebas independientes en la información disponible.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF
- Página del proyecto QUASAR: https://quasar-qat.github.io/
- Código: https://github.com/vincentcounathe/quasar-qat
- Artículo QUASAR (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Detalles de evaluación (EVAL.md): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF/blob/main/EVAL.md
- Colección de modelos QUASAR: https://huggingface.co/collections/QUASAR-QAT/quasar-qat-models-6aa3452a0caa78ce72bbbe0f
- Variantes de la familia: https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4 y https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4-W4A4
- Builds comparados: https://huggingface.co/bartowski/Qwen_Qwen3.5-4B-GGUF, https://huggingface.co/unsloth/Qwen3.5-4B-GGUF, https://huggingface.co/YoozLabs/Qwen3.5-4B-qat-GGUF
