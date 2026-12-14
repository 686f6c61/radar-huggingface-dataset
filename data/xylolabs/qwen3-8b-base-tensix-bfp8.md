# Xylolabs/Qwen3-8B-Base-Tensix-BFP8

## Resumen

Qwen3-8B-Base-Tensix-BFP8 es una cuantización del modelo Qwen3-8B-Base de Alibaba Qwen, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitectura Blackhole, placas TT-QuietBox 2 y p300c). No es un modelo nuevo: los pesos del transformer denso de 8B parámetros se han convertido a formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix, con atención y capas MLP en `bfloat8_b` y el resto en `bf16`, empaquetados como tiles nativos de TT-NN.

La relevancia de esta ficha es doble. Por un lado, demuestra una ruta práctica para ejecutar un LLM de 8B en aceleradores Tensix sin GPU, con métricas de rendimiento medidas en hardware real (prefill de 4.553 tok/s y decodificación de 27,6 tok/s en un solo chip Blackhole). Por otro lado, cuantifica la degradación de calidad frente al modelo base en BF16 mediante divergencia KL (0,00161 de media sobre 8.184 posiciones de texto inglés y coreano), lo que permite evaluar si la cuantización es aceptable para producción.

El modelo hereda del Qwen3-8B-Base original un contexto nativo de 32.768 tokens, entrenamiento sobre 36 billones de tokens en 119 idiomas y licencia Apache 2.0. Esta variante concreta solo incluye el formato BFP8 empaquetado (carpeta `bfp8-packed/`); el formato BFP4 se distribuye en el mismo repositorio pero con mayor pérdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), pesos cuantizados a Tensix BFP |
| Parametros totales | 8B (heredados del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (contexto nativo del Qwen3-8B-Base) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atención y MLP, resto `bf16`); BFP4 (`bfloat4_b`) disponible en el mismo repo |
| Idiomas soportados | 119 idiomas según el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors en el repo; convertible a checkpoint BF16 para Transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B-Base: un transformer denso con normalización QK-LayerNorm, entrenado en tres etapas sobre 36 billones de tokens (etapa 1 de conocimiento general, etapa 2 centrada en STEM, código y razonamiento, etapa 3 de extensión de contexto hasta 32k). Xylolabs no reentrena el modelo; aplica una cuantización post-entrenamiento de tipo block floating point (BFP), donde bloques de valores comparten un exponente común y cada elemento conserva una mantisa reducida. En la carpeta BFP8, las capas de atención y MLP se almacenan en `bfloat8_b` (8 bits de mantisa compartida por bloque) y el resto de tensores permanece en `bf16`.

Los pesos se empaquetan directamente como bytes de tiles Tensix, lo que elimina la conversión en tiempo de carga y permite que `tensix-runner` los consuma de forma nativa. El repositorio incluye también la herramienta `tensix-bfp-gptq` para desempaquetar a un checkpoint BF16 utilizable con Transformers. La validación de fidelidad se hizo comparando 32 tokens greedy generados en dispositivo con los de Transformers sobre los mismos pesos (coincidencia salvo empates dentro de un paso de bfloat16) y verificando capas 0, 18 y 35 con PCC ≥ 0,99999.

## Capacidades

- Generación de texto autoregresiva en modo decoder-only, con decodificación greedy y muestreo.
- Razonamiento y conocimiento general heredados del Qwen3-8B-Base (etapa 2 de preentrenamiento orientada a STEM y lógica).
- Generación de código y matemáticas, aunque sin el post-entrenamiento de instrucciones del Qwen3-8B instruct.
- Capacidades multilingües amplias (119 idiomas declarados en el modelo base).
- Contexto largo de hasta 32.768 tokens para comprensión de documentos extensos.
- No incluye tool calling ni function calling nativo (es un modelo base, no instruct).
- No incluye modo thinking, visión ni audio.
- Ejecución en NPU Tensix mediante `tensix-runner`; sin soporte CUDA nativo en esta distribución.

## Casos de uso

- Inferencia en hardware Tenstorrent sin GPU: desplegar un LLM de 8B en una placa Blackhole p300c o TT-QuietBox 2 usando `tensix-runner`, aprovechando el consumo medido de 67,3 W en decodificación, muy inferior al de una GPU equivalente.
- Servicio de generación de texto de baja concurrencia: con 27,6 tok/s en decodificación y 4.553 tok/s de prefill, es adecuado para asistentes interactivos de un solo usuario o prototipos donde la latencia del primer token (112,5 ms con prompt de 512 tokens) es aceptable.
- Investigación en cuantización BFP: comparar la divergencia KL de BFP8 (0,00161) frente a BFP4 (0,04163) sobre el mismo modelo base para estudiar el compromiso precisión-eficiencia en aceleradores Tensix.
- Fine-tuning sobre checkpoint desempaquetado: usar `tensix_bfp.packed unpack` para obtener un BF16 compatible con Transformers, ajustar la tarea concreta y volver a cuantizar para el dispositivo.
- Procesamiento de documentos largos en el borde: aprovechar los 32k de contexto para resumir o extraer información de contratos, informes o código fuente en entornos con restricciones energéticas.
- Evaluación comparativa de stacks de inferencia: medir throughput y latencia de `tensix-runner` frente a vLLM o llama.cpp sobre el mismo modelo para decidir la plataforma de despliegue.
- Generación de texto multilingüe en inglés y coreano: el modelo fue validado específicamente en WikiText-2 y Wikipedia coreana, por lo que esos idiomas están cubiertos por las métricas publicadas.

