# Xylolabs/gemma-4-31B-it-NVFP4

## Resumen

Xylolabs/gemma-4-31B-it-NVFP4 es una cuantización de precisión mixta del modelo multimodal google/gemma-4-31B-it, publicada por Xylolabs sobre el formato `compressed-tensors` y orientada a la inferencia con vLLM. El modelo acepta entradas de imagen y texto (`image-text-to-text`) y genera respuestas conversacionales; su interés principal es reducir el peso de los pesos a 24,77 GB (NVFP4 para las MLP, FP8 por fila para la atención y BF16 para visión, embeddings y cabeza de salida), con pérdidas de precisión medidas frente a BF16.

El repositorio ocupa 57,4 GB en el Hub, aunque el conjunto de pesos cuantizado que se carga en inferencia es de 24,77 GB. Los metadatos del Hub declaran 21.562.226.540 parámetros en los pesos, un dato que no coincide exactamente con el nombre comercial «31B» del modelo base. Está disponible bajo licencia Apache 2.0 y se actualizó el 25 de diciembre de 2026.

Es relevante para desarrolladores e investigadores que necesiten ejecutar un modelo instruccional multimodal de gran tamaño con requisitos de VRAM reducidos: la model card indica que una petición de hasta 32.768 tokens debería caber en una tarjeta de 32 GB con lotes pequeños y sin vídeo, y aporta comandos de arranque para vLLM 0.35.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-31B-it; cuantización compressed-tensors) |
| Parametros totales | 21.562.226.540 según metadatos del Hub (nombre comercial: 31B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (según los comandos de vLLM de la model card) |
| Tipos de cuantizacion | NVFP4 con grupo 16 (MLP); FP8 por fila (atención y MLP de las capas 1, 57, 58 y 59); BF16 (visión, embeddings y cabeza de salida) |
| Idiomas soportados | No disponibles en los metadatos; la evaluación de precisión incluye inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; librería transformers; compatible con endpoints |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna del modelo base; solo indica que deriva de google/gemma-4-31B-it y que se ha convertido y cuantizado a partir de él. La información disponible sobre la cuantización es detallada: las matrices de las capas MLP usan NVFP4 con grupo de tamaño 16, la atención está en FP8 por fila, cuatro capas MLP concretas (1, 57, 58 y 59) también se almacenan en FP8, y las partes de visión, embeddings y proyección de salida permanecen en BF16. El changelog del 26 de diciembre de 2026 señala que pasar la atención de BF16 a FP8 reduce el archivo en 7,9 GB y que las MLP se recalibraron con un texto de calibración nuevo.

No hay en la información proporcionada datos sobre tokens de entrenamiento, composición del dataset, fases de ajuste por instrucciones o refuerzo por retroalimentación, ni innovaciones de arquitectura. Tampoco se documenta el uso de decodificación especulativa. La única medida de fidelidad disponible es la comparación frente a BF16 en fp32 sobre NVIDIA H200: la cuantización obtiene un KL de 0,02404 y un 97,18 % de top-1 en sus propias respuestas, 0,02535 / 97,05 % en inglés, 0,02292 / 97,29 % en coreano, 0,03470 / 94,66 % en WikiText-2 y 0,04061 / 94,93 % en texto reservado.

## Capacidades

- Generación de texto conversacional con soporte de turnos de instrucción, identificado por el tag `conversational` del Hub.
- Comprensión de imagen combinada con texto (`image-text-to-text`), con capacidad de recibir imágenes en la petición. La model card muestra un ejemplo con una imagen y un prompt de 20.000 tokens.
- Contexto largo de hasta 32.768 tokens, validado con prompts de 20.000 tokens en una H200.
- Multilingüismo parcial: la evaluación de precisión incluye inglés y coreano; no se listan los idiomas oficialmente soportados.
- Compatibilidad con servidores de inferencia tipo endpoint (`endpoints_compatible`) y con el motor vLLM mediante `--quantization compressed-tensors`.
- No se documenta soporte de tool calling, function calling, razonamiento agente multi-paso, modo de razonamiento con etiquetas think, audio o vídeo; de hecho, el comando recomendado para tarjetas de 32 GB desactiva el vídeo (`"video":0`).

## Casos de uso

- Atención al cliente multimodal: permitir al usuario enviar una captura o una foto junto a su consulta; el modelo procesa imagen y texto en la misma petición y mantiene contexto largo de hasta 32.768 tokens, adecuado para historiales extensos.
- Análisis de documentos con imágenes: extraer información de capturas de pantalla, diagramas o tablas convertidas a imagen dentro de flujos de trabajo internos, usando la entrada multimodal y el generador conversacional.
- Asistentes virtuales que se despliegan en infraestructura propia con vLLM: el formato compressed-tensors y los comandos de lanzamiento documentados permiten servirlo como endpoint compatible con la API de OpenAI en una H200 o, con lotes pequeños y sin vídeo, en una tarjeta de 32 GB.
- Chat conversacional de propósito general en inglés y coreano: la evaluación de precisión frente a BF16 reporta un top-1 superior al 97 % en ambos idiomas, lo que sirve de indicador de fidelidad para respuestas de dominio general.
- Sistemas de resumen y respuesta sobre textos reservados o bases internas: la puntuación de texto reservado (KL 0,04061, top-1 94,93 %) orienta sobre la degradación esperada en textos que no forman parte del conjunto de calibración.
- Evaluación de cuantizaciones para despliegues propios: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles para comparar el compromiso tamaño/pérdida antes de decidir la precisión de despliegue.
- Prototipado con agentes de programación: la propia model card ofrece un prompt para que un agente instale y ejecute el modelo en vLLM, lo que reduce el coste de puesta en marcha en entornos de desarrollo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato cuantitativo es la fidelidad frente a BF16 medida en fp32 sobre NVIDIA H200; las celdas muestran KL y acuerdo top-1:

| Conjunto | KL frente a BF16 | Top-1 |
|---|---:|---:|
| Respuestas propias | 0,02404 | 97,18 % |
| Inglés | 0,02535 | 97,05 % |
| Coreano | 0,02292 | 97,29 % |
| WikiText-2 | 0,03470 | 94,66 % |
| Texto reservado | 0,04061 | 94,93 % |

Tamaño de los pesos: 24,77 GB. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 24,77 GB, por lo que el margen restante en una tarjeta de 32 GB se destina a caché KV y activaciones.
- Tarjetas recomendadas: la model card cita pruebas en NVIDIA H200 (31.252 MiB usados con una imagen y un prompt de 20.000 tokens) y menciona máquinas con memoria compartida entre CPU y GPU como NVIDIA DGX Spark, donde recomienda `--gpu-memory-utilization 0.8`.
- Tarjetas de 32 GB: el autor indica que, con lotes pequeños y sin vídeo, una petición de hasta 32.768 tokens debería caber en una tarjeta de 32 GB, aunque aclara explícitamente que ese comando no se ha ejecutado en una tarjeta de 32 GB.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization compressed-tensors`. El formato NVFP4 y compressed-tensors no es compatible con llama.cpp u Ollama; no se ha verificado en la información disponible su funcionamiento en TGI.
- Comandos de arranque documentados: `vllm serve Xylolabs/gemma-4-31B-it-NVFP4 --quantization compressed-tensors --max-model-len 32768 --max-num-batched-tokens 4096 --gpu-memory-utilization 0.8`, y una variante más restrictiva con `--max-num-batched-tokens 1024`, `--max-num-seqs 1`, `--limit-mm-per-prompt '{"video":0,"image":1}'` y `--kv-cache-memory-bytes 5315022028`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Rendimiento medido |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-NVFP4 | 21.562.226.540 según metadatos (31B en nombre) | 32.768 tokens | NVFP4 grupo 16 + FP8 + BF16, compressed-tensors, 24,77 GB | Apache 2.0 | KL 0,02404 y top-1 97,18 % frente a BF16 en respuestas propias |
| google/gemma-4-31B-it | No disponible | No disponible | BF16 | No disponible en esta ficha | Referencia de fidelidad del modelo cuantizado |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache 2.0 (la de esta ficha) | El repositorio incluye `accuracy-by-size.csv` para comparar tamaños |

No se dispone de información sobre alternativas de otros proveedores para esta categoría en la documentación consultada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL de 0,02404 en respuestas propias y de hasta 0,04061 en texto reservado, con top-1 entre el 94,66 % y el 97,29 %.
- El autor advierte de que el arranque pensado para 32 GB no se ha probado en una tarjeta de 32 GB; requiere lotes de tamaño 1, un solo prompt y vídeo desactivado, lo que limita la concurrencia.
- Los comandos documentados fijan la longitud máxima en 32.768 tokens; no se documenta si el modelo base soporta más.
- No se especifican los idiomas soportados; la única evaluación multilingüe publicada cubre inglés y coreano.
- No hay documentación en la información disponible sobre soporte de tool calling, agentes o modo de razonamiento, por lo que no debe asumirse en producción.
- No se publican resultados de benchmarks de tareas; la única métrica es la fidelidad frente a BF16.
- Riesgo de alucinación y sesgos del modelo base: no cuantificados ni documentados en esta ficha; conviene revisar la model card de google/gemma-4-31B-it.
- Licencia Apache 2.0 declarada en el repositorio; las condiciones del modelo base deben verificarse directamente en su página.
- Dependencia de vLLM 0.35.0 y de soporte de compressed-tensors/NVFP4 en el hardware disponible; el uso en otras pilas de inferencia no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía de ejecución de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-nvfp4/
- vllm-project/vllm: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica KL: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica top-1: https://huggingface.co/Xylolabs/gemma-4-31B-it-NVFP4/resolve/main/accuracy-top1-dark.png
