# OrkhonAI/Tonyukuk-1

## Resumen

Tonyukuk-1 es un ajuste fino (fine-tune) del modelo Qwen4-35B-A3B desarrollado por OrkhonAI, orientado a mejorar la calidad de las respuestas en turco. El nombre homenajea a Bilge Tonyukuk, estadista del siglo VIII cuyas inscripciones forman parte del corpus epigráfico túrquico antiguo junto a las piedras del Orkhon. El modelo parte de una arquitectura Mixture-of-Experts (MoE) de Qwen, con 55.518.065.792 parámetros totales en pesos safetensors, y se distribuye principalmente en formato GGUF cuantizado para inferencia local.

El problema que aborda es concreto: el modelo base tiende a introducir palabras en inglés inesperadas y caracteres CJK en respuestas en turco. Tonyukuk-1 se entrena con 2.000 pares instrucción-respuesta en turco y 500 pares de replay en inglés para corregir estos comportamientos sin degradar capacidades generales. La relevancia actual reside en que demuestra un flujo de trabajo de ajuste fino ligero (LoRA de rango 16 sobre proyecciones de atención) aplicado a un modelo MoE grande y publicado con artefactos GGUF listos para llama.cpp, LM Studio y Ollama.

La model card es inusualmente rigurosa: documenta la revisión exacta del modelo base, el recuento de parámetros aprendidos (6.389.760), la comparación byte a byte de los tensores cuantizados y los intervalos de confianza de cada resultado de evaluación. El alcance declarado es exclusivamente texto de entrada y salida; las llamadas a herramientas y las entradas multimodales quedan fuera de lo evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), basada en Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el modelo base se denomina A3B, pero la model card no detalla el recuento activo) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye pesos, tokenizador y plantilla de chat Qwen); el modelo base en safetensors |
| Parametros entrenables (LoRA) | 6.389.760, rango 16 en 40 capas |
| Tamano del repo | 81,9 GB |
| Tamano en disco Q4_K_M | ~32,90 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, un transformer con mezcla de expertos y una tabla de embeddings n-gram grande que domina parte del peso en disco. El ajuste fino se realizó mediante LoRA sobre las proyecciones de atención, con rango 16 aplicado en 40 capas, acumulando la actualización en FP32 y aplicándola una sola vez sobre la base en BF16 con factor 24/16 (alpha 24 en inferencia frente a 32 en entrenamiento). Posteriormente se cuantizaron los pesos fusionados.

Los datos de entrenamiento consisten en 2.000 pares instrucción-respuesta en turco y 500 pares de replay en inglés (425 de prosa y 75 de código) durante 2.500 actualizaciones. La revisión base fijada es `849378c8db0d4537b7c6731738147378729d8920`. La verificación de integridad incluye una comparación byte a byte del Q4_K_M resultante frente al Q4_K_M original: los 70 tensores objetivo cambian y los otros 812 coinciden exactamente. La conversión omite la cabeza opcional de predicción multi-token del modelo base.

## Capacidades

- Generación de texto conversacional en turco e inglés, con especial atención a evitar anglicismos espurios y caracteres CJK.
- Respuestas directas con el modo de razonamiento desactivado (cabecera reasoning-off de Qwen y bloque de pensamiento vacío).
- Modo de razonamiento activable mediante la plantilla de chat Qwen (etiquetas think), aunque la evaluación publicada se centra en respuestas directas.
- Retención de capacidad de generación de código en Python (verificada con HumanEval de una sola pasada).
- Razonamiento de sentido común multilingüe evaluado con XCOPA en turco.
- Conocimiento factual y académico en turco evaluado con TurkishMMLU.
- No se declara soporte evaluado de tool calling ni de entradas multimodales; quedan fuera del alcance probado.

## Casos de uso

- Asistentes conversacionales en turco para atención al cliente: el ajuste reduce la aparición de palabras en inglés y caracteres CJK no deseados, lo que mejora la coherencia de respuestas en conversaciones multi-turno con la plantilla de chat Qwen.
- Generación de contenido editorial en turco: redacción de artículos, resúmenes y respuestas de FAQ donde la pureza lingüística es crítica y se quiere evitar la mezcla de idiomas del modelo base.
- Despliegue local en estaciones de trabajo: con Q4_K_M (~32,9 GB) puede ejecutarse en llama.cpp, LM Studio u Ollama en máquinas con suficiente memoria, sin depender de API externa.
- Evaluación comparativa de ajustes finos: el repositorio incluye `results.json` y `chart-data.json` con cada resultado registrado, intervalos y diferencias pareadas, útil como referencia metodológica para investigadores.
- Traducción y adaptación de documentación técnica del inglés al turco: el replay en inglés preserva la comprensión del idioma fuente mientras el ajuste mejora la salida en turco.
- Prototipado de pipelines de generación de código en Python con requisitos de licencia permisiva: Apache 2.0 permite uso comercial y la retención en HumanEval (149/164) es cercana a la del base.
- Investigación sobre mitigación de mezcla de idiomas en modelos MoE: el caso documenta el efecto de un LoRA pequeño sobre un modelo grande con métricas de diccionario y detección de CJK.

