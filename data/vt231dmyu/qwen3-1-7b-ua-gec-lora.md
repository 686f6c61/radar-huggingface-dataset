# vt231dmyu/qwen3-1.7b-ua-gec-lora

## Resumen

qwen3-1.7b-ua-gec-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-1.7B para realizar corrección gramatical, ortográfica y de puntuación en ucraniano. Lo desarrolla el usuario vt231dmyu y se publica bajo licencia Apache 2.0 en Hugging Face. El adaptador está pensado para corregir errores, rusismos y calcos en una sola frase ucraniana sin modificar las frases que ya son correctas.

El entrenamiento se realizó mediante SFT con LoRA (r=16, lora_alpha=32, dropout 0.05, todas las capas lineales) sobre el corpus UA-GEC de Grammarly, en su partición gec-fluency, con 4000 frases de entrenamiento y 200 de validación. Se usó una sola época, LR 2e-4 con decaimiento coseno, batch 8, precisión fp16 y una GPU Tesla T4 durante 15,7 minutos. El modo de razonamiento está desactivado (enable_thinking=False).

Su relevancia radica en que demuestra que un modelo pequeño (1.7B parámetros) con un adaptador ligero (0,1 GB en el repositorio) puede superar en F0.5 a modelos más grandes como Qwen3-4B en una tarea concreta de corrección gramatical ucraniana, con un prompt corto y sin necesidad de ejemplos few-shot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA (PEFT) |
| Parámetros totales | 1.7B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (r=16, lora_alpha=32) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-1.7B tiene contexto nativo de 32K tokens, pero no se confirma en la ficha) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parámetros. El entrenamiento se realizó con SFT mediante la librería TRL y PEFT, con LoRA de rango 16, lora_alpha 32, dropout 0.05 y aplicado a todas las capas lineales. Se usó `assistant_only_loss=True`, una época, LR 2e-4 con schedule coseno, batch 8 y precisión fp16 sobre una Tesla T4 (15,7 minutos de entrenamiento).

Los datos provienen del corpus UA-GEC (Grammarly, CC BY 4.0), partición gec-fluency, con 4000 frases para entrenamiento y 200 para validación de la pérdida. El prompt de sistema usado tanto en entrenamiento como en inferencia es: "Виправ помилки в українському реченні. Відповідай лише виправленим реченням." El modo de razonamiento del modelo base está desactivado (`enable_thinking=False`), lo que evita la generación de etiquetas think y reduce la latencia.

## Capacidades

- Corrección ortográfica, gramatical y de puntuación en frases ucranianas.
- Detección y corrección de rusismos y calcos léxicos en ucraniano.
- Preservación de frases ya correctas (no las modifica).
- Generación de texto conversacional (heredada del modelo base Qwen3-1.7B).
- Soporte de plantilla de chat con roles system/user/assistant.
- Modo de razonamiento desactivado por defecto en el flujo de uso recomendado.
- Capacidad multilingüe limitada: el adaptador está especializado en ucraniano; el modelo base soporta más idiomas pero el adaptador puede degradar respuestas fuera de la tarea.

## Casos de uso

- Corrección automática de textos en ucraniano en editores y correctores ortográficos: el adaptador recibe una frase y devuelve la versión corregida, con una precisión del 69,5 % en la detección de ediciones según los resultados del autor.
- Preprocesamiento de corpus ucranianos para entrenamiento de otros modelos: normalizar frases con errores antes de incluirlas en datasets de SFT o fine-tuning.
- Moderación de contenido generado por usuarios en plataformas ucranianas: corregir automáticamente publicaciones o comentarios antes de mostrarlos, aunque con la cautela del recall del 33,1 %.
- Integración en pipelines de procesamiento de documentos: limpiar frases extraídas de OCR o transcripciones antes de almacenarlas en bases de datos.
- Asistencia a la redacción en herramientas de escritura: sugerir correcciones frase a frase en un editor colaborativo, aprovechando que el modelo no altera frases correctas.
- Evaluación comparativa de adaptadores LoRA: servir como referencia reproducible para medir el impacto de LoRA en tareas de GEC con modelos pequeños.
- Filtrado de calidad en datasets: identificar y corregir frases con errores antes de usarlas en tareas de evaluación o anotación.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 500 frases del test oficial de UA-GEC, con F0.5 a nivel de palabras y signos de puntuación, comparando con el mejor de dos correctores de referencia:

| Modelo / configuración | Precision (%) | Recall (%) | F0.5 (%) | Coincidencia exacta (%) |
|---|---:|---:|---:|---:|
| No corregir nada | 100 | 0 | 0 | 46,4 |
| Qwen3-1.7B, prompt "detallado + 4 ejemplos" | 38 | 14,3 | 28,6 | 45,8 |
| Qwen3-1.7B + LoRA, prompt corto | 69,5 | 33,1 | 56,9 | 52,4 |
| Qwen3-4B, prompt "detallado + 4 ejemplos" | 45,3 | 33,5 | 42,3 | 44,6 |

El adaptador LoRA con prompt corto obtiene el mejor F0.5 (56,9 %) y la mejor coincidencia exacta (52,4 %) de la comparativa, superando al modelo base con few-shot y a Qwen3-4B con few-shot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo de 1.7B en fp16 requiere aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor entrenó en una Tesla T4; para inferencia son suficientes GPUs consumer con 6-8 GB de VRAM en fp16, o menos con cuantización (no se especifican formatos de cuantización soportados).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores, aunque no se confirma en la ficha.
- Opciones de despliegue: el ejemplo de la model card usa `transformers` + `peft` con `PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El entrenamiento completo (1 época, 4000 frases) tardó 15,7 minutos en una Tesla T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F0.5 en UA-GEC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B + LoRA (este) | 1.7B + LoRA | No disponible | 56,9 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-1.7B (prompt detallado + 4 ejemplos) | 1.7B | No disponible | 28,6 % | Apache 2.0 | Hugging Face |
| Qwen3-4B (prompt detallado + 4 ejemplos) | 4B | No disponible | 42,3 % | Apache 2.0 | Hugging Face |
| No corregir nada (baseline) | — | — | 0 % | — | — |

No se dispone de comparativas con otros adaptadores LoRA específicos para GEC en ucraniano en la información proporcionada.

## Limitaciones y advertencias

- Recall del 33,1 %: el modelo deja pasar una parte importante de los errores presentes en las frases.
- Puede modificar el contenido de frases largas o romper URLs; el autor recomienda enmascarar enlaces y código antes de aplicar la corrección.
- El adaptador puede degradar las respuestas a peticiones fuera de la tarea de corrección gramatical; para esas consultas conviene desactivar el adaptador.
- Especializado únicamente en ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- No se han publicado datos sobre sesgos, alucinaciones ni comportamiento en dominios específicos (legal, médico, técnico).
- El repositorio tiene un tamaño de 0,1 GB y 38 descargas en el momento de la consulta; el ecosistema de usuarios y validación externa es reducido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B y el corpus UA-GEC (CC BY 4.0) tienen sus propias condiciones que deben respetarse.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/vt231dmyu/qwen3-1.7b-ua-gec-lora
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Corpus UA-GEC (Grammarly): https://github.com/grammarly/ua-gec
- Dataset en Hugging Face: https://huggingface.co/datasets/grammarly/ua-gec
