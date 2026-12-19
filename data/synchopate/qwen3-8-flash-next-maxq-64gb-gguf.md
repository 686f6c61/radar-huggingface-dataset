# Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF

## Resumen

Qwen3.8-Flash-Next-MaxQ-64GB-GGUF es una cuantización GGUF del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Synchopate. Se trata de un checkpoint de 53,99 GiB (61,2 GB en el repositorio, repartido en dos shards) diseñado específicamente para hosts con 64 GB de RAM y sin GPU, aunque mantiene compatibilidad total con llama.cpp, Ollama, LM Studio y backends CUDA, Metal y Vulkan. El modelo base es un MoE híbrido de ~176,5B parámetros totales con ~5,0B parámetros activos por token.

La arquitectura combina 48 capas de tronco (36 Gated DeltaNet y 12 GQA Full Attention, con compress_ratio = 4), 512 expertos enrutados sin podar (top-10 activos más un experto compartido) y una capa NextN de predicción multi-token incorporada (blk.48). El pipeline declarado es image-text-to-text, con un módulo de visión opcional (mmproj) de 0,85 GiB.

Su relevancia actual radica en que demuestra que es posible ejecutar un modelo de ~176B parámetros con contexto de 32K en CPU pura mediante cuantización agresiva (sub-2,5 bits en algunas capas), compresión de la tabla PLE y decodificación especulativa, con métricas verificadas por el autor (PPL 3,4325, KLD 0,4971 frente a BF16) y velocidades de 15-22 tok/s en un Zen 5 de 16 núcleos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 36 capas Gated DeltaNet + 12 capas GQA Full Attention + 1 capa NextN MTP (qwen4exp) |
| Parámetros totales | ~176,5B (125,3B tronco + 51,2B PLE; 210.290.858.624 en metadatos del Hub incluyendo visión y MTP) |
| Parámetros activos | ~5,0B por token (10 de 512 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | 32K verificado en 64 GB RAM; hasta 248K escalando memoria KV |
| Tipos de cuantización | GGUF estándar (max_type = 42, 0 tipos personalizados): Q2_0 con escala con signo, Q1_0 para PLE, sub-2,5 bits en algunas capas |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | GGUF (2 shards, 53,99 GiB en disco; mmproj de visión opcional de 0,85 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una topología híbrida denominada qwen4exp: 48 capas de tronco donde 36 son Gated DeltaNet (atención lineal de estado recurrente con matrices 48×128×128) y 12 son GQA Full Attention con compress_ratio = 4. El bloque MoE tiene 512 expertos enrutados con top-10 activo y un experto compartido, con anchura K = 640 y sin sesgo en ffn_down_exps. Adicionalmente incluye una tabla Per-Layer Embedding (PLE) de 320.001.536 filas y una capa NextN de predicción multi-token (MTP) en blk.48.

La cuantización de Synchopate es 100% donor-free (sin modelo donante), lo que significa que no se transfieren estadísticas de un modelo de referencia externo. La tabla PLE se comprime de 26,82 GiB (IQ4_NL) a 10,73 GiB mediante Q1_0 comprimida en subespacio, liberando +16,09 GiB que se reinvierten en mantener los 512 expertos sin podar y en el módulo MTP. Según el autor, no hay modificación de comportamiento respecto al modelo base; la degradación medida es de PPL 3,4325 y KLD 0,4971 frente a BF16 en wiki-alt.txt con 40×512 chunks sin solapamiento de n-gramas con la calibración.

## Capacidades

- Generación de texto conversacional multi-turno con etiquetas think para trazas de razonamiento extendidas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el mmproj opcional de 0,85 GiB.
- Razonamiento multi-paso y decodificación especulativa nativa mediante la capa NextN MTP incorporada.
- Ejecución en CPU pura con llama.cpp y con el acelerador opcional llama-modchip v4.2.0 (kernels AVX-512, AVX2, NEON y Metal).
- Compatibilidad drop-in con Ollama, LM Studio y backends CUDA, Metal y Vulkan.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: sí, con recomendación del autor de usar max_tokens >= 16384 para trazas largas.

## Casos de uso

- Inferencia local en servidores sin GPU: el checkpoint está calibrado para hosts de 64 GB de RAM con CPU Zen 5 de 16 núcleos, alcanzando 15,34 tok/s agregados en 4 cargas de trabajo y 21,38 tok/s en tareas de refactorización de código. Adecuado para entornos con restricciones de presupuesto de GPU.
- Asistentes conversacionales de contexto largo: con 32K tokens verificados en 64 GB (y escalado hasta 248K con más RAM KV), el modelo puede mantener conversaciones extensas con historial completo y trazas de razonamiento largas.
- Análisis de documentos e imágenes: el pipeline image-text-to-text con el mmproj de 0,85 GiB permite procesar capturas, diagramas o documentos escaneados junto con texto en el mismo flujo.
- Refactorización y revisión de código: el autor reporta 21,38 tok/s en una carga W1 de refactorización con 79,95% de aceptación en decodificación especulativa, lo que lo hace viable para tareas de edición de código asistida en local.
- Despliegue en estaciones de trabajo de desarrollo: al ser GGUF estándar (max_type = 42), funciona sin modificaciones en Ollama y LM Studio, lo que simplifica la integración en flujos de trabajo de desarrolladores individuales.
- Evaluación e investigación de cuantización: el checkpoint sirve como referencia reproducible para estudiar el impacto de cuantizaciones sub-2,5 bits en modelos MoE de gran escala, con métricas de PPL y KLD publicadas y verificables.
- Servicio multi-usuario con memoria limitada: el autor documenta un pico de 48,35 GiB en Cgroup v2 con 60 GiB de límite y sin swap, lo que permite planificar despliegues en contenedores con cuotas de memoria estrictas.

## Benchmarks y rendimiento

| Métrica | MaxQ-64GB | GSQ-RCO-Coder-IQ1_M (referencia) |
|---|---|---|
| Tamaño en disco | 53,99 GiB | 54,40 GiB |
| Expertos podados | 0 / 512 | 256 / 512 |
| MTP incorporado | Sí (blk.48) | No |
| Mean PPL (wiki-alt) | 3,4325 ± 0,0708 | 5,0916 |
| Mean KLD vs BF16 | 0,4971 ± 0,0099 | 0,9302 |
| Degradación PPL vs BF16 | 3,53× menor | — |
| Mean KLD reducción | -46,6% | — |

Rendimiento medido por el autor en host Zen 5 de 16 núcleos con 74 GiB de RAM y 0 GPU:

| Métrica | Valor |
|---|---|
| Throughput agregado (4 cargas) | 15,34 tok/s |
| Throughput W1 (refactor) | 21,38 tok/s |
| Prompt processing (pp512) | 71,97 tok/s |
| Aceptación decodificación especulativa | 79,95% |
| Pico de memoria (Cgroup v2, 60 GiB cap) | 48,35 GiB |
| Memoria en caliente (gate previo) | 45,08 GiB |

## Requisitos de hardware

- VRAM/RAM estimada: 53,99 GiB en disco; ~48,35 GiB de pico en RAM para inferencia con contexto de 32K. Con contexto de 248K la memoria KV escala adicionalmente.
- GPU recomendadas: no disponible en la información proporcionada; el checkpoint está optimizado para CPU. Compatible con CUDA, Metal y Vulkan mediante llama.cpp estándar.
- Cabe en GPU de consumo: no disponible en la información proporcionada. El tamaño de 53,99 GiB excede la VRAM de cualquier GPU de consumo actual (RTX 4090 = 24 GB), por lo que requiere offloading a RAM o ejecución en CPU pura.
- Opciones de despliegue: llama.cpp (estándar), Ollama, LM Studio, llama-modchip v4.2.0 (acelerador CPU/híbrido Apache 2.0 con kernels AVX-512/AVX2/NEON/Metal, RouteCrack 2.0, SealKV, MoE Cache y pooling de RAM multi-nodo).
- Latencia y throughput: 15,34 tok/s agregados y 21,38 tok/s en refactorización en Zen 5 de 16 núcleos; 71,97 tok/s en pp512. Con llama-modchip v4.2.0 se reportan 15,6 a 22,0 tok/s en Zen 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL (wiki-alt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MaxQ-64GB | ~176,5B totales / ~5,0B activos | 32K verificado (hasta 248K) | 3,4325 | qwen-community-1.0 | GGUF, 2 shards |
| ISTA-DASLab GSQ-RCO-Coder-IQ1_M | ~176,5B base, 256/512 expertos podados | no disponible | 5,0916 | no disponible | GGUF, 54,40 GiB |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~180,0B (incluye visión y MTP) | no disponible | referencia (KLD = 0) | qwen-community-1.0 | safetensors, 329,72 GiB |

El checkpoint MaxQ-64GB se distingue de la referencia GSQ-RCO-Coder-IQ1_M por no podar expertos (512/512 frente a 256/512), incorporar la capa MTP y obtener una PPL 1,66 puntos menor en prosa general de Wikipedia, aunque la comparación es asimétrica porque el modelo de referencia está ajustado a código.

## Limitaciones y advertencias

- La cuantización sub-2,5 bits introduce una degradación medible frente a BF16 (KLD 0,4971), aceptable para uso general pero relevante en tareas sensibles a precisión numérica.
- El autor recomienda max_tokens >= 16384 para trazas de razonamiento largas; con límites menores el modelo puede truncar el razonamiento.
- El badge general.size_label del Hub indica "5.0B" por herencia de la cabecera de conversión del tronco denso, lo que puede confundir a herramientas que lean ese metadato; el modelo real tiene ~176,5B parámetros.
- Licencia qwen-community-1.0: los términos de uso comercial y redistribución deben consultarse en el LICENSE del modelo base; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las precauciones habituales de modelos generativos.
- El rendimiento medido corresponde a un host Zen 5 específico con llama-modchip; en hardware más antiguo o con llama.cpp estándar las cifras pueden ser sustancialmente menores.
- La ejecución en GPU de consumo no es viable por el tamaño del checkpoint; requiere RAM del sistema o configuraciones híbridas con offloading.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Acelerador llama-modchip: https://github.com/synchopate/llama-modchip
