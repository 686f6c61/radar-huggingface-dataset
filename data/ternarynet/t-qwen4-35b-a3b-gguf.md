# TernaryNet/T-Qwen4-35B-A3B-GGUF

## Resumen

T-Qwen4-35B-A3B-GGUF es una cuantización ternaria del modelo Qwen4-35B-A3B del equipo Qwen, publicada por TernaryNet y empaquetada en formato GGUF para su uso con llama.cpp. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 56.376.973.696 parámetros totales según los metadatos del Hub, y la cuantización reduce los pesos de los expertos enrutados a formatos ternarios y de cinco niveles empaquetados de forma exacta, lo que permite ejecutar el modelo en GPUs de consumo con un tamaño de pesos central de 8,9 GB o 9,8 GB según la variante.

La propuesta es relevante porque demuestra que una cuantización agresiva (2,10-2,31 bits por peso) puede superar en precisión a alternativas como UD-IQ1_S de Unsloth en benchmarks de razonamiento, código y conocimiento, manteniendo además velocidades de decodificación de 281-284 tokens/s en H100. Incluye un cabezal de borrador (draft head) opcional para decodificación especulativa y conserva el codificador de visión original sin cuantizar como archivo separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), cuantizado en formato ternario y de cinco niveles |
| Parametros totales | 56.376.973.696 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan salidas de hasta 262.144 tokens en las evaluaciones) |
| Tipos de cuantizacion | Ternaria y de cinco niveles empaquetados exactos; dos variantes: 8,9 GB (2,10 bits/peso) y 9,8 GB (2,31 bits/peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B sigue una arquitectura Mixture of Experts con 56.376.973.696 parámetros totales. La versión de TernaryNet no reentrena el modelo: comprime los pesos de los expertos enrutados a formatos ternarios y de cinco niveles almacenados en formatos empaquetados exactos, ejecutados mediante un fork propio de llama.cpp. La token embedding permanece en memoria del host junto con la tabla de engram, y el cabezal de borrador (draft head) se carga solo con la opción `--spec-type draft-mtp` (0,91 GB adicionales).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización conserva el codificador de visión original sin cuantizar, distribuido como archivo separado. La variante de 9,8 GB muestra una divergencia KL de 0,271 frente al original en conversaciones retenidas, un 13,9 % menor que la de 8,9 GB (0,315).

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento extendido (hasta 262.144 tokens de salida en las evaluaciones).
- Razonamiento matemático avanzado: AIME 2025, AIME 2026, HMMT February 2026 y OlympiadBench.
- Generación y evaluación de código: LiveCodeBench v6, HumanEval+, MBPP+ y BigCodeBench.
- Conocimiento general y profesional: MMLU-Pro, MMLU-Redux y GPQA-Diamond.
- Seguimiento de instrucciones: IFEval e IFBench.
- Comprensión de imágenes a través del codificador de visión original (MMMU).
- Capacidad de contexto largo: LongBench v2.
- Decodificación especulativa mediante cabezal de borrador (draft head) opcional.
- Soporte de conversación multi-turno (etiqueta "conversational" en el Hub).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Razonamiento matemático en producción: el modelo obtiene 78,3 en AIME 2025 y 77,1 en AIME 2026 con la variante de 8,9 GB, lo que lo hace adecuado para sistemas de resolución de problemas matemáticos donde el presupuesto de VRAM es limitado.
- Generación de código asistida: con 66,3 en LiveCodeBench v6 y 88,3 en HumanEval+, puede integrarse en asistentes de programación o pipelines de revisión de código que requieran ejecución local en GPUs de consumo.
- Evaluación de calidad de respuestas en pipelines de CI: su rendimiento en IFEval (77,4) permite usarlo como juez o generador de instrucciones en flujos automatizados.
- Análisis de documentos con imágenes: el codificador de visión sin cuantizar (MMMU 75,0) permite procesar capturas, diagramas o documentos escaneados en entornos con recursos limitados.
- Atención al cliente con contexto largo: la capacidad de contexto extendido (LongBench v2) y el soporte conversacional lo hacen apto para conversaciones multi-turno con historial extenso.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de cuantizaciones ternarias en modelos MoE, comparando directamente con UD-IQ1_S y el original BF16.
- Despliegue en estaciones de trabajo con GPU única: el tamaño de 8,9-9,8 GB permite ejecutar un modelo de 56B parámetros totales en una GPU de 12-16 GB de VRAM.

## Benchmarks y rendimiento

Resultados con hasta 262k tokens de salida (diferencias emparejadas por pregunta, errores estándar entre paréntesis):

| Benchmark | Muestras | T-Qwen4 8.9 GB | T-Qwen4 9.8 GB | UD-IQ1_S | vs UD-IQ1_S | Original |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 83,8 | 77,1 | +4,8 (1,8) | 88,1 |
| AIME 2025 | 8 | 78,3 | — | 61,7 | +16,7 (3,9) | 94,2 |
| AIME 2026 | 8 | 77,1 | — | 70,4 | +6,7 (3,3) | 89,6 |
| LiveCodeBench v6 | 1 | 66,3 | 67,4 | 54,9 | +11,4 (4,2) | 76,6 |
| IFEval | 1 | 77,4 | 80,8 | 78,7 | −1,3 (2,1) | 81,2 |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 81,5 | — | 83,9 | −2,4 (1,0) | 87,3 |
| **Media de los 6** | | **77,1** | — | 71,1 | **+6,0 (1,2)** | 86,2 |

Con límite de salida de 32k tokens:

| Benchmark | T-Qwen4 8.9 GB | T-Qwen4 9.8 GB | UD-IQ1_S | vs UD-IQ1_S | Original |
|---|---|---|---|---|---|
| GPQA-Diamond | 74,4 | 75,3 | 67,4 | +6,9 (2,0) | 83,5 |
| AIME 2025 | 78,3 | — | 51,7 | +26,7 (4,7) | 91,3 |
| AIME 2026 | 77,1 | — | 58,8 | +18,3 (4,0) | 85,0 |
| LiveCodeBench v6 | 47,4 | 53,1 | 44,6 | +2,9 (3,3) | 57,7 |
| IFEval | 77,1 | 80,8 | 78,0 | −0,9 (2,1) | 80,8 |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 80,6 | — | 82,0 | −1,4 (1,0) | 87,0 |
| **Media de los 6** | **72,5** | — | 63,8 | **+8,7 (1,3)** | 80,9 |

Benchmarks adicionales:

| Benchmark | Muestras | T-Qwen4 8.9 GB | T-Qwen4 9.8 GB | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|---|
| HumanEval+ | 4 | 88,3 | — | 81,6 | +6,7 (1,7) |
| MBPP+ | 4 | 71,1 | — | 66,5 | +4,6 (1,4) |
| IFBench | 2 | 40,5 | 45,0 | 38,5 | +2,0 (1,8) |
| MMLU-Redux | 1 | 90,1 | — | 90,4 | −0,4 (0,4) |
| **Media de los 4** | | **72,5** | — | 69,2 | **+3,2** |

Otros datos: HMMT February 2026 (+17,4 puntos frente a UD-IQ1_S), OlympiadBench (+6,9), empate en LongBench v2 y BigCodeBench. MMMU (val, 900 preguntas): 75,0 (8,9 GB), 76,7 (9,8 GB), 79,1 (original). Divergencia KL frente al original en 64 conversaciones retenidas: 0,315 (8,9 GB), 0,271 (9,8 GB), 0,319 (UD-IQ1_S).

## Requisitos de hardware

- VRAM estimada para inferencia: 8,9 GB de pesos en GPU para la variante de 8,9 GB y 9,8 GB para la de 9,8 GB (la token embedding y la tabla de engram permanecen en memoria del host; el draft head añade 0,91 GB si se activa).
- GPU recomendadas: NVIDIA H100 (281-284 tokens/s en decodificación; 291-299 tokens/s con draft head), NVIDIA A100 (mediciones mencionadas para el draft head).
- Cabe en GPUs de consumo: sí, con 12-16 GB de VRAM; el tamaño de 8,9-9,8 GB lo permite en tarjetas de gama alta de consumo.
- Opciones de despliegue: llama.cpp (fork de TernaryNet), endpoints compatibles.
- Latencia y throughput: 281 tokens/s (8,9 GB) y 284 tokens/s (9,8 GB) en H100; con draft head, 291 y 299 tokens/s respectivamente; frente a 178 tokens/s de UD-IQ1_S en llama.cpp oficial (1,3-1,6x más rápido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Qwen4 8.9 GB | 56.376.973.696 totales (MoE, ternario) | no disponible (hasta 262k salida) | 77,1 | Apache-2.0 | GGUF en Hugging Face |
| T-Qwen4 9.8 GB | 56.376.973.696 totales (MoE, ternario) | no disponible | no disponible en la media de 6; +4,5 en IFBench frente a 8,9 GB | Apache-2.0 | GGUF en Hugging Face |
| Unsloth UD-IQ1_S | no disponible | no disponible | 71,1 | no disponible | GGUF |
| Qwen4-35B-A3B original (BF16) | 56.376.973.696 totales | no disponible | 86,2 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantización ternaria introduce una pérdida medible de precisión frente al original: −9,1 puntos de media en los 6 benchmarks principales (77,1 vs 86,2).
- El rendimiento en LiveCodeBench varía aproximadamente 4 puntos entre ejecuciones del mismo archivo (una muestra por problema).
- Solo cuatro benchmarks se volvieron a ejecutar en la variante de 9,8 GB; el resto de resultados no están medidos para ese tamaño.
- La comparativa de velocidad usa el fork de TernaryNet frente a llama.cpp oficial para UD-IQ1_S, por lo que no es una comparación en igualdad de motor.
- El cabezal de borrador de UD-IQ1_S fue reemplazado el 7 de diciembre de 2026; las comparativas de velocidad con draft head usaron el cabezal anterior.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento en dominios fuera de los benchmarks publicados.
- La token embedding y la tabla de engram residen en memoria del host, lo que exige RAM adicional más allá de la VRAM.
- Requiere el fork de llama.cpp de TernaryNet para ejecutar los formatos empaquetados ternarios; no es compatible con llama.cpp oficial sin adaptación.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
