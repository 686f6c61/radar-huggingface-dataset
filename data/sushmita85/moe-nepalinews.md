# Sushmita85/MoE-NepaliNews

## Resumen

Nepali OLMoE v7-large es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) entrenado desde cero sobre un corpus nepalí deduplicado. Lo desarrolla la usuaria de Hugging Face Sushmita85 y se distribuye en formato nativo de transformers. Con 223,7 millones de parámetros totales y 91,6 millones activos por token, es un modelo compacto pensado para modelado de lenguaje en nepalí, no para instrucciones ni diálogo: es un modelo base que continúa texto.

La arquitectura combina una primera capa densa con SwiGLU y siete capas MoE con 31 expertos enrutados (top-7) más un experto compartido siempre activo. Emplea atención con QK-norm, RoPE intercalado y pre-norm RMSNorm, con una longitud de contexto de 1.024 tokens y un vocabulario de 32.000 tokens basado en SentencePiece BPE con byte fallback.

Su relevancia radica en ser uno de los pocos modelos MoE abiertos entrenados específicamente para nepalí, un idioma con escasa cobertura en los grandes modelos multilingües. El entrenamiento se realizó con el trainer de OLMo y MegaBlocks dropless MoE durante 59.088 pasos (unos 3,9 mil millones de tokens en 3 épocas). Requiere `trust_remote_code=True` porque la arquitectura no es una de las integradas en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (8 capas: capa 0 densa SwiGLU, capas 1-7 MoE) |
| Parametros totales | 223.736.832 (223,7 M) |
| Parametros activos | 91,6 M por token |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | Nepalí (ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato transformers con código custom) |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 8 capas con tamaño oculto de 512 y 8 cabezas de atención (dimensión por cabeza 64). La capa 0 usa una FFN densa SwiGLU con tamaño oculto 4096; las capas 1 a 7 son MoE con 31 expertos SwiGLU enrutados (tamaño oculto 512), router softmax con top-7, pesos no renormalizados y un experto compartido siempre activo. La atención incorpora QK-norm (RMSNorm sobre las proyecciones completas de query y key), RoPE intercalado con theta 10.000 y sin sesgos. La normalización es pre-norm RMSNorm con epsilon 1e-5. El vocabulario es de 32.000 tokens (SentencePiece BPE con byte fallback) y las embeddings de entrada y salida no están atadas.

El preentrenamiento usó el trainer de OLMo con MegaBlocks dropless MoE, AdamW (lr 4e-4, betas 0,9/0,95, weight decay 0,1), scheduler coseno con 2.500 pasos de warmup, precisión mixta bf16 y clipping de gradiente a 1,0. Los lotes fueron de 64 × 1.024 tokens durante 59.088 pasos, lo que equivale a unos 3,9 mil millones de tokens en 3 épocas. La pérdida de balanceo de carga tuvo un peso de 0,01 y la de z-loss del router de 0,001. El formato de texto codifica cada línea como `tokens(line + "\n") + </s>`, sin token `<s>`, y como el tokenizador mapea `"\n"` a un espacio, cada línea termina con el token "▁" (id 31723) seguido de `</s>` (id 2). No se documenta RLHF ni DPO: es un modelo base.

## Capacidades

- Generación de texto en nepalí: continuación de texto y modelado de lenguaje sobre corpus nepalí.
- Razonamiento y código: no disponible; no se documenta entrenamiento específico en estas áreas.
- Matemáticas: no disponible; no se documenta entrenamiento específico.
- Visión: no soportada.
- Tool calling / function calling: no soportado de forma nativa (modelo base).
- Agentes y razonamiento multi-paso: no soportado de forma nativa; requeriría ajuste fino.
- Multilingüe: limitado a nepalí (tag de idioma `ne`).
- Modo thinking: no disponible.
- Capacidad de ajuste fino: compatible con `Trainer`, TRL `SFTTrainer` y PEFT/LoRA, incluida la posibilidad de aplicar LoRA a cada experto porque todas las proyecciones son `nn.Linear` planas.

## Casos de uso

