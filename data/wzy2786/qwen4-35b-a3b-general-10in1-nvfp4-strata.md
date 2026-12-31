# wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata

## Resumen

Qwen4-35B-A3B-General-10in1-NVFP4-Strata es un empaquetado listo para ejecutar del modelo Uni-Merge-Qwen4-35B-A3B-General-10in1 (desarrollado por inclusionAI sobre la base Qwen/Qwen4-35B-A3B) en formato NVFP4 y política de motor Strata, publicado por el usuario wzy2786. Se trata de un modelo de lenguaje de arquitectura MoE con 35.037.668.480 parámetros totales y aproximadamente 3B parámetros activos por token (según la nomenclatura A3B), orientado a generación de texto de uso general en local.

El problema que resuelve es doble: por un lado, Uni-Merge 10-in-1 agrega mediante Uni-Merge diez variantes del modelo base para mejorar tareas de razonamiento, código, matemáticas, instrucciones y uso de herramientas; por otro, este repositorio aplica una cuantización NVFP4 calibrada con NVIDIA ModelOpt y la repaqueta sin pérdida ("bit-for-bit lossless") para el motor Strata, reduciendo el peso en disco a 40,4 GB para hacer viable su ejecución en hardware local con aceleración NVFP4.

Es relevante ahora porque combina un modelo MoE grande con una cuantización de 4 bits de baja precisión y un runtime especializado que permite cacheo de expertos y prefill automático, algo habitual en despliegues de LLM en local con GPUs de consumo de gama alta o profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); atención/shared experts/head en Q8_0, router/GDN/indexer/HC en BF16, expertos enrutados en NVFP4 |
| Parametros totales | 35.037.668.480 |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, reps de bits exactos), Q8_0 (dense), BF16 (proyecciones pequeñas); empaquetado Strata |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (política Strata NVFP4) + directorio `pack/` de runtime Strata (`experts.bin` con escalas FP32, tokenizer y metadatos) |
| Modelo base | inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 |
| Tamaño del repositorio | 40.4 GB |
| Descargas | 495 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE derivada de Qwen4-35B-A3B, con expertos enrutados y componentes densos (atención, shared experts y head) combinados con proyecciones pequeñas de router, GDN, indexer y HC. En este empaquetado se respeta la convención oficial de Strata (`docs/NVFP4.md`): los expertos MoE enrutados se recomprimen bit-for-bit a `GGML_TYPE_NVFP4` con escalas FP32 por experto, las capas densas se mantienen en `Q8_0` y las proyecciones pequeñas en `BF16`. La tabla PLE N-gram se omite del GGUF NVFP4 y puede suministrarse en tiempo de ejecución mediante `--ple-gguf` usando el shard PLE estándar de Qwen4-35B-A3B.

El entrenamiento específico del modelo base y los datos utilizados no se detallan en la información disponible. Sí se documenta que el modelo es un "Uni-Merge 10-in-1", es decir, una fusión mediante Uni-Merge de diez variantes de Qwen4-35B-A3B, lo que explica las mejoras reportadas frente al modelo base en benchmarks de razonamiento, matemáticas, código, instrucciones y uso de herramientas. No se indican detalles sobre número de tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generación de texto de uso general con arquitectura MoE de 35B parámetros totales y unos 3B activos.
- Razonamiento, matemáticas y resolución de problemas (reflejado en mejoras en MATH-500 y C-Eval).
- Generación y comprensión de código (mejoras en HumanEval+ y LiveCodeBench).
- Seguimiento de instrucciones mediante IFEval.
- Tool calling / function calling múltiple, medido con BFCL-v3 y BFCL-v3 Multi-Turn.
- Soporte de agentes y razonamiento multi-paso, al menos según las pruebas BFCL-v3 Multi-Turn.
- Capacidades multilingües: no disponibles explícitamente (los benchmarks C-Eval, CTI-MCQ y SecEval sugieren competencia en chino/inglés, pero no se declara lista de idiomas).
- Capacidades multimodales (visión/audio): no disponibles.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en entornos sin conexión, aprovechando su arquitectura MoE para mantener un coste de cómputo inferior al de un modelo denso de 35B, adecuado para desarrolladores con GPUs profesionales.
- Automatización de agentes y uso de herramientas: su soporte medido en BFCL-v3 (86,3) y BFCL-v3 Multi-Turn (37,8) permite construir agentes que realicen llamadas a funciones y planificaciones multi-paso.
- Razonamiento matemático y educativo en castellano/otros idiomas: la mejora de +3,4 en MATH-500 frente al base permite usarlo en tutores y resolución de problemas.
- Atención al cliente con seguimiento de instrucciones: IFEval de 81,7 indica calidad en instrucciones complejas, útil para respuestas estructuradas y consistentes.
- Generación de documentación técnica y resúmenes: el modelo de 35B totales con buenas métricas en razonamiento y follow-up de instrucciones sirve para tareas de redacción de documentación en pipelines internos.
- Despliegue en estaciones de trabajo con NVFP4: al empaquetar en NVFP4 para el motor Strata, es apto para investigaciones que necesiten ejecutar un MoE de 35B con menor huella de memoria y cacheo de expertos.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia de cuantización bit-for-bit compatible con Strata para reproducir experimentos frente a la versión ModelOpt original.

