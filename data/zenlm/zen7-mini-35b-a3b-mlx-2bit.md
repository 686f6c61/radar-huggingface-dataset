# zenlm/zen7-mini-35b-a3b-mlx-2bit

## Resumen

Zen 7 Mini (zen7-mini-35b-a3b-mlx-2bit) es una edición comprimida del modelo Zen 7 (35B-A3B MoDE) de Hanzo AI, Inc. y Zoo Labs Foundation, publicada bajo el identificador zenlm en Hugging Face. Se trata de una versión cuantizada a 2 bits mediante KL-QAT (Quantization-Aware Training calibrado con divergencia KL) que conserva la arquitectura completa del modelo profesor —35B de parámetros totales con aproximadamente 3B activos, backbone MoE disperso con 256 expertos enrutados y top-8 routing más un experto compartido denso— en lugar de reducir el número de parámetros.

La relevancia del modelo radica en su enfoque de compresión asimétrica: en lugar de aplicar cuantización uniforme a 2 bits, preserva a mayor precisión 357 tensores sensibles (puertas de routing, normas, atención y proyecciones del experto compartido) y comprime únicamente 114 tensores de expertos enrutados internos. El resultado es un checkpoint de aproximadamente 23 GiB (25,2 GB) que cabe en portátiles Apple Silicon y reduce el MSE de cuantización un 21,1 % frente a una cuantización naive a 2 bits.

El modelo está pensado para inferencia local en Apple Silicon mediante MLX, hanzo-engine (Metal nativo) y Hanzo Desktop, e incluye pesos multimodales de visión (893 MB) y un módulo de Multi-Token Prediction (484 MB) en shards dedicados a mayor precisión. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoDE (Mixture of Depths/Experts) dispersa: 256 expertos enrutados con top-8 routing + experto compartido denso; 40 capas híbridas Gated DeltaNet + sparse-attention; tabla de embeddings n-gram de 20B; módulo MTP de 2B |
| Parámetros totales | 55.518.000.128 (según safetensors); ~35B en el backbone MoE según model card |
| Parámetros activos | ~3B (backbone 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 2-bit KL-QAT de precisión mixta asimétrica (expertos enrutados internos a 2 bits; 357 tensores sensibles a mayor precisión); existe variante MLX 4-bit del modelo base |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards; incluye zen7_loop_weights.safetensors, model-vision.safetensors y model-mtp-e45bb9529.safetensors |

## Arquitectura y entrenamiento

El backbone es un transformer disperso MoDE con 256 expertos enrutados, routing top-8 y un experto compartido denso, distribuido en 40 capas que combinan Gated DeltaNet (atención lineal) con sparse-attention. A esta estructura se añaden tres componentes diferenciados: una tabla de embeddings n-gram de 20B parámetros, un módulo de Multi-Token Prediction (MTP) de 2B para decodificación especulativa y pesos multimodales de visión. El modelo incorpora además un mecanismo de pesos de bucle (loop weights) sobre el tramo de capas L12..27, de 24,5 MB, que permite pasadas recurrentes solo en hanzo-engine; las builds MLX ejecutan la red de una sola pasada.

El proceso de compresión es el rasgo técnico distintivo: se aplicó KL-QAT calibrado por divergencia KL sobre 114 tensores de expertos enrutados internos, manteniendo 357 tensores sensibles (puertas de routing, normas, atención, expertos compartidos y capas del Zen 7 original) a mayor precisión. Según la model card, esto reduce el MSE medio de cuantización de 0,00012935 (2 bits naive) a 0,00010206, un 21,1 % menos, con 6/6 sondas de cualificación superadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, conversational).
- Razonamiento y codificación: el modelo base se describe como especializado en razonamiento, coding y agentes MCP.
- Soporte de MCP (Model Context Protocol) y tool calling, según los tags y la descripción del modelo base.
- Capacidades de agente y razonamiento multi-paso, orientadas a sesiones de coding agent local.
- Visión multimodal: incluye model-vision.safetensors (893 MB) con pesos de codificación visual.
- Decodificación especulativa mediante módulo MTP (2B), que acelera la generación.
- Pasadas recurrentes opcionales (loop) sobre las capas L12..27, solo en hanzo-engine.
- Capacidades multilingües limitadas al inglés (idioma declarado: en).

## Casos de uso

