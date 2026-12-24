# XHToken/Spark-X2.5-1.7B-GGUF

## Resumen

Spark-X2.5-1.7B-GGUF es la versión cuantizada en formato GGUF del modelo Spark-X2.5-1.7B, un modelo de lenguaje compacto de propósito general desarrollado por XHToken. Está pensado para conversación, redacción, traducción, razonamiento, generación de código, uso de herramientas y flujos agénticos, y se distribuye en GGUF para su ejecución local en motores como llama.cpp, Ollama, LM Studio y Unsloth Studio.

El modelo cuenta con 1.707.657.216 parámetros (aproximadamente 1,7 mil millones) y utiliza una arquitectura de atención híbrida. Según la model card del autor, soporta una longitud de contexto nativa de hasta 1M de tokens y cubre más de 200 idiomas, aunque los metadatos del Hub solo declaran inglés y chino como idiomas soportados. Esta discrepancia entre la model card y los metadatos debe tenerse en cuenta al evaluar el soporte multilingüe real.

La relevancia de esta ficha radica en que el modelo se publica bajo licencia Apache 2.0, con pesos en GGUF y compatibilidad con herramientas de inferencia local ampliamente extendidas. El repositorio acumula 295.505 descargas y 66 likes, con un tamaño total de 6,3 GB, lo que indica una adopción considerable para un modelo de este tamaño. El modelo base es XHToken/Spark-X2.5-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atención híbrida (hybrid attention); detalles concretos no disponibles |
| Parametros totales | 1.707.657.216 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M de tokens según la model card (nativa); no disponible en metadatos del Hub |
| Tipos de cuantizacion | GGUF (cuantizaciones específicas no disponibles en la información proporcionada) |
| Idiomas soportados | Inglés y chino según metadatos del Hub; la model card afirma más de 200 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de atención híbrida, según la model card del autor. No se proporcionan detalles sobre la proporción de capas de atención completa frente a mecanismos lineales o eficientes, ni sobre el número de capas, cabezas de atención o dimensión oculta. Tampoco se especifica si se trata de un transformer puro o de una combinación con componentes SSM u otros mecanismos de estado recurrente.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card remite a la ficha del modelo base (XHToken/Spark-X2.5-1.7B) para obtener detalles de arquitectura, métodos de entrenamiento y benchmarks, pero esos datos no están incluidos en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Redacción y escritura de contenidos.
- Traducción entre idiomas.
- Razonamiento y resolución de problemas.
- Generación de código.
- Uso de herramientas (tool use) y function calling, según la model card.
- Flujos agénticos y razonamiento multi-paso, según la model card.
- Soporte multilingüe: inglés y chino declarados en el Hub; la model card afirma más de 200 idiomas.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- No se mencionan capacidades de visión, audio ni modo de pensamiento (thinking) en la información disponible.
- La model card menciona un derivado comunitario, Terminus 1, que adapta el modelo a varios idiomas índicos y que en su versión de investigación habilita un modo de razonamiento (thinking-enabled); no se confirma que el modelo base tenga esa capacidad de forma nativa.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, según la model card, dispone de contexto nativo de hasta 1M de tokens, lo que permite mantener historiales extensos sin truncar.
- Generación de código asistida en local: con 1,7B de parámetros y formato GGUF, puede ejecutarse en portátiles o equipos de sobremesa mediante llama.cpp u Ollama para autocompletado y revisión de código sin depender de la nube.
- Traducción inglés-chino: los metadatos declaran soporte para en y zh, lo que lo hace adecuado para tareas de traducción bidireccional en flujos de trabajo locales.
- Agentes y automatización con herramientas: la model card indica soporte de tool use y flujos agénticos, por lo que puede integrarse en pipelines que requieran function calling y razonamiento multi-paso.
- Procesamiento de documentos largos: la ventana de contexto de hasta 1M de tokens (según la model card) permite resumir o consultar documentos extensos en una sola pasada.
- Prototipado rápido y experimentación en investigación: al ejecutarse con llama.cpp, Ollama o LM Studio y publicarse bajo Apache 2.0, es adecuado para pruebas de concepto y evaluación de técnicas de cuantización.
- Asistentes conversacionales en dispositivos con recursos limitados: el tamaño de 1,7B y el formato GGUF facilitan el despliegue en entornos de baja VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo base para consultar los benchmarks, pero esos datos no están incluidos en la información proporcionada.

