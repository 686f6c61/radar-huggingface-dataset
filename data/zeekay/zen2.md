# zeekay/zen2

## Resumen

Zen 2 (7B) es un modelo fundacional denso de 7.000 millones de parámetros perteneciente a la segunda generación de la familia Zen, desarrollado por Hanzo AI en colaboración con Zoo Labs Foundation. El repositorio `zeekay/zen2` publica una cuantización de 4 bits en formato MLX (Apple Silicon), derivada de un checkpoint canónico en BF16, con un peso total de 5,85 GB repartido en cuatro shards `.safetensors`.

La arquitectura es un transformer denso con atención GQA (Grouped Query Attention) de 28 capas y dimensión oculta de 3.584, con una ventana de contexto de 32.768 tokens. Está orientado a generación de texto y conversación, con soporte declarado de inglés, chino y multilingüe, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia locales sobre hardware Apple.

Su relevancia actual radica en ser un modelo abierto con licencia permisiva y cuantización nativa para MLX, lo que permite ejecutarlo en Mac con Apple Silicon sin necesidad de GPUs dedicadas de datacenter. La información pública disponible es escasa (sin datos de entrenamiento, benchmarks ni detalles de RLHF), por lo que esta ficha recoge únicamente los datos verificables del repositorio y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (Zen 2 Dense GQA Transformer) |
| Parametros totales | 7B (denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (group_size=64) |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX, 4 shards, 5,85 GB) |

Detalles adicionales de arquitectura: 28 capas, hidden size de 3.584.

## Arquitectura y entrenamiento

Zen 2 emplea un transformer denso con atención GQA (Grouped Query Attention), una técnica que reduce el coste de memoria del KV cache al compartir cabeceras de clave y valor entre varios grupos de cabeceras de consulta. La configuración concreta publicada es de 28 capas y una dimensión oculta de 3.584, con 7.000 millones de parámetros totales y sin componentes de mezcla de expertos (MoE).

El repositorio distribuido en `zeekay/zen2` es una cuantización de 4 bits en formato MLX affine (`group_size=64`), obtenida a partir de un checkpoint canónico en 16-bit BF16. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas adicionales más allá de la propia cuantización MLX.

## Capacidades

- Generacion de texto autoregresiva en ingles, chino y otros idiomas (etiqueta "multilingual").
- Conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones en contextos de hasta 32.768 tokens.
- Ejecucion local en Apple Silicon mediante la libreria MLX y `mlx-lm`.
- Compatibilidad con `hanzo-engine` para servir el modelo como endpoint.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx-lm` en Apple Silicon con 5,85 GB de pesos, lo que permite desplegar un chatbot privado en un portatil o equipo de escritorio sin conexion a la nube.
- Generacion de texto en aplicaciones de escritorio: integracion mediante `hanzo-engine serve` para exponer un endpoint HTTP local que alimente editores, herramientas de notas o asistentes embebidos.
- Soporte multilingue ingles-chino: util para equipos que necesitan traduccion o generacion en ambos idiomas con una ventana de 32K tokens que permite procesar documentos largos en una sola pasada.
- Prototipado de aplicaciones de IA en investigacion: al ser un modelo Apache 2.0 de 7B con cuantizacion 4-bit, sirve como base para experimentos de prompting y evaluacion comparativa en entornos con recursos limitados.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos sin chunking agresivo.
- Generacion de contenido en pipelines editoriales: el modelo puede redactar borradores y variantes textuales en local, reduciendo costes de API y manteniendo la confidencialidad del contenido.
- Educacion y demos: por su licencia permisiva y su tamano manejable, es adecuado para talleres y cursos sobre inferencia local con MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 5,85 GB en cuantizacion MLX 4-bit (`group_size=64`), repartidos en 4 shards `.safetensors`.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria MLX. No se proporciona informacion sobre ejecucion en GPUs NVIDIA o AMD.
- Cabe en equipos consumer Apple: un Mac con 8 GB de memoria unificada puede cargar los pesos, aunque 16 GB o mas resulta recomendable para trabajar comodamente con la ventana completa de 32K tokens.
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la documentacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas oficiales en la informacion disponible. Como referencia estructural del mismo tamano y categoria (modelos densos de ~7B con licencia permisiva), podrian considerarse Qwen2-7B o Llama-3-8B, pero no hay datos de rendimiento de Zen 2 que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 2 (7B) | 7B denso | 32.768 | Apache 2.0 | Hugging Face (`zeekay/zen2`), formato MLX 4-bit |
| Qwen2-7B | 7B denso | 32.768 (segun familia Qwen2) | Apache 2.0 (variantes) | Amplia disponibilidad publica |
| Llama-3-8B | 8B denso | 8.192 | Llama 3 Community License | Amplia disponibilidad publica |

Los datos de Qwen2-7B y Llama-3-8B se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento con Zen 2.

## Limitaciones y advertencias

- Informacion publica muy limitada: no hay datos de entrenamiento, dataset, tokens, RLHF ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de alucinacion: al igual que otros modelos generativos, puede producir contenido plausible pero incorrecto; no se documentan mecanismos de mitigacion.
- Sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad.
- Cobertura de idiomas: se declaran ingles, chino y "multilingual", pero no se especifica el nivel de calidad en otros idiomas.
- Formato restringido: el repositorio publica exclusivamente cuantizacion MLX 4-bit, por lo que usuarios fuera de Apple Silicon no tienen una version lista para usar en la informacion disponible.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar el archivo NOTICE por atribuciones de terceros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de una publicacion reciente, sin validacion comunitaria.
- Parametros sin verificar: el recuento de parametros proviene de la model card y no esta verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen2
- Licencia (Apache 2.0): https://huggingface.co/zenlm/zen2/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen2/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
