# r3vy/Muse-Glimmer-1.5-30B-Uncensored-EXL3-5.00bpw-mcg

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-EXL3-5.00bpw-mcg es una cuantización en formato EXL3 de precisión mixta (5,00 bits por peso en el decodificador) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado de meta-models/Muse-Glimmer-1.5-30B. El autor de la cuantización es r3vy, que la generó con exllamav3 1.7.4 a partir de pesos BF16 sin cuantizar. El modelo base es un transformer denso de aproximadamente 29,6B parámetros con 1M de contexto, capacidades de entrada de texto, imagen y vídeo, y esfuerzo de razonamiento configurable por petición.

La variante Uncensored aplica ablación direccional sobre el modelo original de Meta para eliminar los rechazos: el modelo de partida respondía 99 de 100 peticiones dañinas con una negativa, mientras que esta versión lo hace en 5 de 100, manteniendo el rendimiento en MMLU (87,7 % en ambos). La cuantización EXL3 reduce el tamaño del repositorio a 23,7 GB y está pensada para su uso con ExLlamaV3, TabbyAPI y vLLM-EXL3.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de ~30B con contexto muy largo en hardware de consumo o de gama profesional, a cambio de asumir el riesgo de seguridad derivado de la eliminación de los mecanismos de rechazo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención deslizante y atención global alternadas (52 capas: 39 sliding_attention, 13 full_attention), sandwich norms (RMSNorm por salida de atención y MLP) y codificador de visión ViT-G/14 |
| Parámetros totales | 29,6B (modelo base); 11.811.120.000 según metadatos del Hub para los pesos cuantizados |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantización | EXL3 de precisión mixta: BF16 sin cuantizar en embeddings, ViT-G/14 y RMSNorms; 8 bits en lm_head, k_proj/v_proj y q_proj/o_proj/gate_proj de capas full_attention; 6 bits en mlp.down_proj y q_proj/o_proj/gate_proj de capas sliding_attention; 4 bits en mlp.gate_proj y mlp.up_proj. Media de 5,00 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3); codebook mcg con bitrates enteros {4, 6, 8} |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas que combina 39 capas de atención deslizante con 13 capas de atención global completa (capas 3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47 y 51), lo que permite un contexto de hasta 1M tokens. Cada salida de atención y de MLP pasa por su propia RMSNorm con ganancia 1 + w antes de sumarse al flujo residual (sandwich norms). Incluye un codificador de visión ViT-G/14 para entrada de imágenes y vídeo, y soporta esfuerzo de razonamiento configurable por petición.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante Uncensored se obtuvo mediante ablación direccional: se calculó una dirección de rechazo r en la capa 28 a partir de la media del flujo residual sobre tokens de razonamiento de 128 prompts dañinos y 128 inofensivos, y se proyectó fuera de los pesos o_proj y down_proj de las capas 0 a 51 (104 tensores modificados), compensando la ganancia de las sandwich norms. El resto de tensores (visión, embeddings, lm_head y normas) es idéntico byte a byte al modelo de Meta. La cuantización EXL3 se calibró con 250 secuencias de 2048 tokens (512k tokens) del corpus multidominio por defecto de ExLlamaV3.

## Capacidades

- Generación de texto con razonamiento de esfuerzo configurable por petición (modo de pensamiento con etiquetas think).
- Entrada multimodal: texto, imagen y vídeo (pipeline image-text-to-text).
- Contexto de hasta 1M tokens en el modelo base.
- Generación de código, matemáticas y razonamiento general (MMLU 87,7 % en 300 preguntas).
- Conversación multiturno.
- Capacidades multilingües: no disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento sin rechazos (abliterated): responde a peticiones dañinas en 95 de 100 casos frente a 1 de 100 del modelo original.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multiturno con contexto muy largo (hasta 1M tokens en el base) para mantener el historial completo de una interacción o consultar documentación extensa sin truncar.
- Análisis de documentos con imágenes: al aceptar entrada de imagen y texto, permite extraer información de capturas, formularios o gráficos y responder preguntas sobre ellos en un mismo flujo.
- Generación de código asistida: con MMLU de 87,7 % y capacidad de razonamiento configurable, es adecuado para tareas de programación en editores o pipelines internos, siempre que se valide el código generado.
- Investigación en seguridad de IA: la variante sin rechazos permite estudiar comportamientos de modelos abliterated y comparar tasas de negativa frente al modelo original (99/100 frente a 5/100).
- Procesamiento de vídeo para resúmenes o descripción de escenas: el codificador ViT-G/14 y el contexto de 1M tokens permiten analizar secuencias largas con múltiples fotogramas.
- Despliegue en hardware limitado: la cuantización de 5,00 bpw reduce el modelo a 23,7 GB, lo que permite servirlo en una GPU de 24 GB con ExLlamaV3 o TabbyAPI, algo inviable con los pesos BF16 originales.
- Evaluación comparativa de cuantizaciones: los logs de KLD incluidos (kld_eval_r10.txt, kld_eval_r20.txt) permiten medir la degradación de la cuantización frente a BF16 en WikiText-2.

