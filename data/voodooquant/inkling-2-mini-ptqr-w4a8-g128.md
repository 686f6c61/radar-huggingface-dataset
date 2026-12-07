# voodooquant/Inkling-2-Mini-PTQR-W4A8-G128

## Resumen

Inkling-2-Mini-PTQR-W4A8-G128 es una cuantización post-entrenamiento del modelo multimodal Inkling-2-Mini desarrollado originalmente por Thinking Machines Lab. El autor de esta versión es voodooquant, que aplica una técnica propia denominada PTQR (post-training quantization with rounding-dither retraining) para comprimir los pesos del modelo a INT4 con activaciones INT8, manteniendo el codificador visual en INT8. El checkpoint resultante ocupa 14,94 GB repartidos en cuatro shards de safetensors, frente a los aproximadamente 53 GB que ocuparían los pesos en BF16 para 26.779 millones de parámetros.

El modelo base es un transformer con arquitectura MoE (mixture of experts) de 24 capas de decodificador que reutiliza las 12 capas centrales tres veces con pesos compartidos, lo que da lugar a 48 aplicaciones de capa por token. Las capas de feed-forward dispersas enrutan cada token a ocho expertos. El límite de contexto probado es de 262.144 tokens, lo que lo sitúa en la categoría de modelos de contexto largo con capacidades de imagen y texto.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones W4A8 documentadas y reproducibles orientadas específicamente a GPUs AMD MI100 con ROCm, mediante un fork de vLLM y de AITER mantenido por el autor. No es un modelo nuevo, sino una receta de despliegue eficiente para hardware AMD de gama de centro de datos, con decodificación especulativa opcional mediante un drafter DSpark INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 24 capas de decodificador y reutilización de las 12 capas centrales (48 aplicaciones por token) |
| Parámetros totales | 26.779.413.632 (26,78 mil millones) |
| Parámetros activos | No disponible (routing a 8 expertos por token; el número de parámetros activos no se especifica) |
| Longitud de contexto | 262.144 tokens (límite probado) |
| Tipos de cuantización | W4A8: pesos INT4 empaquetados, activaciones INT8, tamaño de grupo 128; codificador visual en INT8 (141 matrices de proyección) con escalas de grupo FP16; embeddings, normalizaciones y sesgos en FP16; KV cache INT8 con grupos de escala de 128 elementos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuatro shards, 14,94 GB en total), con tokenizer, chat template y procesador de imágenes incluidos |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con 24 capas de decodificador. La innovación estructural clave es que las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa efectivas. Las capas de feed-forward dispersas aplican routing a ocho expertos por token. Se trata de un modelo multimodal que acepta texto e imágenes y genera texto, con un codificador visual integrado.

