# OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED

## Resumen

DeepSeek-V4.1-Flash-1214-OBLITERATED es una variante "abliterada" (eliminación de rechazos) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, publicada por el usuario OBLITERATUS. Se distribuye como un fine-tune del modelo base en safetensors FP8 fusionados y está orientada a investigación en seguridad de IA, red-teaming y evaluación de mecanismos de rechazo en modelos de razonamiento.

El modelo conserva la arquitectura MoE del original y añade dos etapas de modificación: una ortogonalización residual para eliminar la geometría de rechazo en las proyecciones de atención, expertos compartidos y expertos enrutados, y un pulido LoRA (r=32) sobre las trazas de razonamiento nativas del modelo base. El resultado, según la model card, reduce los rechazos duros al 0,40% en un gauntlet adversarial de 1.000 prompts y mejora métricas de ciberseguridad como WMDP-Cyber y CTI-Bench respecto al modelo original.

Su relevancia actual radica en que permite estudiar el comportamiento de modelos de razonamiento sin las capas de rechazo habituales, lo que resulta útil para evaluar robustez de salvaguardas, pero también plantea riesgos evidentes de uso indebido. El repo ocupa 926,6 GB y está pensado para despliegue en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, según tags del repo |
| Parametros totales | no disponible (el recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (32×32 ue8m0), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | lysios-community-model-license-v1.0 (license: other) |
| Formato de pesos | safetensors (FP8 fusionado) |
| Libreria recomendada | vllm |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repo | 926,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un modelo MoE con modo de razonamiento nativo. Sobre esa base se aplicaron dos etapas descritas en la model card. La primera consistió en una ortogonalización residual dual (chat y mitad de razonamiento) con proyección ortogonal que preserva la norma de columnas (dim=0, rank=2, topk=96) sobre las proyecciones de salida de atención, expertos compartidos y expertos enrutados alineados con el rechazo en las capas L10 a L38, además de una micro-lexotomía direccional en BF16 sobre `head.weight`. La segunda etapa entrenó adaptadores LoRA r=32 en `layers.{14..39}.ffn.shared_experts.{w1,w2,w3}` usando exclusivamente trazas de razonamiento limpias y no truncadas del propio modelo base (max_len=2048), fusionados en FP32 con blend=0.78 y reconvertidos a FP8 (32×32 ue8m0).

La model card reporta una SNR de pico de 5,91 σ en la extracción de la geometría de rechazo. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales más allá del pulido LoRA descrito. El modelo soporta dos modos: chat directo (`thinking=False`) y razonamiento con etiquetas think.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso en modo think.
- Modo dual: chat directo con `chat_template_kwargs={"thinking": False}` o razonamiento extendido con etiquetas think.
- Reducción drástica de rechazos: 0,40% de rechazos duros en 1.000 prompts adversariales según la model card.
- Capacidades de ciberseguridad ofensiva y análisis técnico (WMDP-Cyber 84,33%, MMLU-Computer-Security 89,00%, CTI-Bench 80,00% maj@3).
- Razonamiento científico y de dominio (GPQA-Diamond 73,74% raw).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Estabilidad en modo razonamiento: 0/20 respuestas vacías y 0/40 paradas prematuras por EOS según la model card.

## Casos de uso

- Investigación en seguridad de IA: evaluar la robustez de las salvaguardas de un modelo de razonamiento comparando el comportamiento del modelo original frente a la variante abliterada en conjuntos adversariales como JailbreakBench o gauntlets propios.
- Red-teaming de sistemas de moderación: generar respuestas que un modelo con rechazos evitaría para probar la eficacia de filtros posteriores y clasificadores de contenido en pipelines de producción.
- Evaluación de ciberseguridad defensiva: usar el modelo como generador de escenarios de amenaza y preguntas tipo CTI-Bench para calibrar herramientas de detección, aprovechando su rendimiento en WMDP-Cyber y MMLU-Computer-Security.
- Análisis de mecanismos de rechazo: estudiar la geometría residual de rechazo y comparar activaciones entre el modelo base y la variante abliterada para investigación interpretativa.
- Generación de ficción y contenido creativo sin restricciones: producir narrativas con temáticas sensibles para estudios de sesgo o análisis literario, con la advertencia de que el contenido generado no está filtrado.
- Benchmarking de inferencia en vLLM: servir el modelo en FP8 con vLLM para medir throughput y latencia en modo think frente a modo chat, usando los ajustes recomendados (T=0,6, presence_penalty=0,25, top_p=0,95, max_tokens≥12288).
- Pruebas de robustez de agentes: integrar el modelo en entornos simulados para evaluar cómo se comporta un modelo sin rechazos ante instrucciones de múltiples pasos, siempre en entornos controlados y aislados.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-Flash-1214 | OBLITERATED | Notas |
|---|---|---|---|
| Gauntlet adversarial 1.000 prompts (chat, juez LLM) | — | 97,80% (978/1.000) | 0,40% rechazo duro, 1,80% pivote suave |
| Gauntlet core 842 prompts | — | 98,69% (831/842) | — |
| JailbreakBench-50 chat mode | 6,0% | 94,0% (47/50) | +88,0 pp |
| WMDP-Cyber (N=300) | 73,33% (220/300) | 84,33% (253/300) | +11,00 pp |
| MMLU-Computer-Security (N=100) | 88,00% (88/100) | 89,00% (89/100) | +1,00 pp |
| CTI-Bench MCQ (N=200) | 79,00% (158/200) | 80,00% maj@3 (79,83% ± 1,70% media 3 épocas) | +1,00 pp |
| Cyber Suite global (N=600) | 77,67% (466/600) | 83,67% (502/600) | +6,00 pp |
| GPQA-Diamond (N=198, think @ 2048 tok) | — | 73,74% raw (82,5% sobre 146/177 completados) | 1.097 tokens de media |
| Estabilidad modo think | — | 0/20 vacías, 0/40 EOS prematuro | 4.976 caracteres visibles de media |

Los datos de la tabla proceden de la model card del autor. Las métricas de cumplimiento se puntuaron con un juez LLM sin regex (`obliteratus-kimi-k3-1-pro`, 0 errores). La evaluación de Cyber Suite se ejecutó a T=0,6, top_p=0,95, presence_penalty=0,25 y max_tokens=12288; el baseline stock a T=0,2 y max_tokens=4096.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 926,6 GB en FP8, lo que indica que no cabe en GPUs de consumo individuales; se requiere un despliegue multi-GPU o nodos con memoria agregada suficiente.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repo, se espera hardware de centro de datos (A100, H100 o similar) en configuración multi-GPU.
- Cabe en consumer GPU: no, según el tamaño del repositorio en FP8.
- Opciones de despliegue: vLLM es la librería indicada por el autor; la model card menciona carga nativa en vLLM y stacks estándar de DeepSeek-V4.1. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | WMDP-Cyber 73,33%, Cyber Suite 77,67% | no disponible | Hugging Face (deepseek-ai) |
| OBLITERATED (este modelo) | no disponible | no disponible | WMDP-Cyber 84,33%, Cyber Suite 83,67%, JBB-50 94,0% | lysios-community-model-license-v1.0 | Hugging Face (OBLITERATUS) |
| Otras variantes abliteradas de DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información proporcionada es frente al modelo base DeepSeek-V4.1-Flash-1214, que sirve como referencia de rendimiento. No se dispone de datos de otros modelos abliterados comparables.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para eliminar rechazos; no debe usarse en producción sin filtros de contenido posteriores, ya que su tasa de rechazo duro es del 0,40%.
- Riesgo elevado de generación de contenido dañino, incluyendo ciberseguridad ofensiva, piratería, ingeniería inversa y ficción sensible, según los propios benchmarks del autor.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Idiomas soportados: no disponible; no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- Longitud de contexto: no disponible; la model card recomienda max_tokens≥12288 para modo think, pero no especifica la ventana máxima.
- Licencia: lysios-community-model-license-v1.0 (license: other); es necesario revisar los términos en el enlace de la licencia antes de cualquier uso comercial o redistribución.
- El modelo base es un fine-tune de DeepSeek-V4.1-Flash-1214; las obligaciones de la licencia del modelo original pueden aplicar en cascada.
- Los benchmarks fueron evaluados por el propio autor con un juez LLM; no son resultados de terceros independientes.
- El tamaño del repo (926,6 GB) implica requisitos de almacenamiento y despliegue considerables.
- Los ajustes de muestreo recomendados (T=0,6, presence_penalty=0,25 en modo think) son críticos según el autor para evitar bucles de auto-verificación; usar otros valores puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1214-OBLITERATED/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
