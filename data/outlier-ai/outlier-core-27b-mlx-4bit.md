# Outlier-Ai/Outlier-Core-27B-MLX-4bit

## Resumen

Outlier-Core-27B-MLX-4bit es una conversión a 4 bits en formato MLX del modelo Qwen3.6-27B, publicada por Outlier-Ai para su aplicación de escritorio en macOS. No se trata de un fine-tune ni de un merge: el autor declara explícitamente que los pesos son los del modelo base, únicamente cuantizados para ejecutarse sobre Apple Silicon mediante Metal y la librería mlx-lm. El modelo es text-only y cuenta con 26.895.998.464 parámetros reales según los safetensors del repositorio, lo que lo sitúa en la categoría de modelos densos de ~27B.

Su relevancia radica en que permite ejecutar localmente un modelo de razonamiento y generación de código de esa escala en equipos Mac con memoria unificada de 24 GB o más, sin conexión a la nube. El repositorio ocupa 15,2 GB y está pensado para el consumo offline y privado, con soporte declarado de tool calling, modo thinking y 15 idiomas.

La licencia es Apache 2.0, heredada del modelo base, y el autor atribuye la autoría del modelo a los creadores de Qwen, limitándose su aportación a la conversión de pesos. La ficha del modelo incluye resultados medidos por el propio autor sobre muestras pequeñas, que deben interpretarse con cautela por el tamaño muestral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.6-27B); pesos en formato MLX |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX 4bit); el repositorio solo publica esta variante |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo es una cuantización a 4 bits del Qwen3.6-27B original, un transformer denso de aproximadamente 27.000 millones de parámetros. La model card no aporta detalles sobre la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención, tipo de positional encoding) ni sobre el proceso de entrenamiento: no se especifican el volumen de tokens, la composición del dataset ni si hubo fases de RLHF, DPO o similar. Tampoco se documenta ninguna innovación técnica propia de esta conversión más allá del esquema de cuantización 4-bit de MLX.

La única modificación respecto al modelo base es la reducción de precisión de los pesos para permitir la inferencia en memoria unificada de Apple Silicon. El autor indica que no se ha aplicado ningún ajuste fino ni fusión de pesos. Las etiquetas del repositorio mencionan capacidades de razonamiento, modo thinking y tool use, pero no se detalla cómo se implementan a nivel arquitectónico.

## Capacidades

- Generación de texto conversacional y de tipo instruct, orientada a chat multi-turno.
- Razonamiento con modo thinking (etiquetas think), según las etiquetas del repositorio.
- Generación de código, con resultados declarados en HumanEval del 95,1% pass@1.
- Tool calling y function calling, según las etiquetas del repositorio.
- Uso en flujos agénticos, con un resultado declarado del 46,0% en SWE-bench Verified sobre una muestra de 50 tareas.
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución totalmente local y offline sobre Apple Silicon, sin dependencia de la nube.
- Modelo text-only: no se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistente de código en local: el modelo puede generar y completar funciones en un IDE sobre un Mac, con un pass@1 declarado del 95,1% en HumanEval, sin enviar el código a servicios externos y manteniendo la confidencialidad del repositorio.
- Automatización agéntica de tareas de software: con un 46,0% en SWE-bench Verified sobre muestra de 50 tareas, resulta adecuado para prototipos de agentes que editan ficheros y ejecutan comandos en entornos controlados, siempre con supervisión humana.
- Atención al cliente y chat multi-turno: el modelo puede mantener conversaciones conversacionales en varios idiomas (incluido el español) ejecutándose en local, lo que permite desplegar asistentes sin coste por token y sin transferir datos de clientes a terceros.
- Procesamiento de documentación sensible: abogados, médicos o equipos financieros pueden resumir y analizar documentos confidenciales en un Mac Studio o MacBook Pro sin salida de datos a Internet.
- Integración en pipelines internos mediante tool calling: el modelo puede invocar funciones y APIs definidas por el desarrollador, lo que permite construir automatizaciones de extracción de datos o clasificación dentro de una red corporativa aislada.
- Desarrollo y pruebas de aplicaciones LLM en macOS: al ser un formato MLX nativo, sirve para validar prompts, plantillas de chat y flujos de razonamiento en el mismo entorno en el que se distribuirá la aplicación final, reduciendo discrepancias entre desarrollo y producción.
- Uso educativo y de investigación: investigadores pueden experimentar con un modelo de ~27B en hardware de consumo Apple, sin necesidad de GPUs dedicadas ni de cuotas de API.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente). Las muestras son pequeñas y el propio autor advierte que un resultado de MMLU sobre 200 preguntas puede desviarse hasta 7 puntos porcentuales.

