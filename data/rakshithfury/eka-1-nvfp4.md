# RakshithFury/EKA-1-NVFP4

## Resumen

EKA-1-NVFP4 es una conversión cuantizada del modelo soketlabs/EKA-1, un transformer híbrido de tipo MoE con 14.805.993.280 parámetros totales. La cuantización la ha realizado el usuario RakshithFury utilizando NVIDIA Model Optimizer 0.48.0 sobre una GeForce RTX 5070 Ti de 16 GB de VRAM, aplicando el formato NVFP4 E2M1 en configuración W4A16 (pesos a 4 bits, activaciones en BF16). El resultado reduce el peso en disco de 48,99 GiB a 18,21 GiB, un 62,8 % menos.

El modelo base EKA-1 emplea una arquitectura híbrida poco habitual: 52 bloques de backbone compuestos por 23 bloques Mamba-2, 23 bloques MoE latentes y seis bloques de atención multi-cabeza latente, más una cabeza separada de predicción multi-token (MTP) de un bloque. Cada MoE latente selecciona seis de 128 expertos. La cuantización se ha aplicado exclusivamente a los expertos enrutados SwiGLU (gate/up/down), tanto del backbone como de la cabeza MTP, mientras que routers, embeddings, proyecciones Mamba-2, atención y capas de salida se mantienen en BF16.

La relevancia de esta ficha radica en que demuestra una ruta práctica de despliegue de un MoE híbrido de casi 15 mil millones de parámetros en hardware consumer Blackwell mediante cuantización NVFP4, con una aceleración declarada de aproximadamente 3,4 veces respecto a BF16 y una divergencia KL moderada frente al checkpoint original. Es un artefacto de cuantización, no un modelo nuevo, y su utilidad depende del modelo base subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 23 bloques Mamba-2, 23 bloques MoE latentes, 6 bloques de atención multi-cabeza latente, más cabeza MTP de 1 bloque |
| Parametros totales | 14.805.993.280 |
| Parametros activos | no disponible (MoE con 6 de 128 expertos por bloque; el numero exacto de parametros activos no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 en W4A16 para expertos enrutados; BF16 para el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 19,6 GB), libreria vllm, custom_code |

## Arquitectura y entrenamiento

El modelo base EKA-1 es un transformer híbrido que combina capas de espacio de estados (Mamba-2) con capas de mezcla de expertos y atención. Concretamente, el backbone consta de 52 bloques: 23 Mamba-2, 23 MoE latentes y seis de atención multi-cabeza latente. Cada bloque MoE latente enruta cada token a seis de 128 expertos SwiGLU. Se añade una cabeza de predicción multi-token (MTP) de un bloque con sus propios 128 expertos enrutados. Los routers mantienen pesos BF16 con sesgo de selección en FP32.

La intervención de esta ficha es puramente de cuantización, no de entrenamiento. El autor aplicó NVIDIA Model Optimizer 0.48.0 con formato NVFP4 E2M1: un factor de escala E4M3 por cada 16 pesos a lo largo de la dimensión de entrada, más una escala externa FP32 compartida por el par gate/up y otra separada para la proyección down. Los expertos enrutados representan el 87,41 % de los elementos almacenados (incluyendo MTP) y presentan valores atípicos locales menores (percentil 95 de la relación pico/RMS de aproximadamente 5 veces) frente a las proyecciones compartidas (17-49 veces), lo que justifica cuantizar solo esas rutas. No se realizó quantización con entrenamiento (QAD) para recuperar la pérdida de precisión, según declara el autor por falta de cómputo.

## Capacidades

- Generación de texto conversacional (pipeline text-generation).
- Razonamiento multi-paso con modo de razonamiento de esfuerzo variable (el autor menciona "MAX reasoning effort" y "thinking disabled" en las evaluaciones).
- Generación de código, evaluada mediante divergencia KL sobre 100 ejemplos (3.591 posiciones de token de respuesta).
- Razonamiento matemático, con evaluación parcial sobre GSM8K y divergencia KL sobre 100 ejemplos.
- Capacidades multilingües: la evaluación incluye una categoría en hindi con 100 ejemplos, lo que sugiere cobertura al menos de inglés e hindi; el resto no está especificado.
- Predicción multi-token (MTP) integrada en la arquitectura, útil para decodificación especulativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Despliegue en GPU consumer Blackwell: el checkpoint de 18,21 GiB en NVFP4 cabe en una RTX 5070 Ti de 16 GB con streaming de expertos respaldado por SSD, lo que permite ejecutar un MoE de casi 15 mil millones de parámetros en hardware de gama media-alta.
- Inferencia de baja latencia en local: con una aceleración de 3,4 veces en prefill y decode frente a BF16, es adecuado para prototipos interactivos y asistentes conversacionales en estación de trabajo.
- Evaluación de técnicas de cuantización: sirve como referencia para estudiar el impacto de NVFP4 W4A16 en arquitecturas híbridas Mamba-2 + MoE, comparando la divergencia KL por categoría (hindi, matemáticas, código).
- Generación de código asistida: la categoría de código muestra la menor divergencia KL (0,014211 nats), por lo que es la tarea donde la cuantización degrada menos la distribución de salida.
- Razonamiento matemático con modo de razonamiento: útil para pipelines que requieren cadenas de razonamiento largas (hasta 8.192 tokens nuevos según la configuración de evaluación del autor).
- Experimentación con decodificación especulativa: la cabeza MTP permite implementar propuestas de múltiples tokens, y el autor reporta que el checkpoint cuantizado acelera prefill y decode, lo que encaja con este tipo de optimizaciones.
- Servicio con vLLM: el repo declara library_name vllm y tags de modelopt, por lo que está pensado para servirse con el motor de inferencia de vLLM en lugar de llama.cpp u Ollama.

