# spacetime9/QUARTZ-4B

## Resumen

QUARTZ-4B es un modelo multimodal de texto e imagen de unos 4.660 millones de parámetros (4B en float16) desarrollado por el usuario spacetime9 sobre el backbone Qwen/Qwen3.5-4B. Su rasgo diferencial es que elimina por completo la atención cuadrática global: las 8 capas de atención completa de 32 que tenía el modelo original (índices 3, 7, 11, 15, 19, 23, 27 y 31) se sustituyen por módulos lineales QUARTZ, de modo que el modelo procesa secuencias en tiempo O(T) con un estado recurrente de tamaño constante O(1), sin caché KV global creciente.

La propuesta resulta relevante porque mantiene el 99,26 % de la capacidad del backbone original en la suite oficial de EleutherAI lm-eval (7.470 preguntas completas, 61,78 % de media macro frente al 62,24 % de Qwen3.5-4B) y conserva el codificador de visión y el modo de razonamiento del modelo base. Además, escala hasta 16.384 tokens con una perplejidad de 10,65 (frente a 9,70 del backbone) y un pico de VRAM de 12,8 GB en una única Tesla T4 con fp16. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors en float16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Post-transformer híbrida sobre Qwen3.5-4B: 24 capas lineales GatedDeltaNet + 8 capas QUARTZ (0/32 de atención cuadrática global), memoria recurrente ChunkParallelPaletteV3, pooling de píxeles con cuaterniones de Hamilton y 6 braids cruzados ZigZag |
| Parámetros totales | 4.659.919.686 (~4,66B) |
| Activos | no aplica (no es MoE) |
| Longitud de contexto | Entrenamiento/evaluación presentada de 1K a 16.384 tokens (contexto máximo soportado: no disponible) |
| Tipos de cuantización | no disponible (los pesos publicados están en float16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado en 2 shards, float16 (~8,68 GB; repo de 9,3 GB) |

Otros datos relevantes: modalidad image-text-to-text, librería transformers, vocabulario de 248.320 tokens, d_model = 2560, ventana local deslizante W_LOC = 128 con token-0 sink (buffer circular de 129 posiciones).

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (32 capas, d_model 2560) y sustituye las 8 capas de atención cuadrática global por módulos QUARTZ de tiempo lineal. La memoria global recurrente se implementa con ChunkParallelPaletteV3, compuesta por K = 8 "memory jars" con signo, masa de escritura normalizada, decay condicionado por contenido y lectura con tanh. Los píxeles se comprimen mediante pooling cuaterniónico de Hamilton (g = 4, con rotaciones unitarias que preservan la norma). La precisión local acotada se consigue con una ventana deslizante de 128 tokens más un token-0 sink, configurando un buffer circular constante. El enrutamiento entre capas usa 6 braids ZigZag cruzados (L3→L11, L7→L15, L11→L19, L15→L23, L19→L27, L23→L31); las compuertas de los braids (quartz.braid_gates) se incluyen en los pesos.

Se conservan íntegros el codificador de visión de 297 tensores, la configuración del procesador y la plantilla de chat con cadena de razonamiento (etiquetas think). No se detalla en la información disponible el procedimiento de conversión o destilación, el volumen de datos usados, la composición del dataset ni si hubo fases de RLHF o DPO; cabe señalar que se trata de un finetune del backbone, por lo que hereda su procedencia de preentrenamiento.

## Capacidades

- Generación de texto conversacional multilingüe limitada al inglés.
- Modalidad multimodal de imagen a texto: el codificador de visión de Qwen3.5-4B está íntegro.
- Razonamiento paso a paso mediante la plantilla de chat con etiquetas think.
- Razonamiento multi-turno con ventana de hasta 16K tokens evaluada y estado recurrente de memoria constante.
- Conocimiento de sentido común, razonamiento lógico y veracidad adversarial evaluados en ARC-Easy, ARC-Challenge, WinoGrande, PIQA y TruthfulQA-MC1.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.
- Procesamiento de secuencias largas con prefill paralelo por chunks y decodificación con estado O(1).

## Casos de uso

- Atención al cliente en inglés con conversaciones largas: el estado recurrente constante permite mantener diálogos extensos sin que el consumo de memoria crezca con la longitud del historial, algo útil en despliegues con muchas sesiones concurrentes en una sola T4.
- Inferencia de larga duración en hardware modesto: un modelo multimodal de 4B que cabe en 12,8 GB de VRAM a 16K tokens en una Tesla T4 permite procesar documentos con imágenes en entornos con GPU de gama media o sin A100.
- Análisis de documentos con figuras o capturas de pantalla: al conservar el codificador de visión, puede describir tablas, gráficos o interfaces en inglés junto a texto asociado.
- Generación de resúmenes extensos o análisis de logs: la extrapolación estable hasta 16K con perplejidad de 10,65 lo hace adecuado para condensar informes largos sin degradación severa respecto al backbone.
- Prototipado de investigación en arquitecturas lineales: el repositorio incluye eval_quartz_4b.py y los resultados completos de benchmarks, lo que lo convierte en una base reproducible para comparar atención lineal frente a atención cuadrática.
- Chatbot con razonamiento encadenado: la plantilla de chat con etiquetas think permite obtener respuestas razonadas en tareas de clasificación o explicación de contenido visual y textual.
- Evaluación comparativa de memoria y latencia: útil como referencia para arquitecturas "quadratic-attention-free" en estudios de coste de prefill y decode frente a transformadores estándar.

## Benchmarks y rendimiento

Resultados oficiales de EleutherAI lm-eval-harness (7.470 preguntas completas, 0-shot, Tesla T4, fp16, batch_size=8):

| Benchmark | Métrica | Qwen3.5-4B (8/32 cuad.) | QUARTZ-4B (0/32 cuad.) | Delta | Retención |
|---|---|---|---|---|---|
| ARC-Easy (2.376 Qs) | acc_norm | 75,63 % ± 0,88 % | 74,66 % ± 0,89 % | -0,97 % | 98,7 % |
| ARC-Challenge (1.172 Qs) | acc_norm | 54,61 % ± 1,45 % | 54,01 % ± 1,46 % | -0,60 % | 98,9 % |
| WinoGrande (1.267 Qs) | acc | 70,56 % ± 1,28 % | 70,17 % ± 1,29 % | -0,39 % | 99,4 % |
| PIQA (1.838 Qs) | acc_norm | 78,45 % ± 0,96 % | 78,35 % ± 0,96 % | -0,11 % | 99,9 % |
| TruthfulQA-MC1 (817 Qs) | acc | 31,95 % ± 1,63 % | 31,70 % ± 1,63 % | -0,24 % | 99,2 % |
| Media macro 5 benchmarks | — | 62,24 % | 61,78 % | -0,46 % | 99,26 % |

Escalado de familia (misma suite de 7.470 preguntas):

| Modelo | Capas cuadráticas | Media macro | vs backbone | PPL 16K FineWeb-Edu |
|---|---|---|---|---|
| QUARTZ-2B | 0 / 24 | 55,21 % | +0,83 % (101,5 %) | 13,43 |
| QUARTZ-4B | 0 / 32 | 61,78 % | -0,46 % (99,3 %) | 10,65 |

Escalado de contexto largo (FineWeb-Edu, una Tesla T4, fp16):

| Contexto | Qwen3.5-4B PPL | QUARTZ-4B PPL | Gap | Qwen3.5-4B prefill | QUARTZ-4B prefill (eager PyTorch) | VRAM pico QUARTZ-4B |
|---|---|---|---|---|---|---|
| 1.024 | 16,48 | 17,15 | +0,67 | 1,02 s | 2,39 s | 9.066 MB |
| 2.048 | 15,51 | 16,19 | +0,68 | 1,50 s | 1,68 s | 9.103 MB |
| 4.096 | 10,60 | 11,16 | +0,56 | 3,23 s | 5,20 s | 9.589 MB |
| 8.192 | 9,60 | 10,39 | +0,79 | 7,27 s | 8,91 s | 10.654 MB |
| 16.384 | 9,70 | 10,65 | +0,95 | 17,04 s | 19,67 s | 12.786 MB |

De 8K a 16K, QUARTZ-4B escala 2,21× frente a 2,34× del backbone, con estado de decodificación O(1) constante.

## Requisitos de hardware

- VRAM en fp16: pico medido de 9.066 MB a 1K, 10.654 MB a 8K y 12.786 MB a 16.384 tokens (decodificación con estado recurrente constante).
- GPU recomendadas: Tesla T4 (validado en todos los benchmarks con 12,8 GB de pico a 16K); cualquier GPU con ≥ 16 GB de VRAM como RTX 4090, RTX A5000, L40S, A100 o H100.
- GPU consumer: cabe en modelos de 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) en fp16 si se limita el contexto; con cuantización no se documentan resultados.
- Despliegue: la referencia usa transformers en eager PyTorch y incluye un loader sharded propio (eval_quartz_4b.py). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento observado: prefill de 19,67 s a 16.384 tokens en una Tesla T4 con PyTorch eager; latencia de decode y throughput de tokens/segundo no están publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Atención | Contexto | Resultado 5-bench macro | PPL 16K | Licencia |
|---|---|---|---|---|---|---|
| QUARTZ-4B | ~4,66B | 0/32 cuadrática (lineal) | 16K evaluados | 61,78 % | 10,65 | Apache 2.0 |
| Qwen3.5-4B (backbone) | ~4B | 8/32 cuadrática | no especificado | 62,24 % | 9,70 | Apache 2.0 |
| QUARTZ-2B | ~2B | 0/24 cuadrática | 16K evaluados | 55,21 % | 13,43 | Apache 2.0 |

