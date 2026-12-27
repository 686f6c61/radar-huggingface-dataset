# tuahashaikh/qwen2.5-0.5b-urdu-en-chat

## Resumen

Qwen2.5-0.5B Urdu–English Chat es un modelo conversacional bilingüe de 0,5 mil millones de parámetros derivado de Qwen/Qwen2.5-0.5B, desarrollado por Muhammad Tuaha, Muhammad Hamza Faisal, Muhammad Shahzaib y Hassam Ali como proyecto de la asignatura de LLM del NUST (Islamabad). El modelo parte del checkpoint base de Qwen2.5 y aplica dos etapas de ajuste LoRA: primero un preentrenamiento continuado con 15 millones de tokens (70 % urdu web, 30 % Wikipedia en inglés como *replay*) y después un *supervised fine-tuning* (SFT) sobre unos 29 500 pares de instrucciones en urdu e inglés formateados en ChatML.

El problema que aborda es la adaptación de un modelo de lenguaje pequeño a un idioma de bajos recursos como el urdu, manteniendo a la vez capacidad en inglés. La propuesta es relevante como caso de estudio reproductible y de bajo coste: todo se entrenó en una única T4 de Kaggle en fp16, con LoRA de rango 64 (35,2 millones de parámetros entrenables, el 7,1 % del total) fusionado tras cada etapa.

El autor advierte explícitamente de que es un modelo de **investigación**: la forma del urdu es fluida (gramática y vocabulario correctos), pero el contenido factual suele ser inventado. El repositorio incluye, además de los pesos en safetensors, una exportación ONNX de 4 bits (solo pesos, bloque de 32) para Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen/Qwen2.5-0.5B) |
| Parametros totales | 0,5 mil millones (aproximado, segun el modelo base; cifra sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento empaqueta secuencias a 1024 tokens) |
| Tipos de cuantizacion | Exportacion ONNX de 4 bits (solo pesos, block size 32); fp16 durante entrenamiento |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) + ONNX (carpeta onnx/) |

## Arquitectura y entrenamiento

El modelo es un transformer *decoder-only* de la familia Qwen2, que hereda íntegramente la arquitectura de Qwen/Qwen2.5-0.5B (no se modifican capas, cabezas de atención ni vocabulario). No hay mezcla de expertos ni arquitecturas híbridas SSM. El repo pesa 3,0 GB y expone los pesos en safetensors, además de un export ONNX de 4 bits destinado a ejecutar el modelo en navegador mediante Transformers.js.

El entrenamiento consta de dos etapas con LoRA (r=64, alpha=128, dropout 0,05) sobre las siete proyecciones de atención y MLP, con los adaptadores fusionados al terminar cada fase para obtener un modelo convencional de transformers:

| | Preentrenamiento continuado | Fine-tuning supervisado |
|---|---|---|
| Datos | 15 M tokens, 70 % urdu / 30 % ingles, empaquetado a 1024 | 29,5 k ejemplos, aprox. mitad en urdu |
| Pasos | 459 (1 epoch) | 1844 (2 epochs) |
| Learning rate | 2e-4, coseno | 1e-4, coseno |
| Batch efectivo | 32 secuencias | 32 ejemplos |

El corpus de preentrenamiento en urdu es un *web crawl* limpiado y deduplicado de una asignatura anterior y **no se ha publicado**. El SFT usa `large-traversaal/urdu-instruct`, la parte urdu de `CohereLabs/aya_dataset` y `yahma/alpaca-cleaned` para el inglés. El adaptador de la fase 1 se publica por separado como `qwen2.5-0.5b-urdu-cpt`.

## Capacidades

