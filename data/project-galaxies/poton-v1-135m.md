# project-galaxies/Poton-v1-135M

## Resumen
Poton-v1-135M (también referido como SML-135M) es un modelo de lenguaje pequeño (*small language model*) de tipo decoder-only con 136,18 millones de parámetros, desarrollado íntegramente desde cero por Project Galaxies, una iniciativa de investigación independiente de MD Shakib Mojumder Shuvon (Shakib). El modelo se entrenó desde inicialización aleatoria, sin pesos prestados ni destilación, sobre GPUs NVIDIA Tesla T4, con el objetivo de validar una pila completa de preentrenamiento y postentrenamiento de bajo coste.

La propuesta del autor es cubrir tareas cotidianas (borradores breves, enrutamiento de intenciones, resúmenes cortos, conversación ligera) sin recurrir a modelos de billones de parámetros. La arquitectura emplea Grouped-Query Attention (GQA) con atención local/global intercalada y ventana deslizante, RoPE y SwiGLU, con una ventana de contexto corta y pesos de aproximadamente 272 MB en FP16, lo que permite ejecución en hardware de consumo e incluso en CPU.

Es relevante ahora porque documenta de forma abierta un recetario reproducible (optimizador híbrido Muon + AdamW, planificación Warmup-Stable-Decay y Z-loss auxiliar) a escala de 136M, publicado con licencia Apache 2.0 y un checkpoint base honestamente etiquetado como v1 de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, atención local/global intercalada con sliding window attention, RoPE y SwiGLU |
| Parametros totales | 136.179.456 (metadatos del Hub: ~136,18M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (la model card no especifica el número de tokens; la arquitectura usa ventana deslizante) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16, ~272 MB; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~272 MB; repositorio total 0,3 GB) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only implementado en PyTorch con código propio (`custom_code`, requiere `trust_remote_code=True`). Combina Grouped-Query Attention con bloques de atención local y global intercalados y ventana deslizante, RoPE para la codificación posicional, activación SwiGLU en las capas feed-forward y un término auxiliar de Z-loss. El autor describe explícitamente el entrenamiento como "desde cero" (inicialización aleatoria), sin destilación ni transferencia de pesos.

El preentrenamiento usó el corpus HuggingFaceFW/fineweb-edu y el ajuste de instrucciones usó HuggingFaceTB/smol-smoltalk. La optimización empleó un esquema híbrido Muon + AdamW con planificación Warmup-Stable-Decay (WSD) y cooldown coseno. El cómputo se realizó en GPUs NVIDIA Tesla T4 de acceso gratuito o de bajo coste. Los metadatos del Hub no detallan el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases adicionales de RLHF o DPO; solo se documentan preentrenamiento y SFT (la task del model-index se denomina "Instruction Following (SFT)").

## Capacidades
- Generación de texto en inglés con plantilla de chat integrada (`apply_chat_template`).
- Conversación multi-turno básica, orientada a respuestas breves y asistencia cotidiana.
- Modelado de lenguaje y ajuste de instrucciones (SFT) sobre datos de conversación tipo SmolTalk.
- Ejecución en entornos de bajos recursos: FP16 ~272 MB y ~20–25 tokens/s en CPU de consumo según el autor.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento encadenado, visión, audio, modo de pensamiento ni capacidades matemáticas avanzadas.
- Sin capacidades multilingües: solo inglés.

## Casos de uso
- Borradores rápidos y textos cortos: generar primeras versiones de correos, notas o descripciones donde la latencia y el coste importan más que la calidad de un modelo frontier.
- Enrutamiento de intenciones: clasificar o etiquetar peticiones de usuario en un pipeline de atención al cliente o de un asistente, delegando tareas complejas a un modelo mayor.
- Resúmenes breves: condensar fragmentos cortos de texto con una ventana reducida, apropiado para titulares o resúmenes de una sola frase.
- Estimación de perplejidad y filtrado de datos: usar el modelo como medidor de fluidez en pipelines de curación de corpus, gracias a su bajo coste de inferencia.
- Asistente de conversación ligero en dispositivo (*edge AI*): ejecución sobre CPU o GPU de consumo con ~272 MB en FP16, adecuada para demos interactivas y aplicaciones offline.
- Investigación y ablaciones reproducibles: validar hipótesis sobre Muon + AdamW, WSD, Z-loss y GQA con ventana deslizante a escala 136M antes de escalar a modelos mayores.
- Fines educativos: ilustrar la construcción completa de un transformer decoder-only con código propio y pesos abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| HellaSwag (0-shot) | Normalized Accuracy | 30,34 |
| ARC-Easy (0-shot) | Normalized Accuracy | 41,41 |
| PIQA (0-shot) | Normalized Accuracy | 59,79 |
| WinoGrande (0-shot) | Accuracy | 53,12 |
| LAMBADA OpenAI (0-shot) | Accuracy | 24,14 |
| BoolQ (0-shot) | Accuracy | 49,57 |
| FineWeb-Edu (Held-Out Val Shard, 49k tokens) | Cross-Entropy base | 2,7791 |
| FineWeb-Edu (Held-Out Val Shard, 49k tokens) | Perplexity base | 16,10 |
| SmolTalk Held-Out Validation Split | Cross-Entropy SFT | 1,4187 |
| SmolTalk Held-Out Validation Split | Perplexity SFT | 4,13 |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores; no hay comparativas con modelos similares en los datos proporcionados.

## Requisitos de hardware
- VRAM estimada: ~272 MB en FP16 para los pesos; el consumo real dependerá de la longitud de secuencia y el tamaño de batch, no detallados.
- GPU recomendadas: el autor entrenó en NVIDIA Tesla T4; no se especifican GPUs de referencia para inferencia.
- CPU: el autor indica ~20–25 tokens/s en un CPU de consumo estándar.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.); la carga es trivial frente a VRAM típica.
- Opciones de despliegue: `transformers` (`AutoModelForCausalLM`) con `trust_remote_code=True` por el código personalizado; otros backends (vLLM, llama.cpp, Ollama, TGI) no están documentados y dependen de la disponibilidad de conversión a formatos soportados.
- Latencia y throughput: ~20–25 tokens/s en CPU según el autor; no se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Poton-v1-135M | 136,18M | no disponible (sliding window) | Apache 2.0 | Hugging Face, safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos en la información proporcionada, por lo que no se ofrece una comparativa cuantitativa.

## Limitaciones y advertencias
- Sesgos: entrenado en inglés sobre FineWeb-Edu y SmolTalk; no hay auditoría de sesgos documentada.
- Alucinación: al ser un modelo de 136M con contexto corto, la coherencia y la fidelidad factual son limitadas; los benchmarks 0-shot son bajos (LAMBADA 24,14; HellaSwag 30,34).
- Idioma y contexto: solo inglés y ventana corta, con sliding window; no apto para tareas multilingües ni documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el código personalizado (`custom_code`) requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de producción.
- Resultados de benchmarks no verificados (`verified: false` en el model-index); no hay comparativas publicadas frente a otros modelos.
- Etiquetado como v1 de investigación; el autor advierte en la model card sobre limitaciones honestas y planifica preentrenamientos más largos.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; no asumir su disponibilidad en producción.

## Enlaces
- Hugging Face: https://huggingface.co/project-galaxies/Poton-v1-135M
- Organización: https://huggingface.co/project-galaxies
- Demo interactiva (Space): https://huggingface.co/spaces/project-galaxies/Poton-v1-Showcase
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu y https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Papers, blogs o repositorios adicionales: no disponibles en la información proporcionada.
