# Xylolabs/granite-3.0-8b-instruct-MLX-8bit

## Resumen

`Xylolabs/granite-3.0-8b-instruct-MLX-8bit` es una cuantización de 8 bits en formato MLX del modelo instructivo `ibm-granite/granite-3.0-8b-instruct` de IBM, empaquetada por Xylolabs para su ejecución en Apple Silicon mediante `ml-explore/mlx-lm`, el runtime de inferencia de Apple para sus chips M. Concretamente, el checkpoint se ha generado a partir de la revisión `5af56291` del modelo base, empleando un esquema de cuantización afín de 8 bits con grupo de tamaño 64 y normas, escalas y sesgos mantenidos en BF16. El resultado es un modelo de aproximadamente 8.700 millones de parámetros cuyo repositorio ocupa 8,68 GB, frente a los ~5,99 GB de la variante de 4 bits del mismo autor.

El problema que resuelve es doble: por un lado, permite ejecutar un modelo instructivo de clase 8B en equipos Apple con memoria unificada modesta (desde 16 GB) sin recurrir a servidores en la nube; por otro, mantiene una fidelidad frente a la referencia BF16 muy superior a la de la cuantización en 4 bits, con una divergencia KL media de 0,001185 y un 98,24 % de coincidencia top-1 en WikiText-2. Es relevante en el momento actual porque el ecosistema MLX se ha consolidado como vía nativa para inferencia local en macOS y porque Granite 3.0, con licencia Apache 2.0, es una de las opciones permisivas de 8B orientadas a aplicaciones empresariales con soporte de tool calling.

Nótese que la ficha describe el artefacto cuantizado objeto de la consulta, no el modelo base de IBM. Todos los datos de arquitectura, entrenamiento y capacidades del modelo base que no aparecen en la documentación del repositorio se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0 8B instruct; detalles internos no disponibles) |
| Parámetros totales | 8B (según nombre del modelo; el recuento no está verificado en el repo) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 32K tokens en Apple Silicon según memoria disponible (8K con 16 GB; 32K desde 24 GB) |
| Tipos de cuantización | 8-bit afín con grupo g=64, normas/escalas/sesgos en BF16; existe versión 4-bit OBS del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (biblioteca `mlx`) |

## Arquitectura y entrenamiento

El modelo subyacente es `ibm-granite/granite-3.0-8b-instruct`, un transformer denso de clase 8B con capacidad instructiva, sobre el que se aplica una cuantización posterior al entrenamiento en 8 bits mediante el runtime MLX. El esquema concreto es cuantización afín con group size 64, manteniendo normas, escalas y sesgos en BF16 para preservar estabilidad numérica. No se ha publicado en el repositorio información sobre la arquitectura interna (número de capas, cabezas, dimensión oculta, tipo de atención) ni sobre los datos de entrenamiento del modelo base: tokens totales, composición del corpus, pipelines de RLHF/DPO o técnicas de alineación. Todos esos datos están marcados como no disponibles en esta ficha.

La innovación técnica de este artefacto no reside en el entrenamiento, sino en la cuantización y su evaluación frente al modelo BF16. Xylolabs publica una medición cuantitativa de divergencia KL media y agreement top-1 contra la referencia BF16 en dos conjuntos: WikiText-2 y prosa reservada (held-out). La metodología y el resto de resultados están documentados en el archivo `BENCHMARKS.md` del repositorio.

## Capacidades

- Generación de texto conversacional multi-turno mediante `mlx_lm.generate`.
- Capacidades instructivas del checkpoint base (razonamiento, código, matemáticas, tool calling, agentes) heredadas de `granite-3.0-8b-instruct`, aunque la documentación del repo cuantizado no las enumera en detalle: no disponible en la información proporcionada.
- Ejecución local en Apple Silicon sin necesidad de GPU desconectada ni servicio externo.
- Uso opcional como variante "más fiel" frente a la 4-bit del mismo autor, cuando la precisión numérica importa más que el tamaño.
- Coexistencia documentada con `Xylolabs/granite-3.0-8b-instruct-MLX-4bit` para despliegue con límites de memoria variables.
- Capacidades multilingües y modos especiales (thinking, visión, audio): no disponible.

## Casos de uso

- **Asistente local en macOS para desarrolladores**: ejecutar el modelo con `mlx_lm.generate` o `mlx-lm` en un MacBook con 24 GB y contexto de 32K para asistencia offline en redacción técnica, revisión de documentos o respuesta a preguntas sobre código, sin enviar datos a la nube.
- **Chat empresarial con privacidad de datos**: la licencia Apache 2.0 y la inferencia 100 % local encajan en entornos regulados donde la salida de datos a proveedores externos no es viable; el modelo se sirve en Mac Studio con 64–256 GB para concurrencia moderada.
- **Pipelines de generación de texto largos**: contexto de hasta 32K tokens en equipos con 24 GB o más, útil para resúmenes de documentos extensos, análisis de contratos o extracción de información estructurada de informes.
- **Asistente de línea de comandos**: integrar `mlx-lm` en scripts y herramientas CLI de desarrollo para generar resúmenes de commit, mensajes de PR o explicaciones de código sin red.
- **Prototipado rápido en Apple Silicon**: para investigadores que desarrollan con chips M y necesitan un checkpoint 8B conversacional con buena fidelidad numérica sin portar modelos GGUF; la comparación con la variante 4-bit permite ajustar precisión frente a huella de memoria.
- **Generación de código de asistencia en IDE**: el modelo base está orientado a uso instructivo y tool calling, lo que permite integrarlo en editores locales para autocompletado y generación de funciones; las dimensiones exactas de rendimiento en tareas de código no se han publicado en este repo.
- **Módulo base para pipelines de evaluación**: usar la variante 8-bit como referencia práctica de cuantización MLX frente a BF16, replicando las métricas KL/top-1 publicadas con datos propios.

