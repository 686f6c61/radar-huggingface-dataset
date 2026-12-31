# Tiendat88/Sailor2-1B-Chat-mlx-8bit

## Resumen

Sailor2-1B-Chat-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo Sailor2-1B-Chat, desarrollada por el usuario Tiendat88 y publicada en Hugging Face. El modelo original pertenece a la familia Sailor2, orientada a idiomas del sudeste asiático, y esta conversión está pensada para ejecutarse en equipos Apple con chip de silicio de Apple mediante la librería mlx-lm. El repositorio ocupa 1,1 GB y el autor indica un tamaño de 1,05 GB para los pesos cuantizados.

La relevancia de esta ficha radica en que permite ejecutar un modelo conversacional de aproximadamente 1.000 millones de parámetros en un Mac sin GPU dedicada, con una pérdida de fidelidad muy reducida respecto al modelo original: según las mediciones del autor sobre 13.797 tokens de vietnamita, la perplejidad se mantiene en 15,26 y la coincidencia top-1 es del 97,2 %.

Se trata de una conversión comunitaria, no afiliada a los autores originales del modelo, que hereda la licencia Apache 2.0 del modelo base. El modelo cubre doce idiomas, con especial énfasis en idiomas del sudeste asiático como vietnamita, indonesio, tailandés, malayo, lao, birmano, javanés, jemer, sondanés y tagalo, además de inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, segun el tag del repositorio) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no inferir tamano de pesos a partir del tag) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (existen tambien variantes comunitarias de 6-bit y 4-bit del mismo autor; la de 4-bit no esta publicada) |
| Idiomas soportados | en, zh, id, th, vi, ms, lo, my, jv, km, su, tl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Sailor2-1B-Chat es de tipo Qwen2, un transformer decoder-only, segun la etiqueta declarada en el repositorio. Esta ficha corresponde a una cuantización de 8 bits realizada con el formato MLX, lo que permite la inferencia en silicio de Apple mediante mlx-lm. El autor no documenta en esta ficha detalles sobre el proceso de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF o DPO); esos datos remiten a la model card de sail/Sailor2-1B-Chat.

Como innovación técnica de esta conversión, el autor reporta métricas de deriva frente al modelo original medidos sobre 13.797 tokens de vietnamita procedentes de frases del conjunto de test FLEURS: perplejidad de 15,26 (idéntica al original), KL de 0,0020 y coincidencia top-1 del 97,2 %. Para la variante de 6 bits las cifras son 15,28, 0,0076 y 94,2 %, y para una cuantización de 4 bits no publicada, 16,48, 0,1021 y 80,2 %. El propio autor advierte de que estas cifras miden la deriva respecto al original y no la calidad de las respuestas, y que solo se ha medido en vietnamita.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat, según el pipeline declarado y el ejemplo de uso con plantilla de chat.
- Capacidades multilingües en doce idiomas, con soporte declarado para en, zh, id, th, vi, ms, lo, my, jv, km, su y tl.
- Ejecución local en Apple silicon mediante mlx-lm, incluyendo una interfaz de chat por línea de comandos.
- Generación de texto estándar con control de longitud (parámetro max_tokens en los ejemplos del autor).
- No se documentan en la información disponible capacidades de tool calling, function calling, visión, audio, agentes o modo de razonamiento explícito.

## Casos de uso

- Atención al cliente en vietnamita u otros idiomas del sudeste asiático: el modelo puede gestionar conversaciones multi-turno aplicando una plantilla de chat y ejecutarse en local en un Mac, lo que permite atender consultas sin enviar datos a servicios en la nube.
- Asistentes de escritorio para desarrolladores en macOS: con mlx-lm puede lanzarse un chat interactivo por terminal (`mlx_lm.chat --model Tiendat88/Sailor2-1B-Chat-mlx-8bit`) para prototipar asistentes locales con privacidad de datos.
- Procesamiento de texto multilingüe en el sudeste asiático: dado el soporte de doce idiomas, es adecuado para tareas de redacción, resumen o reformulación en vietnamita, indonesio, tailandés, malayo, javanés, sondanés, jemer o tagalo en entornos sin GPU dedicada.
- Educación y experimentación académica: el tamaño reducido (1,05 GB cuantizado) permite cargar el modelo en portátiles con Apple silicon para prácticas de inferencia y ajuste fino ligero sin infraestructura de servidor.
- Prototipado de aplicaciones de chat integradas en scripts Python: el ejemplo del autor con `mlx_lm.load` y `generate` facilita integrar el modelo en herramientas de línea de comandos o notebooks.
- Evaluación de cuantizaciones: investigadores que estudien el impacto de la cuantización en modelos multilingües pueden usar esta ficha y sus métricas de perplejidad y KL como referencia reproducible en vietnamita.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). La única tabla disponible compara la deriva de las cuantizaciones respecto al modelo original, medida sobre 13.797 tokens de vietnamita del conjunto FLEURS:

| Variante | Tamano | Perplejidad (menor es mejor) | KL | Coincidencia top-1 |
|---|---|---|---|---|
| Original | 1,98 GB | 15,26 | – | – |
| 8-bit (esta ficha) | 1,05 GB | 15,26 | 0,0020 | 97,2 % |
| 6-bit | 0,80 GB | 15,28 | 0,0076 | 94,2 % |
| 4-bit (no publicada) | 0,56 GB | 16,48 | 0,1021 | 80,2 % |

El autor subraya que estas métricas miden la deriva frente al original, no la calidad de las respuestas, y que no se han medido en idiomas distintos del vietnamita.

## Requisitos de hardware

- Tamaño de pesos cuantizados: 1,05 GB (8 bits MLX), según la model card.
- VRAM o memoria unificada estimada: no disponible de forma verificada; por el tamaño de pesos puede requerir del orden de 1,2 a 1,5 GB de memoria en la práctica, aunque el dato exacto no está publicado.
- GPU recomendadas: equipos Apple con silicio de Apple (M1, M2, M3 y posteriores) mediante mlx-lm; no está pensado para CUDA ni ROCm.
- Cabe en memoria de cualquier Mac moderno con Apple silicon; no aplica a GPU de consumo tipo RTX 4090 salvo conversión a otro formato no documentada en esta ficha.
- Opciones de despliegue: mlx-lm (chat por CLI y API Python); no se documentan despliegues en vLLM, llama.cpp, Ollama o TGI para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sailor2-1B-Chat (original) | ~1B (no verificado) | no disponible | Perplejidad 15,26 en vietnamita (referencia) | Apache 2.0 | Hugging Face |
| Sailor2-1B-Chat-mlx-8bit (esta ficha) | ~1B (no verificado) | no disponible | Perplejidad 15,26; coincidencia top-1 97,2 % frente al original | Apache 2.0 | Hugging Face |
| Sailor2-1B-Chat-mlx-6bit | ~1B (no verificado) | no disponible | Perplejidad 15,28; coincidencia top-1 94,2 % | Apache 2.0 | Hugging Face |
| Cuantizacion 4-bit | ~1B (no verificado) | no disponible | Perplejidad 16,48; coincidencia top-1 80,2 % | Apache 2.0 (presumible) | No publicada |

No se dispone en la información proporcionada de comparaciones con otros modelos de la misma categoría en benchmarks estandar.

## Limitaciones y advertencias

- Conversión comunitaria no afiliada a los autores originales; posibles diferencias de comportamiento frente al modelo base.
- Solo se ha medido la deriva de la cuantización en vietnamita; el impacto en el resto de los idiomas declarados no está evaluado.
- Riesgo de alucinación inherente a un modelo de aproximadamente 1.000 millones de parámetros; no hay datos de benchmarks de calidad de respuesta en la información disponible.
- Longitud de contexto no disponible; no se recomienda asumir ventanas largas sin consultar la model card del modelo base.
- Los pesos están en formato MLX y solo son utilizables en entornos Apple con mlx-lm; otros ecosistemas requerirían conversión.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial con atribución; verificar condiciones en la model card del original.
- El autor advierte de que las métricas de perplejidad y KL no deben interpretarse como medidas de calidad de las respuestas.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Tiendat88/Sailor2-1B-Chat-mlx-8bit
- Modelo base: https://huggingface.co/sail/Sailor2-1B-Chat
- Variante de 6 bits del mismo autor: https://huggingface.co/Tiendat88/Sailor2-1B-Chat-mlx-6bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
