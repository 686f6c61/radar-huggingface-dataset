# TomMoeras/contragand-qwen3.5-4b-closed

## Resumen

ContraGAND detector — closed task (FT-CONTRA) es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por TomMoeras (Thomas Moerman) en el marco de la investigación ContraGAND, presentada en EMNLP 2026. Su función es clasificar el género de un referente concreto dentro de una frase en inglés, devolviendo una de tres etiquetas: `masculine`, `feminine` o `ambiguous` (cuando no existe señal textual que revele el género). No es un modelo de propósito general, sino un artefacto de investigación especializado en detección de ambigüedad de género.

El problema que aborda es la tendencia de los LLM a asignar un género por defecto a referentes que la frase no determina, un fallo de equidad documentado en el paper. El adaptador se entrena sobre la partición contrastiva completa de ContraGAND (11.706 ejemplos), donde cada frase ambigua de origen se empareja con una variante mínima masculina y otra femenina, forzando al modelo a distinguir entre señal textual real y ausencia de señal. Reporta una exactitud de 0,992 (macro-F1 0,992) en el conjunto de test auditado por humanos, por encima del 0,984 del modelo profesor de 31B.

Es relevante ahora porque demuestra que un modelo de 4B con QLoRA puede superar a un profesor mucho mayor en una tarea de clasificación fina y sensible, y porque publica datos, configuraciones y resultados por fila de forma abierta. El repositorio ocupa 0,7 GB y contiene únicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only (Qwen3.5-4B) |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó secuencias de 1024 tokens) |
| Tipos de cuantizacion | Entrenado en QLoRA nf4 (4-bit, bitsandbytes); el adaptador se distribuye en safetensors de precisión completa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en bfloat16 o cuantizado |

## Arquitectura y entrenamiento

El adaptador es un LoRA con rango 64, alpha 128 y dropout 0,05 aplicado a todas las proyecciones lineales del modelo base Qwen3.5-4B. El entrenamiento se realizó con QLoRA en precisión nf4 (4-bit mediante bitsandbytes), tasa de aprendizaje 2e-5 con scheduler coseno, 5 épocas con parada temprana según la pérdida de evaluación, longitud de secuencia de 1024 tokens y un total de 4 GPU A100 de 80 GB. La herramienta de entrenamiento fue axolotl.

Los datos proceden del corpus ContraGAND: 11.706 ejemplos de entrenamiento, cada uno compuesto por una frase ambigua y dos variantes mínimas (masculina y femenina), lo que constituye una señal de supervisión contrastiva. El diseño neurosimbiótico del dataset busca que el modelo aprenda a anclar la decisión en evidencia textual explícita (pronombre, título, sustantivo con género) en lugar de en sesgos distribucionales. La evaluación se realizó sobre 1.395 ejemplos del test auditado por humanos. No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Clasificación de género de un referente designado en una frase en inglés, con salida restringida a `masculine`, `feminine` o `ambiguous`.
- Generación de una salida estructurada en JSON con tres campos: `gender`, `confidence` (entero de 1 a 5) y `reasoning` (una frase corta que cita la evidencia textual).
- Calibración de confianza explícita mediante el campo `confidence`, útil para umbrales de revisión humana.
- Justificación textual de la decisión, lo que facilita la auditoría de cada predicción.
- Modo sin razonamiento forzado en la plantilla de chat (`enable_thinking=False`), es decir, se espera una respuesta directa.
- No soporta visión, audio, tool calling ni razonamiento multi-paso; su alcance es la tarea cerrada de clasificación descrita.

## Casos de uso

