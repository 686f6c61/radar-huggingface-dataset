# OlympusML/qwen35-08b-rag-sft-v8b-default-final

## Resumen

qwen35-08b-rag-sft-v8b-default-final es un ajuste fino por LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por OlympusML para la tarea final del curso "LLM講座2 2026", centrada en generación de respuestas sobre RAG (retrieval-augmented generation) con Wikipedia en japonés. El modelo recibe un contexto documental recuperado y debe producir una respuesta junto con el identificador del fragmento (chunk_id) que la sustenta, en formato JSON. Resuelve, por tanto, el problema de la generación aumentada anclada a evidencia en un dominio muy concreto: preguntas de uno y dos saltos sobre un corpus de Wikipedia japonesa.

Técnicamente es un transformer denso de 873.438.784 parámetros (0,87 mil millones), derivado del Qwen3.5-0.8B sin cambios arquitectónicos: el ajuste se aplicó con LoRA (r=16, alpha=32, dropout 0,05) sobre las capas de atención y MLP, con fusión posterior de los pesos. El entrenamiento se hizo en Google Colab con 946 ejemplos y dos épocas a una tasa de aprendizaje de 1e-4, calculando la pérdida únicamente sobre el JSON de respuesta.

Su relevancia es acotada pero clara: demuestra un flujo completo de ajuste ligero para una tarea de RAG en japonés con recursos mínimos, y forma parte de un sistema de dos piezas (este modelo generador y un modelo auxiliar de recuperación) que obtuvo 0,71262 en la clasificación del curso. No es un modelo de propósito general, sino un componente especializado de un pipeline concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B, sin cambios estructurales) |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-0.8B original; el autor indica explícitamente que la estructura no se modifica. El ajuste se realizó con LoRA de rango 16 y alpha 32, dropout 0,05, aplicado a las capas totalmente conectadas de los mecanismos de atención y de los bloques MLP, excluyendo el lado de imagen y el módulo MTP (multi-token prediction) del modelo base. Tras dos épocas con tasa de aprendizaje 1e-4, los deltas se sumaron a los pesos originales y se publicaron fusionados.

Los datos de entrenamiento son 946 ejemplos construidos a partir de JEMHopQA, JSQuAD/JGLUE y cl-nagoya/auto-wiki-qa (todos CC BY-SA 4.0), con procesamiento exclusivamente basado en reglas: filtrado por coincidencia de cadenas, generación de preguntas de dos saltos por recombinación de tripletas y encadenamiento de pares de preguntas de un salto. Cada pregunta se pasó por el mismo sistema de recuperación y prompt que la entrega final para adjuntar el contexto. Para los casos en que la evidencia correcta no estaba en el material recuperado, se insertó el fragmento correcto en una posición aleatoria del contexto. No se usaron preguntas de sí/no ni herramientas de IA conversacional en la preparación de los datos. La pérdida se calculó solo sobre el JSON de respuesta (`{"answer": ..., "chunk_id": ...}`).

## Capacidades

- Generación de respuestas ancladas a contexto: produce una respuesta y el identificador del fragmento que la respalda, en formato JSON.
- RAG sobre Wikipedia en japonés: diseñado específicamente para preguntas de uno y dos saltos con evidencia documental.
- Razonamiento multi-salto limitado: entrenado con preguntas de dos saltos generadas por reglas.
- Seguimiento de formato estructurado: salida JSON con dos campos fijos.
- Capacidades multilingües: solo japonés declarado; el resto de idiomas no está garantizado.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado para este ajuste.
- Visión y audio: no soportados (el ajuste excluye explícitamente el lado de imagen del modelo base).

## Casos de uso

- Generación de respuestas en un pipeline RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y devuelve la respuesta con el chunk_id de respaldo, lo que permite auditar la evidencia de cada afirmación.
- Evaluación de sistemas de recuperación: al devolver el identificador del fragmento usado, sirve para medir si el retriever ha colocado la evidencia correcta en el contexto.
- Preguntas de dos saltos en dominio enciclopédico: entrenado con recombinaciones de tripletas, puede resolver consultas que requieren encadenar dos entidades dentro del material aportado.
- Prototipado educativo y de investigación: con 0,87 mil millones de parámetros y licencia Apache 2.0, es adecuado para experimentos de ajuste fino y pipelines RAG en entornos con recursos limitados, incluido Colab.
- Extracción de citas documentales: el formato JSON con chunk_id facilita integrar la salida en sistemas que muestran la fuente al usuario final.
- Base para ajustes posteriores: al ser un modelo pequeño con licencia permisiva, puede servir como punto de partida para dominios RAG similares en japonés.

## Benchmarks y rendimiento

El autor reporta una puntuación de 0,71262 en la clasificación del curso (leaderboard), correspondiente al sistema completo (este modelo más el modelo de recuperación qwen35-08b-rag-bridge-br1-default-final). No se publican resultados desglosados por benchmark estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Metrica | Valor | Contexto |
|---|---|---|
| Leaderboard del curso (sistema completo) | 0,71262 | Combinación de este modelo (revision fd9ec86) y el modelo de recuperación (revision 217d37b) |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 0,9 GB de pesos; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU consumer, incluidos portátiles con GPU dedicada de gama media.
- Opciones de despliegue: transformers con safetensors, vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles; el tamaño reducido sugiere latencias bajas en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen35-08b-rag-sft-v8b-default-final | 873 M | no disponible | Apache 2.0 | Ajuste LoRA para RAG en japones |
| Qwen/Qwen3.5-0.8B (base) | 0,8 B aprox. | no disponible | Apache 2.0 | Modelo generalista multilingue |
| qwen35-08b-rag-bridge-br1-default-final | no disponible | no disponible | no disponible | Modelo auxiliar de recuperación del mismo autor |

La comparación con alternativas de la misma categoría (modelos pequeños especializados en RAG para japonés) no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en el formato de salida JSON con cita de fragmento y en el dominio de Wikipedia japonesa.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para un único formato de salida y un único tipo de tarea; su comportamiento fuera de ese pipeline no está garantizado.
- Idioma: solo se declara japonés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación: aunque el formato exige un chunk_id, el modelo puede citar fragmentos incorrectos o responder sin evidencia; la puntuación de 0,71262 en el leaderboard indica un margen de error considerable.
- Contexto: la longitud máxima de contexto no está documentada; los prompts de entrenamiento dependen del sistema de recuperación del autor y pueden no transferirse a otros retrievers.
- Datos de entrenamiento con licencia CC BY-SA 4.0: el modelo se distribuye como Apache 2.0, pero la procedencia de los datos impone obligaciones de atribución y compartir igual sobre el corpus fuente; conviene revisar la compatibilidad para uso comercial.
- Entrenamiento limitado: 946 ejemplos y dos épocas en Colab; no hay validación publicada sobre conjuntos externos.
- Sin datos de sesgo, robustez ni evaluaciones de seguridad.
- Uso comercial: la licencia Apache 2.0 del modelo lo permite, pero las licencias de los datasets subyacentes deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OlympusML/qwen35-08b-rag-sft-v8b-default-final
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Modelo de recuperación del mismo autor: https://huggingface.co/OlympusML/qwen35-08b-rag-bridge-br1-default-final
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
