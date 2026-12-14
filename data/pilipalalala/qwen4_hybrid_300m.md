# pilipalalala/qwen4_hybrid_300m

## Resumen

HybridLM-300M es un prototipo de arquitectura de lenguaje híbrida publicado por el usuario pilipalalala en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de aproximadamente 301,8 millones de parámetros totales que combina cuatro mecanismos de atención y memoria distintos en una sola pila de 16 capas: un 75% de capas con atención lineal (GatedDeltaNetAttention), un 25% con atención dispersa de bajo rango estilo DeepSeek-V3 (MLASparseAttention), una capa densa SwiGLU seguida de 15 capas de mezcla de expertos (MoE) con enrutamiento Top-2, y módulos de memoria condicionada por n-gramas hash (Engram) insertados en las capas 1 y 9.

El modelo no es un modelo de producción entrenado a gran escala, sino una implementación de referencia pensada para validar que una arquitectura híbrida compleja es compatible con el ecosistema `transformers` (soporta `Trainer`, `generate()`, `save_pretrained()`, `push_to_hub()` y carga con `trust_remote_code=True`). Su relevancia radica en que demuestra cómo integrar atención lineal con estado recurrente O(1), atención dispersa con indexador ligero y capas MoE de grano fino en un único grafo computacional con una caché unificada (HybridCache).

