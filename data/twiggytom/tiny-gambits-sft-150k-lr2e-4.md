# twiggytom/tiny-gambits-sft-150k-lr2e-4

## Resumen

tiny-gambits-sft-150k-lr2e-4 es un adaptador LoRA publicado por el usuario twiggytom sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Se trata de un ajuste fino supervisado (SFT) realizado con la librería Unsloth y empaquetado en formato PEFT, orientado a generación de texto. El nombre sugiere un entrenamiento sobre 150.000 ejemplos con una tasa de aprendizaje de 2e-4, aunque la model card no documenta ni el dataset ni el propósito concreto del ajuste.

El modelo base Qwen2.5-3B-Instruct es un transformer decoder-only de 3.000 millones de parámetros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante configuración) y soporte multilingüe. El adaptador hereda estas capacidades arquitectónicas, pero no aporta información verificable sobre qué comportamiento específico modifica.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con escasa documentación, 4 descargas y ningún "like" en el momento de la consulta. No dispone de benchmarks publicados ni de una model card completada, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA añade un número no especificado de parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; ampliable a 131.072 con RoPE scaling (no confirmado en el adaptador) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors del adaptador; el base admite GPTQ, AWQ, GGUF, bitsandbytes) |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5 soporta principalmente inglés y chino, con cobertura parcial de otros idiomas |
| Licencia | other (heredada del base Qwen2.5, licencia Apache 2.0 con condiciones adicionales) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm, activación SwiGLU y embeddings RoPE. El modelo base fue preentrenado por Alibaba con un corpus multilingüe de aproximadamente 18 billones de tokens y posteriormente alineado mediante SFT y DPO (RLHF en variantes superiores).

El ajuste fino documentado emplea los siguientes hiperparámetros: learning rate 2e-4 con scheduler coseno, warmup del 3%, batch efectivo de 32 (batch 16 × acumulación 2), una sola época, optimizador AdamW de 8 bits, precisión mixta nativa (AMP) y seed 0. Se utilizó PEFT 0.21.2, Transformers 5.17.0, PyTorch 2.14.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3, con Unsloth como framework de entrenamiento. No se especifica la composición del dataset, el número real de tokens vistos ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional y de un solo turno, heredada del base Qwen2.5-3B-Instruct.
- Razonamiento básico y matemáticas de nivel medio, limitado por el tamaño de 3B parámetros.
- Generación de código en lenguajes populares (Python, JavaScript, etc.), con calidad propia de un modelo de 3B.
- Soporte de tool calling / function calling: el base Qwen2.5 lo implementa de forma nativa; el adaptador podría conservarlo o degradarlo, no verificable.
- Capacidades multilingües parciales (inglés y chino principalmente), sin confirmación de que el ajuste fino las preserve.
- No se documenta modo "thinking", visión, audio ni capacidades multimodales.
- No se documenta soporte de agentes multi-paso específico más allá de lo que ofrece el base.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: al ser un adaptador LoRA sobre un base de 3B, permite experimentar con un comportamiento ajustado sin desplegar modelos mayores; útil en entornos de investigación con recursos limitados.
- Evaluación de técnicas de SFT con Unsloth: sirve como referencia para comparar hiperparámetros (lr 2e-4, batch 32, una época) frente a otros ajustes sobre el mismo base.
- Generación de texto en aplicaciones de bajo throughput: el tamaño de 3B permite ejecución en GPUs de consumo, adecuado para demos y pruebas internas.
- Fine-tuning incremental: al ser un adaptador PEFT, puede combinarse con otros adaptadores o servir de punto de partida para nuevos ajustes sobre Qwen2.5-3B.
- Investigación sobre olvido catastrófico: permite estudiar cómo un SFT de una época sobre 150k ejemplos afecta a las capacidades originales del base.
- Experimentación con cuantización: el base Qwen2.5-3B admite GGUF y GPTQ, por lo que el adaptador puede fusionarse y cuantizarse para despliegue en CPU o GPUs modestas.

## Benchmarks y rendimiento

El model-index del autor declara una lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: ~6-7 GB solo para el base de 3B, más el adaptador LoRA (ligero, típicamente <100 MB).
- VRAM estimada en cuantización 4 bits (bitsandbytes o GPTQ): ~2-3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4; suficiente con 8 GB en FP16 y 4 GB en 4 bits.
- Cabe en GPUs de consumo: sí, en RTX 3060/4060/4070/4090 y equivalentes.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (previa fusión del adaptador), llama.cpp/Ollama (previa fusión y conversión a GGUF), TGI (previa fusión).
- Latencia y throughput: no disponibles; dependen del hardware y del backend. En una RTX 4090 se espera un throughput de decenas a cientos de tokens por segundo para un modelo de 3B, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tiny-gambits-sft-150k-lr2e-4 | 3B (base) | 32.768 | other | Hugging Face (4 descargas) | Adaptador LoRA sin benchmarks ni documentación |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 | Apache 2.0 (con condiciones) | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 131.072 | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mayor |
| google/gemma-2-2b-it | 2B | 8.192 | Gemma Terms of Use | Hugging Face | Menor tamaño y contexto, pero bien documentado |

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta dataset, propósito ni evaluación; el adaptador es esencialmente opaco.
- No hay benchmarks ni métricas de calidad publicadas; el rendimiento real es desconocido.
- Riesgo elevado de olvido catastrófico: una época de SFT sobre 150k ejemplos con lr 2e-4 puede degradar capacidades del base (código, matemáticas, multilingüismo) sin que el autor lo haya medido.
- Sesgos: heredados del base Qwen2.5 y potencialmente amplificados por un dataset no documentado.
- Riesgo de alucinación: propio de modelos de 3B, agravado por la falta de evaluación.
- Licencia "other": debe revisarse la licencia del base Qwen2.5 antes de uso comercial; el adaptador no aclara términos propios.
- Idiomas: no confirmados; el ajuste fino podría haber reducido la cobertura multilingüe del base.
- Uso en producción no recomendado sin una evaluación exhaustiva previa por parte del usuario.
- El tamaño del repo (25,7 GB) es desproporcionado para un adaptador LoRA típico, lo que sugiere que puede contener artefactos de entrenamiento (checkpoints, optimizador) además de los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/twiggytom/tiny-gambits-sft-150k-lr2e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
