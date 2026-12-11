# sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-GGUF

## Resumen

GemDistill es un ajuste fino supervisado (SFT) en japonés del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva de `Qwen/Qwen4-35B-A3B`. Lo desarrolla el usuario de Hugging Face sbdn1234 y se distribuye como una compilación de pesos en formato GGUF (F16, Q8_0 y Q4_K_M) para su uso con llama.cpp. El objetivo declarado es triple: eliminar la fuga de caracteres chinos simplificados en las respuestas en japonés, forzar que la traza de razonamiento se produzca en japonés y mejorar la precisión en la llamada a herramientas.

Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 56.376.690.560 parámetros totales según los pesos en safetensors, lo que contradice parcialmente la nomenclatura "35B-A3B" del nombre (que sugiere 35.000 millones totales y 3.000 millones activos). El modelo conserva las capacidades del modelo base, incluidas la ausencia de censura y un proyector de visión incluido en el repositorio (`mmproj-BF16.gguf`), aunque la entrada de imagen no ha sido validada tras el entrenamiento.

El entrenamiento se realizó en tres etapas sobre aproximadamente 30.000 ejemplos nuevos generados íntegramente por un modelo profesor (Gemma 4 31B), sin reutilizar conjuntos de datos públicos. Es relevante ahora porque documenta un caso práctico de destilación y ajuste de idioma sobre un MoE grande, con evaluación interna detallada y con una advertencia técnica importante: las versiones cuantizadas Q8_0 y Q4_K_M degradan la traza de razonamiento al inglés, por lo que solo la versión F16 mantiene el razonamiento en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención lineal; arquitectura llama.cpp `qwen4exp` |
| Parametros totales | 56.376.690.560 (según safetensors); el nombre comercial indica "35B-A3B" |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); entrenamiento con expertos en INT4 simétrico group=128 |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M) y adaptador LoRA separado |

## Arquitectura y entrenamiento

El modelo parte de un transformer con mezcla de expertos que incorpora atención lineal (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) y un experto compartido (`shared_expert`). El ajuste se realizó mediante LoRA de rango 16, alpha 32 y dropout 0, aplicado sobre las proyecciones q/k/v/o, las proyecciones de la atención lineal y las capas gate/up/down del experto compartido, manteniendo congelados los expertos enrutados, el router y la tabla de n-gramas. Durante el entrenamiento, los pesos de los expertos se mantuvieron en una cuantización INT4 propia (grupo 128, simétrica) y el resto en BF16; el adaptador final se fusionó con los pesos BF16 para producir el modelo publicado.

El proceso constó de tres etapas con datos generados por Gemma 4 31B (`google/gemma-4-31B-it-qat-w4a16-ct`). La primera etapa (29.994 ejemplos de japonés: conversación diaria, multiturno, keigo, redacción, lectura, resumen y traducción) usó tasa de aprendizaje 2e-5, cosine y warmup 50, durante 1.855 pasos con batch efectivo 16 y longitud máxima 1024. La segunda etapa (5.427 ejemplos, incluidos 1.016 problemas con traza de razonamiento en japonés, 564 tareas de razonamiento en japonés con contexto en inglés y 349 de llamada a herramientas) continuó desde el adaptador anterior con tasa 1e-5 y 339 pasos; las trazas se generaron por racionalización posterior estilo STaR (el profesor escribe la inferencia a partir de la respuesta). La tercera etapa (5.752 ejemplos) regeneró las trazas con la misma configuración de inferencia usada en evaluación, lo que corrigió la causa principal de que el razonamiento permaneciera en inglés, y añadió 47 ejemplos nuevos de herramientas revisados manualmente.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con especial atención a la calidad del japonés (eliminación de caracteres simplificados y uso correcto de keigo).
- Traza de razonamiento en japonés (etiquetas think), verificada en la versión F16; en Q8_0 y Q4_K_M la traza revierte al inglés.
- Llamada a herramientas (tool calling / function calling), con precisión reportada de 9/10 en la comprobación interna de la tercera etapa.
- Razonamiento multiturno y tareas de lectura, resumen, redacción y traducción.
- Capacidad de visión heredada del modelo base mediante el proyector `mmproj-BF16.gguf`, aunque no validada tras el ajuste.
- Capacidad multilingüe limitada a japonés e inglés según la model card.
- Modo sin censura heredado del modelo base `OpenUncensored`.

## Casos de uso