| Benchmark | Resultado | Metodología declarada |
|---|---|---|
| MMLU | 89,5% (179/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | 95,1% (156/164) | Los 164 problemas completos, tests oficiales, build 1.11.804, 2026-08-24 |
| SWE-bench Verified (agéntico) | 46,0% (23/50) | Muestra aleatoria de 50 tareas (semilla 42), sin pista de test patch ni de fichero, harness Docker oficial, build 1.11.757, 2026-08-09 |
| Velocidad de decodificación en M1 Ultra | 20,7 tok/s | Medición del 2026-04-29 |

No se han publicado en la información disponible resultados de GSM8K, MMLU-Pro, MATH ni de benchmarks multilingües.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB, según la model card.
- Tamaño de descarga: 15,13 GB en cuantización 4-bit.
- Hardware objetivo: Apple Silicon exclusivamente (etiquetas m1, m2, m3, m4; MacBook Air, MacBook Pro, Mac mini, Mac Studio).
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no soportadas por este formato MLX; para esos entornos habría que usar los pesos originales de Qwen3.6-27B u otra conversión.
- Despliegue: mlx-lm (comando `python -m mlx_lm.generate --model Outlier-Ai/Outlier-Core-27B-MLX-4bit`), o la aplicación Outlier para macOS, que descarga exactamente estos ficheros.
- Velocidad de decodificación medida: 20,7 tok/s en un M1 Ultra. No se dispone de datos de throughput en otros chips ni de latencia de prefill.
- vLLM, llama.cpp, Ollama y TGI no son compatibles con este repositorio tal cual, al estar en formato MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Outlier-Core-27B-MLX-4bit | ~26,9B densos | No disponible | Apache 2.0 | MLX 4-bit, Apple Silicon | Conversión del Qwen3.6-27B; 15,13 GB |
| Qwen3.6-27B (base) | ~27B densos | No disponible | Apache 2.0 | Safetensors completa | Modelo original sin cuantizar; requiere más memoria |
| Outlier-Quick-26B (MoE) | No disponible | No disponible | No disponible | MLX 4-bit, Apple Silicon | Tier Pro de la misma familia; arquitectura MoE según la model card |
| Outlier-Lite-9B (MLX 4-bit) | ~9B | No disponible | No disponible | MLX 4-bit, Apple Silicon | Tier gratuito de la misma familia, menor huella de memoria |

No se dispone de datos de benchmarks comparables de los modelos alternativos en la información proporcionada, por lo que no se incluye comparación de rendimiento.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor, no están verificados de forma independiente y se basan en muestras pequeñas (200 preguntas en MMLU, 50 tareas en SWE-bench Verified), con un margen de error declarado de hasta 7 puntos en MMLU.
- La aplicación distribuida corresponde a un build posterior al medido; el autor indica que las cifras no se han vuelto a ejecutar sobre esa versión.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base de precisión completa, especialmente en tareas de razonamiento largo o matemáticas; no se aportan comparativas entre la versión 4-bit y la original.
- Modelo text-only: no procesa imágenes ni audio.
- Longitud de contexto no documentada en la información disponible; conviene verificarla antes de diseñar flujos con documentos largos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un contexto agéntico (edición de ficheros, ejecución de comandos) requiere validación y sandboxing.
- Sesgos: no se documenta ninguna evaluación de sesgos, toxicidad o robustez en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero la autoría del modelo corresponde a los creadores de Qwen; la conversión la firma Outlier-Ai.
- Dependencia de hardware Apple Silicon: no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales sin reconvertir los pesos.
- La aplicación Outlier para macOS es de pago único en su tier Pro (16,99 USD en oferta de Black Friday hasta el 2 de diciembre, después 39 USD), aunque los pesos del modelo son libres y pueden cargarse con mlx-lm sin la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Aplicación Outlier para Mac: https://outlier.host/
- Benchmarks por tier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Plus 397B (Qwen3.5-397B-A17B, conversión de la comunidad): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (Qwen3.8-27B, conversión de la comunidad): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Instalación vía Homebrew: `brew install --cask outlier-host/tap/outlier`