## Benchmarks y rendimiento

Datos de benchmarks proporcionados en la model card (Uni-Merge 10-in-1 frente al base Qwen4-35B-A3B):

| Benchmark | Base Qwen4-35B-A3B | Uni-Merge 10-in-1 | Ganancia |
|---|---:|---:|---:|
| SecEval | 60.6 | 78.0 | +17.4 |
| C-Eval | 59.8 | 76.1 | +16.3 |
| CTI-MCQ | 63.0 | 74.4 | +11.4 |
| IFEval | 76.3 | 81.7 | +5.4 |
| MATH-500 | 79.6 | 83.0 | +3.4 |
| HumanEval+ | 87.8 | 90.9 | +3.1 |
| LiveCodeBench | 48.0 | 50.9 | +2.9 |
| BFCL-v3 Multi-Turn | 35.1 | 37.8 | +2.6 |
| BFCL-v3 | 84.3 | 86.3 | +2.0 |

No se aportan resultados propios del empaquetado NVFP4-Strata respecto al modelo sin cuantizar; el autor afirma que la conversión es bit-for-bit lossless desde `wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 40,4 GB; con NVFP4 y el pack Strata, la memoria en ejecución completa ronda ese orden de magnitud, aunque el cacheo de expertos (`--expert-cache auto`) puede reducirla en parte.
- GPU recomendadas: NVIDIA con soporte NVFP4 (arquitecturas Blackwell y superiores son las que de forma nativa ejecutan NVFP4; GPUs como A100/H100 no ofrecen NVFP4 nativo y dependerán de rutas de software o de la variante ModelOpt), además de GPUs profesionales con 48-80 GB para cargar el pack completo.
- ¿Cabe en consumer GPU?: no de forma completa; el pack de 40,4 GB excede la VRAM de RTX 4090 (24 GB) y de RTX 5090 (32 GB) para carga total, salvo uso de offload, cacheo de expertos o ejecución parcial. Su empaquetado NVFP4 sugiere orientación a GPUs de gama alta con 48 GB o más.
- Opciones de despliegue: motor Strata (`Niko1221/Strata`) con los argumentos `--pack`, `--native`, `--native-dense-gguf` y `--ple-gguf`; el repositorio compañero `wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4` está pensado para vLLM y SGLang con formato ModelOpt NVFP4; la variante `...-Basalt` ofrece un pack `.basalt`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B base | 35B (sin confirmar exactamente) | no disponible | IFEval 76.3, MATH-500 79.6 | Apache 2.0 | Hugging Face |
| Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B | no disponible | IFEval 81.7, MATH-500 83.0 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-General-10in1-NVFP4 (ModelOpt) | 35B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-General-10in1-NVFP4-Strata (este) | 35.037.668.480 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No hay otros modelos comparables declarados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos no documentados; al tratarse de una fusión de diez variantes, puede heredar los sesgos de todos los modelos fusionados.
- Riesgo de alucinación no cuantificado; como cualquier LLM generativo, requiere validación en producción.
- La lista de idiomas no está declarada de forma explícita en el Hub; los benchmarks indican buen rendimiento en chino e inglés, pero la cobertura de otros idiomas no está confirmada.
- Longitud de contexto no disponible; no se debe asumir un contexto largo en producción sin verificarlo.
- La conversión a NVFP4/Strata es bit-for-bit lossless respecto al modelo ModelOpt NVFP4, pero este último es una cuantización calibrada; la degradación frente al modelo en BF16/FP16 no está documentada.
- La tabla PLE N-gram se omite en el GGUF NVFP4; es obligatorio suministrar `--ple-gguf` en tiempo de ejecución para un comportamiento correcto.
- Requiere el motor Strata y GPUs con soporte NVFP4 nativo para aprovechar la cuantización; en otras configuraciones el rendimiento puede degradarse o no ser ejecutable directamente.
- Licencia Apache 2.0 heredada de Qwen/Qwen4-35B-A3B e inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1; no se han indicado restricciones adicionales, pero conviene revisar los términos de los modelos base antes de uso comercial.
- Repositorio con 0 likes y 495 descargas en la fecha de creación (2026-12-28): madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata
- Variante ModelOpt NVFP4 (vLLM / SGLang): https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4
- Variante Basalt Engine Pack: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Basalt
- Modelo base Uni-Merge: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Motor Strata (referenciado en la model card): Niko1221/Strata
