# Xylolabs/Hy4-flash-MLX-4bit

## Resumen

Hy4-flash-MLX-4bit es una cuantización a 4 bits del modelo multimodal tencent/Hy4-flash, convertida al formato MLX para su ejecución en Apple Silicon. El modelo original, desarrollado por Tencent, es un transformer de tipo mezcla de expertos (MoE) con 220 000 millones de parámetros totales y 12 000 millones activos por token, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y con una ventana de contexto de hasta 1 millón de tokens.

Esta versión, publicada por Xylolabs, resuelve el problema de desplegar un modelo de gran tamaño en hardware de Apple con memoria unificada, mediante cuantización de pesos a 4 bits y conversión al framework MLX. Incluye además un borrador de decodificación especulativa denominado DFly2, que acelera la generación, y un modo de esfuerzo de razonamiento configurable.

Es relevante porque permite ejecutar localmente un modelo MoE multimodal de escala frontier en estaciones de trabajo Mac Studio de gama alta, sin depender de GPUs de centro de datos. El repositorio ocupa 163,5 GB y requiere los ficheros Engram, que se leen de forma aleatoria durante la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 220B (según model card del autor) |
| Parametros activos | 12B |
| Longitud de contexto | Hasta 1M tokens (según tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh |
| Licencia | Tencent Hy License, Version 1.0 (other) |
| Formato de pesos | safetensors (MLX), 160,18 GB en 4-bit |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos: 220 000 millones de parámetros totales con 12 000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Es multimodal, con pipeline image-text-to-text, por lo que acepta imágenes y texto como entrada. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta versión es la integración de un borrador de decodificación especulativa llamado DFly2, usado por defecto en el comando de chat, que adapta código Apache-2.0 de transformers. También incorpora un modo de esfuerzo de razonamiento con tres niveles (`no_think`, `high`, `max`) y ficheros Engram que se leen de forma aleatoria durante la generación, lo que exige almacenamiento local en SSD. La cuantización a 4 bits se evalúa contra BF16 con métricas de divergencia KL y acuerdo top-1.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Razonamiento con esfuerzo configurable en tres niveles: `no_think`, `high` y `max`.
- Decodificación especulativa mediante el borrador DFly2 para acelerar la generación.
- Soporte de contexto largo de hasta 1 millón de tokens.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac Studio: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, adecuado para sesiones largas de análisis documental sin perder el hilo.
- Análisis de documentos con imágenes: al ser image-text-to-text, permite extraer información de capturas, diagramas o figuras junto con texto, útil para revisión técnica de documentación.
- Razonamiento complejo por lotes: con el nivel de esfuerzo `max`, se puede emplear para tareas de análisis que requieren cadenas de razonamiento largas, ejecutadas de forma local y privada.
- Prototipado de aplicaciones multimodales en Apple Silicon: desarrolladores que quieran validar flujos de imagen y texto sin infraestructura cloud pueden usar MLX y el comando de chat incluido.
- Investigación en eficiencia de inferencia: la combinación de MoE con cuantización 4-bit y decodificación especulativa DFly2 sirve como banco de pruebas para estudiar latencia y calidad en hardware de consumo profesional.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, es apto para procesar datos sensibles en inglés o chino sin enviarlos a servicios externos.
- Evaluación comparativa de cuantizaciones: los datos de KL y acuerdo top-1 frente a BF16 permiten a investigadores medir el impacto de la cuantización 4-bit en sus propios dominios.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL divergence | 0,256439 | 0,397236 | 0,184808 |
| Top-1 agreement | 83,608% | 83,821% | 86,922% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima práctica: 256 GB para ejecutar el fichero de 4 bits de 160,2 GB con contexto de 1M tokens, según la tabla del autor.
- Mac Studio M5 Ultra con 256 GB: ejecuta el modelo 4-bit con contexto de 1M.
- Mac Studio M5 Ultra de 80 núcleos GPU con 512 GB: ejecuta el modelo 4-bit con contexto de 1M.
- Configuraciones de 36, 48, 64, 96 y 128 GB: la tabla del autor no asigna fichero ejecutable (columna "none"), por lo que no se considera viable en esas capacidades.
- No cabe en GPUs de consumo tipo RTX 4090 ni en Mac de memoria unificada inferior a 256 GB según los datos disponibles.
- Almacenamiento: se recomienda SSD local, ya que los ficheros Engram se leen de forma aleatoria durante la generación.
- Despliegue: MLX con `mlx-lm==0.32.2` y el paquete `hy4_mlx` incluido; el comando de chat usa DFly2 por defecto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash-MLX-4bit (Xylolabs) | 220B | 12B | 1M | Tencent Hy License 1.0 | MLX, Apple Silicon |
| tencent/Hy4-flash (base) | 220B | 12B | no disponible | Tencent Hy License 1.0 | Pesos originales en Hugging Face |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte declarado de castellano.
- Requiere al menos 256 GB de memoria unificada en Apple Silicon, lo que excluye la mayoría de equipos de consumo.
- Depende de ficheros Engram leídos aleatoriamente: un disco lento degradará la latencia de forma notable.
- La cuantización 4-bit introduce divergencia respecto a BF16 (KL de hasta 0,397 en el conjunto Chat y acuerdo top-1 de aproximadamente el 84%), con posible pérdida de calidad en tareas sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Tencent Hy License 1.0: es necesario revisar sus términos antes de uso comercial; no es una licencia open source estándar.
- El borrador DFly2 adapta código Apache-2.0 de transformers, con su propia licencia en `hy4_mlx/LICENSE.transformers`.
- El recuento de parámetros no está verificado por la plataforma; no debe inferirse el tamaño ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gráfico de precisión por tamaño: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/resolve/main/accuracy-by-size-dark.png
- Gráfico de acuerdo top-1 por tamaño: https://huggingface.co/Xylolabs/Hy4-flash-MLX-4bit/resolve/main/top1-by-size-dark.png