La información publicada no incluye detalles sobre el dataset de entrenamiento, el número de tokens procesados ni resultados de evaluación. El repositorio ocupa 0,6 GB y acumula 85 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso experimental más que una adopción amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 12 capas GatedDeltaNetAttention (atención lineal) + 4 capas MLASparseAttention (MLA con atención dispersa por indexador) + 1 capa densa SwiGLU + 15 capas MoE + módulos Engram en capas 1 y 9 |
| Parametros totales | 301.802.528 |
| Parametros activos | No disponible (MoE con 16 expertos enrutados Top-2 + 1 experto compartido por capa; el número exacto de parámetros activos no se publica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura se organiza en 16 capas con una distribución explícita: 12 capas usan `GatedDeltaNetAttention`, que combina una convolución corta causal con la regla Gated Delta y mantiene un estado recurrente con coste O(1) por token, lo que en teoría permite contextos largos con memoria constante. Las 4 capas restantes usan `MLASparseAttention`, que implementa compresión KV de bajo rango al estilo DeepSeek-V3, RoPE desacoplado y un indexador ligero (Lightning Indexer) que selecciona bloques dispersos de atención. La primera capa es densa con SwiGLU y las 15 siguientes son MoE de grano fino con 16 expertos enrutados (Top-2 activos) más un experto compartido, con una función auxiliar de equilibrio de carga.

Los módulos Engram, insertados en las capas 1 y 9, son tablas hash de n-gramas multi-cabeza y multi-orden que actúan como memoria condicionada por contexto, con compuertas conscientes del contexto y una convolución causal profunda. La caché unificada `HybridCache` gestiona simultáneamente el estado recurrente de las capas lineales, el KV comprimido de las capas MLA, el indexador de atención dispersa y la ventana de tokens históricos de los Engram. No se publican datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El único script mencionado es `verify_and_save.py`, orientado a comprobar la corrección de la implementación.

## Capacidades

- Generación de texto autoregresiva mediante `generate()` de `transformers`.
- Soporte de entrenamiento con `Trainer` y guardado/carga con `save_pretrained()` y `push_to_hub()`.
- Carga mediante `AutoModelForCausalLM(..., trust_remote_code=True)` con código personalizado incluido en el repositorio.
- Atención lineal con estado recurrente O(1) para secuencias potencialmente largas (sin longitud de contexto documentada).
- Atención dispersa por bloques con indexador ligero para reducir el coste cuadrático en las capas MLA.
- Mezcla de expertos con enrutamiento Top-2 y experto compartido, orientada a eficiencia computacional por token activo.
- Memoria condicionada por n-gramas hash (Engram) para capturar patrones locales de secuencias.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, modo de razonamiento explícito ni multilingüismo.

## Casos de uso

- Investigación en arquitecturas híbridas: el modelo sirve como banco de pruebas reproducible para estudiar la interacción entre atención lineal, MLA dispersa, MoE y memoria por n-gramas en un mismo grafo, gracias a su compatibilidad con `Trainer` y `generate()`.
- Validación de implementaciones personalizadas: permite comprobar que el código de `trust_remote_code` funciona con las versiones actuales de `transformers`, incluyendo serialización, carga y generación, antes de portar la arquitectura a modelos mayores.
- Experimentos de eficiencia de memoria: la `HybridCache` unificada permite medir el consumo de VRAM del estado recurrente frente al KV comprimido y la ventana de Engram en secuencias largas.
- Prototipado de enrutamiento MoE: con 16 expertos Top-2 y un experto compartido, es útil para estudiar el equilibrio de carga y el comportamiento del enrutador en modelos pequeños antes de escalar.
- Educación y divulgación técnica: su tamaño (301,8 M de parámetros, 0,6 GB en disco) permite ejecutarlo en hardware modesto para demostrar conceptos de atención lineal y dispersa en cursos o talleres.
- Base para ajuste fino experimental: al ser Apache 2.0 y compatible con el ecosistema Hugging Face, puede servir como punto de partida para fine-tuning en tareas concretas, siempre que se valide previamente su calidad de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente fp32 o bf16 según el checkpoint): aproximadamente 1,2 GB en fp32 y 0,6 GB en bf16 para los pesos, más el estado de la `HybridCache` (no cuantificado en la documentación).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) debería poder cargar los pesos; para entrenamiento se recomienda al menos una RTX 3090/4090 o A100/H100 por el estado de optimizador y activaciones.
- Cabe en GPU consumer: sí, con margen amplio para inferencia; el cuello de botella es el código personalizado y la caché híbrida, no el tamaño de los pesos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la naturaleza de código personalizado probablemente requiere adaptaciones para esos motores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HybridLM-300M (pilipalalala) | 301,8 M | No disponible | Híbrida LA + MLA/SA + MoE + Engram | Apache 2.0 | Hugging Face, código personalizado |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Transformer denso | Apache 2.0 | Hugging Face, ampliamente soportado |
| SmolLM2-360M | 362 M | 8.192 tokens | Transformer denso | Apache 2.0 | Hugging Face, soporte nativo en transformers |
| DeepSeek-V3 (referencia arquitectónica) | 671 B (37 B activos) | 128 K tokens | MoE + MLA | Licencia propia | Hugging Face, producción |

La comparación es orientativa: HybridLM-300M es un prototipo de arquitectura sin benchmarks publicados, mientras que Qwen2.5-0.5B y SmolLM2-360M son modelos densos entrenados y evaluados. La referencia a DeepSeek-V3 se incluye solo porque la model card cita explícitamente su estilo de MLA.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que se desconoce la calidad real de generación del modelo.
- No se documenta el corpus de entrenamiento, el número de tokens ni si el modelo ha sido entrenado o solo inicializado; el script `verify_and_save.py` sugiere un enfoque de verificación más que de entrenamiento a escala.
- No se especifican los idiomas soportados; la model card está redactada en chino, pero no se confirma capacidad multilingüe.
- No se documenta la longitud de contexto efectiva, a pesar de que la arquitectura está diseñada para contextos largos.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no evaluado ni documentado.
- La licencia Apache 2.0 permite uso comercial, pero al ser un prototipo sin evaluación, no se recomienda su uso en producción sin validación previa.
- El número de parámetros activos del MoE no se publica, lo que dificulta estimar el coste real por token.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el despliegue eficiente requeriría trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pilipalalala/qwen4_hybrid_300m
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