No se dispone de comparativa con otros modelos multimodales lineales o SSM (por ejemplo, Mamba o variantes híbridas) en la información facilitada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara inglés; el rendimiento en castellano no está evaluado y no debe asumirse.
- Sesgos: heredados del backbone Qwen/Qwen3.5-4B; no se documentan análisis específicos de sesgo.
- Alucinación: como todo modelo de lenguaje, genera contenido plausible pero incorrecto; la reducción en TruthfulQA-MC1 (-0,24 %) respecto al backbone es pequeña pero existe.
- Longitud de contexto efectiva: los datos experimentales llegan a 16.384 tokens; el máximo nativo soportado por la arquitectura y la configuración de la ventana local (W_LOC=128) no está publicado.
- Licencia: Apache 2.0, por lo que el uso comercial está permitido, aunque conviene verificar las obligaciones de atribución derivadas del backbone Qwen3.5-4B.
- Implementación: el loader y la evaluación publicados usan PyTorch eager; no hay soporte documentado en motores de inferencia optimizados (vLLM, llama.cpp), lo que afecta al rendimiento en producción.
- Madurez: el repositorio es reciente (creado en diciembre de 2026), con 43 descargas y 0 likes; se trata de un trabajo de investigación y no de un modelo ampliamente validado por la comunidad.
- La model card menciona etiquetas think para la cadena de razonamiento; el comportamiento de esas etiquetas en producción no está descrito en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spacetime9/QUARTZ-4B
- Modelo relacionado QUARTZ-2B: https://huggingface.co/spacetime9/QUARTZ-2B
- Backbone Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Script de evaluación incluido en el repo: eval_quartz_4b.py
- EleutherAI lm-eval-harness (requisito de evaluación): https://github.com/EleutherAI/lm-evaluation-harness
