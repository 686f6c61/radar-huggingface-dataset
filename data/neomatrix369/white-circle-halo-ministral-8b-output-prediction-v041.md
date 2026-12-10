# neomatrix369/white-circle-halo-ministral-8b-output-prediction-v041

## Resumen

El modelo `neomatrix369/white-circle-halo-ministral-8b-output-prediction-v041` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` para una tarea muy concreta: predecir la salida exacta por stdout de CPython 3.12 a partir de programas cortos de Python. El autor, neomatrix369, lo desarrolló en el contexto de la competición "White Circle Halo" y lo publica como adaptador separado, no como modelo completo, por lo que requiere cargar los pesos base junto con la configuración PEFT.

El interés de esta ficha es limitado pero instructivo: se trata de un caso de ajuste fino supervisado (SFT) de muy baja escala (seis actualizaciones, según la receta incluida) para una tarea de evaluación de ejecución simbólica. La model card reporta mejoras drásticas en paneles de evaluación muy pequeños (de 0/6 a 6/6 en desarrollo), pero el conjunto final separado sigue en 0/6, lo que evidencia una generalización muy débil y un sobreajuste a los ejemplos de entrenamiento.

No es un modelo de propósito general ni compite con las capacidades del Ministral-3-8B Instruct original; es un artefacto de investigación para una tarea de predicción de salida de Python. La información pública disponible es escasa: no hay licencia declarada, no hay idiomas declarados y no hay benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Mistral (Ministral-3-8B-Instruct) |
| Parametros totales | No disponible (adaptador LoRA de ~0.1 GB; el modelo base tiene 8B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | mistralai/Ministral-3-8B-Instruct-2512-BF16 (revisión fb3313d27dd71163eb24636a1845883489b542f2) |
| Dataset de entrenamiento | neomatrix369/white-circle-halo-output-prediction-v041 (v0.4.1) |
| Libreria | peft |
| Tamano del repo | 0.1 GB |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Ministral-3-8B-Instruct-2512-BF16`, un modelo transformer decoder-only de Mistral AI en precisión BF16. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la librería PEFT, de modo que solo se entrenan matrices de bajo rango y el modelo base permanece congelado. La model card indica que se trata de un SFT (supervised fine-tuning) ejecutado en Modal bajo la etiqueta de run `ministral-sft-v041-seed42-20261210`, con una receta resuelta de seis actualizaciones (six-update training recipe) incluida en el repositorio como `training-recipe.yaml`.

El dataset de entrenamiento es la versión v0.4.1 del conjunto `white-circle-halo-output-prediction-v041`, que preserva los bytes de train, development y regression de la release original. La tarea objetivo es predecir la salida exacta por stdout de CPython 3.12 para programas cortos. No se documentan número de tokens de entrenamiento, composición detallada del dataset, ni uso de RLHF/DPO. El repositorio incluye `provenance.json` con hashes de artefactos, el pin de datos y las puntuaciones de desarrollo y regresión, así como la revisión original del adaptador (`3c8855353bb4bab636067d833872cd87437f5cc1`).

## Capacidades

- Predicción de salida exacta de CPython 3.12 (stdout) para programas cortos de Python.
- Ajuste fino específico de tarea sobre un modelo instruct generalista (Ministral-3-8B-Instruct).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la tarea de predicción.
- Capacidades multilingües no declaradas; la tarea es intrínsecamente de código Python.
- No se declaran capacidades especiales (thinking mode, visión, audio).
- El modelo base subyacente conserva las capacidades generales de Ministral-3-8B-Instruct, pero el adaptador está especializado y puede degradar el comportamiento general.

## Casos de uso

