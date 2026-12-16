# WUrbane/igsm-optimizer-arms-300m

## Resumen

`WUrbane/igsm-optimizer-arms-300m` es una familia de 36 modelos de 300M de parámetros publicados por el usuario WUrbane como parte del proyecto de investigación RebindEval, un benchmark que estudia si un modelo ajustado con problemas de razonamiento generados por reglas ejecuta el cómputo aprendido o depende de la memorización. La familia compara AdamW y Muon como optimizadores, y en concreto los "component arms" asignan Muon a un subconjunto de las matrices ocultas de atención y MLP y AdamW al resto, desde ninguna matriz (AdamW puro) hasta todas (Muon puro).

Cada uno de los 36 modelos parte de un checkpoint base de 300M preentrenado con AdamW (`OptimizerStudy/adamw_300m_4`) o con Muon (`OptimizerStudy/muon_300m_4`), ambos entrenados sobre 24B de tokens, y se ajusta durante una época en la tarea iGSM con el dataset `WUrbane/rebindeval-igsm-v1`. La evaluación compara rendimiento en números nuevos ("Seen") frente a nombres entrenados reubicados en roles que nunca ocuparon ("Rebind"), lo que permite medir si el modelo generaliza la regla o la memoriza.

El interés actual es metodológico más que de producto: es un conjunto de artefactos de investigación para estudiar cómo la elección de optimizador y la proporción de parámetros actualizados con Muon afectan a la generalización composicional en modelos pequeños de arquitectura Llama. No está pensado como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 32 capas, hidden size 768, MLP size 3.072, 12 cabezas de atención |
| Parámetros totales | 499,0M (302,0M no-embedding) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` / `base-model-terms` (términos del modelo base) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar del estilo Llama, con 32 capas, dimensión oculta de 768, tamaño de MLP de 3.072 y 12 cabezas de atención. El modelo total tiene 499,0M de parámetros, de los cuales 302,0M son no-embedding. Los checkpoints base (`adamw_300m_4` y `muon_300m_4`) se preentrenaron con 24B de tokens, uno con AdamW y otro con Muon.

El ajuste se realiza durante una época sobre la tarea iGSM, con problemas de razonamiento generados por reglas a partir del dataset sintético `WUrbane/rebindeval-igsm-v1`. La innovación experimental es la asignación híbrida de optimizadores: en cada "component arm", Muon actualiza un subconjunto concreto de matrices ocultas (W_Q, W_K, W_V, W_O, gate, up, down, o combinaciones como `qk`, `vo`, `attn`, `ffn_every3`) y AdamW actualiza el resto, con tasas de aprendizaje específicas por brazo (por ejemplo, 3e-4 para AdamW puro y 1e-5 para Muon puro en el brazo `none`, y 1e-3 / 1e-4 en el resto). La proporción de parámetros ocultos bajo Muon varía desde el 0 % hasta el 100 %, lo que permite aislar el efecto del optimizador por componente. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto autoregresiva en inglés con arquitectura Llama estándar.
- Resolución de problemas de razonamiento sintéticos de la familia iGSM (aritmética y reglas composicionales).
- Evaluación de generalización composicional mediante los conjuntos "Seen" (números nuevos) y "Rebind" (nombres entrenados en roles nuevos).
- Capacidad de ejecutar cómputo aprendido frente a memorizar, objeto central del benchmark RebindEval.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está orientado a la tarea iGSM.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre optimizadores: comparar AdamW, Muon y asignaciones híbridas por componente (atención frente a MLP) en un mismo presupuesto de ajuste, usando los 36 brazos como condiciones controladas.
- Estudio de generalización composicional: medir la brecha entre "Seen" y "Rebind" para determinar si un modelo ejecuta la regla o la memoriza, y cómo varía con la proporción de parámetros bajo Muon.
- Reproducción de experimentos de preentrenamiento a pequeña escala: los checkpoints base de 300M y 24B de tokens permiten reproducir curvas de optimizador en un único nodo con GPU consumer o de gama media.
- Análisis de intervenciones a nivel de actualización: el paper asociado incluye un apéndice de "Update-Level Interventions" que estos brazos permiten replicar y extender.
- Docencia y formación: conjunto didáctico para explicar diferencias entre optimizadores de primer orden y ortogonalizados en transformers pequeños.
- Desarrollo de benchmarks propios: reutilizar el dataset `rebindeval-igsm-v1` y los registros de evaluación (`rebindeval-results`) como plantilla para nuevas tareas de binding de variables.
- Validación de pipelines de ajuste: usar un brazo concreto como caso de prueba para verificar que un framework de entrenamiento aplica correctamente optimizadores distintos a subconjuntos de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la sección "Why the Deficit Arises" y al apéndice "Update-Level Interventions" del paper de RebindEval para los resultados, pero no incluye cifras numéricas en el texto proporcionado. Los registros de evaluación están publicados en el dataset `WUrbane/rebindeval-results`.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para los 499,0M de parámetros (unos 998 MB de pesos), más overhead de activaciones y KV cache.
- VRAM estimada en fp32: aproximadamente 2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` (librería declarada); vLLM, llama.cpp, Ollama o TGI son compatibles en principio con arquitectura Llama, aunque no se documentan conversiones a GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio ocupa 71,9 GB porque contiene los 36 checkpoints en subcarpetas; cada checkpoint individual es de unos 1-2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WUrbane/igsm-optimizer-arms-300m` | 499,0M totales (302,0M no-embedding) | No disponible | Investigación de optimizadores (AdamW/Muon) en iGSM | `other` / base-model-terms | Hugging Face |
| `OptimizerStudy/adamw_300m_4` | 300M (checkpoint base) | No disponible | Preentrenamiento con AdamW, 24B tokens | No disponible | Hugging Face |
| `OptimizerStudy/muon_300m_4` | 300M (checkpoint base) | No disponible | Preentrenamiento con Muon, 24B tokens | No disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (modelos de 300M orientados a razonamiento sintético con comparación de optimizadores) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado para uso en producción ni para tareas de propósito general; su dominio es la tarea iGSM.
- Idioma: solo inglés según la model card.
- Riesgo de alucinación: no evaluado en la información disponible; el benchmark RebindEval mide precisamente si el modelo memoriza en lugar de generalizar, lo que supone un riesgo de fallo en entradas fuera de distribución.
- Licencia: `other` con nombre `base-model-terms`; es necesario revisar los términos del modelo base antes de cualquier uso comercial.
- Contexto: la longitud de contexto no está documentada, lo que impide planificar despliegues con entradas largas.
- Tamaño del repositorio: 71,9 GB por contener 36 checkpoints; hay que descargar solo la subcarpeta del brazo de interés.
- Sin datos de benchmarks públicos en la información disponible; cualquier afirmación de rendimiento requiere consultar el paper y el dataset de resultados.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WUrbane/igsm-optimizer-arms-300m
- Página del proyecto RebindEval: https://wenbinwang12.github.io/RebindEval/
- Código en GitHub: https://github.com/WenbinWang12/RebindEval
- Colección de modelos RebindEval: https://huggingface.co/collections/WUrbane/rebindeval-models-6b02e99f64daa99e5a95a36a
- Dataset de entrenamiento: https://huggingface.co/datasets/WUrbane/rebindeval-igsm-v1
- Registros de evaluación: https://huggingface.co/datasets/WUrbane/rebindeval-results
- Modelo base AdamW: https://huggingface.co/OptimizerStudy/adamw_300m_4
- Modelo base Muon: https://huggingface.co/OptimizerStudy/muon_300m_4
