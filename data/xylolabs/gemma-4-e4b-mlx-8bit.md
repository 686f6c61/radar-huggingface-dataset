# Xylolabs/gemma-4-E4B-MLX-8bit

## Resumen

Gemma-4-E4B-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo google/gemma-4-E4B, publicada por Xylolabs el 1 de diciembre de 2026 para su uso con `mlx-lm` en hardware Apple Silicon. El modelo original, desarrollado por Google DeepMind, forma parte de la familia Gemma 4, concebida para ejecucion local en dispositivos de consumo (portatiles, moviles y workstations) con un enfoque mixto de arquitectura densa y MoE segun tamano.

Este paquete reproduce las funcionalidades de Gemma-4-E4B (4.500 millones de parametros efectivos, 8.000 millones con embeddings, ventana de contexto de hasta 128.000 tokens para modelos pequenos) en pesos cuantizados a 8 bits, lo que reduce el tamano en disco a 7,93 GB frente a los pesos BF16 originales. La model card reporta valores de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2 y un conjunto held-out, lo que permite evaluar el impacto de la cuantizacion con numeros concretos (KL de 0,007654 en WikiText-2, top-1 del 96,127 %). Es relevante ahora porque permite desplegar en macOS y Apple Silicon un modelo con razonamiento configurable, soporte nativo de function calling y capacidad multimodal (texto, imagen, video y audio), manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local de ventana deslizante intercalada con atencion global (unified K/V y p-RoPE); modelo denso |
| Parametros totales | 4,5B efectivos (8B con embeddings) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 128.000 tokens (modelos pequenos de Gemma 4) |
| Tipos de cuantizacion | 8-bit (MLX); existe tambien una variante 4-bit de Xylolabs (5,28 GB) |
| Idiomas soportados | Mas de 140 idiomas segun la model card de Gemma 4; este paquete no restringe el uso a un subconjunto |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors (cuantizacion 8-bit) |

Otras caracteristicas del paquete:

| Parametro | Valor |
|---|---|
| Libreria | mlx-lm (version recomendada 0.32.2) |
| Tamano del repositorio | 8,0 GB |
| Modelo base | google/gemma-4-E4B |
| Pipeline | text-generation |
| Tipo de variante | Cuantizacion del modelo base (base_model_relation: quantized) |
| Descargas / likes | 391 / 1 (a fecha de creacion de la ficha) |
| Modo de ejecucion | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

Gemma-4-E4B emplea una arquitectura Transformer hybryda: intercala capas de atencion local con ventana deslizante y capas de atencion global, ensuring que la ultima capa sea global. Para reducir memoria en contextos largos, las capas globales comparten claves y valores (unified K/V) y aplican Proportional RoPE (p-RoPE). El modelo es denso, con 4,5B parametros efectivos y 8B si se cuentan embeddings, distribuyendo aproximadamente 42 capas segun el esquema publicado por Google DeepMind.

El modelo original pertenece a la familia Gemma 4, que incluye variantes densas (E2B, E4B, 12B, 31B) y MoE (26B A4B), disenadas para despliegue desde moviles hasta servidores. Gemma 4 introduce razonamiento con modos de "thinking" configurables, soporte nativo del rol `system`, function calling y capacidad multimodal: texto, imagen (con soporte de aspect ratio y resolucion variable), video y audio (en E2B, E4B y 12B). Los detalles completos de datos de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) no se proporcionan en la informacion disponible.

La variante de Xylolabs se limita a convertir los pesos de `google/gemma-4-E4B` a MLX y cuantizarlos a 8 bits; el aviso legal incluido en el repositorio indica que la conversion y cuantizacion son responsabilidad del distribuidor, no de Google DeepMind. No se anaden innovaciones arquitectonicas adicionales en esta version cuantizada.

## Capacidades

- Generacion de texto en mas de 140 idiomas segun la documentacion de Gemma 4.
- Razonamiento con modos de "thinking" configurables (etiquetas think segun el modelo base).
- Generacion de codigo con mejoras explicitas en benchmarks de programacion segun la model card original.
- Function calling / tool calling nativo, orientado a flujos agenticos y ejecucion autonoma.
- Soporte nativo del rol `system` en conversaciones, permitiendo prompts de sistema estructurales.
- Capacidades multimodales en el modelo base: texto, imagen, video y audio (este ultimo en E2B, E4B y 12B). La model card del paquete indica "Text-only MLX weights" del modelo base, por lo que las capacidades multimodales de la variante cuantizada deberian verificarse antes de usarla en produccion.
- Ventana de contexto de hasta 128.000 tokens, adecuada para tareas de contexto largo y agentes de multiples pasos.

## Casos de uso

- Asistentes de codigo en local en macOS: el modelo puede ejecutarse con `mlx-lm` en un Mac con Apple Silicon para sugerencias, refactorizaciones y explicaciones sin enviar codigo a servicios externos, gracias al soporte nativo de function calling y contexto de 128.000 tokens.
- Agentes autonomos de multiples pasos: el function calling nativo y el rol `system` permiten orquestar llamadas a herramientas (APIs, shell, bases de datos) en flujos de varios turnos con el estado residiendo en el modelo.
- Atencion al cliente multilingue: los mas de 140 idiomas soportados y la ventana de contexto larga permiten gestionar conversacionesmulti-turno con historial extenso y documentacion de apoyo embebida en el prompt.
- Analisis de documentos extensos en local: con 128.000 tokens de contexto se pueden resumir informes, contratos o bases de conocimiento sin fragmentacion agresiva, utiles en entornos con requisitos de privacidad.
- Clasificacion y enrutado de tickets con tool calling: integrar el modelo en un backend de soporte para clasificar solicitudes y delegar acciones concretas (crear tickets, consultar inventario) mediante function calling.
- Generacion de codigo en pipelines de CI/CD: usar el modelo como componente de revision estatica o generacion de tests dentro de un pipeline local en runner macOS, aprovechando que la cuantizacion 8-bit mantiene top-1 del 96,127 % frente a BF16.
- Prototipado de agentes en portatil: el paquete de 7,93 GB cabe en un Mac con 16 GB de memoria unificada, lo que facilita iterar sobre prompts de sistema y herramientas sin coste de GPU en la nube.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion de la cuantizacion frente a los pesos MLX BF16 en WikiText-2 y en un conjunto held-out. No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada.