- Asistencia de coding en local: el modelo puede ejecutar sesiones de agente de programación sin salida a la nube mediante `hanzo dev --model zen7-mini`, inspeccionando el workspace y lanzando suites de tests, gracias a su soporte de tool calling y MCP.
- Servidor OpenAI-compatible en portátil: con `hanzo-engine serve` se expone un endpoint `/v1/chat/completions` en el puerto 36900, adecuado para prototipar aplicaciones que consuman una API estándar sin infraestructura cloud.
- Procesamiento de documentos con imagen: los pesos de visión permiten tareas de comprensión de capturas, diagramas o documentos escaneados en flujos locales donde la privacidad impide enviar datos a un proveedor externo.
- Automatización de agentes multi-paso: el modelo base está descrito como agente MCP, por lo que encaja en pipelines que encadenan llamadas a herramientas y requieren razonamiento secuencial con contexto de conversación.
- Desarrollo offline en entornos restringidos: al ejecutarse completamente en Apple Silicon con Hanzo Desktop, sirve para equipos con requisitos de cero egress o sin conectividad.
- Experimentación e investigación en compresión: la variante KL-QAT es útil para estudiar el impacto de la cuantización asimétrica a 2 bits sobre arquitecturas MoE, comparando con el modelo profesor de 35B-A3B.
- Generación asistida con decodificación especulativa: el módulo MTP incluido permite evaluar técnicas de drafting especulativo en MLX frente a generación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente reporta métricas internas de compresión y verificación:

| Métrica | Resultado |
|---|---|
| Sondas de cualificación | 6/6 PASS |
| MSE de cuantización (2 bits naive) | 0,00012935 |
| MSE de cuantización (KL-QAT 2 bits) | 0,00010206 |
| Reducción de MSE | 21,1 % |
| Expertos enrutados comprimidos | 114 tensores |
| Tensores sensibles preservados | 357 tensores |
| Huella en disco del checkpoint | 22,94 GiB (~23 GiB / 25,2 GB) |

## Requisitos de hardware

- VRAM/espacio unificado estimado: ~23 GiB (25,2 GB de repo) para el checkpoint completo en 2 bits KL-QAT.
- Plataforma objetivo: Apple Silicon (MLX, Metal nativo mediante hanzo-engine); no se menciona soporte CUDA en la información disponible.
- Cabe en portátiles Apple Silicon con memoria unificada de 32 GB o superior; con 24 GB el margen es muy ajustado al sumar el runtime y el contexto.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está empaquetado para memoria unificada de Apple Silicon. No se indican requisitos para A100, H100 o RTX 4090.
- Opciones de despliegue: hanzo-engine (servidor OpenAI-compatible), Hanzo Desktop (inferencia offline 1-click), mlx-lm (API de Python y CLI `mlx_lm.generate`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zen7-mini-35b-a3b-mlx-2bit | ~35B (55,5B en safetensors) | ~3B | no disponible | MLX 2-bit KL-QAT | Apache 2.0 | Hugging Face (MLX) |
| zenlm/zen7-35b-a3b (profesor) | ~35B | ~3B | no disponible | completa, MLX 4-bit y GGUF | Apache 2.0 | Hugging Face |
| zenlm/zen7-coder-35b-a3b-mlx-4bit | ~35B | ~3B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada; los únicos modelos comparables documentados son las variantes de la propia familia Zen 7.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea degradado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Cuantización agresiva a 2 bits: aunque KL-QAT reduce el MSE un 21,1 %, persiste pérdida de calidad frente al modelo profesor, especialmente en tareas de razonamiento fino y código.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de tasa de alucinación.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Plataforma: empaquetado exclusivamente para MLX/Apple Silicon; no hay pesos GGUF ni soporte CUDA documentado para esta variante de 2 bits.
- El bucle recurrente (loop) solo funciona en hanzo-engine; en mlx-lm se ejecuta la red de una sola pasada, por lo que el comportamiento difiere según el runtime.
- Ecosistema propietario parcial: Hanzo Desktop y hanzo-engine son herramientas del propio proveedor; conviene evaluar su madurez y soporte antes de depender de ellas en producción.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo derivado conviene conservar los avisos de atribución correspondientes.
- Repositorio sin descargas ni likes en el momento de la consulta: madurez y validación por la comunidad aún no demostradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- Modelo base (profesor): https://huggingface.co/zenlm/zen7-35b-a3b
- Variante MLX 4-bit del base: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Variante GGUF del base: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Zen 7 Coder (MLX 4-bit): https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Hanzo Desktop: https://hanzo.app
- Descarga de Hanzo: https://hanzo.ai/download
- Perfil de Zoo Labs / Zen LM en Hugging Face: https://huggingface.co/zenlm