## Benchmarks y rendimiento

Resultados publicados en la model card (Q4_K_M para Qwen y Tonyukuk; UD-Q4_K_M para Inkling 2 Mini):

| Benchmark | Tonyukuk-1 | Qwen4-35B-A3B (stock) | Inkling 2 Mini |
|---|---|---|---|
| Palabras desconocidas de diccionario (turco, 100 prompts) | 58 / 16.926 | 218 / 22.025 | 26 / 11.577 |
| Respuestas con caracteres CJK (de 100) | 0 (IC 95% superior 3,70%) | 11 | 0 (IC 95% superior 3,70%) |
| XCOPA turco | 142/150 | 134/150 (dif. +5,33 pp; IC +1,33 a +9,33) | no disponible |
| TurkishMMLU | 119/180 | no disponible | 131/180 |
| HumanEval (Python) | 149/164 | 152/164 (dif. −1,83 pp; IC −5,49 a +1,83) | no disponible |

La model card advierte que los intervalos cubren cada contraste por separado sin ajuste por comparaciones múltiples (12 contrastes registrados), que los resultados de opción múltiple usan subconjuntos fijos y que las puntuaciones de adaptadores previos no establecen puntuaciones standalone. En pruebas de consistencia de siguiente token sobre ocho prefijos fijos, el Q4_K_M standalone y el stock con adaptador coincidieron en 7/8 sondas Metal y 8/8 CPU.

## Requisitos de hardware

- VRAM/memoria estimada: ~32,90 GB para Q4_K_M (incluye la tabla de embeddings n-gram grande); el Q8_0 requiere aproximadamente el doble de espacio que Q4, aunque la model card no publica su tamaño exacto.
- GPU recomendadas: no especificadas en la model card; por footprint, una A100 40 GB o H100 encajan en Q4_K_M. En consumer, una RTX 4090 (24 GB) no basta para Q4_K_M completo; haría falta una GPU con 32 GB o más, o bien descarga parcial a CPU.
- Caben en consumer GPU solo con cuantizaciones más agresivas o con offloading parcial; la model card no documenta variantes por debajo de Q4_K_M.
- Opciones de despliegue verificadas: llama.cpp (build con soporte Qwen4), LM Studio (runtime llama.cpp 2.86.0, llmster 0.1.4-1) y Ollama 0.40.21. Ejemplo: `llama-server -m ./Tonyukuk-1-v0.1-Q4_K_M.gguf -c 8192 -np 1`.
- Latencia y throughput: no disponibles; las pruebas documentadas son de carga e importación en CPU, no mediciones de rendimiento.
- Verificación de integridad: `sha256sum -c SHA256SUMS` sobre la carpeta completa o comparación SHA-256 individual por artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tonyukuk-1 | 55.518.065.792 totales (MoE) | no disponible (ejemplos a 8.192) | Apache 2.0 | GGUF Q4_K_M, Q8_0 | Fine-tune turco de Qwen4-35B-A3B; ~32,90 GB en Q4_K_M |
| Qwen4-35B-A3B | 55.518.065.792 totales (MoE) | no disponible | no disponible en la informacion | safetensors, GGUF | Modelo base; mejor HumanEval (152/164) y más anglicismos/CJK en turco |
| Inkling 2 Mini | 26,4B totales, 3,4B activos, 5,4B efectivos por token (tres pasadas de bucle) | no disponible | no disponible en la informacion | GGUF UD-Q4_K_M (16,61 GB) | Mejor TurkishMMLU (131/180) y menos palabras desconocidas; footprint menor |

La model card advierte que las diferencias de tamaño, tokenizador y receta de cuantización afectan la interpretación, y que Inkling conserva sus pasadas recurrentes internas en decodificación de respuesta directa.

## Limitaciones y advertencias

- El alcance evaluado es solo texto; tool calling y entradas multimodales no están probados.
- La evaluación se centra en respuestas directas con razonamiento desactivado; el rendimiento en modo de razonamiento no está documentado.
- El panel de 100 prompts turcos se usó previamente para seleccionar la fuerza del adaptador, por lo que no es una muestra completamente independiente.
- Las banderas de diccionario dependen de la cobertura ortográfica y la longitud de respuesta; no miden exactitud factual.
- Los intervalos de confianza cubren cada contraste por separado sin corrección por comparaciones múltiples.
- La cuantización posterior a la fusión puede alterar tokens posteriores aunque la primera predicción coincida.
- No se deben cargar adaptadores adicionales: aplicar el adaptador original duplicaría la actualización.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks no incluyen pruebas de veracidad factual.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener sus propios términos que conviene revisar.
- El tamaño en disco (~32,90 GB en Q4_K_M) limita el despliegue en GPUs consumer de 24 GB sin offloading.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrkhonAI/Tonyukuk-1
- Organización Orkhon: https://orkhon.ai/
- Modelo base Qwen4-35B-A3B (revisión fijada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Modelo Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Inkling 2 Mini: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
