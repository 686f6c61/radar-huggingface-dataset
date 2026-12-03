# udgamlabs/alder-1.6b-checkpoints

## Resumen

Alder-1.6B es un modelo de lenguaje de 1.600 millones de parámetros entrenado desde cero por Udgam Labs, un laboratorio fundado por Jitesh K Prasad. Este repositorio concreto no contiene un modelo único, sino la trayectoria completa de entrenamiento: 41 checkpoints intermedios que documentan cada hito del preentrenamiento sobre 25.400 millones de tokens (33 checkpoints) y cada etapa del postentrenamiento (8 checkpoints), incluida una ejecución fallida de DPO puro que el autor publica de forma deliberada por transparencia.

El modelo emplea la arquitectura Qwen3 (clase `Qwen3ForCausalLM`) y todos los pesos se han convertido sin pérdida a `safetensors` en `bf16` con el código estándar de Transformers, sin necesidad de `trust_remote_code`. El contexto nativo es de 2.048 tokens en la base, ampliado hasta 32K y 64K en las etapas de contexto largo mediante ajuste de la base RoPE.

La relevancia de esta publicación es fundamentalmente metodológica: ofrece un registro verificable y reproducible del ciclo completo de entrenamiento de un modelo pequeño, con curvas de pérdida, ablaciones y fallos documentados. Es un recurso útil para investigadores que estudian dinámicas de preentrenamiento y postentrenamiento, más que para aplicaciones de producción de alta calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (clase Qwen3, `Qwen3ForCausalLM`) |
| Parametros totales | 1.600 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (base); 32K y 64K en checkpoints de contexto largo |
| Tipos de cuantizacion | `bf16` en este repo; el ecosistema ofrece `F16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `Q3_K_M` (GGUF) y MLX 8-bit/4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`bf16`); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

Alder-1.6B es un transformer decoder-only de tipo Qwen3 con 1.600 millones de parámetros, entrenado desde cero (no es un fine-tuning de un modelo existente). El preentrenamiento cubre 25.400 millones de tokens divididos en dos fases: un tronco principal de 20.900 millones de tokens con contexto de 2.048 tokens y base RoPE de 10.000 (25 checkpoints, de `step_000547` a `step_009989`), seguido de una fase de cooldown de 4.400 millones de tokens adicionales (8 checkpoints, de `step_010411` a `step_012100`). El checkpoint final de preentrenamiento, `step_012100`, alcanza 0,6720 bits por byte (bpb) en un panel de evaluación retenido de cinco materias.

El postentrenamiento se estructura en siete etapas documentadas: SFT inicial de prueba de concepto (2K), SFT 1 completo, dos etapas de extensión de contexto (32K y 64K, esta última con base RoPE de 5.000.000), SFT 2 sobre 32K con 272 millones de tokens y empaquetado sin fugas, RL verificable con GRPO (400 pasos, recompensa media de +0,085 a +0,389), un DPO puro fallido (`dpo1`) y una etapa final de micro-SFT más DPO ligero (`dpo2`) que constituye el modelo publicado como Alder-1.6B. Destaca la transparencia al incluir el checkpoint fallido y las métricas de olvido catastrófico: la etapa de 64K no se seleccionó por un deterioro de +0,0454 bpb en contexto de 2K.

## Capacidades

- Generación de texto en inglés con modo conversacional tras el postentrenamiento.
- Razonamiento de opción múltiple y respuesta a preguntas (ARC, HellaSwag, WinoGrande, MMLU).
- Razonamiento matemático básico evaluado sobre 1.319 problemas de GSM8K.
- Recuperación de información en contexto largo (needle-in-a-haystack) hasta 24K-32K tokens en los checkpoints seleccionados.
- RL verificable con GRPO sobre 904 tareas retenidas, lo que indica cierta capacidad de seguir formatos verificables.
- Declinación honesta de peticiones (59,1% en el checkpoint final `dpo2`).
- Identidad de marca consistente (29/30 comprobaciones en `dpo2`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Investigación sobre dinámicas de preentrenamiento: los 33 checkpoints permiten trazar la evolución de la pérdida y de habilidades concretas a lo largo de 25.400 millones de tokens, útil para estudiar leyes de escala en modelos pequeños.
- Estudio de olvido catastrófico en extensión de contexto: comparar `lc2_32k` frente a `lc3_64k` permite analizar el coste en rendimiento a contexto corto (+0,0008 frente a +0,0454 bpb) al ampliar la ventana.
- Análisis de fallos en alineamiento: el checkpoint `dpo1` documenta un caso de saturación de márgenes con DPO puro y pérdida de identidad (0%), útil como referencia negativa en experimentos de RLHF/DPO.
- Reproducibilidad de pipelines de postentrenamiento: el código, el conversor y el arnés de evaluación están publicados en GitHub, lo que permite replicar las etapas SFT, GRPO y DPO sobre la misma base.
- Despliegue en entornos con recursos muy limitados: el modelo final en 4-bit MLX ocupa 854 MB y el GGUF `Q4_K_M` cabe en portátiles y dispositivos de borde, adecuado para demos y prototipos de chat en inglés.
- Educación y divulgación: el blog en lenguaje llano y el informe técnico con todas las ablaciones sirven para explicar cómo se entrena un LLM desde cero con un presupuesto reducido.
- Evaluación comparativa de harnesses: los 41 checkpoints permiten validar herramientas de evaluación (lm-eval, NIAH) sobre modelos con comportamiento conocido y documentado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Alder-1.6B-Base | Alder-1.6B (final) | Delta |
|---|---|---:|---:|---:|
| ARC-Easy (0-shot, n=2.376) | acc / acc_norm | 65,15% / 58,16% | 65,15% / 60,40% | +2,24 pp (norm) |
| ARC-Challenge (0-shot, n=1.172) | acc_norm | 33,28% | 35,58% | +2,30 pp |
| HellaSwag (0-shot, n=10.042) | acc_norm | 51,46% | 51,53% | +0,07 pp |
| WinoGrande (0-shot xl, n=1.267) | acc | 56,75% | 56,99% | +0,24 pp |
| MMLU (5-shot, n=14.042) | acc | 24,34% | 26,38% | +2,04 pp (dato truncado en la model card) |

Datos adicionales de la model card: la base alcanza 0,6720 bpb en el panel retenido de cinco materias; el SFT 2 reduce la pérdida de validación un 42,4% con 0/24 fugas de empaquetado y un 90% de acierto en NIAH a 32K; el RL con GRPO multiplica por 4,6 la recompensa media (+0,085 a +0,389) sin olvido del SFT. El checkpoint `lc2_32k` logra un 100% en NIAH hasta 24K.

## Requisitos de hardware

- VRAM para inferencia en `bf16`: aproximadamente 3,0 GB de pesos más overhead de activaciones y caché KV; en la práctica unos 4-6 GB.
- VRAM en cuantización 8-bit: aproximadamente 1,6-1,8 GB (MLX 8-bit reporta 1,79 GB de RAM pico).
- VRAM en cuantización 4-bit: aproximadamente 854 MB (MLX 4-bit).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (RTX 3060, RTX 4060, RTX 4090); en centro de datos, A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en todas las RTX modernas y en Apple Silicon mediante MLX.
- Opciones de despliegue: Transformers (carga estándar con `subfolder`), llama.cpp y Ollama mediante el repo GGUF, MLX en Apple Silicon, y text-generation-inference (el repo está etiquetado como `endpoints_compatible`).
- Throughput conocido: 85,8 tokens/s en MLX 8-bit sobre Apple Silicon (dato del autor); latencia y throughput en GPU no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Alder-1.6B | 1,6B | 2K base; 32K/64K en checkpoints | Apache 2.0 | HF, GGUF, MLX | Entrenado desde cero; foco en reproducibilidad |
| Qwen3-1.7B | 1,7B | 32K nativo (ampliable) | Apache 2.0 | HF, GGUF, MLX | Arquitectura de referencia; mayor calidad por volumen de entrenamiento |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | HF, GGUF | Entrenado sobre billones de tokens; multilingüe |
| Llama 3.2-1B | 1,2B | 128K | Llama 3.2 Community | HF, GGUF | Mayor contexto y calidad; licencia con restricciones |

La comparación directa de rendimiento con estos modelos no está disponible en la información proporcionada, ya que la model card solo compara Alder contra su propia base. Por los valores absolutos de MMLU (26,38%) y ARC-Challenge (35,58%), el modelo se sitúa por debajo de los modelos de 1-2B entrenados con volúmenes de datos muy superiores.

## Limitaciones y advertencias

- Calidad general baja: MMLU del 26,38% y ARC-Challenge del 35,58% indican un conocimiento factual y razonamiento limitados, muy por debajo de modelos de tamaño similar con más tokens de entrenamiento.
- Solo inglés: no hay soporte multilingüe declarado; el rendimiento en otros idiomas será deficiente.
- Contexto efectivo limitado: aunque existen checkpoints de 64K, la recuperación NIAH solo se mantiene hasta unos 32K, y la etapa de 64K degrada el rendimiento a contexto corto.
- Riesgo de alucinación elevado por el tamaño y el volumen de datos (25.400 millones de tokens), muy inferior al de modelos comparables.
- El checkpoint `dpo1` está incluido pero falló: no debe usarse en producción; el modelo final es `dpo2_step_000141`.
- Sesgos: no se documentan evaluaciones de sesgo; un modelo entrenado mayoritariamente con datos en inglés hereda los sesgos de esa distribución.
- Licencia Apache 2.0 permite uso comercial sin restricciones, pero la baja calidad hace desaconsejable su uso en producción más allá de prototipos o investigación.
- El repositorio pesa 130,4 GB; descargar todos los checkpoints requiere planificación de almacenamiento.
- No hay soporte de tool calling, visión ni audio documentado.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/udgamlabs/alder-1.6b-checkpoints
- Modelo final de chat: https://huggingface.co/udgamlabs/alder-1.6b
- Modelo base: https://huggingface.co/udgamlabs/alder-1.6b-base
- Suite GGUF: https://huggingface.co/udgamlabs/alder-1.6b-GGUF
- MLX 8-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-8bit
- MLX 4-bit: https://huggingface.co/udgamlabs/alder-1.6b-mlx-4bit
- Página del modelo y demo en navegador: https://udgamlabs.com/models/alder
- Informe técnico: https://udgamlabs.com/research/alder
- Blog divulgativo: https://udgamlabs.com/blog/alder
- Registro de entrenamiento en vivo: https://udgamlabs.com/live/alder
- Código, evaluaciones y ledger de gasto: https://github.com/udgamlabs/alder
- Sitio del laboratorio: https://udgamlabs.com
- Autor: https://jiteshkprasad.com
