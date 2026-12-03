# OpenBlade/Katana-1B

## Resumen

Katana-1B (denominado internamente `VortexV4` / `fuser`) es un modelo de lenguaje de tipo base, desarrollado por OpenBlade, con arquitectura transformer densa decoder-only entrenada desde cero. Cuenta con 1.223.233.608 parámetros totales (1.021.910.088 no pertenecientes a embeddings) y una ventana de contexto de 4.096 tokens. Su propuesta no es competir en rendimiento bruto, sino servir de prueba de concepto para dos innovaciones del autor: el optimizador Avalanche (que reduce el uso de memoria de gradientes y estados del optimizador hasta un 99,99 % en teoría y un 99,8 % en su caso concreto sobre una RTX 3060 de 12 GB) y un conjunto de mecanismos arquitectónicos propietarios basados en modulación gaussiana y fases Kaprekar en el RoPE.

El modelo se ha entrenado con aproximadamente 12.000 millones de tokens a lo largo de unos 700.000 pasos, lo que lo sitúa en la mitad del punto Chinchilla para su tamaño, es decir, deliberadamente infraentrenado. La mezcla de datos es aproximadamente 52 % matemáticas y código y 48 % ciencia y texto web general. El autor sostiene que, gracias a la arquitectura y al pipeline de entrenamiento personalizados, el modelo alcanza hitos lingüísticos (ortografía, gramática, puntuación) con unos 5.000 millones de tokens, la mitad de lo habitual en un transformer de 1B.

Es relevante ahora como artefacto de investigación abierta: publicación de pesos en safetensors bajo licencia Apache 2.0, tokenizador propio de 65.535 tokens y documentación de integración para llama.cpp. No obstante, se trata de un modelo base sin SFT ni destilación, por lo que funciona como motor de autocompletado y no como asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (`VortexV4` / `fuser`) con modulación gaussiana por bloque y fases Kaprekar en RoPE |
| Parámetros totales | 1.223.233.608 (1.021.910.088 no-embedding) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible (pesos publicados en BF16 + FP32 para `GaussianMod`) |
| Idiomas soportados | Inglés (capacidades multilingües limitadas según el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 + FP32), 2,28 GiB, 473 tensores |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 36 capas con `d_model = 1.536`, 24 cabezas de atención (`head_dim = 64`) con proyección QKV fusionada y SDPA causal, y un MLP SwiGLU con dimensión de feed-forward de 4.096 sin sesgo. La normalización es Pre-LayerNorm con sesgo (`eps = 1e-5`) y el positional encoding combina RoPE escalado con NTK (`theta = 1.000.000`) con una modulación de fase derivada del ciclo de Kaprekar (6174). El tokenizador es un BPE a nivel de byte propio de 65.535 tokens, con embeddings y `lm_head` atados (`tok_emb` / `lm_head`).

Sobre el bloque estándar se añaden tres mecanismos propietarios: una compuerta de contexto de embedding (`ctx_gate`) que modula cada dimensión del embedding antes del primer bloque mediante una sigmoide; un `GaussianMod` por bloque que calcula un radio de Mahalanobis diagonal aprendido a partir de `ln1(x)` en FP32 y escala la salida de atención antes de la suma residual (`a = a * (beta + alpha * exp(-0.5 * r^2))`); y los desplazamientos de fase Kaprekar en RoPE, que derivan una firma de 4 dígitos a partir de estadísticas de activación y la mapean a offsets de fase deterministas por capa y cabeza.

El entrenamiento se realizó desde cero con el optimizador `GPUFactorizedAdamV2` y una extensión de contexto posterior con `Avalanche4Bit`. Se procesaron unos 12.000 millones de tokens en aproximadamente 700.000 pasos, con una mezcla de datos de 52 % matemáticas/código y 48 % ciencia/web general. No se ha aplicado SFT, RLHF, DPO ni destilación en esta versión.

## Capacidades

