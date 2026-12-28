# Xylolabs/ETA0-preview-27B-1204-GGUF

## Resumen

ETA0-preview-27B-1204-GGUF es la versión cuantizada en formato GGUF del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs. El modelo base es un derivado de Qwen3.8-27B, afinado mediante 1.575 pasos adicionales de entrenamiento con datos XML de tool calling sobre el checkpoint step6000 del equipo OpenMOSS. El resultado es un modelo de 26.895.998.464 parámetros (aproximadamente 27B) que acepta entradas de texto e imagen y está pensado para flujos conversacionales con uso de herramientas.

La relevancia de esta publicación radica en la disponibilidad de pesos cuantizados en múltiples niveles (desde IQ1_S de 6,23 GB hasta Q8_0 de 28,60 GB) con métricas de degradación medidas frente a la referencia BF16, lo que permite desplegar el modelo en hardware de consumo desde 12 GB de memoria. El repo ocupa 166,4 GB e incluye proyectores de visión multimodales (`mmproj-BF16.gguf`, `mmproj-F16.gguf`, `mmproj-Q8_0.gguf`) y un fichero `imatrix-ETA0-preview-27B-1204.gguf` para cuantización con matrices de importancia.

La licencia heredada es Apache 2.0 y el modelo se presenta como compatible con endpoints y con llama.cpp (build b13681 o posterior). Con más de 11.000 descargas en el momento de la consulta, es una opción consolidada para pruebas de inferencia local de un modelo multimodal de 27B con ventana de contexto declarada de hasta 262.144 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto-imagen) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (límite configurado; capacidad real según runtime y memoria) |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q2_K, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores de visión en BF16, F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj GGUF para la parte visiva) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, una variante multimodal de tipo transformer con codificador de visión y proyectores de visión que permiten procesar simultáneamente texto e imágenes. El export original del checkpoint es en BF16 y consta de 18 shards de Safetensors, además de configuración, tokenizador, procesador y plantilla de chat. La versión aquí descrita es una conversión y cuantización de esos pesos a GGUF realizada por Xylolabs mediante OBS/GPTQ con matrices de importancia (imatrix), y conserva los proyectores de visión como ficheros mmproj separados.

El entrenamiento del modelo base parte de Qwen3.8-27B y pasa por ETA0-preview-27B (checkpoint step6000). Sobre ese punto de control se realizaron 1.575 pasos adicionales con datos XML de tool calling, dando lugar al checkpoint `hf-step-0001575`, que es el que se ha exportado y cuantizado. El autor advierte explícitamente de que las evaluaciones del modelo original step6000 no deben atribuirse a este checkpoint sin una evaluación separada. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens configurados, sujeto a memoria del runtime).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) gracias a los proyectores de visión mmproj.
- Uso de herramientas (tool calling) entrenado específicamente con datos XML de llamadas a herramientas en los 1.575 pasos adicionales.
- Razonamiento encadenado y flujos de agente multi-paso, según el uso habitual de modelos con soporte de tool calling.
- Compatibilidad con endpoints y con la librería GGUF de llama.cpp.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de programación con acceso a herramientas: el modelo puede emitir llamadas a funciones en formato XML y encadenarlas en varios pasos, aprovechando la ventana de contexto larga para mantener el estado de la tarea. La cuantización Q4_K_M (16,3 GB) mantiene una concordancia top-1 del 94,85 % en chat relativa al BF16.
- Atención al cliente automatizada multimodal: puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos escaneados) y contexto largo para mantener el historial completo de la interacción.
- Análisis de documentos e imágenes en entornos con memoria limitada: los proyectores mmproj en Q8_0 permiten ejecutar la parte visiva y el modelo en GPU de 12 GB con IQ2_XXS o en 16 GB con IQ3_S, y desactivar la visión si no se necesita.
- Despliegue en estaciones de trabajo de desarrollo: con Q5_K_M (19,7 GB) en una GPU de 24 GB se obtiene una degradación muy baja (KL media de 0,002962 y top-1 del 97,36 % en WikiText-2), adecuada para pruebas locales de agentes.
- Automatización de tareas sobre APIs internas: el entrenamiento específico en tool calling XML permite usar el modelo como planificador que selecciona y parametriza llamadas a funciones, con una tasa de éxito práctica validada por el autor ("XML tool-call OK" en todas las cuantizaciones desde Q4_K_S hacia arriba).
- Investigación sobre cuantización y multimodalidad: las métricas de KL por fichero (WikiText-2, Chat y held-out) y el fichero imatrix hacen del repositorio un banco de pruebas para estudiar el impacto de la cuantización por debajo de 4,5 bits por peso.
- Inferencia de contexto muy largo en servidores con 48 GB o más: la variante Q8_0 (28,6 GB) acompaña un contexto de 256K, útil para análisis de repositorios o documentación extensa.

## Benchmarks y rendimiento