- Evaluación de ejecución simbólica de Python: usar el adaptador para predecir stdout de fragmentos cortos y comparar con la ejecución real, como banco de pruebas de modelos de razonamiento sobre código.
- Investigación en ajuste fino de bajo coste: reproducir el experimento con la receta de seis actualizaciones y el dataset v0.4.1 para estudiar sobreajuste en paneles pequeños.
- Generación de tests de regresión: emplear las predicciones como candidatos de salida esperada en pruebas unitarias de fragmentos de Python, con validación humana posterior.
- Docencia y divulgación: ilustrar cómo un LoRA sobre un modelo de 8B puede memorizar comportamientos concretos de CPython 3.12 en un conjunto reducido.
- Análisis de provenance y reproducibilidad: usar `provenance.json` y `training-recipe.yaml` como ejemplo de trazabilidad de artefactos en competiciones de ML.
- Detección de sobreajuste: comparar las puntuaciones de desarrollo (6/6) frente al conjunto final (0/6) para estudiar la brecha de generalización en tareas de predicción de salida.
- No se recomienda su uso en producción para predicción general de salida de Python, dada la evidencia de generalización limitada.

## Benchmarks y rendimiento

La model card reporta recuentos de coincidencia exacta (exact-match) con generación greedy y semillas 17, 29 y 43:

| Split | Modelo base fijado | Adaptador v0.4.1 |
|---|---:|---:|
| Development | 0/6 | 6/6 |
| Regression | 0/8 | 5/8 |
| Final (semilla 17, una ejecución) | No disponible | 0/6 |

El autor advierte que los paneles de evaluación son pequeños, cubren comportamientos específicos de Python y proporcionan evidencia limitada de generalización. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa ~0.1 GB; el modelo base de 8B en BF16 requiere aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- En cuantización de 4 bits (por ejemplo, GGUF o bitsandbytes) el modelo base puede caber en GPUs consumer de 8-12 GB, aunque la cuantización no está documentada oficialmente para este adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 para cuantización 4/8 bits.
- Cabe en GPU consumer: sí, con cuantización; en BF16 requiere al menos 24 GB para margen.
- Opciones de despliegue: transformers + peft (carga del adaptador), vLLM (con soporte de adaptadores LoRA), TGI (si soporta el adaptador), llama.cpp/Ollama solo si se fusiona y convierte el adaptador al formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| white-circle-halo-ministral-8b-output-prediction-v041 | LoRA sobre 8B | No disponible | Predicción de stdout Python | No disponible | Hugging Face (0 descargas) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | No disponible | Instruct general | No disponible en la información | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16k (típico) | Código general | Llama 2 | Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | 32k (típico) | Código general | Apache 2.0 | Hugging Face |

La comparación es limitada: el adaptador no es un modelo generalista y no se dispone de benchmarks estándar para comparar rendimiento. Los modelos alternativos se incluyen como referencia de categoría (8B orientados a código), no como equivalentes funcionales.

## Limitaciones y advertencias

- Generalización muy débil: 0/6 en el conjunto final separado frente a 6/6 en desarrollo, lo que indica sobreajuste a los ejemplos de entrenamiento.
- Paneles de evaluación muy pequeños (6 y 8 ejemplos), con evidencia limitada de generalización según el propio autor.
- Licencia no declarada: no se puede asumir uso comercial permitido; verificar con el autor y con la licencia del modelo base.
- Idiomas no declarados; la tarea está restringida a Python y CPython 3.12.
- No se documentan sesgos, pero al ser un ajuste sobre un modelo generalista puede heredar los del base.
- Riesgo de alucinación en la predicción de salida: el modelo puede generar stdout plausible pero incorrecto, especialmente fuera del dominio de entrenamiento.
- Dependencia de una revisión concreta del modelo base (`fb3313d27dd71163eb24636a1845883489b542f2`); usar otra revisión puede romper la compatibilidad.
- No apto para producción sin validación exhaustiva y sin un conjunto de evaluación representativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/neomatrix369/white-circle-halo-ministral-8b-output-prediction-v041
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset v0.4.1: https://huggingface.co/datasets/neomatrix369/white-circle-halo-output-prediction-v041/tree/v0.4.1
- Provenance: https://huggingface.co/neomatrix369/white-circle-halo-ministral-8b-output-prediction-v041/blob/main/provenance.json
- Receta de entrenamiento: https://huggingface.co/neomatrix369/white-circle-halo-ministral-8b-output-prediction-v041/blob/main/training-recipe.yaml