| Version | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (esta version) | 7,930 GB | 0,007654 | 96,127 % | 0,007133 | 96,196 % |
| Xylolabs MLX 4-bit | 5,282237 GB | 0,026612 | 93,049 % | 0,022053 | 93,833 % |

Los datos muestran que la version 8-bit reduce el acuerdo top-1 frente a BF16 en aproximadamente 3,9 puntos porcentuales respecto a la 4-bit (96,127 % vs 93,049 %) a costa de 2,65 GB adicionales de almacenamiento.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: el repositorio ocupa 7,93 GB en disco; para ejecucion se recomienda 16 GB de memoria unificada en Apple Silicon, o al menos 12 GB si se reduce el contexto activo.
- Entorno recomendado: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con `mlx-lm==0.32.2`; el formato MLX no esta disenado para GPUs NVIDIA.
- GPUs recomendadas: no aplica para esta variante MLX; si se necesita ejecutar el modelo base en GPU NVIDIA, debe recurrirse a los pesos originales `google/gemma-4-E4B` y a herramientas como vLLM o TGI.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon y 16 GB o mas de memoria unificada; en GPUs NVIDIA no es aplicable para este formato.
- Opciones de despliegue: `mlx-lm` en macOS, `mlx_lm.generate` para pruebas y `mlx-lm` como libreria dentro de apps Python; para otros entornos, usar los pesos no cuantizados o cuantizaciones GGUF de terceros.
- Latencia y throughput estimados: no disponibles. La model card no incluye mediciones de tokens por segundo ni latencia para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / entorno | Notas |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-MLX-8bit | 4,5B efectivos (8B con embeddings) | 128K tokens | 8-bit MLX | Apache 2.0 | MLX / safetensors, macOS | Esta ficha; 7,93 GB; top-1 96,127 % vs BF16 |
| Xylolabs/gemma-4-E4B-MLX-4bit | 4,5B efectivos (8B con embeddings) | 128K tokens | 4-bit MLX | Apache 2.0 | MLX / safetensors, macOS | 5,28 GB; top-1 93,049 % vs BF16; menor consumo de memoria |
| google/gemma-4-E4B (original) | 4,5B efectivos (8B con embeddings) | 128K tokens | BF16 | Apache 2.0 | safetensors, multiplataforma | Modelo base no cuantizado; incluye capacidades multimodales completas |
| google/gemma-4-E2B | 2,3B efectivos (5,1B con embeddings) | 128K tokens | BF16 | Apache 2.0 | safetensors | Version mas pequena de la familia, 35 capas; menor consumo pero menor capacidad |

No se dispone en la informacion proporcionada de comparaciones directas con otros modelos cuantizados de terceros (Llama, Qwen, Mistral) en MLX; esas comparativas requeririan benchmarks especificos no publicados aqui.

## Limitaciones y advertencias

- La model card del paquete indica "Text-only MLX weights", por lo que las capacidades multimodales de Gemma-4-E4B (imagen, video, audio) pueden no estar operativas en esta variante cuantizada y deberian validarse antes de usarla en produccion.
- La cuantizacion a 8 bits introduce divergencia respecto a los pesos BF16 (KL de 0,007654 en WikiText-2, top-1 del 96,127 %); tareas sensibles a errores como matematicas o codigo pueden degradarse ligeramente.
- El formato MLX limita el despliegue a Apple Silicon; no es compatible directamente con GPUs NVIDIA, vLLM, TGI o llama.cpp sin conversion previa.
- Riesgo de alucinacion inherente a modelos generativos de este tamano; la model card no documenta tasas de alucinacion especificas.
- Sesgos: la informacion disponible no documenta sesgos conocidos del modelo base; se recomienda revisar la model card de `google/gemma-4-E4B` y realizar evaluaciones propias.
- Licencia Apache 2.0: permite uso comercial, pero el distribuidor Xylolabs ha convertido y cuantizado los pesos; debe conservarse el archivo `LICENSE` y `NOTICE` del repositorio.
- El soporte de idiomas (mas de 140) se hereda del modelo base; no se publican evaluaciones por idioma para esta variante cuantizada.
- Las mediciones de rendimiento publicadas se limitan a divergencia de cuantizacion; no hay datos de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-8bit
- Modelo base (Google DeepMind): https://huggingface.co/google/gemma-4-E4B
- Variante 4-bit de Xylolabs: https://huggingface.co/Xylolabs/gemma-4-E4B-MLX-4bit
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-mlx-8bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Informe tecnico de Gemma 4 (arXiv): https://arxiv.org/abs/2607.02770
- Blog de lanzamiento de Gemma 4 (Google): https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion oficial de Gemma: https://ai.google.dev/gemma/docs/core
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Coleccion de Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Pagina del modelo en Google DeepMind: https://deepmind.google/models/gemma/
- Logotipo y assets de Xylolabs (usados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
