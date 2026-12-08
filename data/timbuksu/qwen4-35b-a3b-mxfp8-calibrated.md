# timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated

## Resumen

Qwen4-35B-A3B-MXFP8-Calibrated es una cuantización de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario timbuksu en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión a formato MXFP8 (FP8 E4M3 con escalas E8M0 por bloque de 32 elementos) mediante GPTQ con información de segundo orden (matrices de Hessian), orientada a reducir el peso en memoria y acelerar la inferencia en hardware Blackwell sin degradar significativamente la calidad respecto al profesor en BF16.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text), según indican los tags y el pipeline declarado. El repositorio safetensors reporta 56.823.261.863 parámetros totales y un tamaño de 63,3 GB, aunque la nomenclatura del modelo sugiere 35B de parámetros con 3B activos por token. Esta discrepancia entre el nombre comercial y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que documenta una técnica de cuantización calibrada (Hessian-GPTQ con búsqueda óptima de exponentes E8M0) aplicada a un MoE multimodal, con dos ramas modulares que permiten elegir entre equilibrio memoria/calidad o máxima fidelidad en las proyecciones densas. Es un ejemplo de cómo se está abordando la compresión de modelos MoE grandes para hardware de consumo y estaciones de trabajo Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención dispersa QSA, GDN y tabla PLE; multimodal image-text-to-text |
| Parametros totales | 56.823.261.863 (según safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (E4M3 + escalas E8M0 por bloque de 32), FP8_E4M3_GLOBAL para tabla PLE, BF16 en capas seleccionadas |
| Idiomas soportados | no disponible (el corpus de calibración incluye inglés, código multilingüe, razonamiento STEM, prosa técnica larga, function calling y chino/CJK) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato ModelOpt MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa en las capas 0 a 39, atención dispersa QSA (con proyecciones k/v cuantizadas a FP8) y una tabla de embeddings por capa (PLE) en FP8_E4M3_GLOBAL de 19,07 GiB. Incluye además componentes de visión y MTP (multi-token prediction), según la tabla de ramas del repositorio. La cuantización no reentrena el modelo: aplica GPTQ secuencial capa por capa (L0–L39) propagando las salidas cuantizadas de los expertos enrutados para que las capas posteriores se adapten al error acumulado.

El proceso de calibración usa un corpus de 1.048.576 tokens en 384 secuencias con cuatro buckets de longitud (32×8192, 96×4096, 128×2048, 128×1024), compuesto por chat general en inglés (30,2%), código multilingüe (29,6%), razonamiento STEM/CoT (21,3%), prosa técnica de contexto largo (10,1%), function calling multi-turno (6,7%) y razonamiento en chino/CJK (2,1%). Cada secuencia se renderiza con la plantilla de chat nativa del modelo base, con esfuerzos de razonamiento xhigh/high/low (~75% en modo thinking) y off (~25%). El algoritmo combina Cholesky GPTQ por bloques de 32 con búsqueda óptima del exponente E8M0 por fila y bloque, minimizando la pérdida cuadrática intra-bloque del Hessian. Se aplica contracción empírico-bayesiana del Hessian de cada experto hacia el Hessian agrupado de la capa (tau=32), con 10.237 de 10.240 expertos observados directamente y 3 regularizados por el prior agrupado.

La reducción media de pérdida de Hessian por capa frente a RTN MXFP8 es de -62,58% en gate_proj, -61,95% en up_proj y -35,28% en down_proj. Las escalas KV de QSA se calibran como absmax/448 sobre las 10 capas QSA a lo largo de la pasada completa de 1,05M tokens.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (xhigh, high, low, off), incluyendo modo thinking con etiquetas think nativas.
- Generación y comprensión de código multilingüe, con calibración específica sobre datasets de código.
- Razonamiento matemático y STEM con cadenas de pensamiento (CoT).
- Capacidades multimodales image-text-to-text (pipeline declarado en Hugging Face).
- Soporte de function calling y tool calling con etiquetas tool_call nativas (459 pares en el corpus de calibración).
- Razonamiento multi-paso y uso en agentes, gracias a la plantilla nativa de tool calling.
- Procesamiento de contexto largo (la calibración incluye secuencias de hasta 8.192 tokens y prosa técnica larga).
- Capacidades multilingües parciales: inglés, chino/CJK y código multilingüe aparecen en el corpus de calibración, aunque no se declara una lista oficial de idiomas.

## Casos de uso

- Generación de código en producción: el modelo soporta tool calling nativo y puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests, aprovechando la calibración específica sobre CodeFeedback y Magicoder.
- Asistentes de razonamiento STEM: con modos de esfuerzo xhigh/high y calibración sobre OpenThoughts, es adecuado para resolución de problemas matemáticos y explicaciones paso a paso en entornos educativos o de investigación.
- Agentes autónomos multi-paso: la plantilla nativa de tool calling y el modo thinking permiten construir agentes que planifican, invocan funciones y verifican resultados en flujos de automatización.
- Atención al cliente automatizada: el modelo base es multimodal y soporta conversaciones multi-turno; la calibración incluye chat general y function calling, lo que facilita integrar consultas a sistemas internos.
- Análisis de documentos técnicos largos: la calibración con prosa técnica de arXiv y secuencias de 8K tokens lo hace apto para resumir papers, extraer tablas o responder preguntas sobre documentación extensa.
- Procesamiento de imágenes con texto asociado: al ser image-text-to-text, puede emplearse para descripción de imágenes, extracción de información de capturas o moderación de contenido visual con contexto textual.
- Despliegue en estaciones de trabajo Blackwell: al estar cuantizado a MXFP8 con formato ModelOpt, está pensado para inferencia eficiente en GPUs SM120 (RTX PRO 6000 Blackwell) reduciendo el peso frente a BF16.

## Benchmarks y rendimiento

La model card proporciona una evaluación de calidad frente al profesor exacto en BF16 sobre un panel held-out de 65.536 tokens y 6 dominios, con divergencia KL de vocabulario completo (248.320), acuerdo Top-1% y perplejidad, medida en una NVIDIA RTX PRO 6000 Blackwell (SM120) con aritmética W8A8 MXFP8.

| Metrica | RTN MXFP8 (eidonix) | main (calibrado) | bf16-dense (calibrado + densas BF16) |
|---|---|---|---|
| KLD media 6 dominios | 0,15482 | 0,14348 (-7,3%) | 0,12957 (-16,3%) |
| KLD mediana 6 dominios | 0,00999 | 0,00834 (-16,5%) | 0,00638 (-36,1%) |
| KLD P95 6 dominios | 0,6112 | 0,5616 (-8,1%) | 0,4931 (-19,3%) |
| Top-1% 6 dominios | 90,52% | 91,05% (+0,53 pp) | 91,74% (+1,22 pp) |
| WikiText-2 KLD media | 0,04546 | 0,04302 (-5,4%) | 0,03531 (-22,3%) |
| WikiText-2 mediana KLD / Top-1% | 0,01447 / 91,85% | 0,01264 / 92,24% | 0,00987 / 92,92% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,3 GB en safetensors; la inferencia en MXFP8 requiere aproximadamente esa cifra más overhead de activaciones y caché KV, por lo que se recomienda al menos 80 GB de VRAM para el conjunto completo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120) es la plataforma de referencia usada para la evaluación; también cabría en A100 80GB o H100 80GB si el runtime soporta MXFP8, aunque la aritmética MXFP8 nativa está optimizada para Blackwell.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB en su forma actual; requeriría cuantizaciones adicionales (por ejemplo, GGUF de menor precisión) no publicadas en este repositorio.
- Opciones de despliegue: formato ModelOpt MIXED_PRECISION, pensado para runtimes que soporten MXFP8 y las recetas hyperflare_recipes; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD media 6 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP8-Calibrated (main) | 56,8B (según safetensors) | no disponible | 0,14348 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-MXFP8-Calibrated (bf16-dense) | 56,8B (según safetensors) | no disponible | 0,12957 | apache-2.0 | Hugging Face |
| eidonix/Qwen4-35B-A3B-MXFP8 (RTN) | no disponible | no disponible | 0,15482 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16, profesor) | 56,8B (según safetensors) | no disponible | referencia (0) | apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a la cuantización RTN de referencia; no se dispone de datos de otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo entrenado: hereda los sesgos y limitaciones del modelo base Qwen4-35B-A3B, que no se detallan en la información disponible.
- Riesgo de alucinación inherente al modelo base; la cuantización introduce además una divergencia medible respecto al profesor (KLD media de 0,14348 en la rama main), que puede afectar a tareas sensibles a la fidelidad de la distribución.
- La discrepancia entre el nombre comercial (35B-A3B) y el recuento real de safetensors (56,8B) puede llevar a errores de planificación de memoria; conviene verificar el tamaño efectivo antes de desplegar.
- El repositorio no declara una lista oficial de idiomas soportados; el multilingüismo está respaldado solo por la composición del corpus de calibración.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base y de los datasets de calibración por posibles restricciones adicionales.
- El formato ModelOpt MIXED_PRECISION y la aritmética MXFP8 requieren runtimes específicos; no se garantiza compatibilidad con herramientas estándar como llama.cpp u Ollama.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de su calidad o estabilidad.
- La evaluación se realizó en una única GPU (RTX PRO 6000 Blackwell); el rendimiento en otras plataformas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-Calibrated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama FLARE gb202-cal: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE/tree/gb202-cal
- Rama WARMIND DUO gb202-cal: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE/tree/gb202-cal
- Rama FLARE gb202-bf16dense-cal: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-FLARE/tree/gb202-bf16dense-cal
- Rama WARMIND DUO gb202-bf16dense-cal: https://huggingface.co/timbuksu/Qwen4-35B-A3B-MXFP8-WARMIND-DUO-FLARE/tree/gb202-bf16dense-cal
- Cuantización RTN de referencia: https://huggingface.co/eidonix/Qwen4-35B-A3B-MXFP8
