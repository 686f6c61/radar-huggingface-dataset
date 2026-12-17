# Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 es una exportación cuantizada en formato block-floating-point (BFP) del modelo microsoft/Phi-4-mini-reasoning, publicada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime tensix-runner y la pila tt-metal/ttnn. El modelo base es un transformer denso de Microsoft orientado a razonamiento, y esta variante lo empaqueta en tiles Tensix con precisión mixta: capas MLP en bfloat4_b, atención en bfloat8_b y el resto en bf16.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento sobre hardware NPU alternativo a GPU NVIDIA, con métricas de rendimiento y consumo energético publicadas para chips Blackhole p300c. El repositorio ocupa 4,7 GB y se distribuye bajo licencia MIT, con el único idioma declarado como inglés.

No es un modelo nuevo: es una cuantización/empaquetado del modelo base. Por tanto, las capacidades de razonamiento, contexto y arquitectura heredan las del modelo original de Microsoft, mientras que las especificaciones de precisión, tamaño y rendimiento corresponden a esta exportación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base microsoft/Phi-4-mini-reasoning); empaquetado en tiles Tensix con block-floating-point |
| Parámetros totales | No disponible en la información proporcionada (el recuento del repo no está verificado y no debe inferirse) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); block-floating-point en tiles Tensix |
| Idiomas soportados | Inglés (en); los benchmarks de KL incluyen también coreano |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpeta `bfp4-packed/`); descomprimible a bf16 para Transformers |

## Arquitectura y entrenamiento

Esta exportación no entrena el modelo: parte de microsoft/Phi-4-mini-reasoning y aplica una cuantización post-entrenamiento con empaquetado en tiles compatibles con Tenstorrent Tensix. La precisión es mixta: las capas MLP se almacenan en bfloat4_b, las capas de atención en bfloat8_b y el resto en bf16. El formato block-floating-point (BFP) agrupa valores en bloques con un exponente compartido, lo que permite reducir el ancho de bits manteniendo un rango dinámico razonable.

El empaquetado está pensado para ejecutarse con tensix-runner (versión `e4361257` o posterior) sobre tt-metal y ttnn, y puede desempaquetarse a bf16 para su uso con Transformers mediante `python -m tensix_bfp.packed unpack` del repositorio tensix-bfp-gptq. La calidad de la cuantización se reporta como KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Phi-4-mini-reasoning, orientado a tareas de razonamiento paso a paso.
- Modo de razonamiento: el modelo base emplea etiquetas think para el razonamiento explícito; esta exportación mantiene el comportamiento del modelo original.
- Generación de código y matemáticas: capacidades propias de la familia Phi-4-mini-reasoning (no se detallan métricas en la información disponible).
- Multilingüe limitado: el único idioma declarado es inglés; los benchmarks de cuantización incluyen coreano, pero no se declara soporte oficial.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Ejecución en NPU Tenstorrent: capacidad diferencial de esta exportación, con soporte para 1, 2 y 4 chips (TP2/TP4) en Blackhole p300c.
- Paridad greedy: 32/32 en 1 chip; eager == traced 32/32 y PCC mínimo por capa de 0,999986 en 2 y 4 chips.

## Casos de uso

