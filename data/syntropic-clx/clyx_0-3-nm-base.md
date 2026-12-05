# syntropic-clx/Clyx_0.3-NM-BASE

## Resumen

Clyx 0.3-NM-BASE es un modelo de lenguaje causal decoder-only de 635,51 millones de parámetros entrenado desde cero por syntropic-clx. Se distribuye como checkpoint BASE, es decir, sin ajuste por instrucciones ni alineamiento, orientado a continuación de texto, experimentación con arquitecturas Transformer personalizadas y reentrenamiento posterior. Su relevancia radica en que es un modelo pequeño, completamente abierto en pesos y código de inferencia, con una implementación propia en PyTorch y licencia Apache-2.0.

La arquitectura es un Transformer decoder-only convencional con 24 capas, tamaño oculto de 1.536, atención con grouped-query attention (24 cabezas de consulta y 4 de clave/valor), normalización RMSNorm, activación SwiGLU y codificación posicional RoPE con base 10.000. El contexto máximo es de 2.048 tokens y el vocabulario de 32.768 tokens con tokenizer ByteLevel BPE.

El modelo se entrenó con aproximadamente 2,12 mil millones de tokens de entrenamiento y 20,8 millones de validación, en una única GPU NVIDIA A100 SXM4 de 80 GB con precisión mixta BF16. El corpus combina texto en ruso, texto en inglés y código Python, C y C++. No se han publicado resultados de benchmarks para esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) con implementación personalizada |
| Parametros totales | 635.512.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (export oficial en FP32; el runtime ClyxBox soporta BF16/FP16 nativo) |
| Idiomas soportados | en, ru (texto); código Python, C y C++ |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32, tres shards) |
| Tamano oculto | 1.536 |
| Capas | 24 |
| Cabezas de atencion (query / key-value) | 24 / 4 (GQA) |
| Tamano intermedio | 4.096 |
| Normalizacion | RMSNorm |
| Activacion | SwiGLU |
| Codificacion posicional | RoPE (base 10.000) |
| Vocabulario | 32.768 tokens |
| Tokenizer | ByteLevel BPE |
| Embeddings | atados entrada/salida |
| Tamano del repositorio | 2,5 GB (2,54 GB en pesos) |

## Arquitectura y entrenamiento

El modelo sigue el esquema Transformer decoder-only estándar con atención causal, pero implementado desde cero en PyTorch por el autor. Emplea grouped-query attention con 24 cabezas de consulta y 4 de clave/valor, lo que reduce el coste de memoria de la caché KV en inferencia. La normalización es RMSNorm, la activación SwiGLU y la codificación posicional RoPE con base 10.000. Los embeddings de entrada y salida están atados. El contexto de entrenamiento fue de 1.024 tokens por secuencia, aunque la capacidad declarada del modelo es de 2.048 tokens.

El entrenamiento se realizó sobre un corpus privado de aproximadamente 2,12B tokens de entrenamiento y 20,8M de validación, con una mezcla de ruso, inglés y código Python, C y C++. Se usó precisión mixta BF16, optimizador Fused AdamW, schedule de learning rate coseno con warmup (3e-4 inicial, 3e-5 mínimo), clipping de gradiente 1.0 y un presupuesto objetivo de 2.000.011.264 tokens presentados. No se menciona RLHF, DPO ni ninguna fase de alineamiento; el checkpoint público corresponde al mejor checkpoint de validación de esa ejecución.

## Capacidades

- Generación de texto por continuación: el modelo recibe un contexto y produce texto coherente con él, sin interpretarlo como instrucción.
- Modelado de lenguaje en inglés y ruso, con cobertura limitada y variable según dominio y prompt.
- Generación y continuación de código en Python, C y C++.
- Capacidad de servir como base para ajuste fino supervisado (SFT) o adaptación de dominio por parte del usuario.
- Soporte de inferencia con el runtime propio ClyxBox, con opciones de muestreo (temperature, top_p, top_k, repetition_penalty) y streaming.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking de forma fiable; la model card lo indica explícitamente.
- Sin capacidades de visión ni audio.

## Casos de uso