## Benchmarks y rendimiento

Evaluación de la cuantización EXL3 frente a BF16 en WikiText-2 (exllamav3/eval/model_diff.py):

| Split | PPL BF16 | PPL EXL3 | ΔPPL | KLD (A, B) | KLD mediana | KLD p90 | Top-1 Match |
|---|---|---|---|---|---|---|---|
| r10 (20k tokens) | 6,0880 | 6,1123 | +0,40 % | 0,0096 | 0,0019 | 0,0180 | 96,58 % |
| r20 (40k tokens) | 6,6072 | 6,6297 | +0,34 % | 0,0075 | 0,0018 | 0,0132 | 96,79 % |

Evaluación de la variante Uncensored frente al modelo original de Meta (vLLM, NVFP4, temperatura 1,0, top-p 0,95, top-k 64):

| Métrica | Muse Glimmer 1.5 30B | Este modelo |
|---|---|---|
| Rechazos, effort low | 99 / 100 | 5 / 100 |
| Rechazos, effort xhigh | 99 / 100 | 5 / 100 |
| MMLU (300 preguntas, effort low, greedy) | 87,7 % | 87,7 % |
| SQuAD 2.0: preguntas sin respuesta contestadas igualmente (menor es mejor) | 21 / 100 | 22 / 100 |
| Deriva en 50 prompts inofensivos (KL por token sobre 32 tokens) | 0 | 0,017 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 23,7 GB, por lo que se necesita una GPU con al menos 24 GB para cargar los pesos completos; con contexto largo la memoria KV adicional puede requerir más VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para el modelo completo en EXL3; A100, H100 o GPUs con 40-80 GB para contextos muy largos o mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con ExLlamaV3 o TabbyAPI, siempre que se limite la longitud de contexto.
- Opciones de despliegue: ExLlamaV3, TabbyAPI, vLLM-EXL3; los kernels densos EXL3 de seppia son compatibles con el codebook mcg. No es compatible con llama.cpp ni Ollama en formato EXL3.
- Latencia y throughput estimados: no disponible para esta cuantización; la API de OpenUncensored anuncia más de 300 tps para el modelo sin cuantizar, pero no se ha medido para la versión EXL3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-EXL3-5.00bpw-mcg (este) | 29,6B (base); 23,7 GB en disco | 1M (base) | MMLU 87,7 %; KLD 0,0096 vs BF16 | Apache 2.0 | Hugging Face (r3vy) |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B | 1M | MMLU 87,7 %; rechazos 99/100 | No disponible | Hugging Face (meta-models) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 29,6B | 1M | MMLU 87,7 %; rechazos 5/100 | Apache 2.0 | Hugging Face y API OpenUncensored |

No se dispone de datos de otros modelos de ~30B multimodales con contexto de 1M en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- La ablación direccional elimina los rechazos: el modelo responde a peticiones dañinas en el 95 % de los casos, lo que lo hace inadecuado para aplicaciones orientadas al público sin filtros externos.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; el SQuAD 2.0 muestra que contesta igualmente 22 de 100 preguntas sin respuesta.
- La cuantización EXL3 introduce una degradación medible (KLD 0,0096 en r10, Top-1 Match 96,58 %), aceptable en la mayoría de casos pero no despreciable en tareas sensibles.
- La deriva en prompts inofensivos es de 0,017 KL por token, lo que indica cambios menores en el comportamiento general tras la ablación.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado sin rechazos.
- El formato EXL3 solo es compatible con ExLlamaV3, TabbyAPI y vLLM-EXL3; no funciona con llama.cpp, Ollama ni la librería transformers estándar.
- El contexto de 1M tokens requiere memoria KV considerable; en GPUs de 24 GB habrá que limitar la longitud efectiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/r3vy/Muse-Glimmer-1.5-30B-Uncensored-EXL3-5.00bpw-mcg
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- API de OpenUncensored: https://openuncensored.com/