- Atención al cliente en japonés: el modelo gestiona conversaciones multiturno y mantiene el registro keigo, lo que lo hace adecuado para respuestas automatizadas en entornos japoneses donde la fuga de caracteres chinos simplificados sería un defecto visible.
- Generación de correos y comunicaciones formales en japonés: los ejemplos de entrenamiento incluyen redacción y keigo, y la evaluación interna confirma que las respuestas mantienen el idioma y contienen los pares clave-valor solicitados (10/10 en la comprobación).
- Asistentes con llamada a herramientas en flujos japoneses: la tercera etapa corrige errores sistemáticos como confundir una petición de envío de correo con una consulta de calendario, por lo que encaja en agentes que deban elegir la herramienta correcta a partir de instrucciones en japonés.
- Resumen y análisis de documentos en japonés: el modelo conserva las capacidades de lectura y resumen del base y puede procesar textos largos, aunque la longitud de contexto no está documentada.
- Traducción japonés-inglés en pipelines internos: ambos idiomas están soportados y el ajuste refuerza la coherencia del japonés de salida.
- Investigación sobre destilación y ajuste de idioma: el repositorio documenta con detalle el proceso de tres etapas, las métricas de holdout y los fallos detectados, lo que lo convierte en un caso de estudio útil para quien quiera replicar técnicas de racionalización STaR sobre un MoE.
- Experimentación con modelos sin censura en japonés: para investigadores que necesiten estudiar el comportamiento de modelos no filtrados en ese idioma, con la advertencia de que la seguridad de salida no está garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente evaluaciones internas sobre un holdout de 299 ejemplos y una comprobación puntual de razonamiento de 60 ejemplos:

| Métrica (holdout 299, sin razonamiento) | Antes | Etapa 1 | Etapa 2 | Etapa 3 (modelo final) |
|---|---|---|---|---|
| Caracteres simplificados totales | 70 | 1 | 0 | 1 |
| Respuestas con caracteres simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Respuestas tipo rechazo | 0 | 0 | 0 | 0 |
| Bucles de repetición | 0 | 3 | 2 | 3 |
| Caracteres totales | 72.308 | 92.935 | 80.836 | 99.717 |

| Métrica (comprobación de razonamiento, 60 ejemplos) | Etapa 1 | Etapa 2 | Etapa 3 (modelo final) |
|---|---|---|---|
| Bloque de razonamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento predominantemente en inglés | 49 | 49 | 4 (no centrado en japonés) |
| Acierto en tareas de capacidad (razonamiento on / off) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta válida | 8/10 | 8/10 | 9/10 |
| Respuesta en japonés con pares clave-valor | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- VRAM estimada: la versión F16 ocupa aproximadamente 113 GB, por lo que requiere múltiples GPU o memoria unificada de gran capacidad. Las versiones Q8_0 y Q4_K_M reducen el tamaño, pero la model card las desaconseja porque la traza de razonamiento pasa al inglés.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, la F16 exige configuraciones multi-GPU de clase A100/H100 o equivalentes.
- GPU de consumo: no cabe en tarjetas consumer convencionales en F16. En máquinas con 16 GB de memoria se recomienda usar un motor con streaming desde SSD.
- Opciones de despliegue: llama.cpp (arquitectura `qwen4exp`), con `llama-cli` verificado para carga y generación. También se incluye un proyector de visión `mmproj-BF16.gguf`. Otros motores (vLLM, TGI, Ollama) no están documentados para este modelo.
- Latencia y throughput: no disponibles.
- Ajustes de inferencia recomendados: repetition penalty de 1,05 a 1,1 y presencia de instrucción explícita en el system prompt para responder solo en japonés.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| GemDistill (este modelo) | 56.376.690.560 | no disponible | ja, en | Apache-2.0 | GGUF (F16, Q8_0, Q4_K_M) + LoRA | Ajuste japonés con razonamiento en japonés solo en F16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | safetensors / GGUF | Modelo base sin ajuste japonés; sin las mejoras de idioma |
| Qwen/Qwen4-35B-A3B | ~35B (según nombre) | no disponible | no disponible | Apache-2.0 | safetensors | Modelo original de Qwen; referencia de partida |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Bucles de repetición: persisten en 3 de 299 ejemplos del holdout (repetición de "towards" en correos de keigo y de "もし" en otros casos); se mitigan con repetition penalty, pero no se eliminan por completo.
- Caracteres simplificados residuales: queda un carácter ("过") en una respuesta conversacional.
- Razonamiento en inglés en contextos con muchos términos técnicos: si el contexto incluye definiciones de herramientas o registros en inglés, la traza puede virar al inglés.
- Sensibilidad a la cuantización: Q4_K_M y Q8_0 hacen que el razonamiento pase al inglés; solo F16 conserva el razonamiento en japonés. Esto limita seriamente el despliegue en hardware modesto.
- Evaluación limitada: las métricas provienen de un holdout interno de 299 ejemplos y una comprobación de 60, sin benchmarks a gran escala ni evaluación humana de fluidez.
- Visión no validada: el proyector `mmproj-BF16.gguf` proviene del modelo base y no se ha probado con el ajuste.
- Herencia del modelo base sin censura: los outputs pueden ser inapropiados o inexactos; no hay garantía de seguridad ni de corrección factual.
- Riesgo de alucinación: no evaluado en la información disponible, pero inherente a los modelos generativos de este tamaño.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el desarrollador no ofrece garantías sobre exactitud ni seguridad, y el modelo base incorpora modificaciones de terceros que conviene revisar antes de un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-GGUF
- Adaptador LoRA: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-Adapter
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor: https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
