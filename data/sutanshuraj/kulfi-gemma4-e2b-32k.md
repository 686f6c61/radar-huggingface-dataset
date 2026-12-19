# SutanshuRaj/Kulfi-Gemma4-E2B-32K

## Resumen

Kulfi-Gemma4-E2B-32K es un fine-tune de investigación de `google/gemma-4-E2B` desarrollado por SutanshuRaj, orientado a extender y evaluar el rendimiento en contexto largo (32K tokens) sin modificar la codificación posicional original del modelo base. Se trata del brazo de control con RoPE intacto (denominado B-RoPE en el paper asociado) de un estudio comparativo sobre capas globales libres de posición en arquitecturas híbridas con KV-cache.

El ajuste se realizó sobre 1.500 millones de tokens de documentos largos durante 2.862 pasos a 32.768 tokens de contexto, con atención enmascarada por documento y una mezcla derivada de ProLong. El resultado principal es una puntuación de 99,70 en ranked RULER a 32K y una pérdida de 1,4532 en posiciones 16K-32K sobre libros y código reservados.

Es relevante porque publica baselines controlados y reproducibles para comparar afirmaciones sobre contexto largo en modelos híbridos, y porque redistribuye los pesos bajo licencia Apache 2.0. No es un modelo afinado para chat ni incluye las partes de visión o audio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (`gemma4_text`), con RoPE sin modificar; el paper lo describe como híbrido con KV-cache |
| Parametros totales | 4.628.569.379 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (entrenamiento y evaluación a 32K) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B` (revisión `d29ff6b`) y conserva su codificación posicional RoPE sin cambios. El paper de referencia lo clasifica como un híbrido con KV-cache en el que este brazo actúa como control B-RoPE frente a una variante con capas globales libres de posición. El repositorio contiene únicamente la parte textual del modelo base: no incluye componentes de visión ni de audio.

El fine-tune se ejecutó durante 2.862 pasos a 32.768 tokens, con tasa de aprendizaje 3e-6, 200 pasos de warmup, optimizador AdamW y atención enmascarada por documento. Los datos provienen de una mezcla de documentos largos derivada de ProLong, con un total de 1.500 millones de tokens. No se documenta RLHF, DPO ni ajuste de instrucciones; el autor indica explícitamente que no está afinado para chat.

## Capacidades

- Generación de texto en inglés sobre entradas de hasta 32K tokens.
- Modelado de documentos largos con atención enmascarada por documento durante el entrenamiento.
- Recuperación evaluada mediante ranking (ranked RULER), no mediante generación.
- Copia y seguimiento de información en posiciones intermedias (16K-32K) con pérdida de 1,4532 en libros y código reservados.
- No dispone de modo de razonamiento explícito, tool calling, function calling ni capacidades de agente documentadas.
- No incluye visión, audio ni multimodalidad (el repositorio solo contiene el modelo de texto).
- Capacidad multilingüe limitada al inglés según los metadatos.

## Casos de uso

- Evaluación de baselines de contexto largo: usar este checkpoint como referencia control (RoPE intacto) al comparar variantes con capas globales libres de posición en benchmarks tipo RULER a 32K.
- Investigación sobre codificación posicional: analizar el efecto de mantener RoPE sin cambios frente a modificaciones arquitectónicas en modelos híbridos con KV-cache, con métricas reproducibles de pérdida y ranking.
- Procesamiento de documentos largos en inglés: resumen o extracción sobre libros, informes o código de hasta 32K tokens, aprovechando el ajuste específico en ventanas 16K-32K.
- Estudio de degradación a contextos mayores: el autor documenta que este brazo pierde capacidad de copia a 127K (pérdida de copia de 0,216 a 1,66), lo que lo convierte en un punto de comparación útil para analizar extrapolación posicional.
- Reproducción académica: replicar los experimentos del preprint sobre baselines justos en contexto largo usando los pesos y la configuración publicados.
- Análisis de código en ventanas largas: el modelo fue ajustado con mezcla que incluye código y evaluado en pérdida sobre código reservado en posiciones 16K-32K.
- Base para fine-tunes posteriores de dominio: al ser Apache 2.0 y estar en formato `transformers`, puede servir como punto de partida para ajustes específicos en inglés con contexto largo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Ranked RULER a 32K | 99,70 | Orden de datos 2 (el liberado); el otro orden retenido obtuvo 99,48 |
| Pérdida en libros y código reservados (posiciones 16K-32K) | 1,4532 | Igual para ambos órdenes de datos |
| Pérdida de copia a 127K | 0,216 a 1,66 | Degradación tras el fine-tune; el brazo libre de posición se mantiene cerca de su valor inicial |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos (4.628.569.379 parámetros), más memoria para KV-cache a 32K tokens y activaciones; el tamaño del repositorio es de 9,3 GB.
- GPU recomendadas: no disponibles en la documentación del autor. Por tamaño de pesos, encaja en GPU con 16 GB o más en bfloat16 (por ejemplo, RTX 4080/4090, A10, L4) y en A100/H100 con margen amplio para contexto completo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM en bfloat16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque el autor no publica recetas de cuantización.
- Opciones de despliegue: `transformers` (documentado por el autor con `AutoModelForCausalLM` y `AutoTokenizer`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kulfi-Gemma4-E2B-32K | 4.628.569.379 | 32K | Ranked RULER 32K: 99,70; pérdida 16K-32K: 1,4532 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-4-E2B (base) | ~4,6B (según base del fine-tune) | no disponible | no disponible en la información proporcionada | Apache 2.0 (según el autor) | Hugging Face |
| Brazo libre de posición del estudio | no disponible | 32K en la comparación | Se mantiene cerca del valor inicial en copia a 127K | no disponible | No incluido en esta release |

No hay datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (por ejemplo, otros fine-tunes de contexto largo de tamaño similar).

## Limitaciones y advertencias

- Es un fine-tune de investigación, no un modelo afinado para chat; no debe usarse como asistente conversacional sin ajuste adicional.
- Solo se publica un orden de datos (el de mayor puntuación de los dos retenidos); el autor señala que la diferencia entre órdenes es principalmente ruido.
- Es el brazo de control con RoPE; el brazo libre de posición con el que se compara no está en esta release, lo que limita la reproducibilidad completa del estudio.
- Las semillas varían únicamente el orden de los datos; ambas parten de los mismos pesos preentrenados.
- Alrededor del 3 % de las ventanas reservadas de libros y código también aparecen en el flujo de fine-tune; eliminarlas no desplazó ninguna comparación de pérdida registrada más de 0,0002.
- La recuperación se evalúa por ranking, no por generación, por lo que los resultados de RULER no garantizan calidad de generación en tareas de recuperación.
- Degradación documentada de la capacidad de copia a 127K tras el fine-tune (pérdida de copia de 0,216 a 1,66).
- Soporte exclusivo de inglés; no hay evaluación multilingüe.
- Sin datos de sesgos, alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia Apache 2.0 con archivo NOTICE que indica que los pesos fueron modificados mediante fine-tune; el uso comercial está permitido por la licencia, pero el modelo no está validado para producción.
- No incluye visión ni audio del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Kulfi-Gemma4-E2B-32K
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Preprint citado (en preparación): "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids", Sutanshu Saksena Raj, 2026 (sin URL disponible)
