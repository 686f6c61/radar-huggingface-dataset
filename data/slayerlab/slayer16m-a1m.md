# SlayerLab/Slayer16M-A1M

## Resumen

Slayer16M-A1M es un checkpoint de investigación publicado por SlayerLab dentro de un experimento de ablación controlada que compara un modelo de mezcla de expertos (MoE) con un modelo denso bajo un presupuesto de tiempo de entrenamiento equivalente en una única GPU. El modelo tiene 15.889.795 parámetros totales, de los cuales aproximadamente 1.021.315 están activos por token gracias a un bloque FFN con 56 expertos SwiGLU de anchura 176 y enrutamiento top-1. No es un modelo destinado a uso práctico: la model card lo describe explícitamente como un experimento exploratorio y no incluye código de carga ni de entrenamiento.

El objetivo del experimento es medir si, con el mismo tiempo de cómputo, una arquitectura MoE de ~1M de parámetros activos supera a un transformer denso de tamaño activo comparable. El resultado reportado es una entropía cruzada final inferior en 0,72 nat (polaco) y 0,61 nat (inglés) para el MoE frente al denso pequeño, en 6 de 6 comparaciones por pares de semillas. El checkpoint publicado (`moe16-s1`) es un representante fijado a priori, no el ganador de una selección, ya que la elección sobre ARC-Easy validation resultó no concluyente.

