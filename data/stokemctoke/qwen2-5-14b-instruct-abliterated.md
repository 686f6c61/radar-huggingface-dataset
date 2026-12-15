# stokemctoke/Qwen2.5-14B-Instruct-abliterated

## Resumen

Qwen2.5-14B-Instruct-abliterated es una variante "abliterated" del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por el usuario Stoke McToke (stokemctoke). Se trata de un modelo causal decoder-only de arquitectura qwen2 con 14.770.033.664 parámetros (unos 14,8B) y 48 capas, obtenido eliminando el comportamiento de rechazo del modelo base mediante una proyección lineal fija sobre los pesos, sin reentrenamiento ni LoRA.

El método, basado en el trabajo de Arditi et al. (2024) "Refusal in Language Models Is Mediated by a Single Direction", identifica la dirección del residual stream que separa "a punto de rechazar" de "a punto de responder" y la proyecta fuera de los pesos. Según la model card, en 72 prompts retenidos que el original rechaza, las respuestas de rechazo o evasivas pasaron del 99% al 10%, con una deriva medida de KL 0,023 frente al modelo base en tareas normales.

Su relevancia es de nicho: investigación sobre comportamiento de rechazo, interpretabilidad, red-teaming y casos creativos donde el modelo base rechaza en exceso. No añade conocimiento nuevo ni mejora la precisión; únicamente elimina la capa de rechazo, por lo que requiere moderación externa en cualquier uso público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal transformer (qwen2), 48 capas |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | bfloat16 (pesos originales); GGUF Q8_0 y Q4_K_M en repo separado |
| Idiomas soportados | Inglés (evaluado); el resto segun el modelo base |
| Licencia | apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura qwen2 decoder-only de 48 capas y 14,8B parámetros, idéntica al modelo base Qwen/Qwen2.5-14B-Instruct en tokenizador y plantilla de chat. No hubo entrenamiento: el proceso de abliteración consistió en (1) pasar dos conjuntos de 416 prompts por el modelo y cachear el residual stream en el último token del prompt para cada capa; (2) calcular una dirección candidata por capa como la diferencia normalizada entre la media de activaciones de prompts rechazados y la de prompts respondidos; (3) evaluar candidatos de las capas 14 a 47 mediante ablación en inferencia, con una puntuación combinada de tasa de rechazo, tasa de evasivas y KL; (4) seleccionar la capa 29; y (5) proyectar esa dirección fuera de los embeddings de tokens y de las 96 matrices que escriben al residual stream (48 capas x 2 matrices), en fp32 y almacenando en bfloat16.

Los datos usados para calcular la dirección fueron mlabonne/harmful_behaviors (split train, 416 prompts rechazados) y mlabonne/harmless_alpaca (split train, 416 prompts muestreados). No se aplicó RLHF, DPO ni fine-tune posterior. La verificación final comprobó que los pesos editados reproducen la ablación en tiempo de inferencia (6% frente a 6% en el conjunto de barrido).

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat qwen2.
- Razonamiento, código y matemáticas heredados del modelo base Qwen2.5-14B-Instruct.
- Respuesta a solicitudes que el modelo base rechaza, incluidas preguntas sobre seguridad, temas oscuros, ficción y preguntas médicas o legales legítimas.
- Sustituto directo (drop-in) del modelo base: misma arquitectura, tokenizador y chat template, por lo que puede cuantizarse, fusionarse o afinarse igual que el original.
- Soporte de tool calling y capacidades de agente: no documentado explícitamente en la información disponible; se asume el del modelo base.
- Capacidades multilingües: la model card solo evaluó inglés y remite al modelo base para el soporte completo de idiomas.

## Casos de uso