- Generación de texto conversacional en urdu e inglés, imitando el estilo del idioma del usuario (98 % de respuestas en el idioma correcto según la evaluación LLM-as-a-judge).
- Traducción urdu→inglés e inglés→urdu, con mejora notable respecto al modelo base en la dirección urdu→inglés (de 1,0 a 7,0 según la puntuación del juez).
- Resumen y respuesta a preguntas de tipo factual (aunque el rendimiento factual en urdu es débil, según el propio autor).
- Seguimiento de instrucciones en formato ChatML (roles `system`/`user`, etiqueta de fin `<|im_end|>`).
- Plantilla de chat nativa vía `apply_chat_template`.
- No dispone de *tool calling*, capacidades multimodales, razonamiento multi-paso especializado ni modo de razonamiento visible.
- Capacidad multilingüe limitada estrictamente a los idiomas entrenados (urdu e inglés); cualquier otro idioma cae fuera del alcance.

## Casos de uso

- **Estudio de adaptación a idiomas de bajos recursos**: es el uso principal. Permite comparar perplejidad y calidad de respuesta antes y después de *continued pretraining* + SFT (perplejidad en urdu de 13,39 en el modelo base a 6,45 aquí), en un setup reproducible en una sola T4.
- **Prueba de concepto de asistente bilingüe urdu/inglés en local**: se puede desplegar en una máquina sin GPU con llama.cpp/Ollama (tras convertirlo a GGUF) para demos de chatbot con instrucciones del tipo "responde en el mismo idioma que el usuario".
- **Traducción y parafraseo urdu→inglés en pipelines de baja latencia**: la dirección urdu→inglés es la capacidad que más mejora (puntuación 7,0 frente a 1,0 del modelo base), adecuada para experimentos de preprocesamiento de texto urdu en tareas académicas.
- **Generación de datos sintéticos en urdu para entrenamiento de modelos mayores**: por su tamaño, puede usarse como generador barato de borradores o pares de pregunta-respuesta que después filtran modelos mayores.
- **Evaluación con Transformers.js en el navegador**: la exportación ONNX de 4 bits permite probar un modelo bilingüe urdu/inglés íntegramente en cliente (la demo Space oficial lo hace así), útil para prototipos de interfaz web sin backend.
- **Ablación de técnicas LoRA**: al estar disponibles por separado el adaptador de preentrenamiento continuado y el modelo final, sirve como material docente para medir el efecto de CPT frente a SFT solo (4,23 vs 4,30 en la evaluación con juez).
- **Análisis de fallos de alineación en modelos pequeños**: el problema conocido de tokens basura al final de la respuesta (por el embedding de `<|im_end|>` poco entrenado) es un caso de estudio útil sobre congelación de embeddings en LoRA.

## Benchmarks y rendimiento

Los únicos datos publicados son perplejidad y evaluación con juez LLM (Gemini, 60 prompts: QA, resumen y traducción en ambos idiomas, puntuación 1–10).

**Perplejidad en texto retenido (menor es mejor):**

| Modelo | Urdu | Ingles |
|---|---|---|
| Qwen2.5-0.5B (base) | 13,39 | 13,04 |
| Qwen2.5-0.5B-Instruct | 14,37 | 13,60 |
| SFT solo (sin preentrenamiento continuado) | 9,65 | 13,92 |
| **Este modelo** | **6,45** | **12,71** |

**LLM-as-a-judge (puntuacion 1–10):**

