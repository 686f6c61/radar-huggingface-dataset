# zenvex-hf/gemma-head-surgeon

## Resumen

`gemma-head-surgeon` es un conjunto de artefactos publicado por el usuario `zenvex-hf` para realizar cirugía de modelos sobre la familia Gemma: genera puntuaciones de importancia de cabezas de atención (attention heads) y máscaras de poda binarias o ponderadas. No es un modelo de lenguaje generativo, sino una herramienta de análisis y compresión que permite identificar y ablacionar cabezas de bajo impacto en decodificadores transformer de la familia Gemma.

El repositorio almacena únicamente puntuaciones de importancia en `fp32`, máscaras y metadatos; no incluye los pesos base del modelo Gemma, por lo que su huella es mínima (0.0 GB en el repositorio). Se distribuye con licencia Apache 2.0 y se integra mediante un flujo de scripts (`train.py` para generar artefactos y `test.py` para validarlos) y la librería PyTorch.

Su relevancia radica en que la poda estructurada de cabezas de atención es una técnica consolidada para reducir latencia y memoria de la caché KV sin recurrir a dispersión no estructurada, y este repositorio ofrece un pipeline reproducible con verificación de formas. No obstante, el proyecto presenta señales de escasa madurez: 0 descargas, 0 likes y ausencia de documentación sobre el modelo Gemma objetivo concreto, el conjunto de calibración o los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: artefactos de puntuación y máscaras de cabezas de atención para transformers decodificadores de la familia Gemma |
| Parametros totales | No disponible (el repositorio no contiene pesos del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (las puntuaciones de importancia se almacenan en `fp32`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores PyTorch con puntuaciones de importancia, máscaras binarias o ponderadas y metadatos (sin safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto no define una arquitectura neuronal propia: opera sobre las cabezas de atención de los transformers decodificadores de la familia Gemma. Su función es producir una puntuación de importancia por cabeza y, a partir de ella, una máscara de poda estructurada (binaria o con valores de puntuación) que permite eliminar o ablacionar cabezas concretas. La model card menciona un proceso de calibración determinista con verificación de formas, pero no detalla el criterio de importancia empleado (magnitud de pesos, gradientes, activaciones, perturbación de salidas u otro), ni el número de muestras de calibración, ni el modelo Gemma de referencia.

Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO, lo que es coherente con la naturaleza no generativa del repositorio. El flujo de uso se limita a descargar el repositorio con `hf download`, ejecutar `train.py` para regenerar los artefactos y `test.py` para validarlos.

## Capacidades

- Generación de puntuaciones de importancia por cabeza de atención en modelos de la familia Gemma.
- Generación de máscaras de poda estructurada binarias o ponderadas.
- Ablación de cabezas de atención para medir el impacto en la salida del modelo.
- Calibración determinista con verificación de formas de los tensores generados.
- Almacenamiento ligero de solo metadatos, puntuaciones y máscaras, sin pesos base.
- Integración con PyTorch y descarga mediante la CLI de Hugging Face.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Compresión de modelos Gemma para despliegue: identificar cabezas de baja importancia y aplicar la máscara resultante para reducir parámetros efectivos y acelerar la inferencia en producción.
- Reducción de la memoria de la caché KV: al eliminar cabezas de atención, disminuye el tamaño de la caché KV por token, lo que permite servir secuencias más largas en GPUs con VRAM limitada.
- Análisis interpretativo de atención: usar las puntuaciones de importancia para estudiar qué cabezas son críticas en un checkpoint Gemma concreto y cuáles son redundantes.
- Investigación en pruning estructurado: servir como línea base reproducible para comparar criterios de importancia de cabezas frente a métodos alternativos de poda.
- Ajuste de latencia en entornos de inferencia: aplicar máscaras selectivas en modelos Gemma desplegados con frameworks compatibles para reducir el coste por petición.
- Validación de recetas de compresión en pipelines internos: integrar `train.py` y `test.py` en un flujo de CI para comprobar que las máscaras generadas mantienen las formas y la reproducibilidad esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de perplejidad, precisión tras poda, latencia ni throughput.

## Requisitos de hardware

- VRAM para el repositorio de artefactos: despreciable, ya que el tamaño del repo es de 0.0 GB y solo contiene puntuaciones en `fp32` y máscaras.
- VRAM para ejecutar la calibración: depende del checkpoint Gemma sobre el que se aplique, dato no disponible en la información proporcionada.
- GPU recomendadas: no disponibles; al no especificarse el modelo Gemma objetivo, no puede determinarse si requiere A100, H100, RTX 4090 u otra.
- Compatibilidad con GPU de consumo: no disponible por la misma razón.
- Opciones de despliegue: el flujo documentado usa PyTorch y scripts de Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de puntuación de importancia de cabezas ni referencias a herramientas alternativas de poda estructurada.

## Limitaciones y advertencias

- La model card no especifica qué checkpoint concreto de Gemma se emplea como objetivo, ni la versión, tamaño o revisión.
- No se documenta el criterio de importancia de cabezas ni el conjunto de calibración, lo que impide evaluar la validez de las máscaras generadas.
- Ausencia total de benchmarks: no hay evidencia publicada de la degradación de calidad tras aplicar las máscaras.
- Repositorio sin tracción: 0 descargas y 0 likes, creado y actualizado el mismo día, lo que sugiere un proyecto incipiente y sin validación externa.
- No se declaran idiomas soportados ni casos de uso validados.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de pesos base implica que el usuario debe obtener por su cuenta el modelo Gemma y respetar su licencia específica.
- Riesgo de que las máscaras no sean transferibles entre checkpoints o tamaños distintos de la familia Gemma.
- No se ofrece soporte de cuantización ni formatos de despliegue estándar (GGUF, safetensors), lo que limita su integración directa en stacks de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/gemma-head-surgeon
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