## Benchmarks y rendimiento

| Metrica | BFP8 (`bfp8-packed/`) | BFP4 (`bfp4-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 9,877 | 6,404 |
| KL media a BF16 | 0,00161 | 0,04163 |
| Prefill pp512 (tok/s) | 4.553 | no disponible |
| Primer token, prompt 512 (ms) | 112,5 | no disponible |
| Decodificacion tg128 (tok/s) | 27,6 | no disponible |
| Decodificacion a profundidad 4096 (tok/s) | 26,5 | no disponible |
| Potencia en decodificacion (W) | 67,3 | no disponible |

Medido en un chip Blackhole de una placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con `tensix-runner` sobre TT-NN 0.83.0. La KL se calcula sobre 8.184 posiciones de WikiText-2 y Wikipedia coreana. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, en concreto un chip Blackhole de placa p300c o TT-QuietBox 2. No está pensado para GPU.
- Espacio en disco: 9,877 GB para la carpeta BFP8 empaquetada y 6,404 GB para BFP4; el repositorio completo ocupa 13,8 GB.
- Memoria del dispositivo: debe alojar los tiles BFP8 más el estado de inferencia; la model card no publica la cifra exacta de memoria de dispositivo requerida.
- Consumo: 67,3 W medidos en decodificación sobre un chip Blackhole.
- Software: `tensix-runner` versión `e4361257` o posterior, TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0.
- Despliegue alternativo: desempaquetar a BF16 con `tensix-bfp-gptq` y ejecutar en Transformers, vLLM o llama.cpp sobre GPU convencional, asumiendo el coste de memoria de un modelo de 8B en BF16.
- No cabe en GPU de consumo en formato Tensix; en BF16 desempaquetado requiere aproximadamente 16 GB de VRAM, por lo que encajaría en una RTX 4090 o superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3-8B-Base-Tensix-BFP8 (esta ficha) | 8B | 32.768 | BFP8 Tensix | Apache 2.0 | NPU Tensix |
| Qwen/Qwen3-8B-Base | 8B | 32.768 | BF16 | Apache 2.0 | GPU/CPU |
| Qwen/Qwen3-8B (instruct) | 8B | 32.768 | BF16, GPTQ, AWQ | Apache 2.0 | GPU/CPU |
| Llama 3.1 8B | 8B | 128.000 | BF16, GGUF, GPTQ | Llama 3.1 Community | GPU/CPU |

La comparación directa con alternativas Tensix no está disponible en la información proporcionada. Frente al Qwen3-8B-Base original, esta variante sacrifica una KL media de 0,00161 a cambio de ejecutarse en NPU con un consumo de 67,3 W. Frente a la versión instruct de Qwen3, carece de post-entrenamiento de instrucciones y de modo thinking, por lo que no es intercambiable en tareas de asistente sin ajuste adicional.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable ni está alineado con preferencias humanas; requiere fine-tuning o prompting few-shot para tareas de asistente.
- La cuantización BFP8 introduce una divergencia medible frente a BF16 (KL media 0,00161); en BFP4 la divergencia sube a 0,04163, lo que puede degradar tareas sensibles a la precisión numérica.
- La validación de calidad se limita a 8.184 posiciones de inglés y coreano; no hay evaluación publicada en otros idiomas ni en tareas de razonamiento o código.
- Dependencia fuerte de un stack propietario de Tenstorrent (`tensix-runner`, TT-NN, firmware 19.15.0); cambios de versión pueden romper la compatibilidad.
- Riesgo de alucinación inherente al modelo base, sin mitigaciones de alineación.
- El recuento de parámetros figura como no verificado en los metadatos del repositorio.
- Aunque la licencia es Apache 2.0, el uso comercial en hardware Tensix puede estar sujeto a los términos del SDK de Tenstorrent, no cubiertos por la licencia del modelo.
- No se publican cifras de memoria de dispositivo necesaria ni latencia en configuraciones de batch mayor que 1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base/blob/49e3418fbbbca6ecbdf9608b4d22e5a407081db4/README.md
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Base-Tensix-BFP8/blob/main/BENCHMARKS.md
- Paper de referencia Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
