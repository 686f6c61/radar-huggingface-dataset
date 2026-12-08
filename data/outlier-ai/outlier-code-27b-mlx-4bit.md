# Outlier-Ai/Outlier-Code-27B-MLX-4bit

## Resumen

Outlier Code 27B (MLX 4-bit) es una conversión cuantizada a 4 bits en formato MLX del modelo base Qwen/Qwen3.6-27B, publicada por Outlier-Ai para su ejecución local sobre Apple Silicon (M1, M2, M3, M4). No se trata de un modelo entrenado desde cero, sino de un artefacto de conversión: el autor indica explícitamente que comparte los safetensors de Core 27B y que la diferencia estriba en la plantilla de chat, una temperatura de muestreo más baja y un system prompt especializado en código. Su propósito es ofrecer generación y edición de código con reconocimiento de repositorio en local, sin nube ni cuotas de tokens.

El modelo hereda la arquitectura y los pesos de Qwen3.6-27B, con 26.895.998.464 parámetros totales (aproximadamente 26,9 mil millones) y una licencia Apache 2.0 que se propaga desde el modelo base. El repositorio ocupa 15,2 GB, coherente con una cuantización de 4 bits, y está pensado para integrarse en la aplicación de escritorio Outlier para macOS o para cargarse directamente con mlx-lm. Soporta 15 idiomas declarados, incluyendo castellano, y etiquetas de tool use y razonamiento.

Es relevante ahora porque cubre el nicho de asistentes de código privados y offline en hardware de consumo Apple, un segmento donde las alternativas suelen exigir GPU dedicadas o servicios en la nube. El autor lo etiqueta como checkpoint de investigación, no como modelo de la línea de distribución oficial, y los números publicados proceden de experimentos internos, no de las pruebas de release. La información pública sobre arquitectura interna, datos de entrenamiento y benchmarks más allá de HumanEval es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.6-27B; detalles internos no disponibles) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX 4bit); no se detallan otras variantes en el repo |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de identificarla como derivada de Qwen/Qwen3.6-27B mediante conversión a MLX en 4 bits. No se especifican el número de capas, la dimensión oculta, el tipo de atención ni si incorpora mecanismos híbridos o de atención lineal. Tampoco se documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. El autor aclara que este checkpoint no se ha entrenado de forma independiente: reutiliza los pesos de Core 27B y solo cambia la configuración de inferencia (plantilla de chat, temperatura y system prompt orientado a código).

La innovación técnica declarada es la cuantización a 4 bits en formato MLX para ejecución sobre Metal en Apple Silicon, lo que reduce el peso del repositorio a 15,2 GB y permite cargar el modelo en memoria unificada de equipos Mac. Se etiqueta como compatible con mlx-lm y con la aplicación Outlier. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de pensamiento con detalles técnicos; las etiquetas mencionan razonamiento y etiquetas think, pero sin especificación adicional.

## Capacidades

- Generación de texto conversacional y de código en 15 idiomas, con especial énfasis en inglés y chino según el modelo base.
- Generación, completado y edición de código con reconocimiento de repositorio (repo-aware editing), según la descripción del autor.
- Soporte de tool calling y function calling (etiquetas tool-use y function-calling).
- Flujos agénticos y razonamiento multi-paso (etiquetas agentic y reasoning).
- Modo de razonamiento con etiquetas think, según las etiquetas del repositorio.
- Ejecución local y offline sobre Apple Silicon, sin envío de datos a la nube.
- Integración con la aplicación Outlier para macOS y con mlx-lm para uso programático.
- No se declaran capacidades de visión, audio ni multimodalidad en este checkpoint.

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: cargar el modelo con mlx-lm o con la app Outlier y mantener conversaciones multi-turno sobre el código del proyecto sin salir del equipo, aprovechando la cuantización 4-bit para que quepa en memoria unificada.
- Edición de repositorio con contexto: usar el system prompt especializado en código para tareas de refactorización y generación de parches en archivos concretos, con el modelo actuando sobre fragmentos de código proporcionados en el prompt.
- Autocompletado y generación de funciones en el editor: integrar el modelo mediante mlx-lm en un plugin local que solicite completados de hasta 512 tokens, como muestra el ejemplo de la model card.
- Automatización de tareas de CI/CD en estaciones de trabajo Mac: emplear el soporte de tool calling para que el modelo invoque scripts de build o pruebas y resuma resultados, siempre que el orquestador gestione las llamadas.
- Prototipado privado de agentes: construir agentes multi-paso que razonen sobre código y documentación sin exponer propiedad intelectual a servicios externos, gracias a la ejecución on-device.
- Docencia y aprendizaje de programación: desplegar un tutor de código offline en aulas con Macs, con respuestas en castellano y otros idiomas europeos, sin coste por token ni dependencia de red.
- Evaluación comparativa de cuantizaciones: usar este checkpoint como referencia para medir el impacto de la cuantización 4-bit MLX frente a los pesos originales en tareas de HumanEval.

