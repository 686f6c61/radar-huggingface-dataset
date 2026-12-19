# Tdamre/Ternary-Bonsai-3.2-95B-A7B-Uncensored-GGUF

## Resumen

Ternary-Bonsai-3.2-95B-A7B-Uncensored-GGUF es una cuantización ternaria mixta en formato GGUF del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un transformer de arquitectura MoE con 95.192 millones de parámetros totales y aproximadamente 6.700 millones activos por token. Lo publica el usuario Tdamre en Hugging Face y está diseñado específicamente para ejecutarse en una única GPU RTX 4090 de 24 GB, con un archivo de 22,0615 GiB y 21,62 GiB de pesos residentes en VRAM.

La propuesta técnica combina cuantización ternaria PTQ1_0 (1,75 bits por peso) para los 56 grupos de expertos MoE enrutados con precisión mixta Q6_K/Q5_K/Q8_0 para proyecciones de atención, cabezal de salida y proyecciones latentes, guiada por una matriz de importancia (imatrix) de seis dominios. El autor reivindica mejoras sobre su versión anterior Bonsai 3.1: un incremento del 11,8% en una suite de 204 tareas de Prime Intellect, una reducción del 8,6% en BPB medio en cuatro dominios y una tasa de 3.511 tokens/s en prefill y 116,6 tokens/s en generación.

El modelo está orientado a generación de texto conversacional sin filtros de contenido ("uncensored"), sobre una base derivada de Mistral 5 Nano con 512 expertos enrutados por bloque y 28 bloques MoE en el tronco. La relevancia actual reside en su estrategia de cuantización extrema que permite servir un modelo de casi 100.000 millones de parámetros en hardware de consumo, aunque la licencia no está especificada y el modelo es experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 32 capas de atención lineal GDP Householder-3 + 8 capas de atención dispersa DSA (n_kv_heads = 1); 28 bloques MoE en el tronco con 512 expertos enrutados por bloque |
| Parámetros totales | 95.192.439.439 (95,19B) |
| Parámetros activos | ~6,7B |
| Longitud de contexto | No disponible (la model card menciona un vocabulario de 262.144 tokens y trazas de hasta 262K, pero no especifica la ventana de contexto oficial) |
| Tipos de cuantización | Ternaria PTQ1_0 (1,75 bpw, g128, H_256) para expertos MoE; Q6_K para proyecciones de atención/DSA/GDP y lm_head; Q5_K para expertos compartidos y FFN densos; Q8_0 para proyecciones latentes; Q4_K para embeddings (CPU_Mapped); F32 para routers y normas |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE híbrido derivado de Mistral 5 Nano, con 95,19B parámetros totales y ~6,7B activos. El tronco combina 32 capas de atención lineal GDP (Householder-3) con 8 capas de atención dispersa DSA con un único cabezal KV, más 28 bloques MoE que contienen 512 expertos enrutados cada uno. Los expertos enrutados representan la mayor parte del peso (18.816 MiB en el GGUF) y se cuantizan a ternaria PTQ1_0 con bloques de grupo 128 y transformada Hadamard de 256.

El proceso de cuantización, denominado Bonsai 3.2, introduce tres correcciones técnicas respecto a la versión 3.1: una pre-compensación cerrada de W2 con regularización de contracción (λ = 2,0) seguida de un STE LSQ exacto post-RMSNorm en 3072 dimensiones con guardia monotónica dual; un "ridge healing" de ffn_latent_up que mapea la salida cuantizada de RMSNorm al residuo del profesor en FP64; y una alineación de subespacio global 3072×3072 del lm_head con calibración de temperatura (τ = 0,99). El autor declara que los 28 bloques MoE del tronco mejoraron estrictamente y que se verificó paridad MXFP4 PyTorch frente a llama.cpp con cos = 0,999986.

No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta el entrenamiento del modelo subyacente, solo el proceso de cuantización.

## Capacidades

- Generación de texto conversacional en modo base, sin filtros de contenido ("uncensored").
- Razonamiento multi-paso con modo de pensamiento (etiquetas think), según las trazas mencionadas en la model card.
- Soporte de MoE con enrutamiento a 512 expertos por bloque, lo que permite activar solo ~6,7B parámetros por token.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible (no se menciona en la información).
- Capacidades de agente: no disponible explícitamente, aunque el modo de pensamiento y el razonamiento multi-paso son compatibles con flujos de agente.
- Capacidades de visión o audio: no disponibles.
- Compatibilidad con endpoints (tag "endpoints_compatible" en el Hub).

## Casos de uso