Sobre el entrenamiento original no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí está documentado es el proceso de cuantización PTQR: se ajustan los pesos y las escalas de grupo contra las salidas del profesor sobre activaciones de calibración, y el dithering de redondeo explora opciones de redondeo vecinas durante el entrenamiento. Los códigos y escalas exportados son exactamente los usados en inferencia. Las proyecciones del codificador visual se ajustaron contra el profesor visual BF16 original usando 48 imágenes de entrenamiento y 12 de validación. El checkpoint incluye además un drafter DSpark INT8 para decodificación especulativa, servido como modelo separado.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Procesamiento de imágenes y texto (pipeline image-text-to-text): acepta entradas visuales y genera respuestas textuales.
- Razonamiento y generación de código: no se documentan capacidades específicas ni benchmarks en la información disponible.
- Tool calling y function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponibles; el modelo no declara idiomas soportados.
- Decodificación especulativa: soportada mediante el drafter DSpark INT8 (modelo separado), que acelera la generación al proponer tokens candidatos.
- Modo thinking: la model card no menciona etiquetas think ni modo de razonamiento extendido.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el contexto de 262.144 tokens permite analizar informes, contratos o expedientes completos que incluyan figuras, tablas escaneadas y texto, manteniendo la coherencia a lo largo de decenas de miles de tokens.
- Análisis de imágenes en pipelines de investigación: el codificador visual en INT8 con escalas FP16 permite clasificar, describir o extraer información de imágenes dentro de flujos automatizados, con menor huella de memoria que el modelo en BF16.
- Despliegue en infraestructura AMD MI100 existente: organizaciones con GPUs MI100 y ROCm pueden servir el modelo mediante el fork de vLLM del autor, aprovechando la cuantización W4A8 para reducir el número de tarjetas necesarias frente a BF16.
- Asistente conversacional de contexto largo: atención al cliente o soporte técnico donde el historial de la conversación y la documentación de referencia superan con creces la ventana típica de 8K-32K tokens.
- Generación aumentada por recuperación (RAG) con contexto masivo: al poder insertar muchos fragmentos recuperados en un solo prompt, se reducen las llamadas al modelo y se simplifica la orquestación.
- Evaluación comparativa de cuantizaciones: investigadores que estudien el impacto de W4A8 con PTQR frente a BF16 pueden reproducir la receta con los scripts incluidos (`ptqr_inkling2.py` y `ptqr_inkling2mini_vision.py`) y consultar el registro de medidas en `surface_experiments_ledger.jsonl`.
- Decodificación especulativa en producción: el par target + drafter DSpark INT8 permite reducir la latencia de generación en cargas interactivas, siempre sobre el stack AMD/ROCm documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo base en BF16. El autor remite a `docs/recipes/surface_experiments_ledger.jsonl` del fork para las mediciones registradas, pero esos datos no se recogen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 14,94 GB en safetensors; con overhead de KV cache INT8 (grupos de 128 elementos), activaciones y buffers de runtime, se recomienda al menos 24 GB por instancia para contexto moderado y bastante más para aprovechar los 262.144 tokens.
- GPU recomendadas: AMD MI100 (plataforma validada por el autor, con receta de cuatro tarjetas). No se documenta soporte validado para otras GPUs.
- GPU de consumo: no se documenta compatibilidad con GPUs consumer (RTX 4090, etc.); la receta está atada a ROCm y a los forks de vLLM y AITER del autor.
- Opciones de despliegue: fork de vLLM `curvedinf/int8-vllm` (revisión probada `4e51068a8d31f2fb71f07abda0ac558abea7a98e`) con fork de AITER `curvedinf/int8-aiter` (revisión `a4968c8ce7ebaf2526efa3a1faa08a7219e649e8`), mediante el script `scripts/serve_recipe_inkling2mini.sh`. El método de cuantización en runtime es `inkling2_ptqr`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con el drafter DSpark INT8 está pensada para mejorar la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PTQR-W4A8-G128 (esta ficha) | 26,78 mil millones | 262.144 tokens | W4A8, grupo 128 | Apache 2.0 | Hugging Face, runtime vLLM fork AMD |
| thinkingmachines/Inkling-2-Mini (base) | 26,78 mil millones | 262.144 tokens (según model card del quant) | BF16 (presumiblemente) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-DSpark-INT8-PTQR (drafter) | No disponible | No disponible | INT8 | Apache 2.0 | Hugging Face, se usa junto al target |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con modelos de otras familias. La comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- La cuantización W4A8 introduce pérdida de precisión frente a BF16; el autor no publica métricas de degradación en la información disponible, por lo que conviene validar la calidad en la tarea concreta antes de producción.
- El stack de despliegue está atado a forks específicos de vLLM y AITER y a revisiones concretas; actualizar cualquiera de las dependencias puede romper la receta.
- La plataforma validada es AMD MI100 con ROCm; no hay evidencia de funcionamiento en GPUs NVIDIA u otras AMD.
- El límite de contexto de 262.144 tokens es el "probado"; no se garantiza calidad equivalente en todo el rango.
- No se declaran idiomas soportados, por lo que el rendimiento multilingüe (incluido el castellano) es incierto.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta cuantización dependen de los términos del upstream; conviene revisar el LICENSE del repositorio.
- El número de descargas (59) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.
- El repositorio tiene `inference: false` en los metadatos, lo que refleja que no se sirve directamente en la infraestructura de Hugging Face y requiere el runtime propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voodooquant/Inkling-2-Mini-PTQR-W4A8-G128
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint fuente del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/b85c3cfa615fc413cc9af3379f491b963f3b586a
- Drafter DSpark INT8 PTQR: https://huggingface.co/voodooquant/Inkling-2-Mini-DSpark-INT8-PTQR
- Fork de vLLM: https://github.com/curvedinf/int8-vllm
- Fork de AITER: https://github.com/curvedinf/int8-aiter
- Licencia del repositorio: https://huggingface.co/voodooquant/Inkling-2-Mini-PTQR-W4A8-G128/blob/main/LICENSE