## Benchmarks y rendimiento

El autor no publica puntuaciones completas de benchmarks; solo reporta divergencia KL entre el checkpoint NVFP4 y el BF16, y velocidad de inferencia en su hardware.

Divergencia KL (dirección KL(NVFP4 || BF16), en nats, calculada en float64 sobre 256.000 entradas de vocabulario):

| Categoria | Ejemplos | Posiciones de token | KL media (nats) |
|---|---:|---:|---:|
| Hindi | 100 | 3.854 | 0,028099 |
| Matematicas | 100 | 2.616 | 0,023989 |
| Codigo | 100 | 3.591 | 0,014211 |

Rendimiento en RTX 5070 Ti (batch size 1, streaming de expertos desde SSD):

| Metrica | BF16 (tok/s) | NVFP4 (tok/s) | Aceleracion |
|---|---:|---:|---:|
| Prefill | 0,215 | 0,737 | 3,42x |
| Decode | 0,121 | 0,415 | 3,45x |

El autor indica que interrumpió la ejecución completa de GSM8K (five-shot, temperature 0,7, top-p 1,0, esfuerzo de razonamiento máximo, hasta 8.192 tokens nuevos, 1.319 preguntas de test con exact-match de OpenAI) y de MILU (five-shot, log-likelihood de opción múltiple, thinking desactivado) por el tiempo requerido con offload local de pesos. Por tanto, no hay puntuaciones completas de MMLU, HumanEval ni GSM8K disponibles.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 18,21 GiB en disco; con streaming de expertos desde SSD cabe en 16 GB de VRAM (RTX 5070 Ti), aunque el autor no detalla el reparto exacto entre VRAM y RAM.
- RAM del sistema: el autor empleó 32 GB de RAM junto con la GPU.
- GPU recomendadas: arquitectura Blackwell (RTX 5070 Ti, RTX 5080, RTX 5090, B200) por el soporte nativo de NVFP4. En GPUs sin soporte NVFP4 (Ampere, Ada, Hopper) el formato requeriría de-cuantización o kernels alternativos no documentados.
- Cabe en GPU consumer: sí, al menos en RTX 5070 Ti de 16 GB con streaming de expertos desde SSD; se espera holgura mayor en RTX 5090 y en GPUs de datacenter Blackwell.
- Opciones de despliegue: vLLM (declarado como librería), con soporte de NVIDIA Model Optimizer y kernels NVFP4. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,737 tok/s en prefill y 0,415 tok/s en decode con batch size 1 y streaming desde SSD; estas cifras son de un entorno local con offload y no representan el rendimiento con el checkpoint completo en VRAM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables del modelo base soketlabs/EKA-1 ni de alternativas de la misma categoría en la información proporcionada. Se ofrece una comparación estructural limitada:

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| RakshithFury/EKA-1-NVFP4 | 14.805.993.280 | no disponible | apache-2.0 | safetensors NVFP4 W4A16 | Cuantizacion del base; 18,21 GiB; ~3,4x mas rapido que BF16 |
| soketlabs/EKA-1 (base) | 14.805.993.280 | no disponible | no disponible | BF16 safetensors | Modelo original; 48,99 GiB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Modelo derivado: es una cuantización, no un modelo entrenado; hereda las limitaciones y sesgos del modelo base soketlabs/EKA-1, sobre el que no se aporta información de sesgos.
- Pérdida de precisión medible: la divergencia KL frente a BF16 es de 0,028099 nats en hindi, 0,023989 en matemáticas y 0,014211 en código. No se realizó QAD, por lo que no hay recuperación de la degradación.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización puede amplificar errores en tareas de razonamiento largo.
- Idiomas: solo se confirma evaluación en hindi e inglés de forma implícita; el resto de idiomas no está documentado.
- Contexto: la longitud máxima de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- Hardware restringido: el formato NVFP4 requiere GPUs Blackwell; en otras arquitecturas no hay ruta de despliegue documentada.
- Rendimiento medido con streaming desde SSD: las cifras de tok/s son muy bajas (0,4-0,7 tok/s) y no representan un despliegue con pesos residentes en VRAM.
- Licencia apache-2.0 declarada en el repo, pero la licencia del modelo base no se detalla en la información proporcionada; conviene verificar la del original antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta, y creado en diciembre de 2026: artefacto reciente y sin validación comunitaria.
- Evaluaciones incompletas: GSM8K y MILU no se terminaron, por lo que no hay puntuaciones absolutas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RakshithFury/EKA-1-NVFP4
- Modelo base: https://huggingface.co/soketlabs/EKA-1
- Análisis de sensibilidad de cuantización de NVIDIA (Nemotron 3.5): https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/
- Scorer GSM8K de OpenAI: https://github.com/openai/grade-school-math/blob/3101c7d5072418e28b9008a6636bde82a006892c/grade_school_math/dataset.py
- Evaluación MILU: https://github.com/AI4Bharat/MILU/tree/7d8e6c9102bf44ae9f9ee84cfabefb4cb8fa2e88
- LinkedIn del autor: https://www.linkedin.com/in/12rakshith-rao/