- Experimentación con arquitecturas Transformer: sirve como referencia reproducible para estudiar el efecto de GQA, RMSNorm, SwiGLU y RoPE en un modelo de 635M, con pesos y configuración públicos.
- Continuación de texto multilingüe en inglés y ruso: útil para pruebas de generación con contextos de hasta 2.048 tokens, por ejemplo en la generación de variantes de texto o completado de párrafos.
- Generación de código asistida en dominios acotados: al haberse entrenado con Python, C y C++, puede completar fragmentos de código en esos lenguajes, siempre con revisión humana y sin garantía de corrección.
- Base para ajuste fino supervisado: el checkpoint BASE es el punto de partida natural para quien quiera construir un asistente conversacional o un modelo de dominio mediante SFT o DPO.
- Investigación sobre tokenización y multilingüismo: el vocabulario de 32.768 tokens ByteLevel BPE permite estudiar el reparto de tokens entre inglés, ruso y código, y su impacto en la pérdida.
- Evaluación comparativa de modelos pequeños from-scratch: útil como línea base en estudios académicos sobre escalado, currículos de datos y recetas de entrenamiento.
- Prototipado de pipelines de inferencia: el runtime ClyxBox y los tres shards safetensors permiten probar carga, sharding y precisión (FP32/BF16/FP16) en entornos con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se reclaman puntuaciones de MMLU, GSM8K, ARC, HumanEval ni de ningún otro benchmark para esta versión, y advierte de que una pérdida de lenguaje menor no implica capacidad de seguir instrucciones ni de razonar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,5 GB solo para pesos, más caché KV y activaciones; en la práctica, unos 3-4 GB con contexto de 2.048 tokens.
- VRAM estimada en BF16/FP16: aproximadamente 1,3 GB para pesos, más caché KV y activaciones; alrededor de 2 GB en total con contexto completo.
- GPU recomendadas: NVIDIA A100 SXM4 80 GB fue la hardware de entrenamiento; para inferencia basta con una GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) o una T4 para pruebas en FP32.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en FP32 y 2 GB en BF16/FP16.
- Opciones de despliegue: el runtime oficial ClyxBox (PyPI, versión 2026.12.3) es la vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El modelo usa BF16 nativo en GPUs CUDA compatibles (por ejemplo A100) y FP32 en el resto, incluida la T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Estado |
|---|---|---|---|---|---|
| Clyx 0.3-NM-BASE | 635,5M | 2.048 | Apache-2.0 | en, ru, código | Disponible en HF |
| Modelos de ~600M tipo GPT-2 medium | ~355M | 1.024 | MIT (pesos originales) | en | Referencia histórica |
| Modelos de ~1B tipo TinyLlama | ~1,1B | 2.048 | Apache-2.0 | en | Disponible en HF |
| Modelos de ~500M tipo Qwen2.5-0.5B | ~494M | 32.768 | Apache-2.0 | multilingüe | Disponible en HF |

La comparación con alternativas de la misma categoría es limitada porque la información disponible no incluye benchmarks del modelo. Frente a TinyLlama o Qwen2.5-0.5B, Clyx 0.3-NM-BASE ofrece un contexto mucho menor (2.048 frente a 32.768 tokens) y una cobertura de idiomas más restringida (inglés y ruso), pero comparte la licencia Apache-2.0 y el enfoque from-scratch. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- No está ajustado por instrucciones ni alineado: no debe usarse como chatbot, agente autónomo ni asistente conversacional de producción sin un SFT previo.
- Puede producir texto incompleto, repetitivo, gramaticalmente incorrecto, factualmente erróneo o incoherente.
- Riesgo alto de alucinación: no es una base de datos factual y no debe usarse como fuente de verdad.
- Cobertura lingüística limitada a inglés y ruso; el rendimiento varía sustancialmente según idioma, dominio, prompt y parámetros de muestreo.
- Contexto máximo de 2.048 tokens, inferior al de muchos modelos contemporáneos de tamaño similar.
- Sin soporte fiable de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- La licencia Apache-2.0 del repositorio no sustituye las obligaciones de las licencias de los datasets originales de entrenamiento; conviene revisarlas antes de redistribución comercial o uso en producto.
- El corpus de entrenamiento es privado y no se incluye en el repositorio, lo que limita la auditabilidad de los datos.
- El modelo se distribuye en FP32 (2,54 GB en tres shards); no se ofrecen versiones cuantizadas oficiales.
- El runtime ClyxBox es específico del proyecto y no hay integración documentada con ecosistemas estándar como vLLM o llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/syntropic-clx/Clyx_0.3-NM-BASE
- Runtime ClyxBox en PyPI: https://pypi.org/project/clyxbox/
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
