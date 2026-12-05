# opencerebral/Boris-2-Preview-1

## Resumen

Boris-2-Preview-1 es un checkpoint temprano de Boris-2, un modelo de lenguaje base de 144 millones de parámetros desarrollado por OpenCerebral y entrenado desde cero en una única GPU NVIDIA V100 de 32 GB. Se trata del checkpoint de 50.000 millones de tokens del entrenamiento principal, al que se le ha aplicado una breve fase de decaimiento de la tasa de aprendizaje sobre 2.500 millones de tokens adicionales, alcanzando así 52.500 millones de tokens totales. El entrenamiento completo continuará hasta los 200.000 millones de tokens.

El modelo emplea una arquitectura transformer decoder con 31 capas, tamaño oculto de 512 y atención multi-cabeza completa de 8 cabezas de 64 dimensiones, con una ventana de contexto de 2048 tokens. Incorpora dos componentes poco habituales: capas Canon, que aplican una convolución depthwise causal de 3 taps a la proyección fusionada de query/key/value, y una tabla de n-gramas exacta que recupera vectores aprendidos de rango 64 a partir de los últimos dos y tres identificadores de token.

Su relevancia radica en que demuestra que un modelo de este tamaño puede entrenarse de forma competitiva con recursos muy limitados: con 52.500 millones de tokens supera en el índice Open SLM a modelos como SmolLM2-135M (entrenado con 2 billones de tokens) o cagliostro-v3.5. Es un modelo base, no ajustado para instrucciones ni chat, distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con capas Canon y tabla de n-gramas |
| Parametros totales | 144.192.782 (143,7M segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en float32; se recomienda float32 o bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 31 |
| Tamano oculto | 512 |
| Atencion | 8 cabezas de 64 dimensiones, multi-head completa |
| MLP | SwiGLU, dimension interna 1664 |
| Codificacion posicional | RoPE, theta 10.000 |
| Vocabulario | 32.768 (BPE byte-level entrenado para el modelo) |
| Bloques transformer | 111,9M |
| Embedding de tokens (atado con salida) | 16,8M |
| Tabla de n-gramas | 15,0M (210.938 bigramas y 23.437 trigramas) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder causal de 31 bloques con tamaño oculto 512, MLP SwiGLU de dimensión interna 1664 y RoPE con theta 10.000. Dos componentes la diferencian de un decoder estándar: las capas Canon aplican una convolución depthwise causal de 3 taps a la proyección fusionada QKV, de modo que cada posición mezcla las dos posiciones anteriores antes de la atención; y la tabla de n-gramas realiza una búsqueda exacta sobre los últimos dos y tres identificadores de token (sin hashing) para recuperar un vector aprendido de rango 64 que se suma al flujo residual antes del bloque 2. Esta búsqueda es un gather, no una multiplicación de matrices.

El entrenamiento se realizó en una sola V100 de 32 GB con precisión mixta float16 y flujo residual en float32, con lotes de 524.288 tokens y longitud de secuencia 2048. Se usó el optimizador Muon para matrices (lr 0.0025) y AdamW para embedding, tabla de n-gramas, normalizaciones y Canon (lr 0.003), con weight decay de 0,1 sobre matrices, embedding, tabla de n-gramas y Canon a partir de los 41.000 millones de tokens. El schedule combina warmup, tasa constante y decaimiento 1-sqrt hasta cero. El rendimiento fue de unos 59.000 tokens por segundo gracias a kernels Volta escritos a mano y kernels fusionados. Los datos del run principal son aproximadamente 89% ClimbMix y 11% FineMath; la mezcla de decaimiento incluye ClimbMix (62%), tutoriales estilo WikiHow de Cosmopedia (12%), OpenMathInstruct-2 (10%), FineMath (8%), matemáticas de Cosmopedia (5%) y DCLM-Baseline (3%). El empaquetado de documentos usa máscaras en los límites de documento para atención, Canon y búsqueda de n-gramas, y el código reproduce este comportamiento reiniciando el contexto tras cada token de fin de texto.

## Capacidades

- Generación de texto autoregresiva: continuación de texto y modelado de lenguaje causal en inglés.
- Razonamiento básico y conocimiento factual a escala de 144M de parámetros.
- Aritmética elemental y resolución de problemas matemáticos sencillos, reforzada en la fase de decaimiento con datos de OpenMathInstruct-2 y FineMath.
- Capacidad multilingüe: limitada al inglés; no se declara soporte de otros idiomas.
- Soporte de tool calling / function calling: no disponible; es un modelo base sin ajuste para instrucciones.
- Soporte de agentes y razonamiento multi-paso: no disponible por la misma razón.
- Capacidades especiales: no dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto de las capas Canon y la tabla de n-gramas en modelos pequeños, comparando su rendimiento con decoders estándar de tamaño similar.
- Experimentos de destilación y ajuste fino: al ser un modelo base de 144M con licencia Apache 2.0, es adecuado como punto de partida para SFT y DPO en tareas concretas con presupuesto de cómputo reducido.
- Generación de texto asistida en inglés: continuación de párrafos, redacción de borradores y completado de texto en aplicaciones donde la latencia y el coste importan más que la calidad de un modelo grande.
- Evaluación de infraestructura de inferencia: su pequeño tamaño permite probar pipelines de despliegue, cuantización y batching en una sola GPU consumer antes de escalar a modelos mayores.
- Educación y divulgación: por su tamaño y su entrenamiento documentado en una única GPU, es útil para demostrar el ciclo completo de entrenamiento de un LLM desde cero.
- Generación de datos sintéticos a pequeña escala: puede producir texto de dominio general en inglés para aumentar datasets de entrenamiento de modelos aún más pequeños, con revisión humana posterior.

## Benchmarks y rendimiento

Evaluación zero-shot sobre los pesos en float32 del repositorio, con lm-evaluation-harness 0.4.12 para los cuatro primeros y el script bencharithmark-3.py sin modificar para ArithMark-3.

| Benchmark | Metrica | Puntuacion |
|---|---|---:|
| HellaSwag | acc_norm | 45,23 |
| ARC-Easy | acc_norm | 58,38 |
| ARC-Challenge | acc_norm | 29,95 |
| PIQA | acc_norm | 69,21 |
| ArithMark-3 | acc_norm | 37,60 |
| ArithMark-2 | acc | 37,68 |
| Open SLM Index | - | 27,91 |

Comparativa con modelos de la misma categoría según las cifras publicadas en Open SLM Leaderboard:

| Modelo | Parametros | Tokens | Index |
|---|---:|---:|---:|
| Boris-2-Preview-1 | 144M | 52,5B | 27,91 |
| cagliostro-v3.5 | 146M | 75,4B | 27,49 |
| SmolLM2-135M | 135M | 2T | 27,13 |
| cagliostro-v3 | 146M | 75B | 26,55 |
| SmolLM-135M | 135M | 600B | 25,74 |
| GPT-X2.5-135M | 135M | 75B | 25,17 |

El autor indica que las puntuaciones de checkpoints individuales varían aproximadamente más o menos 0,8 puntos de índice entre checkpoints vecinos. La fase de decaimiento elevó el índice de 25,10 en el checkpoint de 50B a 27,91, con la mayor parte de la mejora en HellaSwag (+5,4) y ARC-Easy (+2,7); ArithMark-3 no mejoró. Ejecutando ArithMark-3 en float32 en lugar de bfloat16, la puntuación es 37,00 y el índice 27,80.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (0,58 GB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo fue entrenado en una V100 de 32 GB, pero la inferencia no requiere ese hardware.
- GPU consumer compatibles: RTX 3060, RTX 4060, RTX 4090 y superiores; también funciona en CPU para pruebas puntuales.
- Opciones de despliegue: transformers con trust_remote_code (el código personalizado es PyTorch puro sin dependencias extra); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de KV cache en el código de modelado implica recomputar el prefijo en cada paso de generación.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el autor señala que, a este tamaño, la recomputación del prefijo es suficientemente rápida para muestreo y evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Open SLM Index | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Boris-2-Preview-1 | 144M | 2048 | 27,91 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8192 | 27,13 | Apache 2.0 | Hugging Face |
| cagliostro-v3.5 | 146M | no disponible | 27,49 | no disponible | Hugging Face |
| SmolLM-135M | 135M | 2048 | 25,74 | Apache 2.0 | Hugging Face |

Boris-2-Preview-1 alcanza el mayor índice de la comparativa con menos tokens de entrenamiento que SmolLM2-135M (52,5B frente a 2T), aunque este último ofrece una ventana de contexto mayor (8192 tokens) y una versión ajustada para instrucciones que Boris-2 no incluye.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; requiere ajuste fino para tareas de instrucción.
- Solo soporta inglés; no se declara ni evalúa capacidad multilingüe.
- Ventana de contexto de 2048 tokens, inferior a la de modelos contemporáneos de tamaño similar.
- Riesgo elevado de alucinación y de errores factuales por su escala de 144M de parámetros; no debe usarse como fuente de verdad sin verificación.
- El código de modelado no implementa KV cache, lo que penaliza el throughput en generaciones largas.
- El flujo residual debe mantenerse en float32 internamente porque un canal alcanza valores cercanos al límite de float16; usar float16 puede degradar los resultados.
- Sesgos conocidos: no se documentan evaluaciones de sesgo ni de toxicidad; los datos de entrenamiento (ClimbMix, FineMath, Cosmopedia, DCLM) pueden introducir sesgos propios de corpus web filtrados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un preview sin garantías de calidad para producción.
- El autor declara que no se entrenó con ningún split de entrenamiento, validación o test de benchmarks, y que los conjuntos de decaimiento se filtraron con comprobación de solapamiento de 13-gramas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opencerebral/Boris-2-Preview-1
- Dataset karpathy/climbmix-400b-shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset nvidia/OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset HuggingFaceTB/cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset mlfoundations/dclm-baseline-1.0: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