El autor publica métricas de degradación de la cuantización medida frente a la referencia BF16 (no benchmarks de capacidades como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | XML tool-call |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| IQ1_S | 6,23 GB | 0,608048 | 66,55 % | 0,882514 | 70,78 % | 0,733624 | 66,25 % | OK* |
| IQ2_XXS | 7,34 GB | 0,261421 | 77,32 % | 0,778636 | 77,01 % | 0,403874 | 75,25 % | OK* |
| Q2_K | 9,68 GB | 0,084556 | 86,60 % | 0,469434 | 84,91 % | 0,164338 | 85,65 % | OK* |
| IQ3_S | 12,00 GB | 0,041059 | 90,77 % | 0,313068 | 88,80 % | 0,074534 | 90,19 % | OK* |
| Q3_K_M | 12,94 GB | 0,024408 | 93,10 % | 0,248587 | 91,53 % | 0,052269 | 91,85 % | OK* |
| IQ4_XS | 14,07 GB | 0,016148 | 94,53 % | 0,164535 | 93,27 % | 0,032049 | 93,57 % | OK* |
| Q4_K_S | 15,25 GB | 0,011103 | 95,40 % | 0,132933 | 93,92 % | 0,026052 | 94,71 % | OK |
| Q4_K_M | 16,30 GB | 0,007351 | 96,11 % | 0,104730 | 94,85 % | 0,016047 | 95,45 % | OK |
| Q5_K_M | 19,70 GB | 0,002962 | 97,36 % | 0,074789 | 96,51 % | 0,005244 | 97,35 % | OK |
| Q6_K | 21,77 GB | 0,001792 | 98,03 % | 0,063705 | 97,17 % | 0,002881 | 98,16 % | OK |
| Q8_0 | 28,60 GB | 0,000849 | 98,72 % | 0,039970 | 97,75 % | 0,000873 | 98,73 % | OK |

\* El autor advierte que por debajo de 4,5 bits por peso estas cuantizaciones son para uso con memoria limitada. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: según la tabla del autor, la elección óptima por presupuesto de memoria es IQ2_XXS (7,3 GB) para 12 GB, IQ3_S (12,0 GB) para 16 GB, Q5_K_M (19,7 GB) para 24 GB, Q6_K (21,8 GB) para 32 GB y Q8_0 (28,6 GB) para 48 GB o más. Cada fichero es el de menor KL media que cabe con su KV cache, el proyector de imagen y 1 GB de buffers.
- GPU recomendadas: no se enumeran modelos concretos en la información disponible; la tabla se organiza por tamaño de memoria (12 GB, 16 GB, 24 GB, 32 GB, 48 GB o más), lo que cubre desde GPUs de consumo de gama alta hasta A100 40 GB/H100 80 GB según memoria disponible.
- Cabe en GPU de consumo: sí, desde 12 GB con IQ2_XXS y 32K de contexto, y desde 16 GB con IQ3_S; con 24 GB se alcanza Q5_K_M con 32K de contexto.
- Opciones de despliegue: llama.cpp build b13681 o posterior (servidor `llama-server -hf Xylolabs/ETA0-preview-27B-1204-GGUF:Q4_K_M -c 32768`), GGUF para otros runtimes compatibles; vLLM, Ollama y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- El repo ocupa 166,4 GB, por lo que conviene descargar solo la cuantización deseada; el comando `-hf` descarga también el proyector mmproj-Q8_0.gguf.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos del mismo tamaño en la información proporcionada. Como referencia estructural, el modelo base declarado es Qwen3.8-27B, del cual ETA0-preview-27B-1204 es un derivado afinado con datos adicionales de tool calling XML y posteriormente cuantizado a GGUF.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-GGUF (Xylolabs) | ~26,9 B | 262.144 (configurado) | Apache 2.0 | GGUF cuantizado; repo 166,4 GB | Derivado de Qwen3.8-27B; fine-tune de 1.575 pasos en tool calling XML |
| ETA0-preview-27B-1204 (OpenMOSS-Team) | ~26,9 B | 262.144 (configurado) | Apache 2.0 | Safetensors BF16 (18 shards) | Referencia sin cuantizar del anterior |
| ETA0-preview-27B (OpenMOSS-Team, step6000) | ~27 B | no disponible | Apache 2.0 | Safetensors | Punto de control previo al fine-tune; sus eval no se trasladan al checkpoint 1204 |

## Limitaciones y advertencias

- Riesgo de alucinación: modelo conversacional de uso general; no se documenta mitigación específica ni evaluación de fiabilidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un derivado de Qwen3.8-27B hereda la distribución de datos del modelo original, no evaluada aquí.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano en ausencia de evaluación específica.
- Contexto: el límite configurado de 262.144 tokens no constituye una evaluación del comportamiento en todas las longitudes; la capacidad de servicio real depende del runtime, la memoria disponible y los ajustes de despliegue.
- Licencia: Apache 2.0, con `LICENSE` incluido; no se indican restricciones adicionales para uso comercial.
- Evaluación: al ser un release de entrenamiento continuado, las puntuaciones del modelo step6000 no deben atribuirse a este checkpoint sin evaluación propia.
- Cuantización: por debajo de 4,5 bits por peso (IQ1_S, IQ2_XXS, Q2_K, IQ3_S e IQ4_XS) el autor indica que son cuantizaciones para uso con memoria limitada; las métricas muestran degradación creciente de KL y caída de concordancia top-1 (hasta 66,55 % en WikiText-2 con IQ1_S).
- Multimodalidad: la parte visiva requiere cargar los ficheros mmproj, que consumen memoria adicional y condicionan la elección de cuantización.
- Nota de precisión: la cuantización `Xylolabs Q4_K_S` aparece con "XML tool-call OK" sin asterisco en la tabla del autor, a diferencia de las variantes por debajo de 4,5 bits; no se explican más detalles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Checkpoint previo (step6000): https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B
- Guía de Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de métricas del repo: ./BENCHMARKS.md (relativo al repositorio)
