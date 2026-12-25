# Xylolabs/gemma-4-31B-MLX-6bit

## Resumen

`Xylolabs/gemma-4-31B-MLX-6bit` es una cuantización de precisión de 6 bits en formato MLX del modelo multimodal `google/gemma-4-31B`, publicado por Xylolabs y derivado de la familia Gemma 4 de Google DeepMind. El modelo base acepta entradas de texto e imagen (con vídeo adicional en la familia) y genera texto, con una ventana de contexto de hasta 256 000 tokens y soporte multilingüe en más de 140 idiomas. Esta versión cuantizada reduce el peso del repositorio a 25,9 GB, lo que la hace desplegable en estaciones de trabajo con Apple Silicon mediante `mlx-lm`.

La familia Gemma 4 se distribuye en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), con arquitecturas densas y Mixture-of-Experts, y con mejoras en razonamiento configurable ("thinking modes"), capacidades agénticas, *function calling* nativo y soporte nativo del rol `system`. El lanzamiento resulta relevante porque combina multimodalidad y un contexto de 256K en pesos abiertos bajo Apache 2.0, y esta cuantización concreta permite ejecutar el modelo de 31B en hardware de consumo con una degradación medida baja frente a BF16 (KL de 0,004053 en WikiText-2 y 97,15 % de acuerdo top-1).

