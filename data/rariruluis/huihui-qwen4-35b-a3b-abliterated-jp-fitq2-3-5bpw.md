# rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw es una cuantización en formato FITQ 2.0 (3,5 bits por peso) del modelo Huihui-Qwen4-35B-A3B-abliterated, sobre el que el autor, rariruluis, ha aplicado un ajuste fino adicional orientado al japonés. El modelo base es un MoE de Qwen4 con 35B parámetros totales y 3B activos por token, en una variante "abliterated" que elimina las capas de rechazo del modelo original. El resultado conserva capacidades de texto e imagen (pipeline image-text-to-text) y está orientado a conversación en japonés e inglés.

La relevancia de esta ficha es doble: por un lado, muestra el estado del arte en cuantización post-entrenamiento extrema (3,5 bpw con evaluación de fidelidad frente al checkpoint BF16); por otro, documenta de forma transparente las diferencias entre revisiones (2.0.3 frente a 2.0.4) y las limitaciones de reproducibilidad del ajuste fino. La licencia Apache 2.0 facilita su uso comercial, aunque el propio autor advierte de que no ha ejecutado el checkpoint en un runtime de inferencia estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mezcla de expertos) con bloque MTP y tabla Engram en host |
| Parametros totales | 35B nominales; 26.208.762.807 según metadatos del Hub |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bits por peso (pesos de texto en GPU: 14,986 GiB); tabla Engram en BF16 exacto (38,148 GiB) en host; encoder de visión en BF16 exacto (0,893 GB); cabeza de salida en plain8; MTP en fq6 con mezclador final exacto |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `fitq_manifest.json` + 18 shards safetensors (formato FITQ 2.0) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4 con 35B parámetros totales y 3B activos. Incluye un bloque MTP (multi-token prediction) y una tabla Engram que se lee en el host en lugar de cargarse en la GPU. La cuantización FITQ 2.0 asigna anchuras variables por tensor: los pesos de texto ocupan 14,986 GiB en GPU a 3,5 bits por peso, mientras que la tabla Engram se almacena en BF16 exacto (38,148 GiB) y el encoder de visión también en BF16 exacto (0,893 GB). Soporta paralelismo de tensores nativo con TP=1, 2 y 4. La revisión 2.0.4 almacena exactamente las dos matrices de mezcla del mixer final del bloque MTP (`input_mix_weight_down` e `input_mix_weight_up`) en lugar de a 6 bits.

El punto de partida es el checkpoint BF16 de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, al que se aplicó un ajuste fino en japonés y se cuantizó directamente a FITQ 2.0. Los datasets empleados son CohereForAI/aya_dataset, OpenAssistant/oasst1, SkelterLabsInc/JaQuAD y kunishou/databricks-dolly-15k-ja. Según la model card, el ajuste fino reduce la perplejidad en japonés de 16,2739 a 9,8954 sobre 84 ejemplos, y en JSQuAD (128 artículos) de 12,5869 a 10,4648; la probabilidad de tokens con caracteres simplificados chinos pasa de 0,5159 % a 0,0000587 %. El autor advierte de que el checkpoint BF16 ajustado de la versión 1.0 no se conservó y que esta versión repite el ajuste con los mismos hiperparámetros sobre datos reconstruidos, por lo que las cifras no son idénticas a las de 1.0.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante un encoder de visión BF16 incluido.
- Razonamiento multi-turno y conversación con historial.
- Capacidades de codificación y matemáticas heredadas del modelo base Qwen4 MoE (no se aportan métricas específicas en la documentación).
- Etiquetas think heredadas del modelo base (la model card no detalla su comportamiento tras el ajuste fino).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Multilingüismo limitado a japonés e inglés según los metadatos del Hub.

## Casos de uso

