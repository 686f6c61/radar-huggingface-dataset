# vamskrish/shamverse-axiom-124m-research

## Resumen

ShamVerse Axiom-124M es un modelo de lenguaje decoder-only de 123.980.544 parámetros entrenados desde cero por Vamshi Krishna Adam, investigador independiente del proyecto ShamVerse. Se trata de un informe técnico de diciembre de 2026 que documenta el modelo y su linaje de entrenamiento, pero que no publica pesos, datos de entrenamiento ni endpoint ejecutable: el repositorio es únicamente documentación.

El modelo emplea una arquitectura transformer con atención causal de consultas agrupadas (GQA), embeddings rotatorios, MLP SwiGLU y normalización RMSNorm pre-capa, con un contexto máximo de 1.024 tokens y un vocabulario de 32.000 tokens BPE a nivel de byte. El entrenamiento V4 se realizó sobre FineWeb (sample-10BT) durante 80.751 pasos de optimizador y 2.646.048.768 posiciones de token, alcanzando una entropía cruzada de validación de 3,4824 nats/token (perplejidad aproximada 32,54).

Su relevancia es principalmente metodológica: el informe documenta resultados negativos (2/8 aciertos en chat directo tras SFT y 1/8 tras PPO) y bloquea la publicación por fallos en las pruebas de seguridad y escalado de emergencia, defendiendo una evaluación independiente y puertas de publicación basadas en evaluación en lugar de escalar solo por tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal con GQA, RoPE y SwiGLU |
| Parámetros totales | 123.980.544 (124M redondeados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | no disponible (pesos no publicados; entrenamiento en FP16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos locales, no subidos; se verificaron tres archivos de 495.931.632 bytes) |

## Arquitectura y entrenamiento

Cada bloque aplica atención causal pre-normalizada con consultas agrupadas y embeddings rotatorios en query y key, una actualización residual, un MLP SwiGLU pre-normalizado y otra actualización residual. La configuración de referencia es: vocabulario de 32.000 tokens BPE a nivel de byte, longitud máxima de secuencia de 1.024, anchura de modelo 768, 12 bloques, 12 cabezas de query y 4 cabezas KV agrupadas (cada KV cubre 3 Q), anchura de cabeza 64, anchura intermedia SwiGLU de 2.912, base RoPE 10.000, RMSNorm pre-capa con épsilon 1e-5, sin dropout ni sesgos de proyección y embeddings de entrada y salida atados. La inferencia incluye caché KV, y el autor advierte explícitamente que un contexto de entrenamiento de 1.024 tokens no es evidencia de razonamiento sobre millones de tokens.

El entrenamiento V4 usó CUDA en FP16, longitud de secuencia 1.024, microbatch 1, 32 pasos de acumulación de gradiente, AdamW (betas 0,9 y 0,95, weight decay 0,1), norma de recorte 1,0, muestreo de validación fijo y entropía cruzada por chunks. El calendario final registró una tasa de aprendizaje de 6e-5 reducida hasta 6e-6. Los datos proceden de FineWeb (configuración sample-10BT, split de entrenamiento, revisión 9bb295ddab0e05d785b879661af7260fed5140fc), con deduplicación exacta y aproximada, eliminación de solapamiento con benchmarks, redacción de privacidad y filtrado semántico de seguridad. El inventario local declarado es de 4.170.393 documentos de entrenamiento, 42.560 de validación y 42.705 de test, empaquetados en 2.482.227.969, 25.431.681 y 25.383.259 tokens respectivamente; las posiciones de token vistas incluyen repeticiones y no son tokens únicos independientes. El post-entrenamiento incluyó adaptación supervisada de instrucciones, aprendizaje de recompensa y PPO, además de una rama separada de SFT con razonamiento.

## Capacidades

- Generación de texto autorregresiva en un contexto máximo de 1.024 tokens.
- Evaluación zero-shot por probabilidad de log-likelihood normalizada por longitud en cinco tareas: HellaSwag, PIQA, ARC-Easy, WinoGrande y BoolQ.
- Adaptación a instrucciones mediante SFT, con rendimiento operativo bajo (2 aciertos de 8 en pruebas de chat directo).
- Preferencias aprendidas mediante aprendizaje de recompensa y PPO (70% de precisión por pares en validación archivada), con caída en chat directo (1 acierto de 8).
- Rama de SFT con razonamiento recuperada, sin puntuación independiente publicada.
- Soporte de tool calling, function calling, agentes, visión, audio o modo de pensamiento: no disponible o no evaluado en este checkpoint.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre el ciclo completo de entrenamiento desde cero: el informe documenta configuraciones replicables de arquitectura, optimización y datos (AdamW con betas 0,9/0,95, escalado de LR de 6e-5 a 6e-6, FineWeb sample-10BT) para comparar decisiones de diseño en modelos de 124M.
- Estudio de post-entrenamiento y alineación a pequeña escala: los resultados de SFT y PPO (2/8 y 1/8 en chat directo, 70% de preferencia por pares) sirven para analizar la brecha entre métricas de recompensa y comportamiento real.
- Metodología de evaluación: el uso declarado de un scorer de log-likelihood normalizado por longitud sobre splits fijados por revisión, con la advertencia de no ser comparable con lm-evaluation-harness, es útil como ejemplo de documentación rigurosa de evaluación propia.
- Diseño de puertas de publicación (release gates): el caso documenta un bloqueo de publicación por fallos en chat directo, escalado de emergencia y promoción de candidatos técnicos, aplicable a políticas de gobernanza de modelos.
- Auditoría de linaje y procedencia de datos: el manifiesto de procedencia con deduplicación, eliminación de solapamiento con benchmarks y redacción de privacidad puede servir de plantilla para trazabilidad de datasets.
- Análisis de eficiencia en hardware definido: el benchmark histórico en RTX 2060 (batch 1, forward completo de 256 tokens, 20 iteraciones: 23,06 ms por forward, 11.103 tokens/s, 550.810.624 bytes de pico asignado) permite calibrar expectativas de rendimiento en GPUs de consumo.

## Benchmarks y rendimiento

Evaluación zero-shot propia con scorer de log-likelihood normalizado por longitud sobre splits de validación fijados por revisión. El autor indica que no son puntuaciones comparables con lm-evaluation-harness ni aptas para tablas de ranking sin reproducción independiente.

| Dataset | Ejemplos | Precisión normalizada por longitud |
|---|---:|---:|
| HellaSwag | 10.042 | 26,84% |
| PIQA | 1.838 | 57,89% |
| ARC-Easy | 570 | 31,23% |
| WinoGrande | 1.267 | 49,01% |
| BoolQ | 3.270 | 45,47% |
| Media macro | 16.987 | 42,09% |

Otras métricas registradas:

| Métrica | Valor |
|---|---|
| Entropía cruzada de validación (paso 78.500) | 3,4824 nats/token (perplejidad ≈ 32,54) |
| Precisión de preferencia por pares (recompensa archivada) | 70% |
| Chat directo tras SFT | 2 de 8 casos superados |
| Chat directo tras PPO | 1 de 8 casos superados |
| Escalado de emergencia | fallido en ambas puertas |
| Forward RTX 2060 (batch 1, 256 tokens, 20 iteraciones) | 23,06 ms, 11.103 tokens/s, 550.810.624 bytes de pico |

No hay puntuaciones independientes actuales de aritmética abierta, corrección de JSON en tool calls, programación ni agentes de largo horizonte para este checkpoint de 124M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; el reporte solo indica 550.810.624 bytes de pico asignado en un forward de batch 1 y 256 tokens en FP16 en RTX 2060.
- GPU recomendadas: no disponibles; el único hardware con datos es una NVIDIA RTX 2060 (6 GB) para el benchmark de forward.
- Cabe en GPU de consumo: sí, según el único dato reportado (RTX 2060), aunque no se publican pesos ni estimaciones de decodificación autoregresiva.
- Opciones de despliegue: no disponibles (no hay pesos publicados; el repositorio es solo documentación).
- Latencia y throughput: 23,06 ms por forward y 11.103 tokens/s de forward en RTX 2060; no son cifras de decodificación autoregresiva ni de latencia de servidor.
- Entrenamiento: CUDA FP16 con checkpointing de activaciones y sin dropout.

## Comparativa con modelos similares

No se dispone de comparativas oficiales en la información proporcionada; la tabla siguiente recoge únicamente lo documentado por el autor frente a referencias de la misma escala citadas en su informe, marcando como "no disponible" los datos no aportados.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ShamVerse Axiom-124M | 123.980.544 | 1.024 | 42,09% de media macro en evaluación propia; 1/8 en chat tras PPO | no disponible | Solo documentación; sin pesos |
| Referencias de la misma escala (GPT-2 124M y similares) | ~124M | no disponible en la información | no disponible en la información | no disponible en la información | no disponible en la información |

El autor no sitúa el modelo en tablas de ranking y compara los resultados con pilotos propios de razonamiento (shamverse-native-reasoning), que documenta como evidencia separada y no como puntuaciones de Axiom-124M.

## Limitaciones y advertencias

- El repositorio no contiene pesos, datos de entrenamiento ni endpoint ejecutable; no es utilizable de forma directa.
- Estado de publicación bloqueado: el propio informe declara "release readiness: blocked" por fallos en chat directo, escalado de emergencia y promoción de candidatos técnicos.
- Riesgo elevado de generación poco fiable: 2/8 aciertos en chat directo tras SFT y 1/8 tras PPO en pruebas de humo pequeñas, deterministas y parcialmente basadas en reglas.
- Calidad lingüística y factual limitada: perplejidad de validación de 32,54 y 26,84% en HellaSwag indican conocimiento del mundo y coherencia de sentido común bajos.
- Los benchmarks son propios, no comparables con lm-evaluation-harness y no reproducibles sin un pipeline independiente equivalente.
- Contexto de 1.024 tokens: insuficiente para tareas multi-turno largas o agentes de largo horizonte; no hay evidencia de razonamiento de contexto largo.
- Idiomas soportados no declarados; el vocabulario es BPE de nivel byte con 32.000 tokens, sin evaluación multilingüe.
- La evaluación de chat no constituye validación humana de seguridad; los filtros de seguridad del dataset no garantizan eliminación completa.
- Derechos de uso posteriores y revisión humana de seguridad pendientes; licencia no disponible, por lo que no se puede asumir uso comercial.
- El linaje de datos registra 2.646.048.768 posiciones de token con repeticiones, no tokens únicos independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vamskrish/shamverse-axiom-124m-research
- Dataset FineWeb (refericiado en el informe): https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Pilotos de razonamiento nativo del autor (evidencia separada): https://huggingface.co/vamskrish/shamverse-native-reasoning
- Referencias arXiv citadas en las etiquetas del modelo: arXiv:2406.17557, arXiv:2305.13245, arXiv:2104.09864, arXiv:2002.05202, arXiv:2203.15556
