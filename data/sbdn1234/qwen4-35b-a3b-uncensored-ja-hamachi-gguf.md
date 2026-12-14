# sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-GGUF

## Resumen

GemDistill es un ajuste fino supervisado (SFT) en japonés del modelo `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez deriva del `Qwen/Qwen4-35B-A3B` con licencia Apache-2.0. Lo desarrolla el usuario `sbdn1234` y su objetivo es triple: eliminar la contaminación de caracteres chinos simplificados en las respuestas en japonés, hacer que la traza de razonamiento se produzca en japonés y mejorar la precisión del uso de herramientas (tool calling). El resultado se distribuye como builds GGUF fusionados para llama.cpp.

El entrenamiento se realizó en tres etapas sobre aproximadamente 30.000 ejemplos en japonés generados íntegramente de forma sintética, usando Gemma 4 31B como modelo profesor. La arquitectura de partida es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, aunque el autor advierte que la arquitectura interna (`qwen4exp`) es sensible al error de cuantización: las versiones Q4_K_M y Q8_0 revierten la traza de razonamiento al inglés, por lo que el F16 es la única variante que preserva el razonamiento en japonés.

El modelo es relevante para quienes necesitan un asistente conversacional en japonés con razonamiento explícito y capacidad de invocar herramientas, sobre una base sin censura. El repositorio ocupa 209,8 GB e incluye los pesos F16, Q8_0 y Q4_K_M, además de un proyector de visión `mmproj-BF16.gguf` sin modificar por el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador en llama.cpp: `qwen4exp`) |
| Parámetros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parámetros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, Q8_0, Q4_K_M); adaptador LoRA en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de un transformer con mezcla de expertos. El ajuste se realizó mediante LoRA (rango 16, alpha 32, dropout 0) sobre los pesos de atención (`q/k/v/o_proj`, `in_proj_qkv`, `in_proj_z`, `out_proj`) y sobre las proyecciones `gate/up/down` del experto compartido. Los expertos enrutados, el router y la tabla n-gram permanecieron congelados. Durante el entrenamiento, los pesos de los expertos se mantuvieron en una cuantización INT4 propia (grupo 128, simétrica) y el resto en BF16; el adaptador final se fusionó sobre los pesos BF16.

El entrenamiento consta de tres etapas. La primera cubre japonés básico con 29.994 ejemplos (conversación diaria, multiturno, keigo, redacción, lectura, resumen, traducción), con 1.855 pasos, learning rate 2e-5, una época y longitud máxima 1024. La segunda añade razonamiento y herramientas con 5.427 ejemplos, generando las trazas de razonamiento mediante una técnica de racionalización inversa tipo STaR (el profesor escribe la inferencia en japonés a partir de la respuesta). La tercera etapa (5.752 ejemplos) corrige defectos detectados, en particular la discrepancia entre los ajustes de inferencia en entrenamiento y evaluación que mantenía el razonamiento en inglés. Los datos se generaron íntegramente con Gemma 4 31B, sin usar conjuntos públicos, y pasaron controles automáticos y auditorías manuales por muestreo.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con soporte de conversaciones multiturno.
- Razonamiento explícito con traza de pensamiento en japonés (solo en la variante F16; en Q8_0 y Q4_K_M la traza revierte al inglés).
- Uso de herramientas (tool calling / function calling), con una tasa de validez de 9/10 en la comprobación interna.
- Comprensión lectora, resumen, traducción y redacción formal en japonés (incluido keigo).
- Capacidad de visión heredada del modelo base mediante el proyector `mmproj-BF16.gguf`, aunque la entrada de imágenes no ha sido validada con este ajuste.
- Ejecución mediante llama.cpp con la arquitectura `qwen4exp`.
- Base sin censura heredada del modelo intermedio `OpenUncensored`.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene conversaciones multiturno con registro formal (keigo) y respuestas en japonés, adecuado para sistemas de soporte que exigen un tono cortés y coherente.
- Asistentes con invocación de herramientas: su tasa de acierto en tool calling (9/10 en pruebas internas) permite integrarlo en flujos que consultan APIs, envían correos o consultan calendarios, aunque conviene validar cada herramienta en producción.
- Generación de documentación y textos corporativos en japonés: redacción, resumen y traducción con salida limpia de caracteres chinos simplificados, lo que reduce la necesidad de posprocesado.
- Razonamiento asistido con traza auditable: al producir el razonamiento en japonés (en F16), resulta útil en entornos donde se requiere revisar el proceso de decisión del modelo, como análisis de casos o apoyo a la toma de decisiones.
- Investigación sobre ajuste fino multilingüe: el repositorio documenta con detalle la metodología de destilación sintética y las métricas de cada etapa, lo que lo convierte en una referencia para estudiar SFT en lenguas no inglesas.
- Prototipado de asistentes sobre hardware con poca memoria: la variante Q4_K_M permite ejecución con streaming desde SSD en máquinas de 16 GB, útil para pruebas locales aunque con la limitación del razonamiento en inglés.
- Evaluación de robustez frente a cuantización: sirve como caso de estudio de cómo la cuantización agresiva degrada capacidades específicas (idioma del razonamiento) en arquitecturas MoE sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta evaluaciones internas sobre conjuntos propios:

| Métrica (holdout de 299 ejemplos, sin razonamiento) | Antes del ajuste | Etapa 1 | Etapa 2 | Etapa 3 (modelo final) |
|---|---|---|---|---|
| Caracteres simplificados (total) | 70 | 1 | 0 | 1 |
| Respuestas con simplificados | 12/299 | 1/299 | 0/299 | 1/299 |
| Bucles de repetición | 0 | 3 | 2 | 3 |
| Caracteres totales generados | 72.308 | 92.935 | 80.836 | 99.717 |

| Métrica (60 comprobaciones con razonamiento) | Etapa 1 | Etapa 2 | Etapa 3 (modelo final) |
|---|---|---|---|
| Bloque de razonamiento abierto y cerrado | 58/60 | 58/60 | 59/60 |
| Respuesta alcanzada (tareas de prosa) | 49/50 | 50/50 | 50/50 |
| Bucles o cortes | 4/60 | 3/60 | 1/60 |
| Razonamiento predominantemente en inglés | 49 | 49 | 4 (no centrado en japonés) |
| Acierto en tareas de capacidad (con/sin razonamiento) | 30/30 y 28/30 | 30/30 y 28/30 | 28/30 y 28/30 |
| Llamada a herramienta válida | 8/10 | 8/10 | 9/10 |
| Respuesta en japonés con pares clave-valor | 9/10 | 10/10 | 10/10 |

## Requisitos de hardware

- VRAM estimada: el build F16 ocupa aproximadamente 113 GB, por lo que requiere múltiples GPU o memoria unificada de gran capacidad. Las variantes Q8_0 y Q4_K_M reducen el tamaño pero degradan el idioma del razonamiento.
- GPU recomendadas: para F16, configuraciones multi-GPU (varias A100 o H100). No se dispone de datos de latencia ni throughput medidos.
- GPU de consumo: el modelo no cabe íntegramente en una RTX 4090 ni en tarjetas de 24 GB en F16. El autor indica que en máquinas de 16 GB de memoria es necesario usar un motor con streaming desde SSD.
- Opciones de despliegue: llama.cpp (arquitectura `qwen4exp`), con `llama-cli` verificado para carga y generación. El adaptador LoRA está disponible por separado para otros entornos.
- Ajustes de inferencia: se recomienda una penalización de repetición de 1.05 a 1.1 y un system prompt que exija responder solo en japonés.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GemDistill (este modelo) | 35B totales / 3B activos | no disponible | ja, en | Apache-2.0 | SFT en japonés, GGUF F16/Q8_0/Q4_K_M, razonamiento en japonés solo en F16 |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo intermedio sin el ajuste en japonés; presenta contaminación de simplificados |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo original de Qwen; sin las modificaciones de los derivados |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Persisten bucles de repetición: 3 de 299 ejemplos en el holdout generaron repeticiones hasta el límite de tokens. La penalización de repetición los mitiga pero no los elimina.
- Queda un carácter simplificado residual (un «过» en una conversación).
- La traza de razonamiento puede volver al inglés si el contexto contiene muchas definiciones de herramientas o registros en inglés.
- Alta sensibilidad a la cuantización: en Q8_0 y Q4_K_M el razonamiento se produce en inglés, aunque las respuestas mantienen el japonés. Solo el F16 conserva el razonamiento en japonés.
- La evaluación se basa en conjuntos internos pequeños (299 y 60 ejemplos) y no incluye puntuación humana de fluidez ni benchmarks estándar.
- Hereda las características del modelo base sin censura; no se garantiza la exactitud ni la seguridad de las salidas.
- La entrada de imágenes mediante el proyector de visión no ha sido validada con este ajuste.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaños de pesos ni de VRAM.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-Hamachi-GGUF
- Adaptador LoRA: https://huggingface.co/sbdn1234/Qwen4-35B-A3B-Uncensored-JA-GemDistill-Adapter
- Modelo base intermedio: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo profesor (Gemma 4 31B): https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
