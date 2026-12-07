# Xylolabs/Nanbeige4.3-33B-MLX-4bit

## Resumen

Nanbeige4.3-33B-MLX-4bit es una cuantización de 4 bits del modelo Nanbeige/Nanbeige4.3-33B, publicada por Xylolabs para su ejecución sobre Apple Silicon mediante la librería MLX. El modelo base, desarrollado por Nanbeige, cuenta con 33.118.977.024 parámetros y está orientado a generación de texto y conversación. Esta versión cuantizada reduce el peso del repositorio a 19,1 GB, lo que permite desplegar un modelo de 33B en equipos con memoria unificada desde 36 GB.

La relevancia de esta ficha radica en que el autor aplica una técnica de calibración Hessian OBS (Optimal Brain Surgeon) con precisión mixta (4/6/8 bits en capas afines con grupo g=64, y normas, escalas y sesgos en BF16), en lugar de una cuantización uniforme. El autor reporta métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite cuantificar la degradación introducida por la cuantización.

Se trata de un artefacto de inferencia, no de un modelo entrenado desde cero: hereda la arquitectura, el contexto y las capacidades del modelo base, y su utilidad principal es habilitar la ejecución local en hardware Apple con un compromiso controlado entre tamaño y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Nanbeige4.3-33B; detalles no disponibles) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (según tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits con precisión mixta 4/6/8 bits, affine g=64, calibración Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit cuantizado |

## Arquitectura y entrenamiento

Esta publicación es una cuantización, no un entrenamiento. El modelo base Nanbeige4.3-33B es un transformer de 33.118.977.024 parámetros; la información proporcionada no detalla el número de capas, la dimensión oculta ni la composición del dataset de entrenamiento original. Tampoco se especifica si el modelo base empleó RLHF, DPO u otras técnicas de alineación.

La innovación técnica de esta versión reside en el proceso de cuantización: el autor aplica calibración Hessian OBS (Optimal Brain Surgeon) para asignar precisiones mixtas de 4, 6 y 8 bits según la sensibilidad de cada capa, manteniendo normas, escalas y sesgos en BF16. El resultado se evalúa frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 en WikiText-2 y en prosa reservada (held-out), lo que documenta la fidelidad de la cuantización de forma cuantitativa.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Herencia de las capacidades del modelo base Nanbeige4.3-33B; la información disponible no detalla capacidades específicas de razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el campo de idiomas no está cumplimentado).
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en MacBook Pro: el modelo cabe en equipos con 36 GB de memoria unificada con contexto de 32K, lo que permite ejecutar un modelo de 33B en un portátil sin GPU dedicada, usando `mlx_lm.generate`.
- Asistente conversacional de escritorio: al ser un modelo conversational con ventana de 32K, puede mantener diálogos multi-turno con historial extenso en aplicaciones locales para macOS.
- Procesamiento de documentos largos en local: la ventana de 32K permite resumir o extraer información de documentos de decenas de miles de tokens sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Prototipado y evaluación de prompts: investigadores pueden comparar el comportamiento del modelo 4-bit frente al 8-bit del mismo autor (35,19 GB) para medir el impacto de la cuantización en sus tareas concretas.
- Despliegue en Mac Studio para cargas de trabajo de oficina: con 64-256 GB de memoria unificada, el modelo puede servir varias sesiones concurrentes o mantener contextos largos estables.
- Generación de texto en pipelines de contenido: dado su tamaño y licencia Apache 2.0, puede integrarse en flujos de generación de borradores, resúmenes o reescritura ejecutados íntegramente en hardware Apple.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no de rendimiento en tareas) frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS (esta versión) | 19,13 GB | 0,081926 | 88,49% | 0,060831 | 90,56% |
| MLX 8-bit | 35,19 GB | 0,008497 | 96,64% | 0,005817 | 97,31% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,13 GB de pesos en 4 bits; con overhead de contexto de 32K se recomienda al menos 36 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (MacBook Pro, Mac mini, Mac Studio); no aplica a GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer hardware: sí, en equipos Apple con 36 GB o más de memoria unificada (MacBook Pro 36 GB, Mac mini/MacBook Pro 48 GB, Mac Studio 64/128/256 GB).
- Opciones de despliegue: `mlx_lm.generate` (librería MLX); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos GGUF o safetensors estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-MLX-4bit (esta versión) | 33,1B | 32K | MLX 4-bit | Apache 2.0 | Hugging Face, 109 descargas |
| Xylolabs/Nanbeige4.3-33B-MLX-8bit | 33,1B | 32K | MLX 8-bit | Apache 2.0 | Hugging Face, 35,19 GB |
| Nanbeige/Nanbeige4.3-33B (base) | 33,1B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

La comparación con modelos de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: 88,49% de acuerdo top-1 en WikiText-2 frente al 96,64% de la versión 8-bit; para tareas sensibles a la fidelidad exacta conviene evaluar la variante 8-bit.
- Sesgos conocidos: no disponibles; dependen del modelo base y de sus datos de entrenamiento, no documentados en esta ficha.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en la información disponible.
- Limitaciones de idioma: el campo de idiomas no está cumplimentado, por lo que no puede confirmarse el soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Nanbeige4.3-33B.
- Compatibilidad: el formato MLX solo se ejecuta en Apple Silicon; no es portable a ecosistemas CUDA ni a herramientas estándar como vLLM o llama.cpp.
- El repositorio tiene pocas descargas (109) y ningún "like", lo que sugiere validación comunitaria limitada.

## Enlaces

- [Xylolabs/Nanbeige4.3-33B-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-4bit)
- [Nanbeige/Nanbeige4.3-33B (modelo base)](https://huggingface.co/Nanbeige/Nanbeige4.3-33B)
- [Xylolabs/Nanbeige4.3-33B-MLX-8bit (variante 8-bit)](https://huggingface.co/Xylolabs/Nanbeige4.3-33B-MLX-8bit)
- [Repositorio tensix-bfp-gptq de Xylolabs (referenciado en la model card)](https://github.com/XylolabsInc/tensix-bfp-gptq)
