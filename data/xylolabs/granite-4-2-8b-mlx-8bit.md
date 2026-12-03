# Xylolabs/granite-4.2-8b-MLX-8bit

## Resumen

Xylolabs/granite-4.2-8b-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo ibm-granite/granite-4.2-8b de IBM, publicada por Xylolabs. El objetivo es ofrecer una versión del modelo base optimizada para ejecución en Apple Silicon mediante el framework MLX, manteniendo una fidelidad muy alta respecto a la referencia en BF16. El repositorio contiene pesos en safetensors con cuantización afín de 8 bits (grupo de 64) y normas, escalas y sesgos en BF16.

El modelo base pertenece a la familia Granite 4.2 de IBM, orientada a generación de texto y conversación, con licencia Apache 2.0. Esta variante cuantizada conserva la licencia permisiva, lo que la hace apta para uso comercial sin restricciones adicionales. El tamaño del repositorio es de 9,3 GB, coherente con un modelo de aproximadamente 8.790 millones de parámetros cuantizados a 8 bits.

La relevancia de esta ficha radica en que permite desplegar un modelo de casi 9.000 millones de parámetros en equipos Mac con memoria unificada desde 16 GB, a costa de limitar la ventana de contexto a 8K en ese caso. La cuantización reporta una divergencia KL media de 0,009481 en WikiText-2 y una concordancia top-1 del 97,12%, lo que indica una degradación muy contenida frente a la referencia BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 4.2 de IBM; detalles de atención no disponibles) |
| Parámetros totales | 8.791.592.960 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K según memoria unificada; 8K en equipos de 16 GB |
| Tipos de cuantización | 8-bit affine (g=64) con normas/escalas/sesgos en BF16; variante hermana de 4-bit OBS mixta (4/6/8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base ibm-granite/granite-4.2-8b, un transformer decoder-only de aproximadamente 8.790 millones de parámetros. No se dispone en la información proporcionada de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni composición del dataset de entrenamiento original. Tampoco se indica si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La innovación técnica de esta variante es la propia cuantización: se aplica una cuantización afín de 8 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar precisión. El autor reporta métricas de fidelidad frente a la referencia BF16: divergencia KL media de 0,009481 y concordancia top-1 del 97,12% en WikiText-2, y 0,004258 y 97,50% respectivamente en prosa reservada. La versión de 4 bits hermana emplea calibración Hessian OBS con precisión mixta (4/6/8 bits), con KL de 0,081666 y top-1 del 90,02% en WikiText-2.

## Capacidades

- Generación de texto y conversación: pipeline declarado como text-generation y conversational.
- Razonamiento y generación de código: capacidades heredadas del modelo base Granite 4.2 (no se detallan en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante MLX: capacidad destacada de esta variante.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en equipos con memoria unificada de 24 GB o más, con hasta 32K tokens de contexto, sin depender de servicios en la nube.
- Prototipado rápido en portátiles Apple: con 16 GB de memoria unificada cabe con contexto de 8K, lo que permite iterar en desarrollo de prompts y evaluaciones sin GPU dedicada.
- Generación de texto y borradores en flujos de trabajo de escritorio: integrable en herramientas macOS mediante MLX para redacción asistida, resúmenes y reescritura con baja latencia local.
- Evaluación de fidelidad de cuantizaciones: las métricas KL y top-1 reportadas permiten usar este checkpoint como referencia de 8 bits frente a la versión de 4 bits en estudios comparativos de compresión.
- Despliegue en estaciones Mac Studio para inferencia por lotes: con 64-256 GB de memoria unificada se puede servir el modelo con contexto completo de 32K para tareas de procesamiento de documentos.
- Base para fine-tuning o adaptación posterior: al estar en formato MLX y licencia Apache 2.0, sirve como punto de partida para ajustes ligeros en entornos Apple, aunque no se documentan recetas de entrenamiento en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización frente a la referencia BF16:

| Variante | Tamaño | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (affine g=64, BF16 norms) | 9,34 GB | 0,009481 | 97,12% | 0,004258 | 97,50% |
| MLX 4-bit OBS (mixta 4/6/8-bit) | 6,55 GB | 0,081666 | 90,02% | 0,044837 | 91,72% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,34 GB de pesos en 8 bits; el fit real depende del contexto y del overhead de MLX.
- Equipos Apple Silicon compatibles según el autor:
  - 16 GB de memoria unificada (MacBook Air, Mac mini): cabe con contexto de 8K.
  - 24 GB o más (MacBook Pro, Mac mini, Mac Studio): cabe con contexto de 32K.
  - 36, 48, 64, 128 y 256 GB: contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX para Apple Silicon; no se documenta soporte en CUDA en la información disponible.
- Opciones de despliegue: `mlx_lm.generate` (comando documentado por el autor). Otras herramientas (vLLM, llama.cpp, Ollama, TGI) no se mencionan para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-8bit | 8,79B | 8K-32K según memoria | 8-bit affine | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs/granite-4.2-8b-MLX-4bit | 8,79B (base) | no disponible | 4/6/8-bit mixta OBS | Apache 2.0 | Apple Silicon (MLX) |
| ibm-granite/granite-4.2-8b | 8,79B (base) | no disponible | BF16 | Apache 2.0 | Multiplataforma |

No se dispone de datos de rendimiento de tareas para comparar con modelos de otros fabricantes de tamaño similar; la comparación se limita a las variantes del mismo modelo base documentadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredarse del modelo base, aplican los sesgos del mismo, pero no se detallan.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos generativos de este tamaño.
- Limitaciones de contexto: en equipos de 16 GB de memoria unificada el contexto se reduce a 8K, frente a los 32K en configuraciones superiores.
- Idiomas: no se declaran idiomas soportados en la model card; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia: Apache 2.0 permite uso comercial, pero deben revisarse las condiciones del modelo base ibm-granite/granite-4.2-8b.
- Plataforma: los pesos están en formato MLX y están pensados para Apple Silicon; no se garantiza su uso en CUDA u otras plataformas sin conversión.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Fechas: la model card indica creación el 2026-12-03; verificar la coherencia temporal si se cita en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Variante 4-bit hermana: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