- Modelado de lenguaje y evaluación de perplejidad en nepalí: sirve como base para medir calidad lingüística sobre corpus nepalíes gracias a su tokenizador específico de 32.000 tokens y su entrenamiento exclusivo en ese idioma.
- Punto de partida para ajuste fino supervisado: al ser un modelo base con soporte de `Trainer` y `SFTTrainer`, se puede adaptar a tareas concretas (clasificación, resumen, generación condicionada) con un coste de cómputo bajo (1,4 GiB con LoRA).
- Generación de texto nepalí en dispositivos modestos: sus 91,6 M de parámetros activos y su reducido tamaño total permiten inferencia en GPU de consumo e incluso CPU, útil para prototipos y demos.
- Investigación sobre arquitecturas MoE de bajo coste: su configuración (31 expertos, top-7, experto compartido) permite estudiar enrutamiento, balanceo de carga y eficiencia en un modelo de escala pequeña.
- Experimentos de destilación o compresión: al ser compacto y de licencia Apache 2.0, puede usarse como alumno o como referencia en pipelines de investigación reproducibles.
- Educación y divulgación en PLN nepalí: sirve para demostrar técnicas de entrenamiento desde cero y de conversión de checkpoints a formato transformers en un idioma con pocos recursos.
- Generación de titulares o frases cortas para medios nepalíes: dado que el modelo detiene la generación al final de la frase por defecto (`eos_token_id = [2, 31723]`), encaja en tareas de completado de líneas breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en bf16 ocupa aproximadamente 0,45 GB (223,7 M de parámetros); en fp32, unos 0,9 GB. El repo pesa 0,9 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sobradamente en RTX 3060, RTX 4090, A100 y H100. También es viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con transformers 4.57 y 5.15). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al requerir código custom es probable que no estén soportadas de forma directa.
- Latencia y throughput: no disponibles de forma oficial. Como referencia de entrenamiento, un ajuste fino completo con lote de 1 × 1.024 tokens alcanzó un pico de 4,1 GiB de VRAM, y LoRA con r=16 un pico de 1,4 GiB (11,8 M de parámetros entrenables).

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nepali OLMoE v7-large | 223,7 M | 91,6 M | 1.024 | Nepalí | Apache 2.0 | Hugging Face (código custom) |
| OLMoE-1B-7B | 6.900 M | 1.300 M | 4.096 | Inglés y multilingüe | Apache 2.0 | Hugging Face, transformers nativo |
| Mixtral 8x7B | 46.700 M | 12.900 M | 32.768 | Multilingüe | Apache 2.0 | Hugging Face, transformers nativo |

La comparación con OLMoE-1B-7B y Mixtral 8x7B es solo orientativa por categoría (MoE abiertos); no hay datos de benchmarks de Nepali OLMoE que permitan una comparación de rendimiento. Frente a ellos, Nepali OLMoE es dos órdenes de magnitud menor, está especializado en un único idioma y su contexto es mucho más corto.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni responde preguntas; para uso conversacional requiere ajuste fino.
- Riesgo de alucinación y de generar texto incoherente o repetitivo, especialmente fuera de dominio o con prompts largos.
- Contexto muy limitado (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado solo en nepalí; su rendimiento en otros idiomas es previsiblemente pobre.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `modeling_nepali_olmoe.py` y `configuration_nepali_olmoe.py` antes de usarlo en producción.
- El formato de texto de entrenamiento es peculiar (sin `<s>`, con token "▁" al final de línea y `</s>`): un ajuste fino con otro formato degradará los resultados.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan evaluaciones de sesgo, seguridad ni robustez.
- No se documentan versiones cuantizadas (GGUF, AWQ, GPTQ); el despliegue en herramientas de inferencia de alto rendimiento no está garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo reciente y sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sushmita85/MoE-NepaliNews
- Checkpoint original de entrenamiento: https://huggingface.co/Sushmita85/MoE-Nepali
- Demo Space: https://huggingface.co/spaces/Sushmita85/MoE-Nepali-Demo
- Código de modelado: `modeling_nepali_olmoe.py` (en el repositorio)
- Código de configuración: `configuration_nepali_olmoe.py` (en el repositorio)
- Tokenizador original: `spm_nepali.model` (en el repositorio)
