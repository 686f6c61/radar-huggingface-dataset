# Ternarycore/Qwen3-0.6B-W1.58A8-Code-Tools

## Resumen

Qwen3-0.6B-W1.58A8-Code-Tools es un modelo experimental de Ternarycore consistente en un estudiante ternario del Qwen3-0.6B de Alibaba, con pesos de 1,58 bits y activaciones de 8 bits, destilado específicamente para generación de código y llamadas a funciones (tool calling). El objetivo declarado por el autor es servir como punto de datos sobre qué capacidades se conservan y cuáles se pierden al aplicar destilación ternaria a un modelo de 0,6B de parámetros: las llamadas a herramientas funcionan con el formato Hermes/ChatML, pero la lógica de código es débil, con un 8,5 % de pass@1 en HumanEval frente al 37,8 % del profesor en punto flotante.

La arquitectura parte del decoder transformer de 28 bloques de Qwen3-0.6B, en el que las 196 capas lineales (440M de pesos) se sustituyen por pesos ternarios {-1, 0, +1} con una escala fp32 por matriz; los embeddings (con `lm_head` atado) y las capas de normalización permanecen en fp16. Todo el proceso de entrenamiento se ejecutó en una única RTX 5070 Ti a unos 4.400 tokens/s. El autor advierte explícitamente que no es un asistente de programación y que la cuantización está simulada en PyTorch, sin kernel acelerado.

