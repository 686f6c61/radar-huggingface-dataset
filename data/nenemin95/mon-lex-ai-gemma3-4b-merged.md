# Nenemin95/mon-lex-ai-gemma3-4b-merged

## Resumen

mon-lex-ai-gemma3-4b-merged es un ajuste fino (fine-tuning) del modelo Gemma 3 de 4.000 millones de parametros en su variante instruct, desarrollado por el usuario Nenemin95 y publicado en Hugging Face. El modelo parte del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/gemma-3-4b-it-unsloth-bnb-4bit`) y se ha fusionado (merged) tras el entrenamiento para producir pesos en safetensors de precision completa. La model card es minima: no documenta el dataset de entrenamiento, el objetivo del ajuste ni los hiperparametros utilizados.

Se trata de un modelo multimodal de tipo image-text-to-text, heredando la capacidad de Gemma 3 para procesar imagenes y texto. Con 4.300.079.472 parametros y un repositorio de 8,6 GB, esta pensado para despliegues relativamente ligeros. La relevancia practica es limitada por ahora: solo 46 descargas, cero likes, documentacion practicamente inexistente y un unico idioma declarado (ingles). Es un artefacto de experimentacion mas que un modelo listo para produccion.

La licencia declarada es Apache 2.0, aunque conviene tener en cuenta que los pesos derivan de Gemma 3, cuyos terminos originales de Google condicionan el uso comercial. El modelo se publico el 30 de noviembre de 2026 y se actualizo minutos despues el mismo dia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (Gemma 3 4B soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible; el checkpoint base era bnb-4bit, pero los pesos publicados son safetensors fusionados |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (declarada), sujeta a los terminos de Gemma 3 de Google |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 3 en su variante de 4.000 millones de parametros: un transformer decoder-only con atencion multimodal para entradas de imagen y texto. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, cabezas de atencion ni el mecanismo exacto de fusion vision-lenguaje, ya que la model card no lo detalla.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica el autor, con una velocidad declarada de 2x respecto a un entrenamiento convencional. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra etapa de alineacion, ni los hiperparametros. El modelo parte de un checkpoint cuantizado en 4 bits y posteriormente se fusiono, lo que implica que los pesos finales se reconstruyeron en precision completa a partir de los adaptadores o del entrenamiento sobre la version cuantizada. Esta practica puede introducir pequenas perdidas de calidad respecto a un entrenamiento nativo en precision completa.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Gemma 3 4B instruct.
- Procesamiento de imagen y texto (image-text-to-text): puede recibir imagenes junto a prompts textuales.
- Razonamiento basico y respuesta a preguntas.
- Generacion de codigo y matematicas a nivel de un modelo de 4B, sin datos especificos de rendimiento.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking o vision extendida: no documentado.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: el modelo cabe en una GPU de consumo y permite iterar sobre prompts sin infraestructura dedicada, aunque la falta de documentacion obliga a validar el comportamiento manualmente.
- Experimentacion academica con fine-tuning de Gemma 3: sirve como ejemplo de pipeline Unsloth + TRL + merge de pesos para investigadores que quieran reproducir el flujo.
- Descripcion de imagenes en ingles: al ser image-text-to-text, puede emplearse para generar leyendas o responder preguntas sobre imagenes en tareas de baja exigencia.
- Base para nuevos ajustes finos: al estar en safetensors y licencia Apache 2.0 declarada, puede servir como punto de partida para experimentos propios, siempre verificando los terminos de Gemma 3.
- Pruebas de integracion con text-generation-inference: el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, util para validar despliegues.
- Evaluacion comparativa de calidad frente a Gemma 3 4B original: util para medir cuanto aporta (o degrada) el ajuste del autor en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB.
- Cuantizacion a 8 bits: en torno a 4,5-5 GB de pesos; a 4 bits (GGUF/AWQ/GPTQ): en torno a 2,5-3 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090/3090 sin cuantizar y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (tag `endpoints_compatible`), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mon-lex-ai-gemma3-4b-merged | 4,3B | no disponible | en | apache-2.0 (sujeta a Gemma 3) | Hugging Face, 46 descargas |
| google/gemma-3-4b-it | 4,3B aprox. | contexto largo (segun Google) | multilingue | terminos Gemma | Hugging Face, ampliamente usado |
| Qwen2.5-VL-3B-Instruct | ~3B | 32K o superior segun variante | multilingue | Apache 2.0 | Hugging Face |
| Llama-3.2-3B-Instruct | 3,2B | 128K | multilingue | Llama 3.2 Community License | Hugging Face |

La comparativa es orientativa: el modelo de Nenemin95 no documenta contexto ni benchmarks, por lo que no puede situarse con rigor frente a las alternativas. Gemma 3 4B original es la referencia directa mas justa.

## Limitaciones y advertencias

- Documentacion inexistente: no se describe el dataset, el objetivo del ajuste ni los hiperparametros, lo que impide evaluar su calidad de forma fiable.
- Riesgo alto de alucinacion y comportamiento impredecible: al no haber benchmarks ni evaluaciones publicadas, no hay evidencia de que el fine-tuning mejore al modelo base.
- Solo ingles declarado: no apto para produccion en castellano u otros idiomas sin validacion previa.
- Licencia ambigua: aunque se declara Apache 2.0, los pesos derivan de Gemma 3, cuyos terminos de uso de Google prevalecen; verificar antes de uso comercial.
- Fusion de pesos desde un checkpoint 4-bit: posible degradacion de calidad frente a un entrenamiento nativo en precision completa.
- Sin garantias de mantenimiento: 46 descargas, cero likes y un unico autor; no hay comunidad ni soporte.
- No recomendado para produccion sin una evaluacion exhaustiva propia (toxicity, sesgos, robustez, tool calling, vision).

## Enlaces

- Hugging Face: https://huggingface.co/Nenemin95/mon-lex-ai-gemma3-4b-merged
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Gemma 3 (Google): https://huggingface.co/google/gemma-3-4b-it
- TRL (Hugging Face): https://github.com/huggingface/trl
