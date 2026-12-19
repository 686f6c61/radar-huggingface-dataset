# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2

## Resumen

SZL-Nemotron-Mini-4B-Estate-DPO-v2 (nombre de visualización "Illapa Mini-4B-Estate-DPO-v2") es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base `nvidia/Nemotron-Mini-4B-Instruct`. No se trata de un modelo completo, sino de un conjunto de pesos PEFT que debe cargarse junto al modelo base para su uso. El repositorio se publicó el 26 de noviembre de 2026 y se actualizó el 12 de diciembre de 2026.

El adaptador se entrenó con 200 pasos sobre un volumen de datos interno denominado "estate training volume (w33 wave, r16 resume)", según el recibo `model_receipt.json` incluido en el propio repositorio. La pérdida registrada pasa de 14,409 en el primer paso a 13,764 en el último (mínimo de 13,706), lo que supone una variación de apenas un 4 % en 200 pasos; el propio autor indica que "la pérdida apenas se movió durante la ejecución" y no formula ninguna afirmación de calidad sobre el resultado.

Su relevancia es limitada: el repositorio tiene 54 descargas, 0 likes y un tamaño de 0,0 GB, lo que es coherente con un adaptador de bajo rango (r16) y no con un modelo de 4B parámetros completos. El interés técnico reside en que documenta un flujo de trabajo de ajuste fino con LoRA sobre Nemotron-Mini-4B-Instruct y publica recibos de entrenamiento verificables, pero no hay evidencia publicada de mejora funcional frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer del modelo base `nvidia/Nemotron-Mini-4B-Instruct`; rango r16 |
| Parametros totales | No disponible (adaptador LoRA; el tamaño del repo es 0,0 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `nvidia-open-model-license` (etiqueta YAML `other`) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | `peft` |
| Pipeline | `text-generation` |
| Modelo base | `nvidia/Nemotron-Mini-4B-Instruct` |
| Pasos de entrenamiento | 200 |
| Perdida inicial / minima / final | 14,409 / 13,706 / 13,764 |
| Tiempo de ejecucion registrado | 207,4 s (GPU 0) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 (r16) acoplado al modelo base `nvidia/Nemotron-Mini-4B-Instruct`. No se publican en la información disponible detalles sobre la arquitectura interna del modelo base (número de capas, dimensión de atención, tipo de atención, etc.), por lo que no es posible describirla con rigor. El adaptador se entrenó durante 200 pasos según el recibo `model_receipt.json` del repositorio, en una ejecución de 207,4 segundos sobre la GPU 0.

El recibo registra una pérdida inicial de 14,409381866455078, un mínimo de 13,705705261230468 y una pérdida final de 13,76405029296875. La relación pérdida final / pérdida inicial es de 0,96, lo que indica un ajuste muy superficial. No se documenta el dataset de entrenamiento (composición, número de tokens, origen), ni si hubo fases de RLHF, DPO o preferencias, pese a que el nombre del repositorio incluye "DPO". Tampoco se documenta el método de cuantización usado durante el entrenamiento ni hiperparámetros distintos del rango.

## Capacidades

- Generación de texto en inglés, heredada del modelo base `nvidia/Nemotron-Mini-4B-Instruct`.
- El adaptador está entrenado sobre un volumen de datos interno no descrito, por lo que no se puede atribuir ninguna capacidad específica adicional al adaptador.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.
- Capacidades multilingües: limitadas al inglés según la etiqueta `en` del repositorio.
- No se documenta ningún benchmark ni evaluación cualitativa del adaptador.

## Casos de uso

- Evaluación de flujos de ajuste fino con LoRA: el repositorio sirve como ejemplo reproducible de un pipeline PEFT sobre Nemotron-Mini-4B-Instruct, con recibos de entrenamiento (`model_receipt.json`) que permiten auditar pasos, pérdida y tiempo de ejecución.
- Investigación sobre adaptadores de bajo rango: útil para estudiar cómo se comporta una pérdida que apenas varía en 200 pasos (de 14,41 a 13,76) y qué implica para la utilidad del adaptador.
- Pruebas de carga de adaptadores PEFT: permite validar el flujo `PeftModel.from_pretrained` con el modelo base para comprobar compatibilidad de versiones de `peft` y `transformers`.
- Reproducción de entrenamiento: el recibo documenta tiempo (207,4 s) y estado (`state=ok`), lo que permite comparar coste computacional de ajustes LoRA de rango 16 en GPUs modestas.
- Auditoría de procedencia de modelos: el repositorio aplica una doctrina de "measured truth" con etiquetas VERIFIED/FAILED/UNKNOWN, útil como plantilla para documentar artefactos internos.
- No se recomienda su uso en producción para generación de texto en inglés sin una evaluación previa frente al modelo base, dado que no hay evidencia publicada de mejora.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un adaptador LoRA sobre un modelo base de 4B parámetros (según el nombre del repositorio y del modelo base), el requisito de VRAM vendrá determinado por el modelo base, no por el adaptador.
- GPU recomendadas: no disponible en la información proporcionada. El recibo indica que el entrenamiento se ejecutó en "gpu=0" durante 207,4 s, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargarse junto al modelo base `nvidia/Nemotron-Mini-4B-Instruct` mediante la librería `peft` (por ejemplo, con `PeftModel.from_pretrained`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-DPO-v2 | Adaptador LoRA r16 sobre base 4B | No disponible | nvidia-open-model-license | Hugging Face (54 descargas, 0 likes) | Perdida apenas varía (0,96 ratio); sin benchmarks |
| nvidia/Nemotron-Mini-4B-Instruct | 4B (según nombre) | No disponible | nvidia-open-model-license | Hugging Face (modelo base oficial) | Modelo base sobre el que se aplica el adaptador |
| Otros adaptadores LoRA sobre Nemotron-Mini-4B | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere el modelo base `nvidia/Nemotron-Mini-4B-Instruct` para funcionar.
- La pérdida de entrenamiento apenas varía (de 14,41 a 13,76 en 200 pasos), lo que sugiere un ajuste muy limitado; el propio autor no formula afirmaciones de calidad.
- No se documenta el dataset de entrenamiento, por lo que no es posible evaluar sesgos ni cobertura.
- El nombre del repositorio incluye "DPO", pero no se documenta ninguna fase de optimización por preferencias en la información disponible.
- Idioma limitado al inglés según la etiqueta del repositorio.
- La licencia `nvidia-open-model-license` impone restricciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue; el adaptador hereda las condiciones del modelo base.
- No hay benchmarks ni evaluación cualitativa publicada.
- El repositorio tiene un tamaño de 0,0 GB y solo 54 descargas, lo que indica un artefacto de uso interno o experimental.
- El nombre de visualización "Illapa" es una propuesta de un registro de nombres (Chakana's naming registry) y no modifica el identificador del repositorio; puede generar confusión al buscar el modelo.
- No se documenta la relación exacta (YAML `relation: UNKNOWN`) entre el adaptador y el modelo base más allá de la etiqueta `base_model`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-DPO-v2/blob/2cc060bbed59d15a488a574d96d723a2a63f7dcc/model_receipt.json
- Modelo base: https://huggingface.co/nvidia/Nemotron-Mini-4B-Instruct
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