- Atención al cliente en japonés: el modelo puede mantener conversaciones multi-turno en japonés con un ajuste fino específico que reduce la perplejidad en ese idioma (de 16,27 a 9,89 en la evaluación interna). Adecuado para despliegues con presupuesto de VRAM limitado gracias a sus 3B parámetros activos.
- Asistentes de escritura en japonés: la reducción de caracteres simplificados chinos (de 0,5159 % a 0,0000587 % en probabilidad de token) lo hace más fiable para generación de texto japonés que modelos base no ajustados, aunque persisten interferencias léxicas.
- Procesamiento de documentos con imágenes: el encoder de visión BF16 incluido permite extraer y razonar sobre texto en imágenes, útil en digitalización de formularios o facturas en japonés.
- Evaluación de calidad de cuantización: el formato FITQ 2.0 con manifiesto y 18 shards safetensors permite reproducir la verificación (`fitq verify`) y comparar fidelidad frente al checkpoint BF16; relevante para equipos que investigan cuantización extrema.
- Clasificación y respuesta a preguntas sobre noticias japonesas: el ajuste sobre JSQuAD y JaQuAD lo orienta a tareas de comprensión lectora en japonés, con perplejidad de 10,46 en JSQuAD.
- Despliegue con paralelismo de tensores: el soporte nativo TP=1, 2 y 4 permite escalar la inferencia en nodos multi-GPU, útil en clústeres con A100 o H100.
- Modelo base para investigación en "abliteration": al proceder de una variante sin capas de rechazo, puede servir de punto de partida para estudiar el comportamiento de modelos sin alineamiento de seguridad, siempre con las cautelas oportunas.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización y de efecto del ajuste fino, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Evaluación | Huihui BF16 | Japonés BF16 | FITQ (según model card) |
|---|---:|---:|---:|
| Japonés, 84 ejemplos · PPL ↓ | 16,2739 | 9,8954 | no disponible |
| JSQuAD, 128 artículos · PPL ↓ | 12,5869 | 10,4648 | no disponible |
| Inglés, 20 ejemplos · PPL ↓ | 6,8840 | 5,8693 | no disponible |
| JCommonsenseQA · aciertos sobre 1.119 ↑ | 1.007 | 1.024 | no disponible |
| Probabilidad de token con carácter simplificado (japonés, 84 ejemplos) · % ↓ | 0,5159 | 0,0000587 | no disponible |
| KL forward medio (nats/token, FITQ 2.0.3) | — | — | 0,03909 |
| KL forward medio (nats/token, FITQ 2.0.4) | — | — | 0,03891 |

El autor indica que las métricas de tarea no se volvieron a medir sobre los pesos cuantizados. La perplejidad BF16 de referencia varió un 0,08 % entre las dos ejecuciones de conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de texto en GPU ocupan 14,986 GiB a 3,5 bpw; el encoder de visión añade 0,893 GB. La tabla Engram (38,148 GiB en BF16) se lee desde el host, por lo que se necesita memoria de sistema suficiente para almacenarla.
- GPU recomendadas: no disponible en la información proporcionada; el modelo no se ha ejecutado en un runtime de inferencia según el autor.
- Cabida en GPU de consumo: no disponible; con 14,986 GiB de pesos en GPU más overhead de activaciones y KV cache, no cabría en GPUs de 16 GB o menos, pero el dato no está confirmado.
- Opciones de despliegue: se requiere un runtime que lea carpetas FITQ 2.0 para Qwen4 MoE. El build de TensorFold fijado en la versión 1.0 apunta a FITQ 1.0 y no se ha comprobado con este formato. vLLM, llama.cpp, Ollama y TGI no se mencionan como compatibles.
- Latencia y throughput: no disponible.
- Paralelismo: soporte nativo TP=1, 2 y 4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw | 35B totales / 3B activos | no disponible | PPL japonés 9,8954 (BF16 ajustado) | Apache 2.0 | Hugging Face |
| rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw (FITQ 1.0) | 35B totales / 3B activos | no disponible | Cercano pero no idéntico al actual | Apache 2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (BF16) | 35B totales / 3B activos | no disponible | PPL japonés 16,2739; JCommonsenseQA 1.007/1.119 | Apache 2.0 | Hugging Face |
| Modelos comparables de otro autor | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor no ha ejecutado el checkpoint en un runtime de inferencia; solo ha pasado `fitq verify` y `fitq eval` con la implementación de referencia FITQ.
- Las métricas de tarea (JCommonsenseQA, perplejidades) no se han recalculado sobre los pesos cuantizados.
- La comparación directa entre la versión 1.0 y la 2.0 no es válida número a número: el checkpoint BF16 intermedio no se conservó y el ajuste fino se repitió sobre datos reconstruidos.
- Algunas interferencias léxicas del chino persisten en la generación en japonés (por ejemplo "知道した" o "声音") aunque la penalización solo actúa sobre caracteres simplificados.
- La evaluación de generación libre se basa en tres prompts, insuficiente para conclusiones sólidas; en uno de ellos, tras el ajuste, el modelo incumplió la restricción de longitud y omitió la frase final exigida.
- La variante "abliterated" elimina las capas de rechazo del modelo original, lo que aumenta el riesgo de generar contenido inapropiado o sensible; no debe desplegarse en aplicaciones públicas sin filtros adicionales.
- Idiomas soportados limitados a japonés e inglés; no hay validación para castellano u otros idiomas.
- No se documentan capacidades de tool calling ni de agentes; no deben asumirse en producción.
- El tamaño del repositorio (74,9 GB) y de la tabla Engram en host (38,148 GiB) requieren planificación de almacenamiento y memoria del sistema.
- No se dispone de datos sobre sesgos, riesgo de alucinación medido ni contexto máximo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw
- README en japonés: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/README_ja.md
- Archivos del repositorio: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/tree/main
- Liberación FITQ 1.0: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-3.5bpw
- Checkpoint BF16 base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Repositorio FITQ (commit fijado): https://github.com/Morrowmake/fitq/tree/96a9c26270c7af8ac18615ee94e4cc1f45f9fd1f
- Recibo de verificación: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/verification.txt
- Registro de entrenamiento: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ2-3.5bpw/blob/main/training.json