- Generación de texto básico en inglés como modelo base de autocompletado.
- Conocimiento de hechos y fórmulas sencillas (por ejemplo, el área de un círculo, definiciones de conceptos comunes).
- Trazas ligeras de razonamiento, según el autor, adquiridas de forma incidental durante el preentrenamiento.
- Capacidades multilingües limitadas y con vinculación débil, pese a estar entrenado principalmente en inglés.
- Soporte de tool calling / function calling: no disponible en esta versión.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor lo lista explícitamente como fuera de alcance.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Investigación sobre optimizadores de bajo consumo de memoria: el modelo sirve como referencia reproducible para validar Avalanche frente a AdamW en hardware de gama consumer, dado que su entrenamiento cupo en una RTX 3060 de 12 GB.
- Estudio de mecanismos arquitectónicos alternativos: permite analizar el efecto de la modulación gaussiana y las fases Kaprekar en la convergencia y en la calidad lingüística frente a un transformer estándar del mismo tamaño.
- Punto de partida para fine-tuning supervisado: al ser un modelo base con licencia Apache 2.0 y pesos safetensors, puede adaptarse a dominios concretos (matemáticas, código, idiomas) mediante SFT sobre datasets propios.
- Experimentación con tokenizadores personalizados: su vocabulario BPE de 65.535 tokens seguro para `uint16` es útil para estudiar eficiencia de embeddings y compatibilidad con formatos binarios compactos.
- Pruebas de integración en llama.cpp: el repositorio incluye documentación de integración (`LLAMACPP_INTEGRATION.md`) que facilita evaluar el modelo en runtimes de inferencia locales.
- Docencia y divulgación sobre entrenamiento de LLM: su escala pequeña y su carácter infraentrenado lo hacen adecuado para ilustrar el ciclo completo de preentrenamiento, desde la tokenización hasta la evaluación de hitos lingüísticos.
- Prototipado de aplicaciones de autocompletado en inglés: puede emplearse como motor de sugerencia de texto en entornos controlados donde no se requiera razonamiento ni fidelidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una "Benchmark Graph" en la model card, pero los datos numéricos no se incluyen en la información proporcionada. Las únicas referencias cualitativas son que el modelo alcanza hitos de ortografía, gramática y puntuación con unos 5.000 millones de tokens vistos y que hacia los 9.000 millones de tokens podía calcular de forma casi consistente el área de un círculo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3 GB de pesos; en 4 bits, alrededor de 0,7 GB, aunque no se han publicado ficheros GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe holgadamente en GPU consumer; el propio autor entrenó el modelo en una RTX 3060 de 12 GB.
- Opciones de despliegue: llama.cpp (con documentación de integración incluida), PyTorch nativo con safetensors y, previsiblemente, vLLM o TGI tras convertir los pesos, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Katana-1B | 1,22 B | 4.096 | Apache 2.0 | Base, sin SFT | Arquitectura propietaria con modulación gaussiana; infraentrenado (12B tokens) |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Base y chat | Entrenado con ~3T tokens; arquitectura Llama estándar |
| Qwen2.5-1.5B | 1,54 B | 32.768 | Apache 2.0 | Base e instruct | Contexto largo y buen rendimiento multilingüe |
| SmolLM2-1.7B | 1,7 B | 8.192 | Apache 2.0 | Base e instruct | Entrenado con ~11T tokens; orientado a despliegue en dispositivo |

La comparación cuantitativa de rendimiento no está disponible para Katana-1B, por lo que no es posible establecer una posición relativa en benchmarks frente a estos modelos.

## Limitaciones y advertencias

- Ausencia total de SFT y destilación: el modelo actúa como autocompletado y no como asistente; no responde instrucciones de forma fiable.
- Alucinaciones frecuentes y vinculación laxa de hechos; puede derivar hacia dominios incorrectos (por ejemplo, pasar de lenguaje natural a código sin motivo).
- No es apto para trabajo agéntico, depuración de código, contextos largos ni respuestas basadas exclusivamente en RAG, según reconoce el propio autor.
- Entrenado principalmente en inglés; el multilingüismo es débil y poco fiable.
- Contexto limitado a 4.096 tokens, insuficiente para muchas aplicaciones de producción actuales.
- Infraentrenado (aproximadamente la mitad del punto Chinchilla), lo que limita su calidad lingüística y su conocimiento factual.
- Riesgo de sesgos heredados de la mezcla de datos web y científica, sin filtrado ni alineación documentados.
- Aunque la licencia Apache 2.0 permite uso comercial, la calidad del modelo base hace desaconsejable su despliegue directo en producción sin fine-tuning previo y evaluación exhaustiva.
- La arquitectura propietaria (modulación gaussiana, fases Kaprekar) puede no estar soportada por todos los runtimes de inferencia; conviene verificar la integración en llama.cpp antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenBlade/Katana-1B
- Documentación de integración en llama.cpp: `integrations/LLAMACPP_INTEGRATION.md` (incluida en el repositorio del modelo)
- Puntos de parche de integración: `integrations/Integrationpatchspots.txt` (incluido en el repositorio del modelo)
- Página del proyecto OpenBlade (investigación y código abierto): no disponible como URL concreta en la información proporcionada
- Aplicación iRun Studio (iOS/macOS): no disponible como URL concreta en la información proporcionada
