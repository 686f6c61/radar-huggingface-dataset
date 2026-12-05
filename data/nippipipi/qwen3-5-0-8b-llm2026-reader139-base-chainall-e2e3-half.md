# nippipipi/qwen3.5-0.8b-llm2026-reader139-base-chainall-e2e3-half

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario nippipipi en el contexto del curso "LLM講座2 2026". Se trata de un modelo "lector" (reader) diseñado específicamente para tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. El modelo recibe una pregunta junto con siete fragmentos de documentos recuperados y genera una respuesta fundamentada en ellos, siguiendo un formato de prompt concreto (prompt_id=101).

El modelo parte de la arquitectura Qwen3.5 de 0.8B parámetros (873.438.784 parámetros reales según los pesos en safetensors) y ha sido ajustado mediante LoRA con un enfoque poco convencional: se entrenaron adaptadores de rangos r16/alpha32 y r32/alpha64 durante tres épocas cada uno, se combinaron los checkpoints de las épocas 2 y 3 con un peso de 0.25, y finalmente se promediaron en FP32 los pesos completos de dos modelos padre (base e2e3 y chainall e2e3) al 50% cada uno. El resultado es un checkpoint fusionado que no requiere cargar adaptadores LoRA adicionales.

Es relevante porque ilustra una técnica de "model merging" aplicada a un modelo pequeño especializado en una tarea muy concreta (lectura extractiva sobre contexto recuperado en japonés), con un dataset de entrenamiento de apenas 4.405 a 7.419 filas. No es un modelo de propósito general ni compite en benchmarks abiertos: es una pieza de un pipeline RAG educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajustado mediante LoRA y fusionado por promedio de pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en FP32/BF16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B base (decoder-only transformer). El ajuste fino se realizó con LoRA en dos configuraciones: r16/alpha32 y r32/alpha64, cada una entrenada durante tres épocas en Google Colab. Para cada configuración padre se combinaron los checkpoints de la segunda y tercera época con un coeficiente de 0.25, y posteriormente se promediaron en CPU y en FP32 los pesos completos de los dos modelos padre resultantes (base e2e3 y chainall e2e3) al 50% cada uno, restaurando el tipo de dato original de almacenamiento. No se aplicó RLHF ni DPO; el entrenamiento es supervisado sobre pares pregunta-respuesta con contexto.

Los datos de entrenamiento provienen de cuatro fuentes bajo licencia CC BY-SA 4.0: JEMHopQA (split de entrenamiento), NIILC QA (dev), JSQuAD de JGLUE (train v1.3) y auto-wiki-qa, todos ellos reasociados a fragmentos de la Wikipedia japonesa distribuida en el curso (dataset bumbuboon/llm-course-final-2026). El modelo base e2e3 usó 4.405 filas; la variante chainall e2e3 añadió concatenaciones mecánicas hasta 7.419 filas. Se eliminaron las preguntas generadas por Qwen, la clave `reasoning` de los datos de origen y las anotaciones de era japonesa que coincidían con fechas occidentales. La innovación técnica principal es el esquema de fusión de pesos (weight averaging) entre dos padres con distintos conjuntos de datos, que produce un único checkpoint sin necesidad de cargar LoRA en inferencia.

## Capacidades

- Generación de respuestas extractivas y abstractivas fundamentadas en un contexto de siete fragmentos recuperados, en japonés.
- Lectura comprensiva de documentos de Wikipedia en japonés para responder preguntas de múltiples saltos (multi-hop) derivadas de JEMHopQA.
- Manejo del formato de prompt específico del curso (dos claves, prompt_id=101) con pregunta y resultados de búsqueda.
- Generación en un solo paso (single-shot), sin razonamiento multi-turno ni tool calling.
- Capacidad multilingüe limitada al japonés; no se documenta soporte de otros idiomas.
- No se documentan capacidades de visión, audio, código ni matemáticas avanzadas.

## Casos de uso

- Pipeline RAG educativo sobre Wikipedia japonesa: el modelo se integra con el código de recuperación distribuido en el curso para responder preguntas a partir de siete fragmentos, siendo adecuado por su entrenamiento específico en ese formato exacto de prompt.
- Evaluación de sistemas de recuperación: al ser un lector entrenado sobre fragmentos concretos, permite medir si la recuperación aporta el contexto necesario para responder, aislando el fallo del recuperador del fallo del generador.
- Respuesta a preguntas multi-hop en japonés: los datos de JEMHopQA entrenan al modelo para combinar información de varios fragmentos, útil en asistentes documentales que requieren cruzar entidades.
- Prototipado de bajo coste: con menos de 900M de parámetros, se puede desplegar en una GPU de consumo para experimentar con pipelines RAG sin infraestructura dedicada.
- Investigación sobre model merging: sirve como caso de estudio reproducible de promedio de pesos entre dos ajustes LoRA con datasets solapados pero distintos.
- Generación de respuestas extractivas en entornos con recursos limitados: al ser un modelo pequeño y de licencia Apache-2.0, es apto para pruebas de concepto en las que no se requiere un LLM de gran tamaño.
- Docencia y formación: útil como ejemplo práctico de fine-tuning con LoRA, combinación de checkpoints y evaluación sobre un corpus controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 4 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB (aunque no se publican versiones GGUF oficiales).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque las de gama alta están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers con safetensors; vLLM y TGI son compatibles con la arquitectura Qwen3.5, aunque no se documenta configuración específica; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen3.5-0.8b-llm2026-reader139-base-chainall-e2e3-half | 873M | no disponible | Apache-2.0 | Hugging Face (122 descargas) | Lector RAG japonés, fusión de dos LoRA |
| Qwen/Qwen3.5-0.8B (base) | ~800M | no disponible | Apache-2.0 | Hugging Face | Modelo generalista multilingüe del que deriva |
| Modelos lectores RAG japoneses de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion proporcionada |

## Limitaciones y advertencias

- Entrenado exclusivamente para japonés; su rendimiento en castellano u otros idiomas no está validado y probablemente sea deficiente.
- Especializado en un formato de prompt muy concreto (dos claves, prompt_id=101, siete fragmentos); usarlo fuera de ese esquema puede degradar gravemente la calidad.
- Riesgo de alucinación: aunque está entrenado para fundamentarse en el contexto, al ser un modelo de 0.8B puede generar respuestas no respaldadas por los fragmentos, especialmente si la recuperación es pobre.
- Dataset de entrenamiento pequeño (4.405-7.419 filas) y educativo; no se han publicado evaluaciones formales de robustez ni de sesgos.
- Los datos de entrenamiento derivan de fuentes CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual sobre obras derivadas, aunque la licencia del modelo sea Apache-2.0; conviene revisar la compatibilidad para uso comercial.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversión manual.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso; no apto para pipelines agénticos.
- El proceso de fusión en FP32 en CPU puede introducir diferencias numéricas menores respecto a los padres; no se documenta su impacto.
- Modelo con 0 descargas registradas en el momento de la consulta (122 descargas según el dato de Hugging Face), sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nippipipi/qwen3.5-0.8b-llm2026-reader139-base-chainall-e2e3-half
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo padre base e2e3: https://huggingface.co/nippipipi/qwen3.5-0.8b-llm2026-reader134-base-e2e3-r16r32
- Modelo padre chainall e2e3: https://huggingface.co/nippipipi/qwen3.5-0.8b-llm2026-reader134-chainall-e2e3-r16r32
- Dataset del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JGLUE (JSQuAD): https://github.com/yahoojapan/JGLUE
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
