# prathamkode/particle-1.8

## Resumen

Particle 1.8 es un modelo de lenguaje conversacional compacto de aproximadamente 109,5 millones de parámetros, entrenado desde cero por el desarrollador independiente prathamkode. Se trata de la octava iteración de la familia Particle, construida sobre la misma base preentrenada con unos 2.000 millones de tokens de texto educativo público que Particle 1.0, y sobre la que se han aplicado sucesivas rondas de ajuste supervisado (SFT). La versión 1.8 parte de los pesos de Particle 1.7 y aplica un segundo ciclo de SFT continuado de 2 épocas sobre unas 120.000 pares de pregunta-respuesta y conversación corta.

El modelo emplea una arquitectura de decodificador estilo Llama (RoPE, SwiGLU, RMSNorm) con 12 capas, dimensión oculta de 768 y 12 cabezas de atención, junto con un tokenizador BPE a nivel de byte de 32.000 entradas y una ventana de contexto de 2.048 tokens. Su relevancia no reside en capacidades de propósito general, sino en ser un caso de estudio reproducible de entrenamiento desde cero y de dinámicas de SFT continuado con mezcla de repetición (replay) a escala de ~100M de parámetros, con pesos publicados bajo licencia MIT.

El foco declarado del ajuste es el conocimiento factual sobre el sistema solar para un público infantil, complementado con una mezcla de repetición general (ciencia de secundaria, pares conversacionales filtrados de código y semillas de modales y hechos). Según la model card, esta iteración elimina la contaminación de plantillas sintéticas de métricas orbitales que arrastraba la 1.7 y eleva la precisión estricta en preguntas del sistema solar de 4/40 a 24/40.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama (RoPE, SwiGLU, RMSNorm) |
| Parametros totales | 109.529.856 (~109,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |
| Capas / dimension oculta / cabezas | 12 / 768 / 12 |
| Tokenizador | BPE a nivel de byte personalizado, vocabulario de 32k |
| Precision de pesos | bfloat16 |
| Tamano del repositorio | 0,2 GB |
| Descargas en Hugging Face | 440 |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso de estilo Llama, con normalización RMSNorm, activación SwiGLU y embeddings posicionales rotatorios (RoPE). El modelo se inicializa de forma aleatoria: no es un fine-tune de Llama, SmolLM ni de ningún checkpoint público, según declara el autor. El entrenamiento se organiza en tres fases. Primero, un preentrenamiento con unos 2.000 millones de tokens de texto educativo público (la misma base que Particle 1.0). Después, un primer SFT (etapa v1.7) de 2 épocas y 15.146 pasos de optimizador, con decaimiento coseno de 2e-5 a 2e-6, longitud de secuencia 1024 y tamaño de lote efectivo 32, sobre una mezcla interna de unas 242.000 filas de pregunta-respuesta y chat.

La etapa 2, que da lugar a la versión 1.8, parte solo de los pesos de Particle 1.7 (weights-only) y aplica 2 épocas adicionales y 7.518 pasos de optimizador con decaimiento coseno de 5e-6 a 5e-7, warmup lineal del 3 %, longitud de secuencia 1024, lote efectivo 32 y weight decay de 0,01, sobre 120.296 filas (98.000 de Q&A del sistema solar y 22.296 de mezcla general de repetición). La pérdida de validación final en el conjunto reservado fue de 0,4973. La mezcla exacta de SFT no se publica. No se documenta RLHF, DPO ni alineamiento de seguridad más allá de la propia mezcla de SFT.

## Capacidades

- Generación de texto conversacional multi-turno breve, con plantilla de chat propia (`apply_chat_template`).
- Respuesta a preguntas factuales, con especial énfasis en astronomía y sistema solar a nivel infantil.
- Recuerdo de hechos de ciencia de secundaria incluidos en la mezcla de repetición.
- Conversación corta con semillas de modales y cortesía.
- Detención limpia de generación: 95 % de paradas EOS correctas dentro de 64 tokens.
- No soporta tool calling ni function calling de forma documentada.
- No soporta razonamiento agéntico ni multi-paso de forma fiable (limitación declarada por el autor).
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades multimodales.

## Casos de uso

- Estudio de entrenamiento desde cero: sirve como referencia reproducible para analizar cómo evoluciona un modelo de ~100M de parámetros a lo largo de preentrenamiento y sucesivos SFT, comparando checkpoints de la familia Particle.
- Investigación de dinámicas de replay en SFT continuado: la mezcla de 98.000 filas de dominio específico con 22.296 de repetición general permite estudiar el olvido catastrófico y la transferencia entre dominios a pequeña escala.
- Demostraciones educativas de astronomía para niños: responde preguntas básicas sobre planetas y sistema solar con una precisión estricta de 24/40 en el benchmark interno, suficiente para prototipos de aula o juguetes conversacionales.
- Evaluación de contaminación de plantillas: útil para medir cómo el ajuste intensivo en un dominio puede filtrarse en prompts de superlativo no relacionados, un fenómeno documentado en esta iteración.
- Prototipado rápido en local: con 109,5M de parámetros y pesos en bfloat16, cabe en cualquier GPU de consumo e incluso en CPU, lo que facilita demos sin infraestructura dedicada.
- Pruebas de pipelines de inferencia: sirve como modelo de juguete para validar integraciones con transformers, text-generation-inference o endpoints compatibles antes de pasar a modelos mayores.
- Benchmarking de métodos de parada: su 95 % de EOS limpio dentro de 64 tokens lo hace útil para comparar estrategias de decodificación y control de longitud.

## Benchmarks y rendimiento

La model card publica un benchmark factual de 100 preguntas en contexto cero (`do_sample=False`, `max_new_tokens=64`):

| Modelo | Parametros | Estricto | Ponderado | Sistema solar (40) | Parada EOS | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Particle 1.8 | 109,5M | 35/100 | 38,0 % | 24/40 (+4p) | 95 % | 23,9 |
| Particle 1.7 | 109,5M | 20/100 | 23,0 % | 4/40 (+4p) | 96 % | 16,0 |
| Particle 1.0 | 109,5M | 11/100 | 14,5 % | 5/40 (+1p) | 49 % | 48,2 |
| Particle 2.0 | 109,5M | 11/100 | 12,0 % | 2/40 | 89 % | 27,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,22 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica menos de 1 GB.
- En cuantización de 8 bits o 4 bits (si se generan variantes, no documentadas): por debajo de 0,15 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 sin problemas.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference` en el repo) y endpoints compatibles; no se documentan variantes GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera decodificación muy rápida en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---:|---|---|---|
| Particle 1.8 | 109,5M | 2.048 | MIT | Chat factual infantil, sistema solar | Hugging Face (440 descargas) |
| Particle 1.7 | 109,5M | 2.048 | MIT | Iteración previa, con contaminación de plantillas | Hugging Face |
| Particle 1.0 | 109,5M | 2.048 | MIT | Base preentrenada + SFT inicial | Hugging Face |
| Particle 2.0 | 109,5M | 2.048 | MIT | Iteración alternativa con peor rendimiento factual | Hugging Face |

No se dispone de comparación con modelos de terceros de tamaño similar (por ejemplo, SmolLM o TinyLlama) en la información proporcionada, ya que el autor solo compara con iteraciones de su propia familia.

## Limitaciones y advertencias

- Capacidad muy reducida (~109,5M de parámetros, ~2.000 millones de tokens de preentrenamiento): rendimiento débil en razonamiento, contexto largo y uso de herramientas.
- El SFT continuado, muy ponderado hacia hechos del sistema solar, puede filtrar datos astronómicos en prompts de superlativo no relacionados y reduce ligeramente el recuerdo no solar respecto a Particle 1.7.
- Riesgo elevado de alucinación y autocontradicción, reconocido por el autor.
- Modelo centrado en inglés; no se garantiza calidad en otros idiomas.
- Sin ajuste de preferencias ni alineamiento de seguridad más allá de la mezcla de SFT: no apto como asistente de producción ni como fuente de hechos.
- No es un modelo de código; el autor lo desaconseja explícitamente para esa tarea.
- Licencia MIT permite uso comercial, pero la mezcla de datos de entrenamiento no se publica, lo que limita la auditabilidad del dataset.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathamkode/particle-1.8
- Particle 1.0: https://huggingface.co/prathamkode/particle-1.0
- Particle 1.6: https://huggingface.co/prathamkode/particle-1.6
- Particle 1.7: https://huggingface.co/prathamkode/particle-1.7