La relevancia es metodológica, no de producto: aporta un protocolo reproducible de comparación MoE vs. denso con presupuesto temporal igualado, métricas de entropía cruzada por idioma y análisis del balanceo de expertos. Los pesos se distribuyen en Apache-2.0, pero sin loader ni trainer públicos, lo que limita su reutilización a quien reconstruya la arquitectura a partir de las formas de tensor en `model.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloque FFN MoE (56 expertos SwiGLU, top-1) |
| Parametros totales | 15.889.795 |
| Parametros activos | 1.021.315 por token |
| Longitud de contexto | 256 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Detalles adicionales del esqueleto: vocabulario de 4.096 tokens (tokenizer con sha256 `f20da09ac1982ba33fe6d6833743d33f8f34c113aee1e7096fc75a1f67c8b49c`), embeddings ligados a la cabeza de salida, anchura 128, 4 capas, atención con claves y valores agrupados (4 cabezas de consulta, 2 de clave/valor), RoPE en variante rotate-half sobre la dimensión completa de cabeza con base 500.000, normalización de consultas y claves, y conexiones residuales sobre valores. Tamaño del repositorio: 0,2 GB.

## Arquitectura y entrenamiento

El modelo comparte esqueleto con las otras dos ramas del experimento (`dense1` y `dense16`) y difiere únicamente en el bloque FFN. La rama MoE usa 56 expertos SwiGLU de anchura 176 con enrutamiento top-1, lo que da 15,9M de parámetros totales pero solo ~1,02M activos por token. La rama densa pequeña (`dense1`) tiene 918.915 parámetros y SwiGLU de anchura 128; la rama densa grande (`dense16`) tiene 15.861.123 parámetros con SwiGLU de anchura 9.856.

El entrenamiento se realizó con un presupuesto de tiempo planificado de 103 minutos por ejecución en una única tarjeta. El tiempo medido fue de 5.875,9 a 5.963,3 segundos (97,9–99,4 minutos), con una diferencia de ≤ 17 s entre `moe16` y `dense1` de la misma semilla. Las tasas de aprendizaje se seleccionaron en una ronda de barrido sobre {6e-4, 1,5e-3, 3e-3, 6e-3} con un conjunto de ajuste disjunto: 3e-3 para `moe16` y 6e-3 para las ramas densas. `moe16` se entrenó durante 58.848 pasos (3,86 mil millones de tokens, 0,69 épocas) con 3 semillas; `dense1` durante 190.233 pasos (12,47 mil millones de tokens, 2,23 épocas) con 3 semillas; `dense16` durante 50.449 pasos (3,31 mil millones de tokens, 0,59 épocas) con 1 semilla. No se reporta uso de RLHF ni DPO.

El hallazgo técnico central es que, con tiempo de entrenamiento igualado, el MoE alcanza menor entropía cruzada que el denso de tamaño activo comparable, con una diferencia media de +0,7224 nat (PL) y +0,6050 nat (EN) a favor del MoE, presente en 6 de 6 pares de semillas. Sin embargo, el enrutamiento presenta desequilibrio: el experto más frecuente recibe hasta 4,6 veces la cuota uniforme, y en la última capa hasta 28 de 56 expertos quedan casi sin trabajo en una ventana individual, lo que el autor señala como un factor que juega en contra del MoE.

## Capacidades

- Generación de texto a nivel de modelado de lenguaje, no ajustado para instrucciones ni diálogo.
- Modelado de lenguaje en polaco e inglés sobre ventanas de 256 tokens.
- Razonamiento de un solo paso evaluado mediante suma de log-probabilidades de respuesta (protocolo ARC-Easy zero-shot), sin generación libre verificada.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a los dos idiomas del corpus de entrenamiento.
- No incluye código de inferencia, loader ni trainer públicos; la única vía de uso es reconstruir la arquitectura a partir de las formas de tensor.

## Casos de uso

- Estudio de ablación MoE frente a denso: el checkpoint sirve como referencia reproducible para replicar la comparación con presupuesto temporal igualado, cargando los pesos y midiendo entropía cruzada sobre los mismos conjuntos de veredicto (2.048 ventanas de 256 tokens por idioma).
- Análisis de enrutamiento de expertos: los pesos permiten inspeccionar el reparto de carga entre los 56 expertos y cuantificar el desequilibrio reportado (hasta 4,6× la cuota uniforme) en distintos corpus y capas.
- Investigación sobre tokenizadores de vocabulario reducido: con 4.096 tokens y embeddings ligados, es un banco de pruebas para estudiar el efecto del vocabulario pequeño en lenguas morfológicamente ricas como el polaco.
- Docencia y divulgación: un modelo de 15,9M de parámetros totales y ~1M activos es lo bastante pequeño para ejecutarse en CPU y explicar conceptos de MoE, GQA y RoPE en un entorno controlado.
- Reproducción de protocolos de selección de checkpoint: el experimento documenta reglas de decisión fijadas antes de leer puntuaciones (test exacto de McNemar, corrección de Holm, umbral de 2 pp) que pueden reutilizarse como plantilla metodológica.
- Validación de infraestructura de entrenamiento: los enlaces a Track permiten contrastar curvas de aprendizaje y tiempos de ejecución para verificar pipelines de registro de métricas.

## Benchmarks y rendimiento

Resultados de entropía cruzada final (nat/token, tokenizer de 4k; menor es mejor) sobre el conjunto de veredicto, 2.048 ventanas de 256 tokens por idioma:

| Rama | Semilla | Pasos | Tokens (miles de millones) | Épocas | CE PL | CE EN |
|---|---|---|---|---|---|---|
| moe16 | 1 | 58.848 | 3,86 | 0,69 | 3,2921 | 2,7537 |
| moe16 | 2 | 58.848 | 3,86 | 0,69 | 3,2678 | 2,7481 |
| moe16 | 3 | 58.848 | 3,86 | 0,69 | 3,2660 | 2,7513 |
| dense1 | 1 | 190.233 | 12,47 | 2,23 | 4,0047 | 3,3586 |
| dense1 | 2 | 190.233 | 12,47 | 2,23 | 3,9924 | 3,3527 |
| dense1 | 3 | 190.233 | 12,47 | 2,23 | 3,9961 | 3,3566 |
| dense16 | 1 | 50.449 | 3,31 | 0,59 | 3,2102 | 2,7082 |

Diferencia media `CE_dense1 − CE_moe16`: +0,7224 (PL) y +0,6050 (EN), con 6/6 pares en la misma dirección y un rango entre semillas de 0,0261 y 0,0059. La rama densa grande (`dense16`, con ~15,5× más parámetros activos que `moe16`) es 0,065 (PL) y 0,043 (EN) mejor que la media de `moe16`.

Selección de checkpoint sobre ARC-Easy validation (570 preguntas, zero-shot, suma de log-probabilidades sin normalización de longitud):

| Par | n10 / n01 | Diferencia (pp) | IC 95% (pp) | p exacta | p Holm |
|---|---|---|---|---|---|
| moe16 s1 − s2 | 51 / 61 | −1,754 | [−7,497; 4,014] | 0,395 | 0,790 |
| moe16 s1 − s3 | 54 / 46 | +1,404 | [−4,089; 6,875] | 0,484 | 0,790 |
| moe16 s2 − s3 | 58 / 40 | +3,158 | [−2,278; 8,548] | 0,085 | 0,256 |

Ningún candidato supera el umbral de 2 pp con significación tras la corrección de Holm, por lo que la elección queda no resuelta y se publica el checkpoint `moe16-s1` fijado a priori. Los resultados del panel (ARC-Easy test, BLiMP, WikiText-2, MultiBLiMP-PL, PIQA) no están medidos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en safetensors; en FP32 serían ~64 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna específica; el modelo se entrenó en una única tarjeta y su tamaño permite ejecución en GTX 1650, RTX 3060, RTX 4090 o inferencia en CPU sin requisitos relevantes.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de memoria libre.
- Opciones de despliegue: no hay loader público. vLLM, llama.cpp, Ollama y TGI no soportan esta arquitectura sin implementación previa; el uso requiere cargar `model.safetensors` con una implementación propia que respete las formas de tensor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos por token | Contexto | CE PL / EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Slayer16M-A1M (moe16) | 15.889.795 | 1.021.315 | 256 | 3,2921 / 2,7537 (semilla 1) | Apache-2.0 | Pesos sin código |
| dense1 (misma familia) | 918.915 | 918.915 | 256 | 4,0047 / 3,3586 (semilla 1) | Apache-2.0 | Pesos sin código |
| dense16 (misma familia) | 15.861.123 | 15.861.123 | 256 | 3,2102 / 2,7082 (semilla 1) | Apache-2.0 | Pesos sin código |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no es un modelo para uso; la model card describe un experimento, no un producto.
- No hay código público de carga, entrenamiento ni inferencia; los pesos solo son utilizables reconstruyendo la arquitectura a partir de las formas de tensor.
- Contexto de solo 256 tokens, insuficiente para la mayoría de aplicaciones reales de generación o diálogo.
- Entropía cruzada de 3,29 (PL) y 2,75 (EN) nat/token, propia de un modelo de 1M de parámetros activos; la calidad de generación libre no está evaluada.
- Enrutamiento de expertos desequilibrado: hasta 4,6× la cuota uniforme en el experto más usado y hasta 28 de 56 expertos casi inactivos en la última capa dentro de una ventana.
- Cobertura lingüística limitada a polaco e inglés; no hay evaluación en otras lenguas.
- Los resultados del panel de benchmarks (ARC-Easy test, BLiMP, WikiText-2, MultiBLiMP-PL, PIQA) no están medidos, por lo que no hay evidencia de rendimiento en tareas estándar.
- La comparación MoE vs. denso iguala tiempo de entrenamiento, no FLOP por token; el autor advierte que la ventaja de `dense16` se expresa como ratio de pesos, no como cómputo medido.
- Riesgo de alucinación no evaluado; sin ajuste por instrucciones, el modelo no está alineado para uso conversacional.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero la ausencia de código y de evaluación de calidad hace inviable su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Slayer16M-A1M
- Curva de entrenamiento moe16 s1: https://track.fabryka.ai/run/5323ef74-389a-55f4-a034-57e8bec54e6e
- Curva de entrenamiento moe16 s2: https://track.fabryka.ai/run/ffcbb81e-b818-522f-9419-6cf120fbf5d0
- Curva de entrenamiento moe16 s3: https://track.fabryka.ai/run/283665b5-1fca-5c9f-8b71-e7ae07b0e085
- Curva de entrenamiento dense1 s1: https://track.fabryka.ai/run/b791a5f3-df07-5a0a-9673-849acd006fb2
- Curva de entrenamiento dense1 s2: https://track.fabryka.ai/run/700749f1-2c49-57ce-a6c7-5c5d9f0f59ce
- Curva de entrenamiento dense1 s3: https://track.fabryka.ai/run/2189de96-bd43-53ad-9a6e-947e54476d6b
- Curva de entrenamiento dense16 s1: https://track.fabryka.ai/run/f3f798dc-f95d-5de1-9d1a-00d478936f03
