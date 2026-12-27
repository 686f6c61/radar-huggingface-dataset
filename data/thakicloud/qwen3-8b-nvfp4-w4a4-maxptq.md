# ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ

## Resumen

Qwen3-8B-NVFP4-W4A4-MaxPTQ es una versión cuantizada del modelo Qwen/Qwen3-8B, publicada por ThakiCloud el 27 de noviembre de 2026. Utiliza la receta oficial de cuantización de máxima calibración NVFP4_DEFAULT_CFG de NVIDIA ModelOpt 0.48.0, que mantiene tanto los pesos como las activaciones en NVFP4 (W4A4, grupo de 16) con escalas de bloque FP8 E4M3. El resultado ocupa 6,40 GB (6.397.059.176 bytes), aproximadamente 6,25 bits por parámetro sobre los 8,19 mil millones de parámetros del modelo base, lo que equivale a 0,39× del checkpoint BF16 original.

Su relevancia radica en que permite ejecutar inferencia en formato FP4 nativo sobre las tensor cores Blackwell (validado en una NVIDIA B200 con vLLM 0.32.0 estándar, sin plugins), reduciendo el tamaño del modelo y mejorando el throughput sin degradar significativamente la precisión en las métricas evaluadas. Es una publicación orientada a investigación, con validación limitada a un entorno concreto (B200, vLLM 0.32.0, decodificación greedy, modo thinking desactivado) y sin evaluaciones de seguridad, seguimiento de instrucciones, contexto largo ni uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B) |
| Parametros totales | 8,19 B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la configuración de ejemplo usa `max_model_len=8192`) |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones 4 bits, grupo 16, escalas de bloque FP8 E4M3); token embeddings y `lm_head` en BF16; KV cache en BF16 |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (incluye `hf_quant_config.json` de ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3-8B, un transformer denso de 8,19 mil millones de parámetros. ThakiCloud aplicó cuantización post-entrenamiento (PTQ) con ModelOpt 0.48.0 y la configuración NVFP4_DEFAULT_CFG sobre el checkpoint BF16 de Qwen3-8B. En las capas lineales del decodificador, tanto los pesos como las activaciones se almacenan en NVFP4 con tamaño de grupo 16 y escalas de bloque FP8 E4M3; los token embeddings y la `lm_head` permanecen en BF16, al igual que la memoria KV.

La calibración se realizó con 192 secuencias de 512 tokens (64 por idioma) extraídas de Wikipedia 20231101 en en, zh y ja, lo que difiere de la configuración predeterminada de NVIDIA (cnn_dailymail, 512 muestras). Con vLLM 0.32.0 estándar sobre Blackwell, las 144 unidades lineales se ejecutan en modo W4A4 sin ninguna degradación a rutas alternativas (0 fallbacks). En hardware anterior a Blackwell el modelo no funcione como W4A4.

## Capacidades

- Generación de texto en inglés, chino, japonés y coreano.
- Razonamiento y conocimiento general evaluado mediante preguntas de opción múltiple (MMLU/Global-MMLU).
- Resolución de problemas matemáticos (GSM8K) en inglés, tanto en formato semántico como en formato estricto con etiqueta `Answer:`.
- Conversación multi-turno mediante plantillas de chat estándar de Qwen.
- Modo thinking disponible en el modelo base, aunque desactivado (`enable_thinking: False`) durante todas las evaluaciones publicadas.
- No dispone de capacidades de visión, audio ni uso de herramientas validadas; el autor indica explícitamente que la evaluación de tool calling no se ha realizado.

## Casos de uso

- Inferencia de alto throughput en clústeres Blackwell: el modelo reduce el tamaño del checkpoint en un 61 % respecto a BF16 y aumenta el throughput de salida a 32 hilos de concurrencia en 1,33×, lo que lo hace adecuado para servir cargas batch de generación de texto en B200.
- Aplicaciones de razonamiento con preguntas de opción múltiple en inglés, chino, japonés y coreano, donde la degradación medida (MMLU overall −2,71 pp) permanece dentro de los umbrales de no inferioridad pre-registrados.
- Resolución de problemas matemáticos en inglés: la precisión semántica se mantiene igual (92,91 % frente a 92,38 % en BF16), por lo que es adecuado para sistemas que aceptan múltiples formatos numéricos equivalentes.
- Procesado batch de textos multilingües en entornos con memoria VRAM limitada, aprovechando el formato FP4 para soportar mayor concurrencia en la misma GPU.
- Investigación sobre cuantización W4A4: el repositorio documenta la metodología completa de calibración, evaluación y reproducción, sirviendo como referencia para estudiar el efecto de NVFP4 en modelos de 8 B.
- Prototipos de chat conversacional con la plantilla de chat de Qwen cuando se dispone de GPU Blackwell y vLLM 0.32.0 o posterior.

## Benchmarks y rendimiento

Los benchmarks provienen de evaluación interna sobre subconjuntos reservados de Global-MMLU y GSM8K. Los datos son los publicados por el autor:

| Eje | n | BF16 | Este modelo | Δ pp [IC 95 %] | Umbral |
|---|---|---|---|---|---|
| MMLU overall | 4.100 | 65,63 | 62,93 | −2,71 [−3,83, −1,61] | −4,0 aprobado |
| MMLU ko | 500 | 54,60 | 53,80 | −0,80 [−3,80, +2,20] | −5,0 aprobado |
| MMLU ja | 1.200 | 59,75 | 58,50 | −1,25 [−3,33, +0,83] | −5,0 aprobado |
| MMLU en (reportado) | 1.200 | 72,75 | 69,58 | −3,17 [−5,08, −1,25] | — |
| MMLU zh (reportado) | 1.200 | 69,00 | 64,50 | −4,50 [−6,50, −2,42] | — |
| Matemáticas en inglés, semántico | 564 | 92,38 | 92,91 | +0,53 [−1,42, +2,48] | −3,0 aprobado |
| Matemáticas en inglés, formato estricto `Answer:` (reportado) | 564 | 91,13 | 88,48 | −2,66 [−5,32, 0,00] | — |
| Fallos de formato de respuesta (reportado) | 564 | 3,55 % | 6,56 % | +3,01 [+0,89, +5,14] | — |

Rendimiento medido en B200 ×1 con vLLM 0.32.0: TPOT de decodificación 2,50 ms frente a 3,71 ms en BF16 (0,67×), throughput de salida a 32 hilos de concurrencia 1,33× BF16, y TTFT superior al de BF16 (reportado, no optimizado).

Comparación solo en MMLU overall frente a nvidia/Qwen3-8B-NVFP4: +0,29 pp [−0,81, +1,34], sin diferencia demostrada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,4 GB de pesos; la VRAM total de inferencia depende de la ventana de contexto y de la concurrencia, pero el peso base es de 6,25 bits por peso frente a 16 bits en BF16.
- GPU recomendadas: NVIDIA Blackwell (B200 validada). No se ejecuta en modo W4A4 en GPUs anteriores a Blackwell.
- GPU de consumo: no disponible; el modelo requiere tensor cores FP4 específicas de Blackwell.
- Opciones de despliegue: vLLM 0.32.0 o posterior con detección automática de `hf_quant_config.json`.
- Latencia: TPOT 2,50 ms en B200 con greedy; TTFT superior a BF16; throughput de salida 1,33× respecto a BF16 a 32 hilos de concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | MMLU overall | Licencia | Hardware |
|---|---|---|---|---|---|
| ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ | 8,19 B | NVFP4 W4A4 (grupo 16, escalas FP8) | 62,93 | Apache-2.0 | Blackwell (B200) |
| nvidia/Qwen3-8B-NVFP4 | 8,19 B | NVFP4 | No disponible | Apache-2.0 | Blackwell |
| Qwen/Qwen3-8B (BF16) | 8,19 B | BF16 | 65,63 | Apache-2.0 | Cualquier GPU |

La comparación directa frente a nvidia/Qwen3-8B-NVFP4 no muestra diferencias significativas en MMLU overall (+0,29 pp, IC que incluye el cero). Difieren en datos de calibración, precisión de KV y versión de ModelOpt, por lo que el autor la califica como comparación de checkpoints y no de algoritmos.

## Limitaciones y advertencias

- Es una publicación de investigación: solo se ha validado con una NVIDIA B200, vLLM 0.32.0, modo thinking desactivado y decodificación greedy.
- No hay evaluación de seguridad, seguimiento de instrucciones (IFEval), contexto largo, uso de herramientas, matemáticas en coreano, generación libre ni modo thinking.
- La mayor degradación en el conjunto reservado se da en preguntas de conocimiento en chino (−4,5 pp) y en inglés (−3,2 pp), ejes que se reportaron pero no se usaron como umbral.
- El modelo sigue peor el formato estricto `Answer:` (+3,01 pp de fallos de formato).
- La ventana de contexto no está especificada en la información disponible.
- La evaluación usa subconjuntos de benchmarks públicos, por lo que no puede descartarse exposición durante el preentrenamiento del modelo base; el autor no lo considera un benchmark privado libre de contaminación.
- La licencia es Apache-2.0, sin restricciones adicionales conocidas para uso comercial.
- El modelo no funciona en modo W4A4 en GPUs anteriores a Blackwell; en ese caso vLLM no seleccionará la ruta FP4.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-8B-NVFP4-W4A4-MaxPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo comparado: nvidia/Qwen3-8B-NVFP4 (referenciado en la model card, sin URL directa)
- Global-MMLU: CohereLabs/Global-MMLU (Apache-2.0), Singh et al., 2024
- MMLU: Hendrycks et al., ICLR 2021
- GSM8K: openai/gsm8k (MIT), Cobbe et al., 2021
- MGSM: juletxara/mgsm (CC BY-SA 4.0), Shi et al., 2022
- Tarjeta en coreano incluida en el repositorio: MODEL_CARD.ko.md