- Inferencia de razonamiento en hardware Tenstorrent: desplegar el modelo en chips Blackhole p300c (TT-QuietBox 2) usando tensix-runner, con 117,64 tok/s de generación en 1 chip y 135,20 tok/s en 4 chips, para entornos que priorizan eficiencia energética (0,653 J/tok en 1 chip).
- Evaluación de cuantización BFP: usar esta exportación como referencia para medir el impacto de bfloat4_b/bfloat8_b en tareas de razonamiento, comparando el KL medio de 1,1629 frente al modelo base en bf16.
- Prototipado en NPU de bajo consumo: el perfil de 77,2 W en 1 chip a 117,64 tok/s lo hace adecuado para despliegues en borde o laboratorios con restricciones térmicas y de potencia.
- Investigación en hardware alternativo: comparar el rendimiento de Tensix frente a GPU en cargas de decodificación autoregresiva (pp512 de 5.876 tok/s en 1 chip).
- Pipeline de generación de texto en inglés: tareas de razonamiento y respuesta a preguntas en inglés, aprovechando el empaquetado en tiles para integración con tt-forge.
- Validación de portabilidad: desempaquetar a bf16 con tensix_bfp y ejecutar en Transformers para verificar paridad funcional antes de pasar a producción en NPU.
- Benchmarking energético: usar las métricas de J/tok publicadas (0,653 en 1 chip, 0,736 en 2, 1,242 en 4) para dimensionar costes operativos de despliegues multi-chip.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple, `--kernels` trazado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.876 | 117,64 | 77,2 | 0,653 |
| `bfp4-packed/` | 2 | 2.732 | 123,62 | 130,7 | 0,736 |
| `bfp4-packed/` | 4 | 5.149 | 135,20 | 209,9 | 1,242 |

Calidad de cuantización: KL medio de 1,1629 sobre 16.192 posiciones en inglés y coreano (WikiText-2 y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en NPU Tenstorrent Tensix, no en GPU. El repositorio ocupa 4,7 GB en disco.
- GPU recomendadas: no aplica para el formato empaquetado; para ejecutar la versión desempaquetada en bf16 con Transformers se requiere hardware compatible con el modelo base (no se especifica en la información disponible).
- Consumer GPU: no aplica al formato Tensix; la versión desempaquetada podría ejecutarse en GPU según el tamaño del modelo base, pero no se detallan requisitos.
- Opciones de despliegue: tensix-runner (`e4361257` o posterior) sobre tt-metal/ttnn; tt-forge; desempaquetado a bf16 para Transformers mediante tensix_bfp.
- Latencia y throughput: 117,64 tok/s (1 chip), 123,62 tok/s (2 chips) y 135,20 tok/s (4 chips) en tg128; pp512 de 5.876 tok/s (1 chip), 2.732 tok/s (2 chips) y 5.149 tok/s (4 chips).
- Consumo: 77,2 W (1 chip), 130,7 W (2 chips) y 209,9 W (4 chips), con 0,653 / 0,736 / 1,242 J/tok respectivamente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4 (este) | No disponible (base: Phi-4-mini-reasoning) | No disponible | safetensors Tensix (bfp4-packed) | MIT | Hugging Face, 119 descargas |
| microsoft/Phi-4-mini-reasoning (base) | No disponible en la información | No disponible | safetensors bf16 | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-mini-reasoning (GGUF, AWQ, etc.) | No disponible | No disponible | GGUF / otros | MIT (según base) | No disponible en la información |

La comparativa se limita al modelo base y a cuantizaciones genéricas, ya que no se proporcionan datos de modelos alternativos para NPU Tensix. No disponible información sobre modelos comparables en el mismo hardware.

## Limitaciones y advertencias

- Es una cuantización: la precisión bfloat4_b en MLP y bfloat8_b en atención introduce degradación medible (KL medio de 1,1629), que puede afectar a tareas de razonamiento sensibles.
- Idioma: solo se declara inglés; el rendimiento en otros idiomas no está garantizado.
- Hardware específico: requiere Tenstorrent Tensix y tensix-runner `e4361257` o posterior; no es ejecutable directamente en GPU sin desempaquetar a bf16.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia MIT: permite uso comercial, pero se debe citar microsoft/Phi-4-mini-reasoning y respetar el NOTICE con los cambios.
- Riesgo de alucinación: no se documenta en la información disponible; aplican las limitaciones del modelo base.
- Parámetros totales y contexto: no disponibles en la información proporcionada; no deben inferirse del tamaño del repositorio.
- Benchmarks de tareas: no se publican resultados de MMLU, HumanEval, GSM8K u otros; solo métricas de throughput, energía y KL.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-reasoning
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-mini-reasoning-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
