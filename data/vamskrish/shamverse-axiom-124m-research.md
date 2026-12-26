# vamskrish/shamverse-axiom-124m-research

## Resumen

ShamVerse Axiom-124M es un modelo de lenguaje nativo de tipo decoder-only desarrollado por Vamshi Krishna Adam (ShamVerse, investigador independiente), presentado en un informe tecnico en diciembre de 2026. Se trata de un experimento de entrenamiento *from-scratch* con 123.980.544 parametros entrenables (124M redondeados) sobre un corpus derivado de FineWeb (configuracion sample-10BT, revision 9bb295dd...), con un contexto maximo de 1.024 tokens.

El modelo resuelve el objetivo de investigacion basico de construir un LM nativo con arquitectura Transformer moderna (atención agrupada por consultas, SwiGLU, RoPE, RMSNorm previa) desde cero, y el informe documenta tanto las metricas de entrenamiento como una evaluacion posterior al entrenamiento (SFT y PPO). Es relevante ahora por su caracter de informe de recuperacion de un checkpoint local con integridad verificada por SHA-256, y por su postura explicita sobre la importancia del *evaluation-driven release gating* frente al escalado ciego.

**Importante:** el repositorio es solo documentacion; **no se publican pesos, datos ni endpoint ejecutable**. La licencia y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención agrupada por consultas (GQA), SwiGLU y RoPE |
| Parametros totales | 123.980.544 (124M redondeados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | No publicados. Mencion de tres ficheros locales de 495.931.632 bytes cada uno, verificados por SHA-256 contra sus manifiestos |

**Detalles de configuracion:**

| Componente | Valor |
|---|---|
| Vocabulario | 32.000 tokens BPE a nivel de byte nativo |
| Ancho / bloques | 768 / 12 |
| Cabeceras Q / cabeceras KV agrupadas | 12 / 4 |
| Ancho por cabecera de atencion | 64 |
| Ancho intermedio SwiGLU | 2.912 |
| Base de embeddings rotatorios | 10.000 |
| Normalizacion | RMSNorm pre-capa, epsilon 1e-5 |
| Dropout y sesgos de proyeccion | Ninguno |
| Embeddings | Entrada y salida compartidas (tied) |

## Arquitectura y entrenamiento

Cada bloque aplica atencion causal agrupada por consultas pre-normalizada con embeddings rotatorios en consulta y clave, una actualizacion residual, un MLP SwiGLU pre-normalizado y una segunda actualizacion residual. La atencion agrupa las cabeceras KV: cada cabecera KV sirve a tres cabeceras Q. La proyeccion de salida reutiliza los pesos del embedding de entrada. El conteo se desglosa como 32.000 x 768 de embedding de tokens + 12 x [2 x 768^2 + 2 x 768 x 256 + 3 x 768 x 2.912 + 2 x 768] + 768 parametros de normalizacion final = 123.980.544. La configuracion de entrenamiento observada habilita checkpointing de activaciones y desactiva dropout; la inferencia incluye cache KV.

El manifiesto de procedencia de la version V4 identifica FineWeb (configuracion sample-10BT, split de entrenamiento, revision 9bb295ddab0e05d785b879661af7260fed5140fc), transmitido en streaming y filtrado localmente con deduplicacion exacta y aproximada, eliminacion de solapamiento con benchmarks, redaccion de privacidad y filtrado semantico de seguridad (ninguno garantiza eliminacion completa). El inventario local de splits registra 4.170.393 documentos de entrenamiento (2.482.227.969 tokens empaquetados), 42.560 de validacion (25.431.681 tokens) y 42.705 de test (25.383.259 tokens). La version V4 ejecuto 80.751 pasos de optimizador sobre 2.646.048.768 posiciones de token (posiciones repetidas, no tokens unicos del corpus).

El entrenamiento uso CUDA FP16, secuencia de 1.024, microbatch 1, 32 pasos de acumulacion de gradiente, AdamW (betas 0,9 y 0,95, weight decay 0,1), clipping de norma 1,0 y entropia cruzada troceada por bloques. El plan final registrado bajo el *learning rate* de 6e-5 a 6e-6. En el paso 78.500 se registro la mejor entropia cruzada de validacion, 3,4824 nats/token (perplejidad aproximada de 32,54), como estimacion muestreada de validacion. Se registraron tambien adaptacion supervisada a instrucciones, aprendizaje de recompensa y PPO; existe una rama separada de razonamiento-SFT recuperada, sin nueva puntuacion independiente de razonamiento en el informe.

## Capacidades

- Generacion autoregresiva de texto en ingles (corpus derivado de FineWeb), con contexto de hasta 1.024 tokens.
- Ajuste posterior a instrucciones (SFT) y PPO, aunque con resultados operativos pobres.
- Evaluacion de candidatos en cero-tiros mediante puntuacion de verosimilitud normalizada por longitud.
- Razonamiento clase *thinking*: la rama separada de razonamiento-SFT existe pero no puntuada; no se detalla el formato de etiquetas think.
- Tool calling / function calling: no disponible; sin benchmark especifico de correctitud JSON.
- Uso como agente multi-paso: no disponible; sin benchmark de agentes de horizonte largo.
- Multilingue: no disponible; solo se asume ingles por FineWeb.
- Vision, audio: no disponible.

## Casos de uso

- **Aprendizaje e investigacion sobre arquitecturas transformer**: el informe documenta cada hiperparametro, el conteo exacto de parametros y la configuracion de entrenamiento, lo que lo hace util como material didactico y de reproduccion para cursos y estudios de escalado de juguete.
- **Estudio de pipeline de entrenamiento completo (preentrenamiento, SFT, RLHF/PPO)**: permite analizar como un modelo de 124M se comporta en cada etapa con presupuestos de computo limitados; la comparacion entre SFT y PPO en la suite de chat (2/8 frente a 1/8) es un caso de estudio sobre por que el RLHF basico no mejora la generacion directa.
- **Investigacion sobre *evaluation-driven release gating***: el informe sirve como plantilla de gate de publicacion (integridad del checkpoint, linaje, evaluacion de chat, escalado de emergencia, promocion) sin liberar pesos, aplicable a equipos que definan politicas de publicacion de checkpoints.
- **Estudio de deduplicacion y filtrado de corpus**: el manifiesto de procedencia documenta deduplicacion exacta/aproxima, eliminacion de solapamiento con benchmarks y redaccion de privacidad, util para replicar criterios en otros proyectos *from-scratch*.
- **Evaluacion con puntuacion de verosimilitud normalizada por longitud**: el metodo usado (HellaSwag, PIQA, ARC-Easy, WinoGrande, BoolQ, 16.987 ejemplos) es reutilizable para comparar checkpoints intermedios sin harness oficial.
- **Benchmark de inferencia en hardware consumer**: la medicion historica en RTX 2060 (23,06 ms por *forward* de 256 tokens, 11.103 tokens/s, 550,8 MB pico) sirve como referencia de rendimiento en GPU modestas para modelos de este tamano.

## Benchmarks y rendimiento

Evaluacion local personalizada en cero-tiros con puntuacion de log-verosimilitud de candidatos, normalizacion por longitud y splits de validacion fijados por revision. **No son puntuaciones oficiales comparables con lm-evaluation-harness.**

| Dataset | Ejemplos | Precision normalizada por longitud |
|---|---:|---:|
| HellaSwag | 10.042 | 26,84% |
| PIQA | 1.838 | 57,89% |
| ARC-Easy | 570 | 31,23% |
| WinoGrande | 1.267 | 49,01% |
| BoolQ | 3.270 | 45,47% |
| Media macro | 16.987 total | 42,09% |

**Otras cifras:**

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (paso 78.500, estimacion muestreada) | 3,4824 nats/token (ppl ~32,54) |
| Precision de preferencia por pares (validacion de recompensa) | 70% |
| Suite de chat directa (smoke test, 8 casos, SFT) | 2/8 satisfactorios |
| Suite de chat directa (smoke test, 8 casos, PPO) | 1/8 satisfactorios |
| Escalado de emergencia | Fallo en ambas puertas de candidato |
| Rendimiento en RTX 2060 (batch 1, forward completo de 256 tokens, 20 iteraciones) | 23,06 ms por forward; 11.103 tokens/s; 550.810.624 bytes pico asignados |

No hay benchmark independiente actual de aritmetica abierta, correctitud JSON de tool calls, codigo ni agentes de horizonte largo para este checkpoint de 124M. Los pilotos previos de razonamiento nativo son evidencia separada y no puntuaciones de Axiom-124M.

## Requisitos de hardware

- **VRAM estimada**: el pico asignado medido en un *forward* completo de batch 1 y 256 tokens es de 550,8 MB (incompatible con cuantizacion enlistada, no disponible). Con 124M parametros en FP16 los pesos ocupan unos 248 MB; la memoria real depende del estado del optimizador y del cache KV (no se publica la huella de inferencia autoregresiva).
- **GPU recomendadas**: no disponible como recomendacion oficial; el informe usa una RTX 2060 para la medicion historica.
- **GPU consumer**: cabe en cualquier GPU consumer moderna con al menos ~1 GB de VRAM para inferencia FP16; no se ha documentado con mas detalle.
- **Despliegue**: no disponible; no se publican pesos ni formatos GGUF o safetensors, por lo que no hay soporte verificable de llama.cpp, vLLM, TGI u Ollama.
- **Latencia y throughput**: 23,06 ms por *forward* de 256 tokens y 11.103 tokens/s en RTX 2060 (throughput de *forward*, no decodificacion autoregresiva ni latencia de servidor). No disponible la latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| ShamVerse Axiom-124M | 123.980.544 | 1.024 | 42,09% macro en suite local propia | no disponible | no |
| GPT-2 (referencia de tamano) | 124M | 1.024 | no disponible en esta ficha | no disponible | no disponible |
| GPT-2 Medium (referencia proxima) | 355M | 1.024 | no disponible en esta ficha | no disponible | no disponible |

No hay modelos similares documentados en la informacion proporcionada con puntuaciones directamente comparables; las cifras de evaluacion propias del informe no son equiparables a leaderboards estandar. Cualquier comparacion numerica adicional seria especulativa y no se incluye.

## Limitaciones y advertencias

- El repositorio es solo documentacion: **no hay pesos, datos de entrenamiento ni endpoint ejecutable**; no es posible reproducir la inferencia.
- Evaluacion de generacion directa muy debil: 2/8 en chat SFT y 1/8 en chat PPO; el escalado de emergencia fallo en ambas puertas. El informe califica la preparacion para publicacion como **bloqueada**.
- Riesgo alto de alucinacion y degradacion en tareas abiertas: la puntuacion macro de 42,09% es baja y las metricas de chat son malas.
- Contexto limitado a 1.024 tokens: no es evidencia de razonamiento sobre contextos largos ni de memoria conversacional extendida.
- Idiomas no documentados; previsiblemente sesgo hacia el ingles por proceder de FineWeb.
- La perplejidad de 3,4824 nats/token es una estimacion muestreada de validacion, no una evaluacion independiente completa.
- Las metricas de evaluacion propias no son comparables con lm-evaluation-harness; no deben colocarse en tablas de leaderboards sin reproducecion en harness emparejado.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido.
- Derechos posteriores y revision humana calificada de seguridad permanecen pendientes segun el informe.
- Los filtros de datos no garantizan eliminacion completa de contenido sensible ni de solapamiento con benchmarks.
- La verificacion SHA-256 cubre los tres ficheros locales de 495.931.632 bytes, pero estos no se han subido.
- Los smoke tests de chat son pequenos, deterministicos y parcialmente basados en reglas; no constituyen validacion humana de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-axiom-124m-research
- Dataset FineWeb (HuggingFaceFW/fineweb): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Pilotos de razonamiento nativo previos: https://huggingface.co/vamskrish/shamverse-native-reasoning
- Articulos referenciados en los tags (titulos no disponibles en la informacion): arXiv:2406.17557, arXiv:2305.13245, arXiv:2104.09864, arXiv:2002.05202, arXiv:2203.15556
