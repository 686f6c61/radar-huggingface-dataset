# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de aproximadamente 2.031 millones de parametros, desarrollado por reaperdoesntknow (Convergent Intelligence LLC: Research Division), obtenido mediante destilacion de conocimiento del profesor Qwen/Qwen3-30B-A3B-Instruct-2507 sobre el estudiante base Qwen/Qwen3-1.7B. El objetivo es trasladar capacidades de razonamiento STEM (matematicas, fisica, ingenieria, biologia) a un modelo de 1.7B apto para entornos edge, donde un modelo de 30B no es viable. La propuesta tecnica central es una destilacion informada por discrepancia (DISC v3), que pondera dinamicamente los tokens de pivote del razonamiento en lugar de tratar todos los tokens por igual.

El modelo se entrena sobre 6.122 muestras de chain-of-thought STEM procedentes de 10 datasets especializados (fisica, algebra lineal, electromagnetismo, biologia molecular, fisiologia, mecanica clasica, ecuaciones diferenciales, ingenieria y matematicas). Frente a la destilacion clasica, introduce tres operadores sobre la dinamica de entrenamiento: ponderacion de la KL por token segun saltos locales de discrepancia, suavizado de tokens de alta entropia del estudiante y regularizacion por energia de discrepancia. Es relevante porque propone una metodologia reproducible para mejorar la fidelidad estructural del razonamiento en modelos pequenos sin aumentar el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parametros totales | ~2.031.739.904 (2.031M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de entrenamiento; no se especifica la ventana nativa del base) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones GGUF/INT8 no documentadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 causal decoder-only del base Qwen/Qwen3-1.7B, con ~2.031M parametros en bf16. El profesor es Qwen/Qwen3-30B-A3B-Instruct-2507 (MoE de 30B totales y 3B activos). El entrenamiento se realiza en una sola epoca sobre 6.122 muestras (5.815 de entrenamiento y 307 de evaluacion), con batch efectivo de 8 mediante acumulacion de gradientes, AdamW, learning rate 1.5e-5 con decaimiento coseno y 30 pasos de warmup, clipping de gradiente 1.0 y temperatura de destilacion 2.0.

La innovacion principal es la destilacion informada por discrepancia, con tres componentes combinados en la funcion de perdida: L = 0.55·CE_weighted + 0.45·KD_disc + 0.02·E_disc. El termino CE pondera mas los tokens dentro del tramo de derivacion (identificado entre las marcas "Proof:" y "Final Answer:"), con un peso que decae linealmente de 2.5x a 1.5x durante el entrenamiento. El termino KD aplica un operador de discrepancia discreto sobre la secuencia de KL por token: los tokens con saltos de discrepancia superiores a media + 2 sigma se clasifican como pivotes de razonamiento y reciben un amplificador de 3.0x. Ademas, los tokens con entropia del estudiante superior a media + 1 sigma se suavizan con una ventana de 3 tokens antes de calcular la KL, y la energia de discrepancia se registra y regulariza con lambda = 0.02 para evitar que la perdida media mejore a costa de degradar las transiciones duras del razonamiento.

## Capacidades

- Generacion de texto en ingles con enfasis en cadenas de razonamiento STEM.
- Razonamiento matematico y fisico con estructura de demostracion (tramos "Proof:" y "Final Answer:").
- Resolucion de problemas de algebra lineal, ecuaciones diferenciales, mecanica clasica, electromagnetismo, ingenieria, biologia molecular y fisiologia.
- Generacion de texto conversacional (tag "conversational").
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera de la cadena de pensamiento.
- Capacidades multilingues limitadas al ingles segun la metadata.
- No se documenta vision, audio ni modo de pensamiento explicito con etiquetas think.

## Casos de uso

- Tutoria STEM en dispositivos edge: el modelo cabe en GPU de consumo y puede ejecutarse localmente para explicar derivaciones paso a paso de fisica o matematicas, aprovechando el enfasis de entrenamiento en estructura de prueba.
- Generacion de soluciones razonadas para problemas de algebra lineal y ecuaciones diferenciales: util como asistente de estudio que produce la derivacion completa antes de la respuesta final.
- Prototipado de asistentes educativos offline: al ser Apache 2.0 y de 1.7B, se puede integrar en aplicaciones de escritorio o moviles sin depender de API externa.
- Filtrado y verificacion de explicaciones cientificas: el modelo puede generar cadenas de razonamiento para comparar con soluciones de referencia en pipelines de evaluacion de datasets STEM.
- Generacion de contenido tecnico en ingles para documentacion de laboratorio o apuntes de ingenieria, con contexto de 1024 tokens suficiente para problemas acotados.
- Base para fine-tuning posterior en dominios STEM especificos: al estar destilado sobre 10 dominios, sirve como punto de partida para ajuste con datos propios manteniendo un coste de computo bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4-5 GB para pesos (2.031M parametros x 2 bytes) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 2,5-3 GB y en 4 bits 1,5-2 GB (estimacion, el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16; RTX 3060/4060 en adelante; A100/H100 solo si se busca throughput alto.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs integradas con suficiente memoria tras cuantizacion.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag tgi y endpoints_compatible), y en principio llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B | ~2.031M | 1024 (entrenamiento) | Destilacion STEM con discrepancia | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en la ficha | Base generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / 3B activos | no disponible en la ficha | Profesor MoE instruct | Apache 2.0 | Hugging Face |

El modelo destilado comparte licencia Apache 2.0 con el base y el profesor, pero se especializa en STEM con cadenas de razonamiento estructuradas a cambio de un contexto de entrenamiento corto (1024 tokens) y soporte solo en ingles. Frente al base Qwen3-1.7B, la diferencia declarada es la metodologia de destilacion, sin benchmarks publicados que cuantifiquen la mejora.

## Limitaciones y advertencias

- Ventana de contexto de entrenamiento de solo 1024 tokens: problemas o derivaciones largas pueden truncarse o degradar la calidad.
- Entrenado exclusivamente en ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion en derivaciones largas, especialmente fuera de los dominios cubiertos por el dataset.
- El modelo esta especializado en STEM; su comportamiento conversacional general puede ser inferior al del base.
- No se publican benchmarks ni evaluaciones independientes que validen las mejoras declaradas por la metodologia DISC v3.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El tamano del repositorio (12,2 GB) es muy superior al de los pesos en bf16, lo que sugiere artefactos adicionales no documentados; conviene revisar los archivos antes de descargar.
- No se documenta soporte de tool calling, agentes ni cuantizaciones listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Datasets de entrenamiento (prefijo 0xZee): https://huggingface.co/0xZee (dataset-CoT-Theoretical-Mechanics-307, dataset-CoT-Linear-Algebra-667, dataset-CoT-Electromagnetism-580, dataset-CoT-Molecular-Biology-71, dataset-CoT-Physiology-114, dataset-CoT-Classical-Mechanics-343, dataset-CoT-Differential-Equations-636, dataset-CoT-Physics-2254, dataset-CoT-Engineering-574, dataset-CoT-mathematics)