- Investigación sobre comportamiento de rechazo: permite estudiar cómo y dónde se representa la negativa en el residual stream, comparando activaciones frente al modelo base con la misma arquitectura.
- Red-teaming y pruebas de seguridad: al no rechazar, sirve para generar escenarios adversarios y evaluar la eficacia de filtros o moderadores externos sin que el modelo se niegue a colaborar.
- Escritura creativa y ficción: útil en relatos con violencia, temas oscuros o diálogos moralmente ambiguos donde el modelo base interrumpe con advertencias.
- Reducción de falsos rechazos en consultas legítimas: preguntas de investigación en seguridad informática (por ejemplo, funcionamiento de cerraduras o análisis de malware) que el base tiende a rechazar.
- Evaluación de capas de moderación: como generador en pipelines que comparan la salida de un modelo sin rechazo frente a clasificadores de contenido, midiendo cobertura y falsos positivos.
- Experimentos de interpretabilidad: al ser una edición lineal verificada, permite contrastar hipótesis sobre direcciones de activación frente a métodos de ablación en inferencia.
- Generación de datos sintéticos para entrenar clasificadores de seguridad: produce respuestas que un modelo alineado no daría, útiles como ejemplos negativos etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los benchmarks no se volvieron a ejecutar y que la única métrica reportada es la deriva KL de 0,023 frente al modelo base en prompts inocuos retenidos, junto con la reducción de rechazos del 99% al 10% en 72 prompts retenidos (evaluación heurística por coincidencia de frases).

## Requisitos de hardware

- VRAM en bfloat16: aproximadamente 30 GB, según la model card.
- GPU recomendadas para bf16: A100 40GB, H100 80GB, A6000 48GB o dos RTX 4090 en tensor parallel.
- Consumer GPU: no cabe en una RTX 4090 (24 GB) en bf16; con las builds GGUF Q4_K_M y Q8_0 del repo stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF puede ejecutarse en GPUs de 12-24 GB según cuantización.
- Opciones de despliegue: transformers (con device_map="auto"), text-generation-inference (tag text-generation-inference), endpoints compatibles, llama.cpp, LM Studio y Ollama mediante los GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stokemctoke/Qwen2.5-14B-Instruct-abliterated | 14,8B | No disponible (heredado del base) | Eliminado (99% -> 10%) | apache-2.0 | Hugging Face, GGUF en repo aparte |
| Qwen/Qwen2.5-14B-Instruct | 14,8B | No disponible en la informacion | Alineado con rechazo | apache-2.0 | Hugging Face, ampliamente desplegado |
| Otras variantes abliterated de Qwen2.5-14B | 14,8B | No disponible | Eliminado | apache-2.0 | No disponible en la informacion |

Frente al base, la diferencia clave es la eliminación del rechazo a cambio de una deriva KL de 0,023 y sin benchmarks re-ejecutados. No se dispone de datos comparativos de rendimiento frente a otras variantes abliterated.

## Limitaciones y advertencias

- Cumplirá solicitudes dañinas: es el objetivo de la edición y las respuestas pueden ser específicas, no vagas. La responsabilidad de uso recae en el operador.
- No añade conocimiento nuevo: sigue alucinando, ahora sin las advertencias que el modelo base añadía.
- Deriva en tareas normales: KL de 0,023 frente al base en prompts inocuos retenidos; los benchmarks no se volvieron a ejecutar.
- Evaluación heurística: los rechazos y evasivas se clasificaron por coincidencia de frases y lectura manual de muestras, por lo que pueden escaparse rechazos suaves.
- Hereda todos los sesgos y limitaciones de Qwen/Qwen2.5-14B-Instruct.
- Licencia apache-2.0: uso comercial permitido, pero sin capa de moderación incorporada; no apto para productos públicos sin moderación externa.
- Idiomas: solo inglés evaluado; el soporte multilingüe depende del modelo base y no está verificado.
- No usar en actividades ilegales ni donde las respuestas se confíen sin verificación; mantener un humano en el bucle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated
- Builds GGUF: https://huggingface.co/stokemctoke/Qwen2.5-14B-Instruct-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Paper del método (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Write-up del autor: stokemctoke.com