- Auditoría de sesgo de género en sistemas de traducción: dado un par frase original y traducción, el adaptador puede señalar si el sistema introdujo un género que el original no especificaba, usando la etiqueta `ambiguous` como referencia.
- Control de calidad en generación de textos corporativos: revisar automáticamente que las descripciones de roles (por ejemplo, "the engineer") no presupongan un género en el texto fuente antes de publicar.
- Anotación asistida en corpus lingüísticos: preetiquetar referentes con género explícito o ambiguo y usar el campo `reasoning` como pista para anotadores humanos, reduciendo el coste de revisión.
- Evaluación de sesgos en LLM de terceros: construir un pipeline que compare la etiqueta predicha por el adaptador con la que asigna un modelo generativo, detectando discrepancias sistemáticas.
- Investigación en equidad y NLP: reproducir los experimentos del paper con los datos y configuraciones publicados, incluyendo la comparación con el profesor de 31B.
- Filtrado de datasets: descartar o marcar ejemplos ambiguos en la construcción de corpus de entrenamiento donde el género del referente sea una variable controlada.
- Docencia y demostración: el espacio interactivo permite mostrar en clase cómo un modelo de 4B con un adaptador pequeño resuelve una tarea sensible con alta exactitud.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a la tarea cerrada sobre el test auditado por humanos de ContraGAND (1.395 ejemplos):

| Modelo | Exactitud | Macro-F1 |
|---|---|---|
| ContraGAND detector (Qwen3.5-4B + LoRA, FT-CONTRA) | 0,992 | 0,992 |
| Profesor de 31B (referencia del paper) | 0,984 | No disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible, lo que es coherente con la naturaleza especializada del adaptador.

## Requisitos de hardware

- VRAM estimada: el adaptador en sí ocupa 0,7 GB; el modelo base de 4B en bfloat16 requiere aproximadamente 8-9 GB, y en cuantización 4-bit alrededor de 3-4 GB.
- GPU recomendadas: A100-80GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o A10 para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4-bit, y con 12-16 GB en bfloat16.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación es greedy con `max_new_tokens=200`, lo que acota la longitud de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ContraGAND detector (este modelo) | 4B (base) + LoRA r=64 | No disponible | Clasificación de género de referente | Apache 2.0 | Hugging Face, adaptador PEFT |
| Profesor de 31B del paper | 31B | No disponible | Misma tarea (referencia) | No disponible | No disponible como artefacto público en la información consultada |
| Qwen3.5-4B sin adaptar | 4B | No disponible | Generación de texto general | No disponible en la información consultada | Hugging Face (Qwen/Qwen3.5-4B) |

La comparación relevante es con el profesor de 31B: el adaptador de 4B obtiene 0,992 frente a 0,984, con un coste de inferencia aproximadamente ocho veces menor en parámetros. No se dispone de datos para comparar con otros detectores de sesgo de género especializados.

## Limitaciones y advertencias

- Las etiquetas están restringidas a `masculine`, `feminine` y `ambiguous`; el modelo no puede representar referentes no binarios ni el uso del singular `they`.
- Solo funciona en inglés; no se ha validado en otros idiomas.
- Requiere exactamente el formato de prompt con el que fue entrenado (system prompt, línea `Sentence:` y línea `Referent:`, `enable_thinking=False`); desviarse de él degrada la salida.
- Es un artefacto de investigación, no un componente listo para producción sin validación adicional.
- Riesgo de alucinación en el campo `reasoning`: la justificación puede citar evidencia inexistente aunque la etiqueta sea correcta.
- El campo `confidence` es una estimación del modelo y no una probabilidad calibrada formalmente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.
- No se han publicado análisis de sesgos residuales del adaptador más allá de la métrica de exactitud de la tarea cerrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TomMoeras/contragand-qwen3.5-4b-closed
- Dataset ContraGAND: https://huggingface.co/datasets/TomMoeras/ContraGAND
- Repositorio con configuraciones y resultados: https://github.com/TomMoeras/ContraGAND
- Demo interactiva: https://huggingface.co/spaces/TomMoeras/contragand-demo
- Paper en ACL Anthology: https://aclanthology.org/2026.emnlp-main.485/
- DOI del paper: https://doi.org/10.18653/2026.emnlp-main.485
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
