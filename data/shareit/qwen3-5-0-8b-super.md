# shareit/qwen3.5-0.8B-Super

## Resumen

`shareit/qwen3.5-0.8B-Super` es un ajuste continuado (continual learning) del modelo base `Qwen/Qwen3.5-0.8B`, publicado por el usuario `shareit` en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con 852.985.920 parámetros de pesos completos, empaquetado en safetensors y compatible con la librería `transformers` mediante la clase `Qwen3_5ForConditionalGeneration`.

El autor describe el proceso como una combinación de selección de datos mediante "Active Ignorance (AE-v12)" y "Epistemic Book Triage (EVT-v16)", con 2.00B tokens seleccionados de un corpus escaneado de 4.88B tokens, todos ellos de autoría humana y sin datos sintéticos generados por LLM. El entrenamiento se denomina "Basin-Safe Anatomical Reverse Mid-Training (RMT-v8 + LR-v9 + CAP-v11)" y selecciona un checkpoint de 0.50B tokens, con parada temprana a 1.00B por saturación de capacidad del MLP de 0.8B.

Su relevancia es limitada y muy específica: se presenta como una mejora incremental sobre el modelo base (media de 39.36% frente a 39.16% en 9 benchmarks evaluados localmente, +0.20 puntos porcentuales), con ganancias claras en código, visión y algunos benchmarks de razonamiento, pero con retrocesos en MMLU-Pro, MMLU-Redux 2.0, SuperGPQA, IFEval y MMMLU. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (Gated DeltaNet + Full Attention) según la model card; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el quickstart usa `torch.bfloat16`) |
| Idiomas soportados | No disponible (la model card menciona evaluación multilingüe MMMLU de 14 idiomas, pero no lista los idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B` y conserva su arquitectura multimodal. La model card menciona una combinación de "Gated DeltaNet + Full Attention", lo que apunta a un esquema híbrido entre atención lineal recurrente y atención completa clásica. El componente de visión tiene 100.6M parámetros, los embeddings y la LM head suman 254.3M, y los bancos declarativos del MLP tienen 264.2M. Durante el entrenamiento continuado, el encoder de visión, los embeddings, la LM head y las RMSNorms permanecieron congelados al 100%; solo se actualizaron los bancos del MLP.

El entrenamiento se realizó sobre 0.50B tokens de "Batch-Airlock", anclado con una KL continua de logits top-32 con `λ=0.90` y `weight_decay=0.0`, seguido de un re-sellado de 60 pasos en modo `routing_only` con KL pura (`kl_lambda=2.0`, `ce_weight=0.05`) para armonizar Gated DeltaNet y Full Attention. Los datos provienen de 12 corpus abiertos verificados (entre ellos `common-pile/stackv2_edu_filtered`, `OpenCoder-LLM/opc-fineweb-code-corpus`, `common-pile/stackexchange`, `common-pile/github_archive`, `bigcode/commitpackft`, `finemath-4plus`, `infiwebmath-4plus`, `finepdfs_edu`, `arxiv_papers_filtered`, `dolmino-mix-1124/pes2o`, `fineweb-edu 2025`, `libretexts_filtered` y `project_gutenberg_filtered`), con un 37.9% de tokens de código e informática, y decontaminación estricta por 13-gramas (1.85M hashes) frente a los 9 benchmarks de evaluación.

## Capacidades

- Generación de texto y razonamiento en modo no-thinking y thinking (`enable_thinking=True` en la plantilla de chat).
- Generación y comprensión de código: la model card reporta mejoras en HumanEval (34.2% a 34.8%) y MBPP (39.3% a 42.4%), y en modo thinking el benchmark `coding_think` sube de 10.13% a 18.46%.
- Capacidades multimodales de visión: pipeline `image-text-to-text`; en AI2D_TEST pasa de 57.80% a 60.10%.
- Razonamiento matemático y de dominio científico evaluado en MMLU-Pro, GPQA Diamond, SuperGPQA y C-Eval.
- Capacidades multilingües evaluadas en MMMLU (14 idiomas), aunque con ligero retroceso (-0.71 puntos porcentuales).
- Seguimiento de instrucciones evaluado en IFEval Prompt-Strict (55.27%, con retroceso de -0.92 puntos porcentuales).
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.

## Casos de uso

- Asistente de código en local: el modelo puede generar funciones y completar fragmentos de código en Python y otros lenguajes dentro de un entorno con `transformers`, con mejoras medidas en HumanEval y MBPP, y con la ventaja de ejecutarse en GPUs de consumo por su tamaño de 0.85B parámetros.
- Clasificación y respuesta sobre imágenes técnicas: al ser un modelo image-text-to-text, puede usarse para preguntas sobre diagramas, gráficos o figuras científicas (evaluado en AI2D_TEST con 60.10%), adecuado para prototipos de asistencia visual en documentación técnica.
- Razonamiento científico de baja latencia: con GPQA Diamond en 11.11% (no-thinking) y 11.11% en thinking, es utilizable como primer filtro o generador de hipótesis en pipelines de preguntas de dominio científico donde se prioriza velocidad y coste frente a precisión máxima.
- Evaluación multilingüe ligera: soporta consultas en varios idiomas (MMMLU 14-Lang con 35.79%), útil para prototipos de atención al usuario en entornos multilingües con requisitos de privacidad (ejecución local).
- Generación de texto con instrucciones estrictas: IFEval Prompt-Strict en 55.27% lo hace apto para tareas de formato controlado (JSON, listas, resúmenes con restricciones) en aplicaciones internas donde no se requiere el estado del arte.
- Investigación en entrenamiento continuado: el modelo sirve como caso de estudio reproducible de técnicas de "reverse mid-training" y selección de datos por "active ignorance", útil para investigadores que quieran replicar o comparar metodologías de ajuste con congelación selectiva de capas.
- Prototipado educativo y de bajo coste: su tamaño permite ejecutarlo en una única GPU de consumo en `bfloat16` (aproximadamente 1.7 GB de pesos), adecuado para docencia y experimentación sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor en su arnés de evaluación local, con prompts, plantillas de chat y evaluadores deterministas idénticos entre modelo base y ajustado:

| Benchmark | Model card (ref.) | Base `Qwen/Qwen3.5-0.8B` | `qwen3.5-0.8B-Super` | Mejora |
|---|---|---|---|---|
| MMLU-Pro (no-thinking) | 29.7% | 32.57% | 31.36% | -1.21 pp |
| MMLU-Redux 2.0 (no-thinking) | 48.5% | 56.47% | 54.87% | -1.60 pp |
| C-Eval (no-thinking) | 46.4% | 46.95% | 48.89% | +1.94 pp |
| SuperGPQA (no-thinking) | 16.9% | 19.10% | 18.30% | -0.80 pp |
| GPQA Diamond (no-thinking) | — (think: 11.9%) | 10.10% | 11.11% | +1.01 pp |
| IFEval Prompt-Strict (no-thinking) | 52.1% | 56.19% | 55.27% | -0.92 pp |
| MMMLU 14-Lang (no-thinking) | 34.1% | 36.50% | 35.79% | -0.71 pp |
| Coding Suite (HumanEval + MBPP Pass@1) | — | 36.72% | 38.58% | +1.86 pp (HE: 34.2%→34.8%, MBPP: 39.3%→42.4%) |
| AI2D_TEST (visión multimodal) | 68.7% | 57.80% | 60.10% | +2.30 pp |
| Media global (9 benchmarks) | — | 39.16% | 39.36% | +0.20 pp |

Verificación secundaria en modo thinking (`enable_thinking=True`):

| Benchmark | Base `Qwen3.5-0.8B` | `qwen3.5-0.8B-Super` | Delta |
|---|---|---|---|
| `mmlu_pro_think` | 16.07% | 16.07% | +0.00 pp |
| `gpqa_diamond_think` | 8.59% | 11.11% | +2.52 pp |
| `coding_think` | 10.13% | 18.46% | +8.33 pp |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1.7 GB en `bfloat16` para los pesos (tamaño del repo: 1.7 GB); con overhead de activaciones y KV cache, el consumo real será mayor y depende de la longitud de contexto, que no está documentada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en `bfloat16`; caben en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o RTX 4090. Para mayor margen de contexto, se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (0.85B) y formato `bfloat16`.
- Opciones de despliegue: `transformers` con `Qwen3_5ForConditionalGeneration` (documentado en el quickstart). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `shareit/qwen3.5-0.8B-Super` | 852.985.920 | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | Ajuste continuado multimodal con mejoras en código y visión, retrocesos en MMLU |
| `Qwen/Qwen3.5-0.8B` | No disponible en la información | No disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo base; media de 39.16% en los 9 benchmarks del arnés del autor |
| Otros modelos de ~0.8B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas de la misma categoría (mismo tamaño o misma tarea) más allá del propio modelo base.

## Limitaciones y advertencias

- El ajuste no mejora de forma uniforme: retrocede en MMLU-Pro (-1.21 pp), MMLU-Redux 2.0 (-1.60 pp), SuperGPQA (-0.80 pp), IFEval (-0.92 pp) y MMMLU (-0.71 pp) frente al modelo base. La ganancia global es marginal (+0.20 pp).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- Los benchmarks provienen de un arnés de evaluación local del propio autor, no de evaluaciones de terceros; no se han publicado resultados en el Open LLM Leaderboard ni en otros rankings independientes.
- No se documenta la longitud de contexto soportada, dato crítico para aplicaciones de producción.
- No se documentan sesgos conocidos, aunque al ser un ajuste sobre un modelo base de 0.8B es esperable un riesgo de alucinación elevado en tareas de razonamiento complejo (GPQA Diamond en torno al 11%).
- La model card menciona etiquetas think y modo thinking, pero no se detallan las limitaciones específicas de ese modo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3.5-0.8B`, que no se detallan en la información disponible.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin verificación previa.
- El proceso de entrenamiento descrito (congelación selectiva, KL top-32, re-sellado routing_only) es inusual y no está respaldado por publicaciones revisadas por pares en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/shareit/qwen3.5-0.8B-Super
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Corpus citados en la model card (referencias de datos, no enlaces directos en la información disponible): `common-pile/stackv2_edu_filtered`, `OpenCoder-LLM/opc-fineweb-code-corpus`, `common-pile/stackexchange`, `common-pile/github_archive`, `bigcode/commitpackft`, `finemath-4plus`, `infiwebmath-4plus`, `finepdfs_edu`, `arxiv_papers_filtered`, `dolmino-mix-1124/pes2o`, `fineweb-edu 2025`, `libretexts_filtered`, `project_gutenberg_filtered`
- Resultados de búsqueda web: los enlaces devueltos corresponden a la aplicación SHAREit (transferencia de archivos) y no guardan relación con el modelo; se descartan por no ser relevantes.
