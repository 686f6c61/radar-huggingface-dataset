# trace-000/bitgc-lm-1b-base

## Resumen

bitgc-lm-1b-base es un modelo de lenguaje en coreano de 1.090 millones de parámetros, desarrollado por el usuario trace-000 como parte de un trabajo de fin de grado sobre modelos ternarios (1,58 bits) en coreano. Combina pesos ternarios BitNet b1.58 con una arquitectura híbrida de convolución con puerta (gated convolution) y atención, en la que solo 6 de las 24 capas son de atención y las 18 restantes son convolucionales con kernel 9.

El modelo es un checkpoint de preentrenamiento (sin ajuste por instrucciones ni conversacional) entrenado con aproximadamente 2.375 millones de tokens (unos 2,2 tokens por parámetro) sobre datos de AI Hub y Wikipedia en coreano, durante unas 33 horas en una A100. Su propósito declarado es estudiar el coste de la cuantización ternaria y el comportamiento de la arquitectura híbrida a escala de 1B, no competir como modelo de propósito general; los propios autores advierten que los resultados en benchmarks estándar están cerca del azar.

Es relevante como referencia técnica para quienes investigan modelos de pesos ternarios, arquitecturas híbridas conv-atención y entrenamiento de bajo presupuesto en idiomas distintos del inglés, con código de entrenamiento y evaluación publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con pesos ternarios BitNet b1.58: 24 bloques, 6 capas de atención (bloques 3, 7, 11, 15, 19 y 23) y 18 capas de gated convolution (kernel 9); FFN con ReLU², residual scalar, BitLinear con pesos ternarios {−γ, 0, +γ} y activaciones de 8 bits |
| Parametros totales | 1.092.923.440 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con 512 tokens en KoBEST) |
| Tipos de cuantizacion | Pesos ternarios (1,58 bits) nativos con activaciones de 8 bits (BitLinear); no se listan formatos de cuantización adicionales |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la línea BitNet b1.58: todas las capas lineales de cada bloque usan pesos ternarios {−γ, 0, +γ} con activaciones cuantizadas a 8 bits (BitLinear), FFN con activación ReLU² y residual scalar. La innovación estructural principal es la mezcla de capas: de los 24 bloques, solo 6 son de auto-atención y 18 son de gated convolution con kernel 9. Además incorpora una "recall layer gate": durante el preentrenamiento se identifica automáticamente una capa de recuperación (bloque 11) cuyo output se bloquea en la posición del primer token de respuesta (etiqueta `<|bot|>`); el registro de la medición está en `config.json` (campo `recall`). Como el texto de preentrenamiento no contiene esa etiqueta, el gate no afecta a la generación normal del modelo base.

El entrenamiento usó 2.375 millones de tokens mezclando datos de AI Hub (seis datasets de dominios técnico-científico, ciencias sociales, búsqueda de conocimiento, sentido común y desarrollo de modelos de lenguaje coreanos) con Wikipedia en coreano (CC BY-SA 4.0). Se realizaron 289.418 pasos con batch 16×512, learning rate 1,5e-4 con warmup de 3.000 pasos y decaimiento coseno, en bf16, durante aproximadamente 33 horas en una A100. La perplejidad de validación fue 9,02, frente a 9,25 de la variante anterior E1c. El tokenizador es un SentencePiece BPE de 16.384 tokens entrenado con los datos de AI Hub. No se reporta RLHF ni DPO.

## Capacidades

- Generación de texto en coreano (continuación de texto), sin ajuste conversacional ni de instrucciones.
- Razonamiento y conocimiento general limitados: los resultados en KoBEST están cerca del nivel aleatorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe restringida al coreano (idioma declarado: ko).
- Capacidad especial: gate de capa de recuperación configurable para experimentos de SFT (bloque 11, campo `recall` en `config.json`).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre cuantización ternaria: sirve como punto de partida reproducible para estudiar de dónde proviene el coste de la cuantización a 1,58 bits, comparando variantes de arquitectura (E1c frente a E1d) con el código del repositorio.
- Experimentos de arquitecturas híbridas conv-atención: permite evaluar cómo se comporta una proporción 6:18 de atención frente a convolución con puerta a escala de 1B, reutilizando `scripts/probe_recall.py` para medir la capa de recuperación.
- Base para SFT en coreano: el script `sft.py` permite ajustar el checkpoint sobre un dataset propio manteniendo activo el gate de la capa de recuperación, útil para proyectos académicos de ajuste fino con presupuesto reducido.
- Estudio de eficiencia de entrenamiento: con 2,2 tokens por parámetro y 33 horas en A100, es un caso práctico para analizar curvas de perplejidad y decisiones de diseño en modelos de bajo presupuesto.
- Docencia y formación: ejemplo real de implementación BitNet b1.58 con tokenizador SentencePiece y pipeline completo de preentrenamiento y evaluación en un idioma no inglés.
- Evaluación de sesgos y comportamiento lingüístico en coreano: al estar entrenado solo con datos coreanos de dominios específicos, puede usarse para analizar qué tipo de conocimiento adquiere un modelo de 1B con 2,4B tokens.

