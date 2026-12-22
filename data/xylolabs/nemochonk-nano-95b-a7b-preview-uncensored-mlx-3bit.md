# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantización en 3 bits (formato MLX) del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, a su vez una versión "abliterated" en dos pasadas del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), desarrollado por Mistral AI en colaboración con NVIDIA dentro de la Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 95,2B parámetros totales y 6,7B parámetros activos, con una ventana de contexto de 1M de tokens y entrada multimodal de texto e imagen.

El modelo resuelve el problema de servir capacidad de frontera con una huella de GPU reducida: al activar solo 6,7B parámetros por token, puede ejecutarse en una única GPU H100 o H200, y esta variante cuantizada en 3 bits reduce el peso del repositorio a 48,16 GB, pensada para Apple Silicon mediante MLX. La versión Uncensored elimina los mecanismos de rechazo mediante abliteration, lo que la hace relevante para aplicaciones que requieren respuestas sin filtros de seguridad del proveedor, a costa de una ligera pérdida de rendimiento medible frente al modelo base.

Esta ficha se centra en la variante MLX-3bit publicada por Xylolabs; los datos de arquitectura, entrenamiento y capacidades provienen del modelo base Mistral 5 Nano Preview, ya que la model card de la cuantización no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Mistral Large 5 / NemoChonk |
| Parametros totales | 95,2B (95B según el nombre del modelo) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit MLX (3-bit + 8-bit, 3,85 bpw), pesos de visión en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (según la model card del base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors (MLX), tokenizer tekken.json, loader mlx_mistral_large5.py |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95,2B parámetros totales y 6,7B activos por token, con tokenizer n4-v6 de aproximadamente 262k de vocabulario y precisión nativa MXFP4. Es el primer modelo preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. Soporta entrada de texto e imagen y salida de texto, con un esfuerzo de razonamiento configurable (low, high, max; por defecto high).

La variante Uncensored se obtuvo mediante abliteration de rechazo en dos pasadas sobre el modelo base (referencia de commit `b53157c9e7`). La cuantización MLX-3bit aplica 3 bits a los pesos principales con una precisión media de 3,85 bits por peso y mantiene los pesos de visión en BF16, alcanzando un tamaño de repositorio de 48,16 GB. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto, razonamiento y matemáticas con esfuerzo de razonamiento ajustable (low, high, max).
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agénticas extendidas.
- Capacidades multilingües en aproximadamente 50 idiomas.
- Generación de código y resumen, según los usos previstos declarados por el autor del base.
- Etiquetas think para razonamiento estructurado, con cierre de bloque de pensamiento en la evaluación reportada.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales muy largos gracias a su ventana de 1M de tokens, manteniendo el coste de inferencia bajo por sus 6,7B parámetros activos.
- Generación de código en producción: adecuado para copilotos y pipelines de revisión de código en entornos de alta concurrencia, ya que el coste por token es reducido al activar solo 6,7B parámetros.
- Resumen y análisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens caben en una única pasada sin truncado ni técnicas de recuperación.
- Flujos agénticos de varios pasos: la combinación de contexto de 1M tokens y razonamiento configurable permite mantener estado de tareas largas y decidir cuándo emplear esfuerzo high o max.
- Procesamiento de documentos con imágenes: al aceptar imagen y texto, sirve para extracción de información de capturas, escaneos o gráficos combinados con texto.
- Traducción multilingüe: con aproximadamente 50 idiomas soportados, puede emplearse en traducción y localización de contenido a escala.
- Investigación y ajuste fino local en Apple Silicon: la variante MLX-3bit con loader propio permite ejecutar y experimentar con un modelo de frontera en hardware de Apple.
- Aplicaciones que requieren respuestas sin filtros de rechazo: la abliteration elimina los mecanismos de negativa, útil en investigación de seguridad o generación creativa sin restricciones del proveedor.

## Benchmarks y rendimiento

Calidad de la cuantización MLX-3bit frente al modelo nativo mistralai/NemoChonk-Nano-95B-A7B-Preview (160×512 tokens, incluyendo el desplazamiento por abliteration):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 3,85 | 0,07734 | 0,07160 | 0,06119 | 0,09922 | 89,11% | 7/7 |

Capacidad frente al base, evaluada en GGUF MXFP4_MOE con llama.cpp, decodificación greedy (temperature=0), reasoning_effort="low", thinking cerrado y max_length=8192:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 48,16 GB de pesos en la cuantización MLX-3bit, más overhead de contexto KV; el modelo base en precisión nativa MXFP4/FP8 está pensado para una única H100 o H200.
- GPU recomendadas: 1x H100 o 1x H200 para el modelo base; la variante MLX está orientada a Apple Silicon con Metal.
- Cabe en GPU de consumo: no disponible para esta cuantización; el tamaño de 48 GB supera la VRAM de GPUs de consumo habituales (RTX 4090 de 24 GB).
- Opciones de despliegue: MLX (con el loader incluido mlx_mistral_large5.py, ya que el soporte upstream de mlx-lm para mistral_large5 está pendiente); llama.cpp para la variante GGUF MXFP4_MOE evaluada; vLLM, Ollama o TGI no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit | 95,2B totales / 6,7B activos | 1M tokens | MMLU 81,61%, GSM8K 92,65% (strict) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (MLX, 263 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | MMLU 83,43%, GSM8K 93,86% (strict) | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B totales / 6,7B activos | 1M tokens | No disponible en la información | Mistral 5 Ecosystem Open-Weight License | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration introduce pérdida de rendimiento medible frente al base: -1,82 pp en MMLU, -9,78 pp en GSM8K flex y -0,68 pp en ARC-Challenge.
- Al eliminar los mecanismos de rechazo, el modelo puede generar contenido inapropiado, dañino o no seguro sin filtros; requiere moderación adicional en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; el autor del base advierte que no está diseñado para diagnóstico médico, asesoría legal ni decisiones de alto riesgo sin revisión humana.
- La cuantización a 3 bits degrada la fidelidad frente al modelo nativo (Mean KL 0,07734, Top-1 89,11%), con mayor deriva en texto fuera de dominio (Held KL 0,09922).
- El soporte upstream de mlx-lm para mistral_large5 está pendiente; el despliegue depende del loader incluido en el repositorio.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; es necesario revisar LICENSE.md para condiciones de uso comercial.
- Idiomas soportados no disponibles a nivel de esta ficha (aproximadamente 50 según el base); no se detalla cobertura por idioma.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