La relevancia es únicamente de investigación: proporciona pesos reales, código de carga, log de entrenamiento y completions crudos por problema para replicar el análisis, con licencia Apache-2.0 y 0 descargas y 0 likes en el momento de la ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen3 con pesos ternarios {-1, 0, +1}, activaciones int8, SubLN |
| Parametros totales | 751.775.940 (metadatos del Hub); 440M en capas lineales ternarias, embeddings y normas en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | W1.58A8: pesos ternarios con escala fp32 por matriz; activaciones int8 por token (absmax/127) |
| Idiomas soportados | Inglés (`language: [en]`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` con claves `<module>.weight_ternary` (int8) y `<module>.weight_scale` (fp32); carga mediante `ternary_load.py` |

## Arquitectura y entrenamiento

El modelo replica la estructura de Qwen3-0.6B (28 bloques decoder) y sustituye las 196 capas lineales, que contienen 440M de pesos, por pesos ternarios con una escala fp32 de mean-abs por matriz, siguiendo la metodología de BitNet b1.58 y BitDistill. Las activaciones se cuantizan en tiempo de ejecución a int8 con absmax/127 por token, y se añade normalización RMSNorm (SubLN) antes de `o_proj` y `down_proj`. Los embeddings, con `lm_head` atado, y las normas permanecen en fp16.

El entrenamiento se dividió en dos fases ejecutadas en una RTX 5070 Ti (≈4.400 tokens/s). Primero, un calentamiento de 100M de tokens con pérdida de language modeling sobre una mezcla de FineWeb-Edu (60 %) y codeparrot-clean (40 %), con lr 2e-4. Después, una destilación de 190M de tokens (40M + 150M) desde el Qwen3-0.6B en punto flotante, con una pérdida combinada de 0,5 CE + 0,5 logit KD (τ = 2) sobre tokens de respuesta, más un término de atención de relación con peso 0,01 y lr 5e-5. El dataset de destilación fue Magicoder-OSS-Instruct (55 %) y Hermes function calling (45 %), incluyendo casos de un turno, multi-turno y Glaive. El autor reporta una verificación de ida y vuelta frente al checkpoing de entrenamiento con pérdida de next-token de 3,594 frente a 3,596 en texto inglés (`roundtrip.json`).

## Capacidades

- Generación de texto en inglés con pesos ternarios cargados mediante `ternary_load.py`.
- Llamadas a herramientas y funciones: genera llamadas correctas en formato Hermes/ChatML (`<tool_call>`), con ejemplos del autor como `get_weather` con `{"location": "Lagos", "unit": "celsius"}`.
- Generación de código Python (funcionalmente muy limitada: 8,5 % de pass@1 en HumanEval).
- Razonamiento multi-turno en conversaciones de function calling (formato incluido en el dataset de destilación).
- Plantilla de chat compatible con el template de Qwen3 (`enable_thinking=False` en el ejemplo de uso).
- No se incluye: visión, audio, thinking mode operativo, ni soporte multilingüe más allá del inglés.

## Casos de uso

- Investigación sobre cuantización ternaria: servir de referencia reproducible para medir la degradación de capacidades en modelos de 0,6B, ya que el repo incluye `eval/humaneval_*.json`, `eval/train_log.jsonl` y `training/` completos.
- Estudio de destilación con logit KD en modelos pequeños: el log de entrenamiento y el checkpoing permiten analizar la contribución de cada fase (warm-up frente a destilación) al rendimiento final.
- Pruebas de prototipado de function calling en entornos con memoria extremadamente restringida: el modelo ocupa ~1,1 GB en el repo y la cuantización ternaria reduce el almacenamiento de pesos a 1,58 bits, adecuado para explorar formatos de tool calling en dispositivos embebidos.
- Validación de pipelines de carga de pesos ternarios: `ternary_load.py` permite validar la conversión y la ruta de cuantización en PyTorch antes de llevar el modelo a un kernel real.
- Evaluación de plantillas de chat: el modelo mantiene la plantilla de Qwen3, útil para comprobar la compatibilidad de herramientas de inferencia con modelos derivados de Qwen3 destilados.
- Docencia y ejemplos de herramientas: para explicar cómo se comporta un modelo con activaciones int8 y pesos ternarios, con fallos documentados por categoría (137 respuestas con lógica incorrecta, 7 sin bloque de código, 3 con errores de sintaxis, 3 con repeticiones degeneradas).

## Benchmarks y rendimiento

| Modelo | HumanEval pass@1 (greedy, 164 problemas) |
|---|---|
| Qwen3-0.6B en punto flotante (profesor) | 37,8 % |
| Este modelo ternario | 8,5 % |
| Ternario con el mismo warm-up, destilado sobre código crudo (190M tokens) | 6,7 % |
| Ternario, warm-up + 40M tokens de destilación | 4,9 % |

Desglose de fallos de este modelo: 137 de 164 respuestas son Python válido con lógica incorrecta, 7 no tienen bloque de código, 3 tienen errores de sintaxis y 3 degeneran en repetición; el profesor falla en 90 casos por lógica. No se ha medido el tool calling con ningún benchmark; las llamadas correctas se comprobaron únicamente sobre prompts fijos propios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 1,1 GB en disco (aguanta en cualquier GPU consumer con ≥ 2 GB de VRAM). Con cuantización ternaria, los 440M de pesos lineales ocupan ~87 MB en memoria si se usa un kernel BitNet real, pero `ternary_load.py` simula la cuantización en PyTorch y no es más rápido que fp16.
- GPUs recomendadas: no se especifican; el entrenamiento se realizó en una RTX 5070 Ti. Para inferencia en el estado actual, cualquier GPU con ≥ 2 GB funciona.
- GPU consumer: sí, cabe en prácticamente todas (RTX 4090, RTX 5070 Ti, RTX 3060, etc.), pero el rendimiento actual es limitado por la simulación.
- Opciones de despliegue: la única referenciada es la carga manual mediante `huggingface_hub.snapshot_download` y `ternary_load.load_qwen3` en PyTorch. No se menciona vLLM, llama.cpp, Ollama ni TGI, y los formatos GGUF no están disponibles.
- Latencia y throughput: no se reportan cifras de inferencia; solo 4.400 tokens/s durante el entrenamiento en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B (profesor) | 0,6B | no disponible | 37,8 % | Apache 2.0 | Qwen/Qwen3-0.6B |
| Qwen3-0.6B-W1.58A8-Code-Tools (este) | ~752M en metadatos; 440M ternarios | no disponible | 8,5 % | Apache 2.0 | Hugging Face, 0 descargas |
| Ternario destilado sobre código crudo (variante del autor) | no disponible | no disponible | 6,7 % | no disponible | no disponible |
| Ternario con 40M tokens de destilación (variante del autor) | no disponible | no disponible | 4,9 % | no disponible | no disponible |

No hay resultados publicados de comparación con otros modelos ternarios de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Lógica de código débil: 137 de 164 respuestas en HumanEval son Python válido con lógica incorrecta; el propio autor lo describe como «Tool calls work; code logic is weak» y lo desaconseja como asistente de programación.
- Sin medidas de seguridad: el modelo no ha sido ajustado para seguridad ni alineación.
- Cuantización simulada: `ternary_load.py` ejecuta la cuantización en PyTorch y no es más rápido que fp16 en GPU; no hay kernel acelerado ni formatos GGUF.
- Tool calling no evaluado con benchmark: la corrección se verificó solo sobre prompts fijos propios (por ejemplo, `get_weather` con `{"location": "Lagos", "unit": "celsius"}`).
- Idioma único: solo inglés.
- Riesgo de repetición degenerada: 3 de 164 completions en HumanEval degeneran en repetición.
- Licencia Apache 2.0: permite uso comercial, siempre que se mantengan las atribuciones de Qwen3 y de los datasets empleados (FineWeb-Edu licencia ODC-By; codeparrot-clean; Magicoder-OSS-Instruct-75K; Hermes function-calling v1).
- Sin datos de contexto ni de rendimiento en producción; el autor no ha publicado mediciones de latencia ni de throughput de inferencia.
- 0 descargas y 0 likes en el Hub en la fecha de la ficha: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternarycore/Qwen3-0.6B-W1.58A8-Code-Tools
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Perfil del autor: https://huggingface.co/Ternarycore
- Datasets de entrenamiento citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/codeparrot/codeparrot-clean, https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K, https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Artefactos de evaluación en el repo: `eval/humaneval_*.json`, `eval/train_log.jsonl`, `roundtrip.json`, directorio `training/`
