# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit

## Resumen

Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 de NVIDIA, preparada por Xylolabs para ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un modelo de lenguaje de tipo Mixture of Experts con arquitectura `nemotron_h`, 30.000 millones de parámetros totales y 3.000 millones activos por token, lo que lo convierte en un candidato para inferencia local en equipos con memoria unificada de gama alta.

La relevancia de esta ficha reside en que permite desplegar un modelo MoE de 30B en MacBook Pro, Mac mini y Mac Studio con 36 GB o más de memoria unificada, manteniendo una fidelidad respecto al BF16 de referencia del 93,01 % de acuerdo top-1 en WikiText-2 y una divergencia KL media de 0,02905. Xylolabs publica además una variante en 8 bits (33,56 GB) para escenarios con más memoria disponible.

El repositorio ocupa 18,9 GB y utiliza cuantización mixta de 4, 6 y 8 bits con escalas y sesgos en BF16. La licencia es la NVIDIA Nemotron Open Model License, por lo que conviene revisar sus términos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`nemotron_h`), según tag del repo |
| Parametros totales | 30B (según denominación del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 32K según la tabla de hardware de la model card |
| Tipos de cuantizacion | 4-bit/6-bit/8-bit mixta con cuantización affine g=64 y normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base, nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (commit `bf77c317`), emplea la arquitectura `nemotron_h` con diseño Mixture of Experts de 30B parámetros totales y 3B activos. Esta ficha corresponde a una cuantización post-entrenamiento realizada por Xylolabs, no a un reentrenamiento: no se ha publicado información sobre el dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO en la model card disponible.

La innovación técnica de esta variante es la cuantización mixta con optimización OBS (4-bit/6-bit/8-bit, grupo de cuantización g=64, normas, escalas y sesgos en BF16), que reduce el tamaño del repositorio a 18,87 GB frente a los 33,56 GB de la variante 8-bit de Xylolabs. La fidelidad medida frente al BF16 de referencia es de 0,02905 de KL media y 93,01 % de acuerdo top-1 en WikiText-2, y 0,03098 de KL y 92,62 % top-1 en prosa reservada.

## Capacidades

- Generación de texto conversacional en modo `text-generation`, con soporte de chat multi-turno según el pipeline declarado.
- Razonamiento y generación de código heredados del modelo base Nemotron 3 Nano (no se detallan capacidades específicas en la model card de la cuantización).
- Ejecución local nativa en Apple Silicon a través de `mlx-lm`, con integración sencilla mediante línea de comandos (`mlx_lm.generate`).
- Contexto de hasta 32K tokens según la tabla de hardware publicada.
- Compatibilidad con agentes de programación mediante prompt de arranque rápido (la model card incluye un prompt listo para indicar a un agente cómo cargar el modelo).
- Soporte multilingüe: no disponible en la información proporcionada.
- Capacidades de visión, audio o tool calling: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente de programación local en Mac**: cargar el modelo con `mlx-lm` en un MacBook Pro de 36 GB o superior y usarlo como autocompletado y generación de código offline, aprovechando que no hay dependencia de servicios en la nube ni de GPUs NVIDIA.
- **Chat conversacional con contexto de 32K**: desplegar un chatbot privado sobre documentos personales o de empresa que se ajusten a 32K tokens de contexto, ejecutado íntegramente en memoria unificada del Mac.
- **Prototipado rápido de agentes**: usar el prompt de arranque de la model card para que un agente de código (por ejemplo, un asistente tipo CLI) instale `mlx-lm` y cargue automáticamente el modelo, acelerando la puesta en marcha de pruebas de agentes.
- **Investigación sobre cuantización y fidelidad**: emplear las métricas de KL y acuerdo top-1 publicadas en WikiText-2 y prosa reservada para comparar metodologías de cuantización (OBS mixta frente a 8-bit estándar) en un entorno reproducible en Apple Silicon.
- **Generación de texto en entornos aislados**: el modelo se puede usar en un Mac sin conexión a Internet para tareas de redacción técnica, resúmenes o reescritura, con la ventaja de que todo el procesamiento queda en local.
- **Evaluación de MoE en memoria unificada**: medir latencia y consumo de memoria de un MoE de 30B con 3B activos en hardware Apple Silicon, útil para dimensionar despliegues en Mac Studio con 64-256 GB.
- **Comparativa entre cuantizaciones 4-bit y 8-bit**: ejecutar el mismo pipeline con la variante 4-bit (18,87 GB) y la 8-bit (33,56 GB) de Xylolabs para elegir el punto de equilibrio entre huella de memoria y fidelidad (0,02905 de KL frente a 0,01692 en WikiText-2).

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí aporta métricas de fidelidad de cuantización frente al BF16 de referencia:

| Metrica | Xylolabs MLX 4-bit (esta ficha) | Xylolabs MLX 8-bit |
|---|---:|---:|
| Tamano | 18,87 GB | 33,56 GB |
| WikiText-2 KL | 0,02905 | 0,01692 |
| WikiText-2 top-1 | 93,01 % | 95,45 % |
| Prosa reservada KL | 0,03098 | 0,00802 |
| Prosa reservada top-1 | 92,62 % | 96,11 % |

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM/memoria unificada mínima**: 36 GB de memoria unificada para MacBook Pro con la variante 4-bit y contexto de 32K, según la tabla de hardware de la model card. Tamaño del repositorio: 18,9 GB.
- **Equipos compatibles Apple Silicon**: MacBook Pro (36/48/64 GB), Mac mini (48 GB), Mac Studio (64/128 GB) y Mac Studio Ultra (256 GB), todos con 32K de contexto según la tabla publicada.
- **GPU NVIDIA**: no aplica para esta variante MLX; para GPUs NVIDIA se debe usar el modelo base `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` con vLLM, TGI u otro runtime compatible con safetensors BF16.
- **Opciones de despliegue**: `mlx-lm` (recomendado por Xylolabs), y guía de ejecución en el Model Zoo de Xylolabs.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Tamaño | Fidelidad (WikiText-2) |
|---|---:|---:|---|---|---:|---|
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit (esta ficha) | 30B totales / 3B activos | 32K | 4/6/8-bit mixta MLX | nvidia-nemotron-open-model-license | 18,87 GB | KL 0,02905, top-1 93,01 % |
| Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit | 30B totales / 3B activos | 32K (no confirmado en la info) | 8-bit MLX | nvidia-nemotron-open-model-license | 33,56 GB | KL 0,01692, top-1 95,45 % |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | BF16 | nvidia-nemotron-open-model-license | no disponible | Referencia (BF16) |

No se han aportado datos de otros modelos comparables de 30B MoE (por ejemplo, familias Qwen MoE, Mixtral o DeepSeek) en la información proporcionada, por lo que la comparativa se limita a las variantes de esta misma familia.

## Limitaciones y advertencias

- **Fidelidad de cuantización**: la variante 4-bit pierde aproximadamente 2,4 puntos de acuerdo top-1 en WikiText-2 respecto a la 8-bit (93,01 % frente a 95,45 %) y más del triple de KL en prosa reservada (0,03098 frente a 0,00802). Para tareas sensibles a exactitud, evaluar la variante 8-bit.
- **Alcance de ejecución**: es un formato MLX, orientado exclusivamente a Apple Silicon; no se puede cargar directamente en vLLM, TensorRT-LLM ni pipelines CUDA sin reconvertir.
- **Licencia**: la NVIDIA Nemotron Open Model License no es una licencia permisiva estándar; revisar sus condiciones antes de un uso comercial o de redistribución.
- **Idiomas**: no se declaran los idiomas soportados; no asumir cobertura multilingüe sin evaluación previa.
- **Sesgos y alucinaciones**: no se han publicado evaluaciones de sesgo ni de tasa de alucinación para esta cuantización. Como en cualquier LLM, existe riesgo de alucinación, agravado por el uso de pesos cuantizados.
- **Recuento de parámetros sin verificar**: el propio repositorio advierte que el recuento de parámetros no está verificado; los 30B/3B proceden de la denominación del modelo base.
- **Contexto**: la ventana de 32K proviene de la tabla de hardware de la model card; no se ha confirmado la longitud máxima nativa del modelo base en esta información.
- **Metadatos incompletos**: la model card no documenta dataset de entrenamiento, idiomas, ni benchmarks estándar; para uso en producción conviene consultar la card del modelo base de NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-MLX-8bit
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: BENCHMARKS.md (dentro del repo de Hugging Face)
