# sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1

## Resumen

`gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (SFT con LoRA) del modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (configuración de serie `s01m_language_medium`, semilla 11). El modelo se ha entrenado sobre el dataset `sanggusti/gsm8k-en-rft` (914 filas, revisión fijada) con método RFT-SFT en LoRA, y está orientado a tareas de razonamiento matemático de tipo GSM8K en inglés.

Su relevancia es acotada: se trata de un artefacto de investigación más que de un modelo listo para producción. La model card declara explícitamente que el checkpoint no ha sido evaluado ("unevaluated"), por lo que no existen métricas publicadas que permitan verificar su rendimiento frente al modelo base. La arquitectura subyacente es la del Qwen3.5-2B original (familia `qwen3_5_text`), con pesos en formato safetensors y un tamaño de repositorio de 7,7 GB.

A pesar de que la model card incluye la etiqueta `low-resource` y `indonesian-languages`, el propio autor especifica que el idioma de entrenamiento es `en` y el dataset es GSM8K en inglés; la relación con lenguas indonesias no queda explicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5_text`, transformer decoder-only según el modelo base) |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no inferir tamaño a partir de los pesos) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | inglés (`en`) según la model card |
| Licencia | MIT (declarada en la model card; el campo de licencia de la ficha HF figura como no disponible) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Metodo de ajuste | SFT con LoRA (RFT-SFT), r=16, alpha=32, dropout=0,05, all-linear |
| Dataset de entrenamiento | sanggusti/gsm8k-en-rft (914 filas, revisión `5c8d0bac...`) |
| Hiperparametros | batch 4, lr 2e-4, cosine, 3 épocas, warmup 0,03, weight_decay 0,0 |
| Libreria | transformers |
| Tamano del repo | 7,7 GB |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 orientado a texto (`qwen3_5_text`). No se ha modificado la arquitectura: el ajuste se realiza mediante LoRA sobre módulos lineales, con `lora_r=16`, `lora_alpha=32`, `lora_dropout=0,05` y `train_on_inputs=True`. Los módulos objetivo listados incluyen proyecciones estándar de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de módulos específicos de la arquitectura Qwen3.5 (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere la presencia de componentes de atención lineal o híbrida en el modelo base; no se dispone de más detalle técnico.

El entrenamiento usa 914 filas del dataset `sanggusti/gsm8k-en-rft` durante 3 épocas, con batch de 4, tasa de aprendizaje 2e-4, scheduler coseno con 0,5 ciclos, warmup del 3 % y `max_grad_norm=1,0`. El método se etiqueta como RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) dentro de un estudio de "native-preference-tuning". No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo fases adicionales de RLHF o DPO. Tampoco se describe ninguna innovación técnica propia del checkpoint más allá del procedimiento de ajuste.

## Capacidades

- Generación de texto en inglés, con foco en razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos).
- Resolución de problemas matemáticos de primaria/secundaria en formato de cadena de razonamiento, presumiblemente por el formato del dataset de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del propio formato de respuesta.
- Capacidades multilingües: solo inglés declarado; no hay evidencia de otros idiomas.
- No se documenta modo de pensamiento explícito, visión, audio ni otras capacidades especiales.
- No se documenta ninguna capacidad más allá de las derivadas del modelo base, que no se detallan en la información disponible.

## Casos de uso

- Investigación en ajuste fino de modelos pequeños: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de RFT-SFT con LoRA sobre Qwen3.5-2B, gracias a la semilla fijada (11) y a la configuración de serie documentada.
- Evaluación comparativa de métodos de preferencia: puede usarse como una celda concreta dentro de una matriz de experimentos (configuración `s01m_language_medium`) para comparar contra otros checkpoints del mismo estudio.
- Generación de soluciones a problemas GSM8K en inglés: el modelo está ajustado específicamente sobre ese dominio, por lo que es adecuado para experimentos de razonamiento aritmético de pocos pasos en entornos de investigación.
- Prototipado de asistentes matemáticos de bajo coste: al derivar de un modelo de 2B, puede desplegarse en hardware modesto para pruebas de concepto de resolución de problemas escolares, siempre que se valide su precisión antes de usarlo.
- Base para ajustes posteriores: al ser un checkpoint LoRA-SFT, puede servir como inicialización para nuevos ciclos de SFT o DPO en dominios relacionados.
- Análisis de linaje y reproducibilidad: el repositorio documenta revisiones de dataset, hiperparámetros y configuración de serie, lo que lo hace útil como ejemplo de trazabilidad experimental en trabajos de ajuste fino.
- No se recomienda su uso en producción sin evaluación previa, dado que el autor declara el checkpoint como no evaluado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evals of this checkpoint found in `logs/` (unevaluated)" y "Unevaluated: matrix cells planned but never run (no sweep exports)". No hay datos de MMLU, GSM8K, HumanEval ni de ninguna otra prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repositorio ocupa 7,7 GB, pero el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de esa cifra.
- GPU recomendadas: no disponible. Al derivar de un modelo base de 2B, es razonable esperar que quepa en GPU de consumo (por ejemplo, RTX 3060/4060/4090) en cuantizaciones de 4-8 bits, pero esto no está confirmado en la información proporcionada.
- Cabe en consumer GPU: no confirmado; depende del formato de pesos y de la cuantización, no documentados.
- Opciones de despliegue: la librería declarada es `transformers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni se publican cuantizaciones GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1 | no disponible (base 2B) | no disponible | no evaluado | MIT (según model card) | Hugging Face |
| Qwen/Qwen3.5-2B (modelo base) | 2B (según nombre) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Otros checkpoints del estudio s01m_language_medium | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría. La única referencia clara es el modelo base Qwen/Qwen3.5-2B, del que este checkpoint es un ajuste LoRA-SFT; no se han publicado métricas que permitan medir la ganancia o pérdida respecto al base.

## Limitaciones y advertencias

- Checkpoint no evaluado: el autor declara explícitamente que no existen evaluaciones ("unevaluated") y que las celdas de la matriz de experimentos planificadas nunca se ejecutaron.
- Riesgo de alucinación: no cuantificado; al ser un ajuste sobre un dataset pequeño (914 filas) de un modelo de 2B, el riesgo en dominios fuera de GSM8K es alto y no está medido.
- Sesgos conocidos: no documentados. El dataset de entrenamiento es GSM8K en inglés, con la distribución y sesgos propios de ese corpus.
- Limitaciones de idioma: solo se declara inglés (`en`); no hay evidencia de competencia en castellano ni en otros idiomas. Las etiquetas `low-resource` e `indonesian-languages` de la model card no se corresponden con el idioma de entrenamiento declarado y su significado no está explicado.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como "no disponible"; conviene verificar la licencia aplicable antes de uso comercial.
- Caveat de producción: al ser un artefacto de investigación sin evaluación, no es adecuado para despliegue en producción sin una validación exhaustiva propia.
- Tamaño del repositorio (7,7 GB) desproporcionado respecto a un modelo base de 2B: probablemente incluye pesos en precisión completa y artefactos de entrenamiento; no se detalla su contenido.
- No se documenta el número de tokens de entrenamiento ni la composición completa del dataset, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01m_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