- Inferencia local en RTX 4090: el modelo cabe en 24 GB de VRAM con 21,62 GiB de pesos residentes y el resto de embeddings mapeados en CPU, lo que permite ejecutar un modelo de 95B en una GPU de consumo con llama.cpp (llama-cli o llama-server).
- Asistente conversacional sin filtros: para aplicaciones donde se requiere generación de texto sin restricciones de contenido, con conversaciones multi-turno gracias al soporte conversacional y al modo de pensamiento.
- Razonamiento multi-paso en local: el modo de pensamiento con etiquetas think permite tareas de razonamiento encadenado en entornos sin conexión a la nube.
- Prototipado de pipelines de agentes: la compatibilidad con endpoints y el formato GGUF permiten integrarlo en servidores locales compatibles con la API de OpenAI mediante llama-server.
- Evaluación de técnicas de cuantización ternaria: el modelo sirve como referencia reproducible para investigar cuantización PTQ1_0 con imatrix y correcciones post-RMSNorm en arquitecturas MoE.
- Despliegue en entornos con presupuesto de memoria ajustado: la combinación de expertos ternarios y precisión mixta reduce el footprint a 22,06 GiB, adecuado para servidores con una sola GPU de 24 GB.
- Investigación sobre alineación de lm_head y calibración de logits: el autor documenta el proceso de alineación de subespacio y calibración de temperatura, útil como caso de estudio.

## Benchmarks y rendimiento

La model card reporta resultados sobre una suite congelada de 204 tareas de Prime Intellect (prime-envs) y métricas de BPB en cuatro dominios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Métrica | Bonsai 3.1 | Bonsai 3.2 | Variación |
|---|---|---|---|
| Tareas prime-envs (sobre 204) | 139/204 | 163/204 | +11,8% |
| BPB medio en 4 dominios | No disponible | No disponible | -8,6% |
| Bucles (loops) | No disponible | 0/204 | No disponible |
| Prefill | No disponible | 3.511 t/s | No disponible |
| Generación | No disponible | 116,6 t/s | No disponible |
| Tamaño del archivo | 22,0632 GiB (aprox.) | 22,0615 GiB | -1,73 MiB |
| Acuerdo Top-1 con el profesor | No disponible | 89,08% | No disponible |
| KL full-262K-vocab | 0,13395 | No disponible (reducido) | No disponible |

El autor indica que Bonsai 3.2 alcanza el primer puesto global en Code, Math y STEM frente a Bonsai 2.5, 3 y 3.1, pero no se proporcionan las puntuaciones concretas por dominio.

## Requisitos de hardware

- VRAM estimada: 21,62 GiB de pesos residentes en GPU; el archivo completo ocupa 22,0615 GiB (23.688.348.672 bytes). Los embeddings de tokens (432 MiB) se mapean en CPU.
- GPU recomendada: una única RTX 4090 de 24 GB, según el autor, que construyó y validó el modelo en ese hardware.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB). No se especifica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), con exportación solo de tronco (--no-mtp) para cargar los 56 tensores de expertos prism.hadamard. El tag "endpoints_compatible" sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: 3.511 tokens/s en prefill y 116,6 tokens/s en generación, medidos por el autor en RTX 4090.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con modelos alternativos de la misma categoría, ya que la información proporcionada no incluye benchmarks estándar ni especificaciones de modelos comparables. La model card menciona comparaciones internas con Bonsai 2.5, 3 y 3.1 (versiones anteriores del mismo autor), pero no con modelos de terceros.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ternary-Bonsai-3.2-95B-A7B-Uncensored-GGUF | 95,19B totales / ~6,7B activos | No disponible | No disponible | Hugging Face (Tdamre) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,19B totales / ~6,7B activos | No disponible | No disponible | Hugging Face (modelo base) |
| Bonsai 3.1 (versión anterior) | 95,19B totales | No disponible | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial está permitido. Es un riesgo crítico para producción.
- Modelo "uncensored": al estar diseñado sin filtros de contenido, puede generar texto inapropiado, ofensivo o peligroso sin salvaguardas, lo que requiere moderación externa en aplicaciones públicas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modo de pensamiento y la cuantización ternaria extrema pueden degradar la precisión en tareas de conocimiento.
- Idiomas no especificados: no se documenta qué idiomas soporta, por lo que el rendimiento multilingüe es incierto.
- Contexto no especificado: aunque se mencionan trazas de hasta 262K tokens y un vocabulario de 262.144 tokens, no se confirma la ventana de contexto oficial.
- Cuantización agresiva: los expertos MoE a 1,75 bpw pueden introducir pérdida de calidad frente al modelo base en FP16/BF16; el autor reporta mejoras sobre 3.1, pero no compara con el modelo sin cuantizar en benchmarks estándar.
- Dependencia de llama.cpp: el formato GGUF y la exportación solo de tronco (--no-mtp) limitan el despliegue a ecosistemas compatibles con llama.cpp.
- Modelo experimental: 0 descargas y 0 likes en el Hub en el momento de la ficha, sin validación comunitaria.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/Ternary-Bonsai-3.2-95B-A7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