## Benchmarks y rendimiento

| Modelo | Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Outlier-Code-27B-MLX-4bit | HumanEval (test) | pass@1 | 0,8659 | No (declarado por el autor) |

El autor indica que los números proceden de experimentos internos y no de las pruebas de release, y remite a outlier.host/benchmarks para resultados con procedencia completa de MMLU, HumanEval y velocidad de inferencia en Mac. No se han publicado en la información disponible resultados de MMLU, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 15,2 GB en 4-bit; se recomienda al menos 16 GB de memoria unificada, y 24 GB o más para margen de contexto y caché KV.
- Hardware objetivo: Apple Silicon exclusivamente (M1, M2, M3, M4), incluyendo MacBook Air, MacBook Pro, Mac mini y Mac Studio, según las etiquetas del repositorio.
- GPU dedicadas: no aplica; el formato MLX está orientado a Metal en Apple Silicon, no a CUDA.
- Cabe en GPU de consumo Apple: sí, en equipos con 16 GB o más de memoria unificada; en configuraciones de 8 GB no es viable.
- Opciones de despliegue: mlx-lm (Python), aplicación Outlier para macOS (instalación vía `brew install --cask outlier-host/tap/outlier`), y uso directo con `python -m mlx_lm.generate`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor remite a outlier.host/benchmarks para cifras de velocidad de inferencia en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Code-27B-MLX-4bit | ~26,9 mil millones | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, app Outlier |
| Outlier-Core-27B-MLX-4bit | ~26,9 mil millones (mismos pesos) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, app Outlier |
| Outlier-Quick-26B-A4B-MLX-4bit | no disponible (MoE) | no disponible | 4-bit MLX | Apache 2.0 | Hugging Face, app Outlier |
| Qwen/Qwen3.6-27B (base) | ~26,9 mil millones | no disponible | pesos originales | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia Outlier y al modelo base, ya que la información disponible no incluye datos de contexto ni benchmarks de alternativas externas. La diferencia clave frente a Core 27B es la configuración de código (plantilla, temperatura y system prompt), no los pesos.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no se distribuye en la aplicación Outlier y que los números proceden de experimentos internos, no de pruebas de release.
- Benchmark no verificado: el resultado de HumanEval pass@1 (0,8659) está marcado como no verificado; conviene tratarlo con cautela.
- Sesgos: no se documentan sesgos conocidos; al heredar los pesos de Qwen3.6-27B, arrastra los sesgos del modelo base, no evaluados en esta ficha.
- Alucinación: no se han publicado evaluaciones de tasa de alucinación; en tareas de código, verificar siempre el código generado antes de llevarlo a producción.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar tareas de repositorio grande sin pruebas previas.
- Idioma: aunque declara 15 idiomas, el rendimiento relativo por idioma no está documentado; el castellano figura entre los soportados, pero sin métricas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor recuerda que es un artefacto de conversión y que los pesos subyacentes se rigen por la licencia del modelo base.
- Plataforma: requiere Apple Silicon y MLX; no es desplegable en CUDA ni en GPUs NVIDIA sin reconversión.
- Memoria: con 15,2 GB de pesos, equipos con 16 GB de memoria unificada tendrán poco margen para contexto largo y otras aplicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Code-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Aplicación Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
- Captura del selector de tiers: https://outlier.host/screenshots/tier-picker.png
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B-A4B MoE: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
