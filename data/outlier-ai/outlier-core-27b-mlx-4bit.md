# Outlier-Ai/Outlier-Core-27B-MLX-4bit

## Resumen

Outlier Core 27B (MLX 4-bit) es una conversión a formato MLX de 4 bits del modelo Qwen3.6-27B, publicada por Outlier-Ai como parte de la línea de modelos que distribuye su aplicación de escritorio para macOS. No se trata de un fine-tune ni de una fusión: el autor declara explícitamente que solo se han cuantizado los pesos del modelo base sin modificar el comportamiento, por lo que las capacidades subyacentes corresponden íntegramente a Qwen3.6-27B.

El modelo resuelve un problema de despliegue: permite ejecutar un modelo de aproximadamente 27 000 millones de parámetros en Apple Silicon con un mínimo de 24 GB de memoria unificada, con un tamaño de descarga de 15,13 GB. Está pensado para inferencia local, sin nube, con soporte de tool calling, razonamiento y modo thinking según las etiquetas del repositorio.

Es relevante en el ecosistema de IA local porque combina una licencia permisiva (Apache 2.0, heredada del modelo base), una ventana de contexto amplia según la familia Qwen3.6 y un pipeline listo para `mlx-lm`. Los benchmarks publicados por el autor, no verificados de forma independiente, sitúan MMLU en 89,5 % y HumanEval en 95,1 % sobre muestras concretas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.6-27B); etiqueta de arquitectura `qwen3_5` en el repositorio |
| Parametros totales | 26 895 998 464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); no se detallan variantes adicionales |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. La arquitectura subyacente es la de Qwen3.6-27B, un transformer denso de aproximadamente 26,9 mil millones de parámetros según el recuento real de safetensors. La cuantización a 4 bits se realiza con las herramientas de MLX para Apple Silicon, lo que reduce el repositorio a 15,13 GB y permite cargar el modelo en memoria unificada a partir de 24 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre fases de RLHF o DPO, ya que la model card no los detalla y corresponden al modelo base. Tampoco se documentan innovaciones técnicas propias del proceso de conversión más allá de la cuantización MLX. Las etiquetas del repositorio indican soporte de razonamiento, modo thinking y tool use, heredados del modelo base.

## Capacidades

- Generación de texto conversacional y de instruct, orientada a chat multi-turno.
- Razonamiento explícito con modo thinking (etiquetas think) según las etiquetas del repositorio.
- Generación de código, respaldada por el resultado declarado en HumanEval.
- Tool calling y function calling, con etiquetas específicas `function-calling` y `tool-use`.
- Uso en agentes y razonamiento multi-paso, evidenciado por la evaluación agentic de SWE-bench Verified reportada por el autor.
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Inferencia local y offline en Apple Silicon, sin dependencia de la nube.
- Modelo exclusivamente de texto: no se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en el editor sin enviar el código a un servicio externo, aprovechando su resultado declarado de 95,1 % en HumanEval y su soporte de tool calling para integrarse con herramientas del IDE.
- Automatización de tareas de agente sobre repositorios: con un 46,0 % declarado en SWE-bench Verified sobre una muestra de 50 tareas, es adecuado para flujos de resolución de incidencias y parcheo guiado en entornos controlados.
- Atención al cliente en escritorio: conversaciones multi-turno con contexto amplio (la longitud exacta no está disponible) y ejecución local para cumplir requisitos de privacidad de datos.
- Procesamiento de documentos confidenciales: al ejecutarse íntegramente en el Mac del usuario, permite resumir, clasificar y extraer información de contratos o informes sin salida a Internet.
- Desarrollo de prototipos de agentes con function calling: útil para validar pipelines de herramientas y razonamiento multi-paso antes de desplegar en infraestructura mayor.
- Traducción y asistencia multilingüe: cubre 15 idiomas, incluido el español, para tareas de traducción y redacción en equipos distribuidos.
- Evaluación comparativa de cuantizaciones: sirve como referencia de calidad 4-bit MLX frente a otras cuantizaciones del mismo modelo base en estudios de degradación por cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo, no verificados de forma independiente:

| Test | Resultado | Metodología |
|---|---|---|
| MMLU | 89,5 % (179/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | 95,1 % (156/164) | Los 164 problemas, tests oficiales, build 1.11.804, 2026-08-24 |
| SWE-bench Verified (agentic) | 46,0 % (23/50) | Muestra aleatoria de 50 tareas (semilla 42), harness Docker oficial, sin test patch ni pista de ficheros, build 1.11.757, 2026-08-09 |
| Velocidad de decodificación en M1 Ultra | 20,7 tok/s | Medición del 2026-04-29 |

El propio autor advierte que, con n=200, la cifra de MMLU puede desviarse hasta 7 puntos en cualquier dirección. Además, la aplicación distribuida es una build posterior a la medida y las cifras no se han vuelto a ejecutar sobre ella.

## Requisitos de hardware

- Memoria unificada mínima: 24 GB en Apple Silicon.
- Tamaño de descarga: 15,13 GB.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra); no hay soporte para CUDA ni ROCm en este repositorio.
- Cabe en equipos de consumo Apple: MacBook Air, MacBook Pro, Mac mini y Mac Studio con al menos 24 GB de memoria unificada.
- Despliegue: `mlx-lm` mediante `python -m mlx_lm.generate`, o la aplicación Outlier para Mac, que descarga exactamente estos ficheros.
- Rendimiento medido: 20,7 tok/s de decodificación en un M1 Ultra; no se han publicado cifras para otros chips.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este formato MLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Core 27B (MLX 4-bit) | ~26,9 B | No disponible | 4 bits MLX | Apache 2.0 | Hugging Face, app Outlier |
| Outlier Quick 26B (MoE, MLX 4-bit) | No disponible | No disponible | 4 bits MLX | No disponible | Hugging Face, app Outlier (Pro) |
| Outlier Lite 9B (MLX 4-bit) | ~9 B (por nombre) | No disponible | 4 bits MLX | No disponible | Hugging Face, app Outlier (gratis) |
| Outlier Nano 4B (MLX 4-bit) | ~4 B (por nombre) | No disponible | 4 bits MLX | No disponible | Hugging Face, app Outlier (gratis) |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada; las cifras de benchmarks solo están publicadas para el modelo Core 27B.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor, no verificados de forma independiente, y las muestras son pequeñas (n=200 en MMLU, n=50 en SWE-bench), con márgenes de error amplios.
- La aplicación distribuida es una build posterior a la medida; las cifras no se han revalidado sobre ella.
- Modelo exclusivamente de texto: no hay capacidades de visión ni audio.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar cargas de contexto largo con precisión.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta conversión.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineación para esta cuantización.
- Restricción de plataforma: solo Apple Silicon; no es desplegable en GPU NVIDIA o AMD con este repositorio.
- La licencia Apache 2.0 es permisiva para uso comercial, pero se hereda del modelo base y el autor no ofrece garantías sobre la conversión.
- El modelo pertenece a la línea de pago (Pro, 39 USD) de la aplicación Outlier; el acceso a los pesos en Hugging Face es independiente de la app.
- No se han publicado resultados de benchmarks de terceros en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Aplicación Outlier para Mac: https://outlier.host/
- Datos de benchmarks del autor: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
