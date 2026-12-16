# vt231dmyu/qwen3-1.7b-ua-gec-lora

## Resumen

`vt231dmyu/qwen3-1.7b-ua-gec-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-1.7B, entrenado mediante SFT para corrección gramatical de oraciones en ucraniano. Lo desarrolla el usuario vt231dmyu como trabajo de laboratorio de la asignatura «Sistemas de inteligencia artificial» de la Universidad Politécnica de Zhytomyr (grupo VT-23-1, autor Dzhahur Makar Yuriyovych). El adaptador corrige errores ortográficos, de puntuación y gramaticales, así como rusismos y calcos, en una sola oración ucraniana, y está diseñado para no alterar oraciones que ya son correctas.

El modelo resuelve un problema concreto y acotado: la corrección de errores gramaticales (GEC) en ucraniano, un idioma con menos recursos que el inglés y con interferencia frecuente del ruso. Se entrena sobre el corpus UA-GEC de Grammarly (capa `gec-fluency`), con 4000 oraciones de entrenamiento y 200 de validación. El resultado es un adaptador de 0.2 GB que, combinado con Qwen3-1.7B, alcanza un F0.5 del 55.7 % en el conjunto de test oficial de UA-GEC, superando al modelo base sin adaptar (26.8 %) y a Qwen3-4B con prompt detallado (33.5 %).

Es relevante porque demuestra que un ajuste fino ligero (LoRA r=16) sobre un modelo pequeño de 1.7B parámetros puede superar a modelos más grandes en una tarea lingüística específica de un idioma de recursos medios, con un coste de entrenamiento de 15.5 minutos en una Tesla T4. El adaptador está pensado exclusivamente para la tarea de corrección: fuera de ese uso debe desactivarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible (adaptador de 0.2 GB; el modelo base tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Tamano del repo | 0.2 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Dataset de entrenamiento | grammarly/ua-gec (capa gec-fluency) |
| Hiperparametros LoRA | r=16, lora_alpha=32, dropout 0.05, todas las capas lineales |
| Entrenamiento | 1 época, LR 2e-4 (cosine), batch 8, fp16, Tesla T4, 15.5 min |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un modelo transformer decoder-only de 1.7B parámetros. El ajuste se realiza con LoRA de rango 16 y alpha 32, dropout 0.05, aplicado a todas las capas lineales del modelo base. El entrenamiento emplea SFT con `assistant_only_loss=True` (la pérdida se calcula solo sobre la respuesta del asistente), una época, tasa de aprendizaje 2e-4 con decaimiento coseno, batch de 8 y precisión fp16, durante 15.5 minutos en una GPU Tesla T4.

Los datos provienen del corpus UA-GEC de Grammarly (licencia CC BY 4.0), capa `gec-fluency`: 4000 oraciones para entrenamiento y 200 para validación de la pérdida. Durante el entrenamiento y la inferencia se usa un prompt de sistema fijo en ucraniano («Виправ помилки в українському реченні. Відповідай лише виправленим реченням.», es decir, «Corrige los errores en la oración ucraniana. Responde solo con la oración corregida.») y se desactiva el modo de razonamiento del modelo base (`enable_thinking=False`). No se menciona uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Corrección ortográfica, de puntuación y gramatical en oraciones individuales en ucraniano.
- Detección y corrección de rusismos y calcos léxicos en ucraniano.
- Preservación de oraciones ya correctas (no las modifica).
- Generación de texto conversacional en formato chat (heredada del modelo base), aunque el adaptador está especializado en la tarea de corrección.
- Modo de razonamiento desactivado durante el entrenamiento e inferencia (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Corrección de textos en editores y procesadores de texto: el adaptador puede integrarse como paso de revisión oración por oración para detectar y corregir errores ortográficos, de puntuación y gramaticales en ucraniano, con la ventaja de que no altera oraciones correctas.
- Normalización de contenido generado por usuarios: en plataformas con comentarios o publicaciones en ucraniano, se puede aplicar el adaptador para limpiar errores frecuentes antes de almacenar o mostrar el texto.
- Preprocesado para pipelines de NLP en ucraniano: como paso previo a tareas de análisis de sentimiento, clasificación o traducción, el adaptador reduce el ruido gramatical y los rusismos del texto de entrada.
- Detección de rusismos y calcos en corpus ucranianos: el adaptador está entrenado para corregir interferencias del ruso, por lo que puede usarse en tareas de normalización lingüística o auditoría de textos.
- Asistencia a la redacción académica o administrativa: para revisar oraciones individuales en documentos ucranianos antes de su publicación, con la advertencia de que el recall es limitado (alrededor de un tercio).
- Evaluación comparativa de modelos GEC: el adaptador sirve como referencia reproducible para comparar el rendimiento de modelos pequeños ajustados con LoRA frente a modelos más grandes con prompt en tareas de corrección gramatical.
- Prototipado educativo: al ser un trabajo de laboratorio con coste de entrenamiento de 15.5 minutos en T4, es un ejemplo práctico de ajuste fino ligero para investigadores y estudiantes que quieran replicar el flujo SFT + LoRA.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 oraciones del conjunto de test oficial de UA-GEC. La métrica F0.5 se calcula a nivel de palabras y signos de puntuación, comparando con el mejor de dos correctores de referencia.

| Modelo / configuración | Precision (%) | Recall (%) | F0.5 (%) | Coincidencia exacta (%) |
|---|---:|---:|---:|---:|
| No corregir nada | 100 | 0 | 0 | 46.4 |
| Qwen3-1.7B, prompt «detallado» | 34.8 | 14 | 26.8 | 44.8 |
| Qwen3-1.7B + LoRA, prompt corto | 67.5 | 32.8 | 55.7 | 52 |
| Qwen3-4B, prompt «detallado» | 34.6 | 29.8 | 33.5 | 33.8 |

El adaptador LoRA mejora el F0.5 del modelo base de 26.8 % a 55.7 % y supera a Qwen3-4B con prompt detallado (33.5 %), con una precisión del 67.5 % y una coincidencia exacta del 52 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0.2 GB; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3.4 GB de VRAM (más overhead de activaciones y caché KV). No se proporcionan cifras oficiales de VRAM en la información disponible.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 (15.5 minutos). Para inferencia, cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente en fp16; no se documentan requisitos específicos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060), aunque no se confirma en la información disponible.
- Opciones de despliegue: la model card muestra uso con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador LoRA sobre safetensors, requeriría cargar el modelo base y aplicar el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F0.5 en UA-GEC test (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B + LoRA (este adaptador) | 1.7B base + LoRA r=16 | No disponible | 55.7 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen3-1.7B (sin adaptar, prompt detallado) | 1.7B | No disponible | 26.8 | Apache 2.0 | Hugging Face |
| Qwen3-4B (prompt detallado) | 4B | No disponible | 33.5 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros correctores GEC en ucraniano en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Recall bajo: alrededor de un tercio (32.8 %). La mayoría de calcos y errores léxicos no se detectan.
- En ocasiones modifica el contenido de oraciones largas con estilo directo (discurso directo) y puede estropear URL; se recomienda enmascarar enlaces y código antes de aplicar el adaptador.
- El adaptador aprende a tratar cualquier entrada como texto a corregir, por lo que debe desactivarse para otras tareas (generación libre, preguntas, etc.).
- Está entrenado únicamente para ucraniano; no se documenta soporte para otros idiomas.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus de un único dominio (UA-GEC) puede tener un rendimiento inferior en registros muy distintos.
- Riesgo de alucinación: no se documenta explícitamente, pero al ser un modelo generativo aplicado a corrección, existe el riesgo de reescrituras no deseadas, como se indica en las limitaciones.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- El adaptador es un trabajo de laboratorio académico; no se documenta validación en producción ni pruebas de robustez más allá del conjunto de test de UA-GEC.

## Enlaces

- Hugging Face: https://huggingface.co/vt231dmyu/qwen3-1.7b-ua-gec-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Corpus UA-GEC: https://github.com/grammarly/ua-gec