La ficha se centra en la cuantización de Xylolabs, pero incluye los datos disponibles del modelo base cuando la model card los menciona explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Gemma 4: atención híbrida con intercalado de *sliding window attention* local y atención global, última capa siempre global. Cuantización MLX de 6 bits sobre los pesos de `google/gemma-4-31B` |
| Parametros totales | La model card del modelo base no confirma el número exacto de parámetros. La etiqueta del repositorio es 31B; el alcance del recuento de parámetros aparece sin verificar en la información de Hugging Face, por lo que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él |
| Parametros activos | No disponible (no se especifica si la variante 31B es densa o MoE; la familia incluye variantes MoE como la 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en los modelos medianos según la model card del modelo base. No se detalla el valor concreto para la variante 31B |
| Tipos de cuantizacion | 6 bits (esta versión). Disponibles versiones de 8, 4 y 3 bits del mismo autor |
| Idiomas soportados | Más de 140 idiomas según la model card del modelo base. La ficha de Hugging Face no declara idiomas específicos ("no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx`, tamaño del repo 25,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Google DeepMind con una arquitectura de atención híbrida: intercala capas de atención local de ventana deslizante con capas de atención global, y garantiza que la última capa sea siempre global. La familia Gemma 4 combina variantes densas y MoE, procesa texto, imagen con soporte de relación de aspecto y resolución variable, y añade audio de forma nativa en los tamaños E2B, E4B y 12B. Incluye modos de razonamiento configurables y soporte nativo del rol `system`.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del uso de RLHF o DPO en el modelo base. La cuantización de Xylolabs se ha realizado a 6 bits sobre los pesos de `google/gemma-4-31B` (referencia `5bbc2fb1c1b2`). La model card reporta una evaluación de precisión frente a BF16 medida en una NVIDIA H200 con `mlx-lm` sobre WikiText-2, conversación y texto reservado: KL de 0,004053 y 97,15 % top-1 en WikiText-2; KL de 0,002018 y 98,24 % en chat; KL de 0,003243 y 97,22 % en texto reservado; y 7/7 en la comprobación de respuestas.

## Capacidades

- Generación de texto, razonamiento y código con mejoras reportadas en benchmarks de programación para la familia Gemma 4.
- Procesamiento multimodal de imagen con soporte de relación de aspecto y resolución variable (pipeline `image-text-to-text`).
- Soporte de vídeo en la familia y audio nativo en los tamaños E2B, E4B y 12B (no se confirma audio en la variante 31B).
- Modos de razonamiento ("thinking") configurables; la model card menciona etiquetas think.
- *Function calling* nativo y capacidades agénticas para flujos con varios pasos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüismo en más de 140 idiomas según el modelo base.
- Ventana de contexto de hasta 256K tokens en modelos medianos.

## Casos de uso

- Asistentes multimodales en macOS: el formato MLX permite cargar el modelo con `mlx-lm` en Apple Silicon y responder preguntas sobre capturas, diagramas o documentos escaneados junto con texto, con una ventana de contexto larga para conversaciones extendidas.
- Aplicaciones de *retrieval-augmented generation* de contexto largo: los 256K tokens del modelo base permiten incluir documentos extensos completos (manuales, contratos, bases de código) sin trocearlos, manteniendo el formato MLX para equipos de desarrollo locales.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multiturno con rol `system` nativo y hasta 256K tokens, lo que facilita mantener el historial y las políticas de la empresa en el mismo contexto.
- Agentes de programación y automatización: con *function calling* nativo y capacidades agénticas, el modelo puede orquestar llamadas a herramientas en pipelines de desarrollo, compilación o CI, aunque la latencia real debe medirse en el entorno de despliegue.
- Análisis documental con imágenes: usando el pipeline `image-text-to-text`, extrae información de formularios, facturas o gráficos y combina el resultado con texto adicional.
- Prototipado local en portátiles Apple Silicon: la cuantización de 6 bits (25,9 GB) permite probar un modelo de clase 31B en equipos con memoria unificada elevada, frente a la versión BF16 o a las de 8 bits (32,6 GB).
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16 para 8, 6, 4 y 3 bits, lo que sirve para decidir el equilibrio entre memoria y fidelidad en una aplicación concreta.

## Benchmarks y rendimiento

La model card no publica resultados de benchmark de tareas (MMLU, HumanEval, GSM8K) para la cuantización. Sí reporta métricas de fidelidad frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Texto reservado KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 25,88 GB | 0,004053 | 97,15 % | 0,002018 | 98,24 % | 0,003243 | 97,22 % | 7/7 |
| Xylolabs MLX 8-bit | 32,60 GB | 0,002090 | 97,67 % | 0,001199 | 98,45 % | 0,001777 | 97,94 % | no disponible |
| Xylolabs MLX 4-bit | 17,73 GB | 0,031661 | 93,23 % | 0,021049 | 94,20 % | 0,032489 | 92,84 % | no disponible |
| Xylolabs MLX 3-bit | 15,194 GB | 0,104080 | 87,33 % | 0,056169 | 90,75 % | 0,114637 | 87,53 % | 7/7 |

Medido en NVIDIA H200 con `mlx-lm` frente a BF16. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia en formato MLX: el repositorio pesa 25,9 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM disponible, más margen para el contexto y la activación. No se deben inferir requisitos a partir del recuento de parámetros, que aparece sin verificar.
- Hardware: la model card del modelo base indica que la familia se dirige a estaciones de trabajo y GPUs de consumo para los tamaños 12B, 26B A4B y 31B. El formato MLX está optimizado para Apple Silicon (memoria unificada); la evaluación de precisión se realizó en una NVIDIA H200 con `mlx-lm`.
- GPU de consumo: no se dispone de datos específicos de compatibilidad con RTX 4090 u otras GPUs de consumo para esta cuantización. Con 25,9 GB de pesos, encaja en GPUs con 32 GB o más de VRAM si se usa un runtime compatible; la información proporcionada no lo confirma.
- Despliegue: la model card recomienda `mlx-lm` (`mlx_lm.generate --model Xylolabs/gemma-4-31B-MLX-6bit --prompt "Hello"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible. No se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

La información disponible solo permite comparar cuantizaciones del mismo modelo y los enlaces al modelo base y a la familia:

| Modelo | Tipo | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-6bit (esta ficha) | Cuantización MLX 6 bits de gemma-4-31B | Hasta 256K en la familia (valor de 31B no detallado) | 25,88 GB; KL 0,004053 en WikiText-2; 97,15 % top-1 | Apache 2.0 | Hugging Face, 217 descargas, 0 likes |
| Xylolabs/gemma-4-31B-MLX-8bit | Cuantización MLX 8 bits | Igual que el base | 32,60 GB; KL 0,002090; 97,67 % top-1 | Apache 2.0 | Hugging Face (enlazado) |
| Xylolabs/gemma-4-31B-MLX-4bit | Cuantización MLX 4 bits | Igual que el base | 17,73 GB; KL 0,031661; 93,23 % top-1 | Apache 2.0 | Hugging Face (enlazado) |
| Xylolabs/gemma-4-31B-MLX-3bit | Cuantización MLX 3 bits | Igual que el base | 15,194 GB; KL 0,104080; 87,33 % top-1 | Apache 2.0 | Hugging Face (enlazado) |
| google/gemma-4-31B (modelo base) | Modelo multimodal original | Hasta 256K en la familia | No disponible en esta información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias.

## Limitaciones y advertencias

- La cuantización de 6 bits introduce una degradación medible frente a BF16: KL de 0,004053 y 97,15 % de acuerdo top-1 en WikiText-2, y 97,22 % en texto reservado. Para tareas sensibles a la precisión puede ser preferible la versión de 8 bits.
- El recuento de parámetros aparece sin verificar en la información de Hugging Face; no debe usarse para dimensionar hardware.
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantización, por lo que su rendimiento en razonamiento o código no está verificado de forma independiente.
- No se detallan sesgos conocidos, composición del dataset ni procesos de alineación (RLHF/DPO) en la información disponible; la procedencia de los datos del modelo base es desconocida en esta ficha.
- La longitud de contexto de 256K corresponde a "modelos medianos" según la model card del modelo base; no se confirma el valor exacto para la variante 31B.
- No se dispone de datos de latencia, throughput ni compatibilidad con runtimes distintos de `mlx-lm`.
- La model card no describe restricciones adicionales a Apache 2.0; no obstante, conviene verificar la licencia original del modelo base (`google/gemma-4-31B`) antes de uso comercial.
- El modelo puede alucinar contenido, especialmente en tareas multimodales o de contexto muy largo; no se ofrecen garantías de veracidad en la model card.
- El repositorio tiene 0 likes y 217 descargas; se trata de una publicación reciente (creada el 2026-12-08) sin validación amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Cuantización 8 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Cuantización 4 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Cuantización 3 bits: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
- Guía de la Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-6bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Colección de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind: https://deepmind.google/models/gemma/