Como referencia indirecta, la model card menciona resultados de un derivado comunitario (Terminus 1) que adapta Spark-X2.5-1.7B a idiomas índicos: en 100 pasajes de Belebele por idioma, el tokenizador adaptado produjo un 41,9% menos de tokens en telugu y un 34,2% menos en tamil que el tokenizador base de Spark. En la comparativa reportada por esos autores, su versión de investigación con modo de razonamiento obtuvo mejores resultados que Krutrim-2 12B y Param2 17B en las seis columnas informadas, incluido MMLU en inglés (Indic-ARC: 84,0 frente a 68,9 y 65,2). Estos datos corresponden a un derivado y no al modelo base, y los autores advierten que el cómputo de inferencia no estaba igualado entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 1,7B en GGUF, el requisito depende de la cuantización elegida (los archivos concretos y sus tamaños no se detallan en la información proporcionada). El repositorio completo ocupa 6,3 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, pero el tamaño de 1,7B y el formato GGUF son compatibles con ejecución en GPU de consumo según las herramientas soportadas; no se especifican modelos concretos.
- Opciones de despliegue:
  - llama.cpp (requiere versión b10828 o posterior para soporte nativo de `spark2_5`), con CLI (`llama cli`) y servidor API compatible con OpenAI (`llama serve`).
  - Ollama (requiere v0.34.1 o posterior), mediante `ollama run SparkLLM/Spark-X2.5-1.7B`.
  - LM Studio (requiere runtime 2.34.0 o posterior).
  - Unsloth Studio (la versión más reciente soporta inferencia nativa de Spark-X2.5 GGUF).
  - Compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto o rendimiento de modelos comparables en la información proporcionada, salvo la comparativa indirecta del derivado Terminus 1 frente a Krutrim-2 12B y Param2 17B, que no son modelos equivalentes en tamaño ni en tarea.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-1.7B-GGUF | 1,7B | Hasta 1M (según model card) | Apache 2.0 | GGUF en Hugging Face; llama.cpp, Ollama, LM Studio, Unsloth |
| Krutrim-2 12B | No disponible | No disponible | No disponible | No disponible |
| Param2 17B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se proporcionan evaluaciones de fiabilidad ni tasas de alucinación; como modelo de 1,7B, debe verificarse la salida en tareas críticas.
- Limitaciones de contexto o idioma: existe una discrepancia entre los metadatos del Hub (inglés y chino) y la model card (más de 200 idiomas). La ventana de 1M de tokens no está verificada en los metadatos y su comportamiento real en contextos largos no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; deben revisarse las obligaciones de la licencia en producción.
- Caveats para producción: el soporte nativo de `spark2_5` exige versiones mínimas concretas de llama.cpp (b10828+), Ollama (v0.34.1+) y LM Studio (runtime 2.34.0+); versiones anteriores pueden no funcionar correctamente. No se documentan detalles de cuantización ni métricas de calidad por cuantización.
- El derivado comunitario Terminus 1 es un proyecto independiente; su rendimiento y licencia no deben atribuirse al modelo base.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/XHToken/Spark-X2.5-1.7B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Ollama: https://ollama.com/download
- Releases de Ollama: https://github.com/ollama/ollama/releases
- LM Studio: https://lmstudio.ai/download
- Unsloth Studio: https://unsloth.ai/
- Derivado Terminus 1: https://huggingface.co/compactintelligence-ai/Terminus-1
- Model card fijada de Terminus 1: https://huggingface.co/compactintelligence-ai/Terminus-1/blob/e8d7b9086e49de8f01f29494b607617e92d83bbf/README.md
- Discusión comunitaria: https://huggingface.co/XHToken/Spark-X2.5-1.7B-GGUF/discussions/2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