| Modelo | Global | Prompts en urdu | Prompts en ingles | Respuestas en el idioma correcto |
|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 3,48 | 1,93 | 5,03 | 70 % |
| Qwen2.5-0.5B-Instruct | 3,35 | 1,13 | 5,57 | 82 % |
| SFT solo | 4,23 | 4,33 | 4,13 | 97 % |
| **Este modelo** | **4,30** | 3,83 | 4,77 | **98 %** |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- **VRAM en inferencia**: con 0,5 mil millones de parámetros, en fp16 serían aproximadamente 1 GB de pesos (más overhead de activaciones), y en 4 bits menos de 500 MB.
- **GPU**: entrenado en una sola Kaggle T4 (16 GB) en fp16; para inferencia basta cualquier GPU consumer reciente (RTX 3060, 4060, 4090) y también CPU.
- **Cabe en GPU consumer**: sí, con amplio margen, y también en memoria de móviles/navegador en la versión ONNX 4 bits.
- **Opciones de despliegue**: transformers, transformers.js (export ONNX incluido y Space oficial), llama.cpp/Ollama tras conversión a GGUF, y cualquier servidor compatible con TGI (`text-generation-inference` y `endpoints_compatible` figuran en los tags).
- **Latencia y throughput**: no se han publicado mediciones en la información disponible.
- **Calidad de cuantización**: el autor advierte de que la cuantización 4 bits cambia respuestas en un modelo tan pequeño (su traducción al urdu de "Knowledge is power" es incorrecta en 4 bits y correcta en precisión completa). Para evaluar, usar safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento relevante |
|---|---|---|---|---|---|
| **Este modelo** (Qwen2.5-0.5B Urdu-EN Chat) | 0,5 B | No disponible | Apache 2.0 | Bilingüe urdu/inglés via LoRA (CPT + SFT) | Perplejidad urdu 6,45; juez LLM 4,30 / 98 % idioma correcto |
| Qwen/Qwen2.5-0.5B | 0,5 B | No disponible | Apache 2.0 | Base monolingüe predominantemente inglés | Perplejidad urdu 13,39; juez LLM 3,48 / 70 % idioma correcto |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | No disponible | Apache 2.0 | Instruct generalista multilingüe oficial | Perplejidad urdu 14,37; juez LLM 3,35 / 82 % idioma correcto |
| `qwen2.5-0.5b-urdu-cpt` (mismo autor) | 0,5 B | No disponible | Apache 2.0 | Solo preentrenamiento continuado | No disponible como modelo de chat |

La comparación directa con otros modelos específicos de urdu de tamaño similar (por ejemplo, adaptaciones de Gemma o Llama a 0,5–3 B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Alucinación factual elevada, especialmente en urdu**: el autor documenta que el modelo respondió con una ciudad incorrecta a la pregunta por la capital de Pakistán en urdu, mientras acertaba en inglés. No debe usarse como fuente de respuestas fácticas.
- **Tokens basura al final de las respuestas**: el embedding de `<|im_end|>` del modelo base está poco entrenado y el LoRA congela los embeddings, por lo que tras terminar una respuesta el modelo puede emitir caracteres coreanos, chinos, tailandeses, `U+FFFD` o cadenas como `FilterWhere` en lugar de detenerse. El oil recomendado es cortar la salida en el primer token de ese tipo o usar la `StoppingCriteria` del repositorio (`src/utils/clean_output.py`).
- **Cuantización 4 bits**: modifica respuestas en un modelo de este tamaño; solo usar safetensors para medir o evaluar.
- **Cobertura de idiomas**: solo urdu e inglés. No hay garantía de comportamiento fuera de esos dos idiomas.
- **Transferencia de conocimiento limitada**: 15 M tokens de preentrenamiento continuado enseñan forma del idioma, pero no conocimiento nuevo; el modelo transfiere poco conocimiento del inglés al urdu.
- **Licencia y datos**: los pesos son Apache 2.0, pero los datasets de entrenamiento conservan sus propias licencias y el corpus de preentrenamiento en urdu no se ha publicado, por lo que la reproducibilidad exacta no es completa.
- **Estado del proyecto**: es un trabajo universitario de fin de semestre, con 135 descargas y 0 likes en el momento de redactar; no hay mantenimiento ni garantía declarada.
- **Uso comercial**: aunque la licencia Apache 2.0 lo permitiría, el bajo rendimiento factual lo desaconseja para producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Checkpoint de preentrenamiento continuado: https://huggingface.co/tuahashaikh/qwen2.5-0.5b-urdu-cpt
- Demo Space: https://huggingface.co/spaces/tuahashaikh/urdu-english-chat
- Repositorio de codigo, informe y salidas de evaluacion: https://github.com/TUAHASHAIKH/LLM-project
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Datasets: https://huggingface.co/datasets/large-traversaal/urdu-instruct · https://huggingface.co/datasets/CohereLabs/aya_dataset · https://huggingface.co/datasets/yahma/alpaca-cleaned
