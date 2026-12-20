# tahamajs/llava-qwen-0.5b-wgqa-attention-scienceqa

## Resumen

`llava-qwen-0.5b-wgqa-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la técnica de "attention surgery" del proyecto NeuralOps. El autor, `tahamajs`, sustituye el mecanismo de atención estándar de 18 de las 24 capas del decodificador Qwen2 por una variante propietaria denominada Weighted Grouped-Query Attention (WGQA), que añade pesos de importancia aprendibles por cada cabeza KV junto con LoRA y caché KV con enmascaramiento causal.

El modelo se ha afinado sobre el subconjunto con imágenes de ScienceQA (validación) mediante destilación de conocimiento desde el modelo base original, y se distribuye únicamente como delta de pesos de atención (`attention_weights.safetensors`, 92,72 MB) que debe cargarse con la librería `neuralops` sobre el modelo base. La evaluación declarada por el autor reporta un 43,75 % de precisión y una perplejidad de 3,09 en ScienceQA, frente a un 63,75 % del profesor original y un 30,63 % en el estado previo a la destilación.

Su relevancia es sobre todo metodológica: demuestra que es posible reemplazar selectivamente capas de atención en un VLM de 0,5 B de parámetros conservando el 68,6 % de la precisión del profesor con un artefacto 18,35 veces más pequeño que el modelo completo en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con WGQA en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de aproximadamente 0,5 B y el delta guardado pesa 92,72 MB en FP16 (318 tensores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 (`weights_format=attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (enlace a LICENSE del repositorio NeuralOps) |
| Formato de pesos | Safetensors (delta modular de atención) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y `head_dim` de 64. La intervención quirúrgica ("attention surgery") reemplaza el módulo `self_attn` en 18 de las 24 capas del decodificador, siguiendo un patrón `hybrid_3_1` que deja intactas seis capas de atención cuadrática "ancla" en los índices `[3, 7, 11, 15, 19, 23]`. El operador WGQA introduce pesos de importancia aprendibles por cada cabeza KV, sumados a LoRA y a una caché KV con enmascaramiento causal, lo que reduce el coste de atención en las capas modificadas.

El entrenamiento se realizó con destilación de conocimiento en dos etapas (139 y 172 pasos, 311 en total) sobre el subconjunto de ScienceQA con imágenes, en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 15 339 MB y una duración total de 120,5 segundos. Se congelaron la torre de visión, el proyector multimodal, las seis capas ancla, los MLP y los embeddings del decodificador; solo se entrenaron las atenciones modificadas y los layernorms del decodificador. El delta resultante ocupa 92,72 MB (97 220 704 bytes) frente a los 1,66 GB del modelo base en FP16, lo que supone un ahorro del 94,6 % y un artefacto 18,35 veces más pequeño.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes de contenido científico y STEM, con el formato de ScienceQA (selección de letra de opción).
- Generación de texto condicionada por imagen en modalidad `image-text-to-text`.
- Razonamiento multimodal de un solo turno orientado a preguntas de ciencia (biología, física, química, ciencias de la Tierra).
- Formato conversacional con plantilla de chat (`chat_template.json` incluido).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido ni entrada de audio.
- La atención WGQA añade pesos de importancia por cabeza KV, pero no se documenta ninguna capacidad de interpretabilidad expuesta al usuario.

## Casos de uso

- Evaluación de investigación en "attention surgery": el checkpoint sirve como referencia reproducible para medir el impacto de sustituir atención cuadrática por WGQA en un VLM pequeño, gracias al manifiesto `surgical_manifest.json` que documenta exactamente qué capas se modificaron.
- Destilación de conocimiento a bajo coste: con 120,5 segundos de entrenamiento en una RTX 3090, el flujo es replicable para experimentar con otros subconjuntos de ScienceQA o dominios STEM similares.
- Prototipado de tutores educativos de ciencias: el modelo responde preguntas de opción múltiple sobre diagramas y figuras científicas, adecuado para demos de bajo presupuesto en hardware de consumo.
- Despliegue en entornos con VRAM muy limitada: al ser un delta de 92,72 MB sobre un base de 0,5 B, el conjunto cabe en GPUs de gama media y permite experimentar con cuantización posterior.
- Estudio de la relación precisión-compresión: los datos declarados (63,75 % profesor, 30,63 % pre-KD, 43,75 % post-KD) permiten trazar curvas de degradación frente a compresión de atención en artículos académicos.
- Integración en pipelines de evaluación de VLM: al exponer métricas de precisión y perplejidad en `training_metrics.json`, se puede incorporar como baseline en benchmarks internos de ScienceQA.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy ScienceQA (subconjunto con imágenes, validación) | 63,75 % | 30,63 % | 43,75 % | +13,12 pp |
| Perplejidad | 2,45 | 252 731,75 | 3,09 | -252 728,66 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió 15 339 MB de pico en una RTX 3090 de 24 GB, y el modelo base de 0,5 B en FP16 ocupa 1,66 GB de pesos más la torre SigLIP y las activaciones.
- GPU recomendadas: RTX 3090 (usada por el autor en entrenamiento); cualquier GPU con al menos 8-12 GB de VRAM debería poder cargar el modelo base más el delta en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; no se han publicado mediciones específicas de inferencia.
- Opciones de despliegue: la model card solo documenta la API pública `neuralops.hub.load_surgeried_model` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de delta modular probablemente requiera fusión previa con el modelo base para usar esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-wgqa-attention-scienceqa` | ~0,5 B (delta de 92,72 MB sobre base) | No disponible | 43,75 % acc., PPL 3,09 | MIT | HF + librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5 B | No disponible | 63,75 % acc., PPL 2,45 | No disponible en la información | HF |
| Otros VLM de ~0,5 B (p. ej. variantes LLaVA-Qwen 0.5B) | ~0,5 B | No disponible | No disponible | No disponible | HF |

La comparación se limita al modelo base del que deriva; no se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- La precisión final (43,75 %) es 20 puntos porcentuales inferior a la del profesor original (63,75 %); el modelo no es una mejora de capacidad, sino un experimento de compresión.
- La perplejidad previa a la destilación (252 731,75) indica que el modelo sin ajuste es inutilizable; solo la versión post-KD es funcional.
- Entrenado exclusivamente sobre el subconjunto con imágenes de ScienceQA, por lo que el dominio fuera de STEM escolar es muy limitado.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo alto de alucinación fuera de la distribución de ScienceQA, dado el tamaño reducido (0,5 B) y el ajuste estrecho.
- No se documenta el contexto máximo; en preguntas con imágenes grandes o conversaciones multi-turno el comportamiento no está caracterizado.
- El delta de pesos requiere la librería `neuralops` y el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`; no es un checkpoint autocontenido y los motores de inferencia estándar (vLLM, llama.cpp, Ollama) no están soportados de forma documentada.
- Las métricas del `model-index` están marcadas como `verified: false`; son declaraciones del autor sin verificación independiente.
- Uso comercial permitido por la licencia MIT, pero el modelo base puede tener condiciones propias que conviene revisar antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-wgqa-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación WGQA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/wgqa_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
