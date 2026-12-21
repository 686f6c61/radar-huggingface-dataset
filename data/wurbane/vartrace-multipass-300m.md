# WUrbane/vartrace-multipass-300m

## Resumen

VarTrace Multipass 300M es un repositorio que agrupa 16 modelos de 300M de parámetros fine-tuneados sobre la tarea sintética VarTrace, desarrollados por WUrbane (Wenbin Wang) en el marco del benchmark RebindEval. El objetivo del proyecto es estudiar si un modelo fine-tuneado en problemas de razonamiento generados por reglas ejecuta realmente el cómputo aprendido o si depende de la memoria, evaluando su comportamiento en números nuevos (Seen) y en nombres entrenados trasladados a roles que nunca ocuparon (Rebind).

Cada uno de los 16 checkpoints parte de una de dos bases preentrenadas con 24B de tokens —una entrenada con AdamW y otra con Muon— y se fine-tunea con AdamW o Muon durante 1, 2, 4 u 8 épocas, siempre reiniciando desde el checkpoint preentrenado. La arquitectura es Llama de 32 capas, hidden size 768, MLP de 3.072 y 12 cabezas de atención, con 302,0M de parámetros no-embedding y 499,0M totales.

Es relevante ahora porque aporta evidencia empírica sobre la divergencia entre optimizadores (Muon frente a AdamW) en tareas de variable binding y razonamiento simbólico, un área poco explorada en modelos pequeños y con datos sintéticos controlados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas, hidden size 768, MLP 3.072, 12 cabezas |
| Parámetros totales | 499,0M (302,0M no-embedding) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el ejemplo de uso carga en float32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Other (`base-model-terms`, heredada del modelo base) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

Los modelos siguen la arquitectura Llama estándar: transformer decoder-only con 32 capas, dimensión oculta 768, MLP de 3.072 y 12 cabezas de atención. El preentrenamiento se realizó sobre 24B de tokens a partir de dos checkpoints base: `OptimizerStudy/adamw_300m_4` (fuente AdamW) y `OptimizerStudy/muon_300m_4` (fuente Muon).

El fine-tuning se ejecuta sobre un bloque de la tarea VarTrace, con problemas de aritmética módulo 23 y asignación de variables. Se generan 16 combinaciones: dos fuentes de preentrenamiento × dos optimizadores de fine-tuning (AdamW o Muon) × cuatro duraciones (1, 2, 4 y 8 épocas). Los learning rates varían según la combinación: 1e-4 para AdamW→AdamW, 1e-3 para AdamW→Muon, 1e-5 para Muon→AdamW y 3e-4 para Muon→Muon. El número de pasos va de 682 (1 época) a 5.456 (8 épocas). Cada ejecución parte de nuevo del checkpoint preentrenado, lo que permite aislar el efecto de las épocas repetidas.

La innovación metodológica destacable es el protocolo de evaluación RebindEval, que distingue entre problemas Seen (números nuevos con los mismos roles) y Rebind (nombres entrenados movidos a roles que nunca ocuparon), diseñado para detectar si el modelo generaliza el cómputo o memoriza patrones superficiales.

## Capacidades

- Generación de texto autoregresiva en inglés sobre problemas de razonamiento simbólico y aritmética modular.
- Ejecución de cadenas de asignación de variables con dependencias (por ejemplo, cálculo de valores derivados en módulo 23).
- Razonamiento de múltiples pasos dentro de un mismo prompt (resolución de sistemas de asignaciones encadenadas).
- Evaluación de generalización mediante el protocolo RebindEval (Seen frente a Rebind).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre optimizadores: comparar el efecto de AdamW y Muon en el fine-tuning de modelos pequeños sobre tareas de razonamiento controladas, usando los 16 checkpoints como matriz experimental reproducible.
- Estudio de variable binding: analizar si un modelo de 300M ejecuta cómputo aprendido o memoriza, empleando la distinción Seen/Rebind del benchmark RebindEval.
- Experimentos de repetición de épocas: medir cómo evoluciona la brecha entre Seen y Rebind al pasar de 1 a 8 épocas, para estudiar sobreajuste y generalización en datos sintéticos.
- Validación de pipelines de evaluación: usar los checkpoints como referencia para probar implementaciones propias del protocolo RebindEval (prompts sin token BOS, decodificación greedy).
- Docencia y formación: ilustrar con un modelo pequeño y datos sintéticos cómo se diseñan benchmarks que separan memoria de cómputo en modelos de lenguaje.
- Reproducción de resultados del paper: los subdirectorios y `EXPORT.json` permiten reproducir las condiciones exactas de cada ejecución (learning rate, pasos, épocas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la sección "Why the Deficit Arises" y al apéndice "Repeated Training" del paper para los resultados, pero no incluye cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 2 GB para los pesos (499M parámetros × 4 bytes), más overhead de activaciones y KV cache.
- En float16/bfloat16: aproximadamente 1 GB de pesos.
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4090, etc.) y en GPUs de gama media con 4 GB o más.
- Opciones de despliegue: transformers (soporte nativo documentado), y previsiblemente llama.cpp, Ollama o vLLM al ser arquitectura Llama estándar, aunque no se documenta explícitamente en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VarTrace Multipass 300M | 499,0M totales (302,0M no-embedding) | No disponible | Razonamiento simbólico sintético, estudio de optimizadores | Other (base-model-terms) | Hugging Face |
| OptimizerStudy/adamw_300m_4 | 300M (arquitectura Llama) | No disponible | Checkpoint base preentrenado con AdamW | No disponible | Hugging Face |
| OptimizerStudy/muon_300m_4 | 300M (arquitectura Llama) | No disponible | Checkpoint base preentrenado con Muon | No disponible | Hugging Face |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (estudio de optimizadores sobre variable binding en 300M).

## Limitaciones y advertencias

- Modelo de nicho experimental: entrenado sobre una tarea sintética concreta (VarTrace, aritmética módulo 23), no es un modelo de propósito general.
- Riesgo de alucinación y de memorización: precisamente el objeto de estudio del benchmark; los modelos pueden fallar en problemas Rebind aunque acierten en Seen.
- Capacidades multilingües limitadas al inglés.
- Longitud de contexto no documentada; el ejemplo de uso emplea prompts cortos y `max_new_tokens=256`.
- Licencia `base-model-terms` heredada del modelo base: es necesario revisar los términos del checkpoint original antes de cualquier uso comercial.
- El repositorio ocupa 32,0 GB porque contiene 16 checkpoints completos; descargar solo el subdirectorio necesario.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- La evaluación debe replicar las condiciones de entrenamiento (sin token BOS, decodificación greedy) para obtener resultados comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-300m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset VarTrace v1: https://huggingface.co/datasets/WUrbane/vartrace-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_300m_4
