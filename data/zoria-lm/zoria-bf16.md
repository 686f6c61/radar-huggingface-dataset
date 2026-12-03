# zoria-lm/Zoria-BF16

## Resumen

Zoria-BF16 es la version en precision completa (BF16) del modelo Zoria, un ajuste fino (finetune) del modelo multimodal google/gemma-4-31B-it desarrollado por el colectivo zoria-lm. Se trata de un modelo de 31.273.088.876 parametros (31B) orientado a generacion de texto y razonamiento, con un enfasis explicito en el idioma ucraniano (uk) complementado con ingles (en). Su proposito principal es ofrecer una variante especializada linguisticamente del Gemma 4 de Google, manteniendo la arquitectura y capacidades del modelo base pero reforzando el rendimiento en ucraniano.

Este repositorio concreto contiene los pesos originales en BF16 (aproximadamente 62 GB) antes de la cuantizacion a FP8. Segun la model card, esta pensado para reentrenamiento posterior, cuantizacion propia o despliegue en entornos donde FP8 no esta soportado. Para inferencia convencional, el autor recomienda usar la variante FP8 (zoria-lm/Zoria, ~33 GB), que es sobre la que se realizaron todas las mediciones reportadas.

La relevancia de este lanzamiento radica en dos factores: por un lado, la escasez de modelos de gran tamano con soporte nativo y entrenamiento especifico en ucraniano; por otro, la licencia Apache 2.0, que permite uso comercial sin las restricciones adicionales que suelen acompanar a los modelos Gemma. La ventana de contexto declarada es de 256K tokens, y el modelo hereda la capacidad image-text-to-text del Gemma 4 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (heredada de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 (31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (segun badge de la model card); ejemplo de despliegue con `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (este repo); FP8 disponible en zoria-lm/Zoria; otras cuantizaciones no disponibles |
| Idiomas soportados | Ucraniano (uk), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El modelo se presenta como un finetune de google/gemma-4-31B-it, por lo que hereda la arquitectura del Gemma 4 de 31B, descrito con capacidad image-text-to-text (multimodal texto-imagen) y etiquetado como razonamiento (reasoning). El pipeline declarado es text-generation y la libreria es transformers.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o similares. Tampoco se especifican innovaciones tecnicas propias del ajuste. La unica informacion sobre el proceso es que este repositorio contiene los pesos BF16 previos a la cuantizacion FP8, y que las mediciones de rendimiento se realizaron sobre el checkpoint FP8. Cualquier dato adicional sobre el entrenamiento debe consultarse en la model card de zoria-lm/Zoria, que no forma parte de la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ucraniano e ingles.
- Razonamiento (etiqueta reasoning declarada por el autor); no se detalla si emplea modo thinking explicito ni etiquetas think.
- Procesamiento image-text-to-text heredado del Gemma 4 base (entrada de imagen y texto).
- Capacidad multimodal declarada por el tag del modelo base; el pipeline del repo es text-generation.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ucraniano e ingles segun los metadatos.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente en ucraniano: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 256K tokens declarados), lo que permite mantener historiales extensos y documentacion de referencia en la misma ventana, algo poco comun en modelos con soporte nativo de ucraniano.
- Reentrenamiento y ajuste especifico: al tratarse de pesos BF16 sin cuantizar, es adecuado como punto de partida para finetuning adicional (por ejemplo, dominio legal, medico o tecnico en ucraniano) sin la perdida de precision que introduce una base FP8.
- Cuantizacion propia: equipos que necesiten formatos o niveles de cuantizacion distintos (GGUF, AWQ, GPTQ) pueden partir de estos pesos BF16 para generar sus propias versiones optimizadas.
- Despliegue en hardware sin soporte FP8: en GPUs que no implementan FP8 de forma eficiente (por ejemplo, generaciones anteriores a Hopper), los pesos BF16 permiten ejecutar el modelo con tensor parallelism en varias tarjetas.
- Traduccion y redaccion tecnica uk-en: el modelo puede emplearse para traduccion bidireccional y generacion de documentacion tecnica, aprovechando su entrenamiento bilingue.
- Procesamiento de documentos con imagen y texto: gracias a la herencia multimodal de Gemma 4, puede emplearse para tareas de comprension de documentos escaneados con texto en ucraniano, combinando OCR implicito y razonamiento sobre el contenido.
- Investigacion linguistica en ucraniano: como modelo abierto con licencia Apache 2.0, sirve de base para estudios comparativos de rendimiento en lenguas eslavas orientales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todas las mediciones reportadas se realizaron sobre el checkpoint FP8 (zoria-lm/Zoria), no sobre estos pesos BF16, y no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62 GB solo para los pesos, segun la model card.
- GPU recomendadas: una GPU de 80 GB (A100 80GB, H100 80GB) para ejecucion en una sola tarjeta.
- Multi-GPU: configuracion con `--tensor-parallel-size 2` sobre varias GPU menores para repartir los 62 GB de pesos.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) ni de 48 GB en BF16; requeriria cuantizacion (por ejemplo, la variante FP8 de ~33 GB, aun asi fuera del alcance de una RTX 4090 en una sola tarjeta).
- Opciones de despliegue: vLLM es el metodo documentado en la model card (`vllm serve zoria-lm/Zoria-BF16 --max-model-len 32768`). Otros frameworks (llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Zoria-BF16 | 31B | 256K | uk, en | Apache 2.0 | safetensors BF16 |
| google/gemma-4-31B-it | 31B | no disponible en la informacion | no disponible en la informacion | licencia Gemma (no Apache 2.0) | safetensors |
| zoria-lm/Zoria (FP8) | 31B | 256K | uk, en | Apache 2.0 | FP8 (~33 GB) |

La comparativa con modelos de otros desarrolladores centrados en ucraniano no esta disponible en la informacion proporcionada. La diferencia principal frente al Gemma 4 base es el ajuste linguistico hacia ucraniano y el cambio de licencia a Apache 2.0; frente a la variante FP8, la diferencia es la precision y el tamano (62 GB frente a 33 GB).

## Limitaciones y advertencias

- No es el checkpoint recomendado para inferencia: el propio autor indica que la variante FP8 es mas rapida, mas pequena y sobre la que se midieron los resultados; usar BF16 implica mayor coste de memoria y posible menor throughput.
- Cobertura linguistica limitada a ucraniano e ingles; no se declara soporte de castellano ni de otras lenguas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Gemma 4, puede heredar sesgos del modelo base, no documentados aqui.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de 31B, es esperable en tareas de conocimiento factual, pero no se aportan datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la compatibilidad con la licencia del modelo base Gemma 4 de Google, ya que el finetune se distribuye bajo Apache 2.0.
- Ausencia de benchmarks publicados sobre estos pesos BF16: el rendimiento real puede diferir del reportado para la variante FP8.
- No se documentan capacidades de tool calling ni de agentes, por lo que no deben asumirse en produccion sin validacion previa.
- El contexto de 256K es una cifra declarada en la model card; el ejemplo de despliegue usa 32768 tokens, por lo que el soporte efectivo a maxima longitud no esta verificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (BF16): https://huggingface.co/zoria-lm/Zoria-BF16
- Variante FP8 recomendada: https://huggingface.co/zoria-lm/Zoria
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Telegram del proyecto: https://t.me/zoria_lm
- Logo del proyecto: https://huggingface.co/zoria-lm/Zoria/resolve/main/assets/logo.png
