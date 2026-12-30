# tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit

## Resumen

Moon-Beam 1.5 (8B-A1B) es un modelo de lenguaje de arquitectura mixta de expertos (MoE) desarrollado por el usuario tablinum, publicado como vista previa (Preview) con la etiqueta de versión `GRPO-R3`. Cuenta con 7,89 mil millones de parámetros totales y aproximadamente 1.000 millones de parámetros activos por token, y se construye a partir del checkpoint abierto Moon-Beam 1.0 (`merged-r2`). La ficha corresponde concretamente al build en formato MLX de 8 bits con agrupación g64 para Apple Silicon, de 8,88 GB.

El modelo utiliza una arquitectura híbrida denominada `bailing_hybrid`, compuesta por 18 capas KDA y 6 capas MLA, con 128 expertos enrutados (top-8) más un experto compartido. Está orientado a generación de texto y conversación, con capacidades destacadas de razonamiento de múltiples pasos mediante mecanismos propios como `RalphLoop` y `AdaptiveSwarm`, además de decodificación especulativa con una cabeza MTP en la capa 24.

Su relevancia se debe a que combina un modelo MoE de tamaño medio con optimizaciones de eficiencia en razonamiento (un 31% menos de tokens en respuestas típicas respecto a la versión 1.0), y ofrece distribuciones nativas para hardware Apple mediante MLX. La licencia MIT facilita su uso comercial y su integración en flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (hibrida MoE: 18 capas KDA + 6 capas MLA) |
| Parametros totales | 7,89 mil millones |
| Parametros activos | ~1.000 millones por token (128 expertos enrutados top-8 + 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8 bits (g64) en esta ficha; el ecosistema ofrece BF16, FP8 block-128 y GGUF (Q8_0 hasta 1 bit curado) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos híbrida denominada `bailing_hybrid`. Integra 18 capas KDA (del inglés *key-value delta attention*) y 6 capas MLA (atención multi-cabeza latente), con 128 expertos enrutados seleccionados top-8 por token, más un experto compartido que actúa en cada paso. La cuantización de este repositorio es de 8 bits con tamaño de grupo 64 sobre pesos en formato MLX, lo que reduce el checkpoint a 8,88 GB.

El entrenamiento parte del modelo base Moon-Beam 1.0 (`merged-r2`) y aplica una cadena de optimizaciones documentada en la model card: SFT (con variante `ScopeA`, `Wave-1` y `SFT-W2`) seguida de RL con GRPO y DAPO (`GRPO-R1`, `GRPO-R2` y `GRPO-R3`). La versión incluida en esta ficha es `GRPO-R3`. El modelo incorpora decodificación especulativa mediante una cabeza MTP (multi-token prediction) en la capa 24, con un borrador de 0,55 GB. También se describe el mecanismo `Lite-Beam v3` como una escalera de precisión bit-exacta con suavizado PO2 y curado de expertos a 1 bit.

## Capacidades

- Generación de texto y conversación de múltiples turnos.
- Razonamiento matemático y resolución de problemas complejos (GSM8K, MATH-500, AIME, HMMT, GPQA Diamond en pruebas del autor).
- Razonamiento de múltiples pasos mediante el modo `RalphLoop` (bucle de verificación propia).
- Razonamiento en enjambre mediante `AdaptiveSwarm`, con un promedio de 2,925 llamadas por pregunta.
- Autoverificación intrínseca (`self-check`): mejora medible de la tasa de acierto tras una pasada de comprobación (por ejemplo, del 67,5% al 76,7% en BF16).
- Decodificación especulativa con cabeza MTP en capa 24 para acelerar inferencia.
- Generación eficiente en tokens de razonamiento: mediana de 617 tokens frente a los 894 de la versión 1.0.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Resolución de problemas matemáticos en entornos educativos o de investigación: el modelo logra un 95,3% en GSM8K y un 85,2% en MATH-500 según los datos del autor, con un consumo reducido de tokens de razonamiento, adecuado para aplicaciones interactivas con latencia sensible.
- Asistentes conversacionales en dispositivos Apple: al distribuirse en formato MLX 8 bits de 8,88 GB, puede ejecutarse localmente en Macs con Apple Silicon, lo que lo hace apropiado para aplicaciones de chat privadas sin conexión a la nube.
- Verificación automática de respuestas: el modo `self-check` incrementa la tasa de acierto en tareas difíciles (de 67,5% a 76,7% en BF16), útil en pipelines donde se requiere una segunda pasada para filtrar errores antes de devolver una respuesta.
- Razonamiento en enjambre (`AdaptiveSwarm`) para tareas complejas: el modelo genera varias llamadas por pregunta con un coste computacional medido (12,06 T FLOPs activos), adecuado para aplicaciones de análisis o planificación que toleran latencia superior a cambio de precisión (79,17% de acierto en el conjunto evaluado por el autor).
- Integración en flujos de trabajo con hardware cuantizado: la disponibilidad de variantes GGUF (desde Q8_0 hasta 1 bit curado `LB3-IQ1_S-Ultra-Healed`) permite desplegar el modelo en entornos con restricciones de memoria, a costa de reducir la tasa de acierto (del 32,1% inicial al 48,2% tras self-check en la variante más agresiva).
- Generación de texto conversacional en producción con licencia MIT: la ausencia de restricciones de uso comercial facilita su incorporación en productos propietarios que requieran un modelo local sin dependencias externas.

## Benchmarks y rendimiento

Los datos disponibles provienen de las pruebas del autor en la model card, con `T=1.0, top_p=0.95, top_k=20`:

| Checkpoint | Single (n=268) | Med Tok | Swarm (n=120) | Swarm FLOP | Ralph (n=120) | Ralph FLOP | W2-Hard (n=80) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Moon-Beam 1.0 (`merged-r2`) | 65,67% | 894 | 75,00% | 17,22 T | — | — | — |
| Wave-1 SFT `ScopeA` | 71,27% | 676 | 77,50% | 13,72 T | — | — | — |
| GRPO-R1 | 70,52% | 631 | 80,00% | 14,73 T | 71,67% | 11,66 T | 73,75% |
| GRPO-R2 | 69,78% | 620 | 76,67% | 13,74 T | 75,83% | 10,77 T | 77,50% |
| GRPO-R3 (esta Preview) | 69,78% | 617 | 79,17% | 12,06 T | 76,67% | 11,22 T | 80,00% |

Resultados de referencia adicionales del autor:

| Tarea | Moon-Beam 1.0 | Moon-Beam 1.5 |
|---|---:|---:|
| Accuracy (una respuesta, tareas held-out) | 65,7% | 69,8% |
| Swarm (tareas held-out) | 75,0% | 79,2% |
| GSM8K | 95,5% | 95,3% |
| MATH-500 | 86,0% | 85,2% |
| HMMT Feb 2025 | 52,9% | 52,5% |

Tasa de éxito con autoverificación (`self-check`):

| Variante | Primera respuesta | Tras self-check |
|---|---:|---:|
| BF16 | 67,5% | 76,7% |
| Q4_K_M | 66,1% | 78,6% |
| LB3-IQ2_XXS | 50,0% | 62,5% |
| LB3-IQ1_M-Healed | 39,3% | 51,8% |
| LB3-IQ1_S-Ultra-Healed | 32,1% | 48,2% |

El autor indica que las diferencias son compatibles con ruido de muestreo y que las pruebas públicas de `RalphLoop`, `AdaptiveSwarm` (`MATH-500`, `AIME 24/26`, `GPQA Diamond`) y la prueba de retención de `LB3-IQ1_S-Ultra-Healed` están en curso y se añadirán a la model card cuando finalicen.

## Requisitos de hardware

- El repositorio MLX 8 bits ocupa 8,88 GB en disco; el requisito de memoria unificada en Apple Silicon se corresponde aproximadamente con ese tamaño más el espacio de la caché KV.
- Hardware específico: Apple Silicon (requerido por el formato MLX). No se indica compatibilidad con GPU NVIDIA o AMD para esta variante concreta.
- El tamaño del repo es de 8,9 GB, por lo que no cabe en GPUs consumer de gama baja (por ejemplo, 8 GB de VRAM) en esta cuantización; cabe en chips Apple con ≥16 GB de memoria unificada.
- Para otras plataformas, la model card ofrece variantes GGUF (2,57–15,80 GB) y FP8 (8,43 GB) que permiten desplegarse con herramientas como llama.cpp o vLLM (no se detalla en la información proporcionada qué motor concreto soporta cada formato).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Opciones de despliegue: librería MLX (formato de esta ficha); para otras distribuciones, la model card enlaza las variantes BF16, FP8 y GGUF.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos de referencia comparables directamente. La model card menciona `inclusionAI/Ling-3.0-tiny-fp8` únicamente como referencia del layout FP8 (con 0 tensores faltantes o extra), no como comparativa de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B (esta ficha) | 7,89B totales, ~1B activos | no disponible | MIT | MLX 8 bits, BF16, FP8, GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado de vista previa (Preview Release): las pruebas públicas de benchmark están en curso y los resultados completos aún no se han publicado en la model card.
- Los datos de evaluación provienen del autor y las variaciones de precisión entre checkpoints (por ejemplo, 69,78% frente a 71,27%) son compatibles con ruido de muestreo, por lo que deben interpretarse con cautela.
- Solo soporta inglés, lo que limita su uso en aplicaciones en castellano u otros idiomas.
- La longitud de contexto no está documentada en la información disponible, lo que dificulta dimensionar la caché KV y los costes de memoria.
- Riesgo de alucinación presente, como en cualquier modelo de lenguaje; las tareas de razonamiento requieren mecanismos adicionales (self-check, modo RalphLoop) para mejorar la fiabilidad.
- La cuantización agresiva a 1 bit reduce drásticamente la tasa de acierto (32,1% inicial en `LB3-IQ1_S-Ultra-Healed`), por lo que no es adecuada para tareas que exigent precisión.
- Las variantes de menor tamaño en el ecosistema GGUF requieren comprobar su compatibilidad con el motor de despliegue deseado.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero el modelo está marcado como preview y su ecosistema de herramientas y documentación puede cambiar.

## Enlaces

- [tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit](https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit)
- [tablinum/Moon-Beam-1.5-8B-A1B (BF16)](https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B)
- [tablinum/Moon-Beam-1.5-8B-A1B-GGUF](https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF)
- [tablinum/Moon-Beam-1.5-8B-A1B-FP8](https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8)
- [tablinum/Moon-Beam-1.5-8B-A1B-MLX](https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX)
- [tablinum/Moon-Beam-8B-A1B (modelo base 1.0)](https://huggingface.co/tablinum/Moon-Beam-8B-A1B)
