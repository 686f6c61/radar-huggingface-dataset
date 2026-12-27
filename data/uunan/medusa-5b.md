# Uunan/Medusa-5B

## Resumen

Medusa 5B es un paquete de pesos fusionados publicado por el usuario Uunan que combina en un único checkpoint `model.safetensors` los pesos de dos modelos distintos: `google/gemma-2-2b-it` (Gemma 2 2B instruct, de Google) y el backbone de texto de `Qwen/Qwen3.5-2B` (de Alibaba Cloud / Qwen). El resultado es un modelo de generación de texto de aproximadamente 4,50B de parámetros en `bfloat16`, con tokenizador unificado (`tokenizer.json`) y un loader propio en Hugging Face (`modeling_medusa.py`, `tokenization_medusa.py`).

El problema que aborda es experimental: explorar la "fusión" (*fusion*) de dos backbones heterogéneos de pequeño tamaño para obtener un único modelo desplegable con una sola dependencia de inferencia. La ruta por defecto (`generate_text`) aplica una fusión por prefijo de hasta 12 pasos sobre prompts de hasta 512 bytes UTF-8; para prompts más largos recae únicamente en Gemma. También expone un modo opcional de generación independiente con verificación cruzada (`verify_disagreement`).

Es relevante ahora porque ejemplifica una tendencia de 2025-2026 de checkpoints comunitarios que agregan modelos de 2B en paquetes de ~4,5B con licencias mixtas, y porque introduce un mecanismo de inferencia cooperativa entre dos modelos que no ha sido validado con benchmarks publicados. El repo tiene 174 descargas, 0 likes y un tamaño de 9,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer fusionado a partir de dos backbones (Gemma 2 y Qwen 3.5, familia detectada como `qwen3_5`); loader personalizado `medusa_sem_fusion` |
| Parametros totales | 4.496.171.584 (~4,50B) |
| Parametros activos | No disponible (no es MoE, no indicado) |
| Longitud de contexto | No disponible (el modo por defecto fusiona prefijos de hasta 512 bytes UTF-8 y 12 pasos; para prompts mayores usa solo Gemma) |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16`; no se indica GGUF ni cuantizaciones alternativas) |
| Idiomas soportados | Multilingüe, con inglés (`en`) y turco (`tr`) declarados explícitamente |
| Licencia | `gemma` (Gemma Terms of Use + Gemma Prohibited Use Policy para los pesos Gemma; Apache 2.0 para los pesos Qwen 3.5; MIT para los archivos `*_medusa.py`) |
| Formato de pesos | `safetensors` (checkpoint único `model.safetensors`, `bfloat16`), `tokenizer.json` único |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento desde cero, sino un *merge* de paquetes: los pesos de `google/gemma-2-2b-it` y del backbone de texto de `Qwen/Qwen3.5-2B` se combinan en un único `model.safetensors` de ~9 GB en `bfloat16`. La arquitectura resultante requiere código remoto (`trust_remote_code=True`) porque el repo incluye `modeling_medusa.py` y `tokenization_medusa.py`, un loader personalizado identificado en el Hub como `medusa_sem_fusion`. No se detalla cómo se asigna cada bloque de capas a cada backbone original ni las reglas de compatibilidad de dimensiones entre ambos.

No se documenta ningún proceso de entrenamiento sobre el modelo publicado: el autor indica explícitamente que el script opcional `joint.py` entrena un adaptador separado con backbones congelados, independiente de `generate_text`, que los pesos base no se modifican y que **no se incluye ningún adaptador entrenado**. El script `pilot_data.py` genera un dataset sintético de aritmética con 100 ejemplos de entrenamiento y 20 de evaluación, pero no hay resultados de ese piloto en la model card. No hay datos de tokens de entrenamiento, composición del dataset, RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés, turco y otros idiomas multilingües (sin lista exhaustiva).
- Fusión por prefijo (*prefix fusion*) de hasta 12 pasos en prompts de hasta 512 bytes UTF-8 como ruta por defecto de `generate_text`.
- Modo opcional de generación independiente con verificación cruzada mediante `model.config.verify_disagreement = True`.
- Aritmética elemental: el repo incluye un dataset piloto sintético de operaciones aritméticas, aunque no se publican métricas.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo *thinking*, visión, audio ni multimodalidad.

## Casos de uso

- Experimentación en laboratorio de inferencia cooperativa: permite estudiar si dos backbones de 2B fusionados en un paquete de 4,5B ofrecen ganancia frente a cualquiera de los dos por separado, usando `verify_disagreement` para medir desacuerdo entre generaciones antes de adoptar la idea en producción.
- Generación de texto corto en inglés y turco: el límite de 512 bytes UTF-8 en la ruta de fusión lo hace adecuado para prompts de chat breves, titulares, etiquetas o resúmenes de una frase donde no se necesita contexto largo.
- Prototipado de asistentes de conversación ligeros: un solo checkpoint y un solo tokenizador reducen la complejidad de despliegue frente a orquestar dos modelos separados en un entorno de pruebas.
- Evaluación de licencias mixtas en pipelines corporativos: sirve como caso de estudio para equipos que necesitan comprobar si un modelo comunitario con pesos Gemma y Apache 2.0 puede pasar una revisión legal antes de su uso interno.
- Docencia e investigación sobre *model merging*: el repo incluye scripts de entrenamiento de adaptador (`joint.py`) y generación de datos sintéticos (`pilot_data.py`) que permiten reproducir un experimento de adaptación con backbones congelados.
- Baseline para comparativas de modelos pequeños: con 4,5B de parámetros y multimodalidad no declarada, puede actuar como referencia en pruebas internas frente a modelos de 2B y 3B en tareas de generación de texto y aritmética básica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor recomienda al menos ~10 GB de VRAM o memoria RAM del sistema para inferencia en `bfloat16`, consistente con un checkpoint de 4,5B en 16 bits.
- GPU compatibles con 16 GB o más: A100 40/80 GB, H100, L40S, L4, RTX A6000; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen holgado, RTX 4080/4070 Ti Super (16 GB) en el límite recomendado.
- No cabe sin cuantizar en GPU consumer de 8 GB o 12 GB; no se ofrecen cuantizaciones oficiales para reducir el requisito.
- Despliegue: la única integración documentada es `transformers` con `trust_remote_code=True`, `torch`, `safetensors`, `tokenizers` y `accelerate`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni TensorRT-LLM, y el formato `safetensors` sin GGUF no permite su uso directo en `llama.cpp` u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Medusa 5B (Uunan) | ~4,50B | No disponible (fusión limitada a 512 bytes UTF-8) | Gemma + Apache 2.0 + MIT en código | safetensors bf16 | Merge comunitario de 2 backbones; requiere `trust_remote_code` |
| google/gemma-2-2b-it | 2B (aprox.) | No disponible en esta ficha | Gemma Terms of Use | safetensors | Modelo base original; una de las dos fuentes de Medusa 5B |
| Qwen/Qwen3.5-2B | 2B (aprox.) | No disponible en esta ficha | Apache 2.0 | safetensors | Segundo backbone de texto de Medusa 5B |

No se dispone de datos comparativos de rendimiento entre Medusa 5B y sus modelos base, ni con otros merges comunitarios de tamaño similar.

## Limitaciones y advertencias

- El checkpoint es un *merge* experimental: no se publica evidencia de que el rendimiento supere al de cualquiera de sus dos modelos base por separado.
- El modo `generate_text` limita la fusión por prefijo a 512 bytes UTF-8 y 12 pasos; por encima de ese umbral el modelo usa únicamente Gemma, por lo que el comportamiento cambia silenciosamente según la longitud del prompt.
- No se incluye adaptador entrenado: el repositorio documenta `joint.py` y `pilot_data.py`, pero cualquier ganancia derivada del adaptador queda fuera del paquete publicado.
- Riesgo de alucinación: al ser un merge de dos modelos con tokenizadores y vocabularios distintos unificados en un `tokenizer.json`, no hay evaluación publicada de coherencia, factualidad ni degradación por conflicto de pesos.
- Sesgos: no se documenta ningún análisis de sesgos; hereda los sesgos desconocidos de Gemma 2 2B IT y de Qwen 3.5 2B.
- Idiomas: aunque declara `multilingual`, solo se citan inglés y turco; el castellano no está declarado explícitamente y no se garantiza calidad.
- Licencia: la combinación de pesos obliga a cumplir simultáneamente la Gemma Terms of Use y la Gemma Prohibited Use Policy (por los pesos Gemma) y la Apache 2.0 (por los pesos Qwen). El uso comercial está sujeto a las restricciones de Gemma, lo que debe revisarse antes de producción.
- Código remoto: requiere `trust_remote_code=True`; el loader `modeling_medusa.py` se ejecuta en tu máquina, por lo que conviene auditar los archivos `*_medusa.py` antes de cargarlo en entornos de producción.
- Madurez: 174 descargas y 0 likes, publicado y actualizado el 23-24 de diciembre de 2026, sin terceros independientes que hayan reproducido resultados.
- No hay soporte para cuantización, GGUF, vLLM ni Ollama, lo que limita las opciones de despliegue y optimización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Uunan/Medusa-5B
- Modelo base (Gemma 2 2B IT): https://huggingface.co/google/gemma-2-2b-it
- Modelo base (Qwen 3.5 2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Archivos de licencia y avisos dentro del repo: `LICENSE-APACHE-2.0`, `LICENSE-MEDUSA-MIT`, `NOTICE`
- Scripts incluidos en el repo: `joint.py`, `pilot_data.py`, `modeling_medusa.py`, `tokenization_medusa.py`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