## Benchmarks y rendimiento

Los benchmarks publicados en el repositorio son métricas de fidelidad de cuantización, no de calidad de tarea (MMLU, HumanEval, GSM8K no se reportan).

| Modelo | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (8-bit affine g=64, BF16 norms/scales/biases) | 8,68 GB | 0,001185 | 98,24 % | 0,001221 | 97,99 % |
| Xylolabs MLX 4-bit (OBS) | 5,99 GB | 0,032784 | 92,45 % | 0,026210 | 91,43 % |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM efectiva**: al ser MLX sobre Apple Silicon, el modelo reside en memoria unificada. El repositorio ocupa 8,68 GB; el autor indica que cabe en un Mac con 16 GB (contexto 8K) y que desde 24 GB permite el contexto completo de 32K.
- **GPU compatibles**: exclusivamente Apple Silicon (M1/M2/M3/M4 y variantes Pro, Max, Ultra). No es ejecutable en GPUs NVIDIA/AMD sin converter a otro runtime, ya que usa el formato MLX.
- **Equipos concretos recomendados por el autor**: MacBook Air / Mac mini (16 GB, contexto 8K), MacBook Pro / Mac mini (24 GB, 32K), MacBook Pro (36 GB / 48 GB, 32K), MacBook Pro / Mac Studio (64 GB, 32K), Mac Studio (128 GB y 256 GB, 32K).
- **Opciones de despliegue**: `mlx_lm.generate` (CLI), `mlx-lm` (biblioteca Python), y el runtime `ml-explore/mlx-lm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- **Latencia y throughput**: no disponibles; el autor no publica medidas de tokens/s.
- **Comparativa 4-bit**: la variante 4-bit OBS del mismo autor reduce la huella a 5,99 GB a costa de caer a ~91–92 % de agreement top-1, lo que permite equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-3.0-8b-instruct-MLX-8bit (este) | 8B (approx.) | 8K–32K según RAM | KL WikiText-2 0,001185; top-1 98,24 % | Apache 2.0 | Hugging Face (`mlx`) |
| Xylolabs granite-3.0-8b-instruct-MLX-4bit | 8B (approx.) | No especificado | KL WikiText-2 0,032784; top-1 92,45 % | Apache 2.0 | Hugging Face (`mlx`) |
| `ibm-granite/granite-3.0-8b-instruct` (BF16) | 8B | No especificado en esta ficha | Referencia BF16 usada para medir las cuantizaciones | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo base (llama.cpp) | 8B | No disponible | No disponible | Apache 2.0 | No referenciado en el repo |

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- **Dependencia de ecosistema**: el formato MLX solo es directamente utilizable en Apple Silicon; su portabilidad a Linux/Windows con NVIDIA o AMD exige reconversión.
- **Sesgos y alucinación**: no hay información específica en el repositorio sobre sesgos del modelo base ni tasas de alucinación; al ser un modelo de 8B instructivo, la tendencia general a generar contenido plausible pero incorrecto debe asumirse en producción y mitigarse con verificación.
- **Idiomas**: la ficha del repo no declara idiomas soportados; no se puede asumir cobertura multilingüe sin verificarla con el modelo base.
- **Contexto efectivo**: el autor indica 8K para equipos de 16 GB y 32K para 24 GB o más; el contexto máximo real depende de la configuración de KV cache y no está documentado en más detalle.
- **Calidad de cuantización**: aunque las métricas KL/top-1 son muy altas frente a BF16, son medidas sobre WikiText-2 y prosa reservada; su generalización a otras tareas (código, matemáticas, tool calling) no está verificada en el repositorio.
- **Licencia**: Apache 2.0 permite uso comercial con atribución; conviene verificar los términos exactos del modelo base y del runtime MLX para distribución.
- **Datos de parámetros no verificados**: el repositorio advierte que el recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir del nombre o de la tarjeta.
- **Métricas de tarea ausentes**: no hay benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) ni latencias publicadas; cualquier decisión de producción debería basarse en una evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-MLX-4bit
- Benchmark del repo: ./BENCHMARKS.md (dentro del repositorio Hugging Face)
- Runtime MLX LM: https://github.com/ml-explore/mlx-lm
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-mlx-8bit/
- Repositorio del autor con arte: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
