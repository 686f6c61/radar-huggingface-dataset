# Taykhoom/Evo1-1-7B-8K

## Resumen

Evo1-1-7B-8K es un port a Hugging Face del modelo fundacional de ADN Evo 1 en su variante de 7B parámetros con contexto de 8.192 tokens, desarrollado originalmente por Together AI y reempaquetado por Taykhoom. Se trata de un modelo de lenguaje especializado en secuencias genómicas, entrenado sobre ADN procariota completo, que emplea la arquitectura híbrida StripedHyena en lugar del transformer convencional. Resuelve el problema de modelar secuencias de ADN de forma generativa a nivel de byte, sin tokenizador biológico intermedio.

El port corrige cuatro limitaciones del repositorio de referencia: expone `output_hidden_states` y `output_attentions`, permite seleccionar el backend de atención en tiempo de carga y publica el backbone desnudo vía `AutoModel`. La implementación es numéricamente idéntica (bit-exact) a la referencia de Together AI cuando se usa `flash_attention_2` en bfloat16.

Con 6.452.781.056 parámetros reales según safetensors, licencia Apache 2.0 y un tamaño de repositorio de 12,9 GB, es relevante para investigadores en genómica computacional que necesitan embeddings de ADN de alta calidad o generación de secuencias, y que requieren acceso a estados intermedios sin parchear el código del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StripedHyena (29 bloques Hyena + 3 bloques MHA causal) |
| Parametros totales | 6.452.781.056 (~7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; fp32 para `poles`/`residues` e `inv_freq`) |
| Idiomas soportados | no disponible (modelo de ADN, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura StripedHyena, un híbrido que intercala 29 capas Hyena (convoluciones implícitas de filtro IIR de estado 8, sin softmax) con 3 capas de atención multi-cabeza causal en los índices [8, 16, 24]. Cuenta con 32 capas, 32 cabezas de atención, dimensión de embedding 4096, FFN gated GELU de dimensión 10.928, normalización RMSNorm (eps 1e-6) y codificación posicional RoPE con base 10.000. El vocabulario es de 512 entradas (relleno sobre los 256 bytes UTF-8 crudos), donde el byte 0 actúa como EOD/EOS y el byte 1 como PAD.

El preentrenamiento usa el objetivo causal de predicción del siguiente byte sobre OpenGenome, un corpus de aproximadamente 300.000 millones de tokens de ADN de genomas procariotas completos. El checkpoint de origen es `togethercomputer/evo-1-8k-base@1.1_fix`. Se entrenó en bfloat16, manteniendo los parámetros de filtro en forma modal (`poles`/`residues`) y `inv_freq` en fp32 por estabilidad numérica. No se menciona RLHF ni DPO; el modelo es una base sin ajuste por preferencias. Como innovación técnica destaca el chunking de canales (`channel_chunk_size=1024`) para reducir memoria pico en entradas largas sin alterar la salida.

## Capacidades

- Modelado generativo de ADN a nivel de byte: predice el siguiente byte de una secuencia genómica.
- Generación de embeddings de ADN mediante el backbone desnudo (`AutoModel`), sin cabeza LM.
- Acceso a estados ocultos intermedios (`output_hidden_states=True`) en los 34 niveles de representación.
- Soporte de `output_attentions=True` en las capas MHA.
- Selección de backend de atención en carga: `flash_attention_2`, `sdpa` o `eager`.
- Procesamiento de secuencias de hasta 8.192 tokens (aproximadamente 8 kb de ADN).
- No soporta tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso en lenguaje natural.
- Capacidades multilingües: no aplicables; opera sobre bytes de ADN.

## Casos de uso

- Extracción de embeddings genómicos: usar `AutoModel` para obtener representaciones vectoriales de fragmentos de ADN de hasta 8 kb, útiles para clasificación de regiones genómicas, detección de motivos o clustering de secuencias.
- Anotación funcional de genomas procariotas: dado que se entrenó sobre genomas bacterianos y arqueas, puede puntuar la verosimilitud de secuencias candidatas para priorizar regiones codificantes o regulatorias.
- Análisis de variantes: calcular la probabilidad de secuencias mutantes frente a la referencia para estimar el impacto de variantes puntuales en contexto de 8 kb.
- Generación de secuencias de ADN sintéticas: muestrear secuencias con la cabeza LM para explorar el espacio de secuencias plausibles bajo la distribución aprendida.
- Investigación en modelos fundacionales biológicos: el acceso a estados ocultos intermedios y mapas de atención facilita estudios de interpretabilidad sobre cómo el modelo representa el ADN.
- Reproducción de experimentos: al ser bit-exact con la referencia con `flash_attention_2`, sirve para replicar resultados publicados sobre Evo 1 sin depender de parches manuales.
- Preentrenamiento o fine-tuning posterior: el backbone expuesto permite inicializar modelos especializados en tareas genómicas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificación de paridad numérica: `max_abs_diff = 0.000e+00` en los 34 niveles de representación y coincidencia top-1 de 128/128 posiciones en los logits, usando `flash_attention_2` en bf16 sobre H100 con PyTorch 2.7.1 y CUDA 12.9. Con backends `sdpa` o `eager` la divergencia relativa por bloque se sitúa en el ruido de bf16 (1e-4 a 1e-2), amplificada por la ganancia no acotada de los filtros Hyena hasta ~1% de error relativo en el stream residual intermedio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 13 GB solo para pesos; con activaciones y caché para contexto de 8.192 tokens, se recomienda al menos 24 GB.
- GPU recomendadas: H100 o A100 para paridad bit-exact con `flash_attention_2` y máximo throughput; L40S o RTX 6000 Ada como alternativas.
- Cabe en GPU de consumo: sí en RTX 4090 (24 GB) para contexto completo en bf16; en GPUs de 16 GB probablemente requiera reducir longitud de secuencia o cuantización (no documentada oficialmente).
- Opciones de despliegue: transformers con `custom_code` (requiere `trust_remote_code`), `flash-attn` para el backend exacto; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Memoria en entradas largas: el `channel_chunk_size=1024` reduce el pico; en la variante de 131K, una entrada de 24 kb baja de 31 a 23 GiB, y una transcripción de 205 kb embebida en piezas de 131K cabe en 79 GiB.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Taykhoom/Evo1-1-7B-8K | ~6,45B | 8.192 | StripedHyena | Apache 2.0 | Port con paridad bit-exact y backbone expuesto |
| Taykhoom/Evo1-1-7B-131K | ~7B | 131.072 | StripedHyena | Apache 2.0 | Variante de contexto largo con RoPE escalado linealmente |
| Taykhoom/Evo1-1.5-7B-8K | ~7B | 8.192 | StripedHyena | Apache 2.0 | Evo 1.5, entrenado con ~50% más tokens |
| togethercomputer/evo-1-8k-base | ~7B | 8.192 | StripedHyena | Apache 2.0 | Referencia original; sin backbone expuesto ni control de backend |

## Limitaciones y advertencias

- Modelo especializado en ADN procariota: no es un modelo de lenguaje natural y no debe usarse para tareas de texto.
- Sesgo de dominio: entrenado solo sobre genomas procariotas (OpenGenome), por lo que su rendimiento en eucariotas o ADN humano no está validado.
- Contexto limitado a 8.192 tokens (~8 kb); secuencias mayores requieren la variante de 131K o fragmentación.
- Riesgo de generación de secuencias no plausibles biológicamente: la cabeza LM muestrea de la distribución aprendida sin garantías de viabilidad.
- Divergencia numérica con backends `sdpa`/`eager`: no usar si se requiere reproducibilidad exacta con la referencia.
- Requiere `trust_remote_code=True` por el código remoto incluido; auditar antes de desplegar en entornos sensibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base no incluye garantías ni ajuste de seguridad.
- Descargas y adopción muy bajas (28 descargas, 0 likes), lo que implica escasa validación comunitaria.
- No disponible información sobre cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taykhoom/Evo1-1-7B-8K
- Colección Evo1: https://huggingface.co/collections/Taykhoom/evo1-6a24ae4a98f04906482db8c2
- Variante de contexto largo: https://huggingface.co/Taykhoom/Evo1-1-7B-131K
- Variante Evo 1.5: https://huggingface.co/Taykhoom/Evo1-1.5-7B-8K
- Modelo de referencia original: https://huggingface.co/togethercomputer/evo-1-8k-base
- Dataset OpenGenome: https://huggingface.co/datasets/LongSafari/open-genome