## Benchmarks y rendimiento

Resultados de KoBEST zero-shot publicados por el autor (test de `skt/kobest_v1`, 4.561 preguntas, plantilla y métricas de lm-evaluation-harness, argmax por log-likelihood de cada opción, sin greedy, dentro de 512 tokens):

| Tarea | Preguntas | acc | macro F1 | Azar |
|---|---|---|---|---|
| BoolQ | 1.404 | 49,1 | 41,8 | 50 |
| COPA | 1.000 | 57,3 | 57,2 | 50 |
| HellaSwag | 500 | 33,0 (acc_norm 41,4) | 32,7 | 25 |
| SentiNeg | 397 | 51,9 | 50,5 | 50 |
| WiC | 1.260 | 48,8 | 32,8 | 50 |
| Media acc | | 48,0 | | 45 |

El autor indica que, con este tamaño y presupuesto de entrenamiento, los resultados están cerca del azar y que otros modelos comparables de 1B (incluidos transformers estándar en coma flotante) obtuvieron entre 47 y 49, sin diferencias distinguibles. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,4 GB en safetensors; con pesos ternarios nativos y activaciones de 8 bits, la huella en memoria es del orden de 1-2 GB para los pesos, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el entrenamiento se realizó en A100 (~33 h); para inferencia no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: el autor proporciona scripts propios (`chat.py`, `scripts/probe_recall.py`, `sft.py`) desde el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato ternario BitLinear no es compatible con los formatos GGUF estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bitgc-lm-1b-base | 1,09B (ternario 1,58 bits) | no disponible | KoBEST media acc 48,0 (azar 45) | MIT | Hugging Face + GitHub |
| bitgc-lm-1b (versión conversacional) | 1,09B (ternario) | no disponible | no disponible | MIT (según el autor) | Hugging Face |
| Otros modelos de 1B comparables citados por el autor | ~1B (Transformer estándar en coma flotante) | no disponible | 47-49 en KoBEST | no disponible | no disponible |

El autor no identifica por nombre los modelos comparables de 1B; solo indica que, en las mismas condiciones, obtuvieron entre 47 y 49 en KoBEST. No se dispone de comparativas con modelos ternarios de referencia como BitNet b1.58 de Microsoft en la información proporcionada.

## Limitaciones y advertencias

- Modelo de preentrenamiento sin ajuste por instrucciones ni conversacional: no es adecuado para uso directo como asistente; la versión conversacional es bitgc-lm-1b.
- Rendimiento en benchmarks estándar cercano al azar (KoBEST media acc 48,0 frente a 45 de azar): no debe usarse como referencia de calidad general.
- Entrenado solo en coreano y con un presupuesto muy bajo (2,375B tokens, ~2,2 tokens por parámetro): conocimiento limitado y alta probabilidad de alucinación en dominios fuera de los datos de AI Hub y Wikipedia.
- Sesgos conocidos: no documentados explícitamente, pero los datos de AI Hub y Wikipedia en coreano pueden introducir sesgos de dominio y de representación.
- Longitud de contexto no especificada; las evaluaciones se limitaron a 512 tokens.
- Licencia MIT: permite uso comercial, pero el modelo base no está pensado para producción sin ajuste previo.
- El gate de la capa de recuperación (bloque 11) está activo en el checkpoint base; aunque el autor indica que no afecta a la generación normal, cualquier uso que introduzca la etiqueta `<|bot|>` debe revisarse.
- El autor rechaza explícitamente evaluaciones de terceros, envíos a leaderboards y servicios de evaluación; no se debe esperar soporte para ese tipo de solicitudes.
- Formato de pesos ternario propietario (BitLinear) no compatible con runtimes estándar de inferencia; requiere el código del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trace-000/bitgc-lm-1b-base
- Repositorio de código: https://github.com/Trace-0/bitgc-lm
- AI Hub (datos de entrenamiento): https://www.aihub.or.kr
- Wikipedia en coreano: https://ko.wikipedia.org
