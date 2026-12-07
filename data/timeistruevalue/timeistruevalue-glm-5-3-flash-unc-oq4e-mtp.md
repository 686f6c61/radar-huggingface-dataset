# timeistruevalue/timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp

## Resumen

Este repositorio contiene una cuantización de 4 bits del modelo GLM-5.3-Flash Uncensored, publicada por el usuario timeistruevalue y orientada específicamente a Apple Silicon mediante la herramienta oMLX. Se trata de una variante derivada de la release FP8 de dealignai, que a su vez parte del modelo original zai-org/GLM-5.3-Flash. El trabajo de este repositorio es exclusivamente de re-cuantización: no entrena ni modifica los pesos más allá del proceso de cuantización.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con arquitectura `glm5_next`, aproximadamente 320 mil millones de parámetros totales y unos 18 mil millones activos por token, con una ventana de contexto de hasta 1 millón de tokens. Incluye una torre de visión y una capa de predicción multi-token (MTP) que actúa como cabecera de borrador para decodificación especulativa. La variante "uncensored" procede de dealignai y aplica una modificación a nivel de pesos que elimina parte de los filtros de rechazo del modelo original.

La relevancia de esta build concreta reside en que corrige un defecto de calibración de la cabecera MTP presente en cuantizaciones anteriores de la misma familia, que se publicaron con 15 tensores de la cabecera MTP sin entradas de calibración. Esta versión, generada con oMLX 0.8.4 y calibración estricta, incluye las 671 entradas de imatrix sin tensores ausentes, lo que se traduce en una mejor tasa de aceptación del borrador especulativo durante la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next, transformer MoE con torre de visión y capa MTP |
| Parametros totales | 321.323.031.390 (~320B) |
| Parametros activos | ~18B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | oQ4 (4 bits efectivos, 4.64 bpw), grupo de 64, dtype bfloat16 |
| Idiomas soportados | no disponible (el set de calibración es `oqe_code_multilingual`, pero no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (35 shards), librería mlx |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con la arquitectura denominada `glm5_next`. Cuenta con unos 320B de parámetros totales de los que aproximadamente 18B se activan por token, lo que sitúa el coste de cómputo por token en el orden de un modelo denso de 18B. Incorpora una torre de visión que se ha conservado en esta cuantización (el flag `text_only` está desactivado) y una única capa de predicción multi-token (MTP) almacenada como capa 45, también preservada. La ventana de contexto alcanza 1.048.576 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de este repositorio no los detalla. La innovación técnica destacable es la cabecera MTP para decodificación especulativa (denominada "Lightning MTP" en oMLX), que según el autor aporta entre un 23% y un 47% de mejora en la decodificación de una sola petición frente a la especulación desactivada. La cuantización se realizó con oMLX 0.8.4 aplicando oQe con calibración estricta (`imatrix_strict`), un conjunto de calibración de 128 muestras por 512 tokens y refinamiento por mínimos cuadrados más refinamiento de código.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de visión se mantiene en esta build.
- Razonamiento y generación de código, con un conjunto de calibración orientado a código multilingüe.
- Decodificación especulativa mediante cabecera MTP calibrada, con profundidad adaptativa configurable.
- Capacidades multilingües: no se detalla la lista de idiomas soportados.
- Comportamiento "uncensored": los pesos han sido modificados para reducir los rechazos del modelo original.
- Soporte de tool calling y function calling: no confirmado en la información disponible.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el modelo puede integrarse en un flujo de trabajo de edición y revisión de código ejecutándose íntegramente en un Mac Studio con memoria unificada suficiente, sin depender de la nube.
- Análisis de documentos largos con imágenes: gracias a la ventana de 1M tokens y a la torre de visión conservada, es adecuado para procesar informes extensos con figuras o capturas en una sola pasada.
- Revisión y generación de JSON estructurado: el autor reporta unos 50 tok/s en prompts de estilo revisión/JSON, lo que permite usarlo en pipelines de validación de datos o extracción de campos.
- Procesamiento por lotes en local: con 4 peticiones concurrentes el autor mide unos 80,7 tok/s agregados, útil para tareas de clasificación o resumen en lote sobre hardware propio.
- Investigación sobre alineación y comportamiento de modelos: al ser una variante uncensored, sirve para estudiar diferencias de comportamiento respecto al modelo original en entornos controlados.
- Prototipado de asistentes conversacionales con contexto muy largo: la ventana de 1M tokens permite mantener historiales de conversación extensos sin truncar.
- Experimentación con decodificación especulativa: la cabecera MTP calibrada permite medir el impacto de la profundidad adaptativa en la velocidad de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta mediciones de velocidad de decodificación en un Mac Studio M3 Ultra de 512 GB con oMLX 0.8.4:

| Carga de trabajo | tok/s |
|---|---:|
| Prompt de revisión/JSON, greedy | 50,8 |
| Prompt de revisión/JSON, temperatura 1.0 | 50,0 |
| Prompt de código, greedy | 52,5 |
| Prompt de código, temperatura 1.0 | 54,4 |
| 4 peticiones concurrentes, total | 80,7 |
| Carga del modelo (disco caliente) | 17-35 s |

El autor indica además que esta build decodifica entre un 2% y un 10% más lento que la build anterior (por situar las 405 proyecciones de atención a 8 bits), pero obtiene una calidad ligeramente superior en su suite de 950 preguntas.

## Requisitos de hardware

- Espacio en disco: 186,4 GB para los 35 shards en safetensors.
- Memoria: el autor construyó y probó la build en un Mac Studio M3 Ultra con 512 GB de memoria unificada. El proceso de cuantización incluía un guardián que cancelaba si la RAM libre más inactiva bajaba de 56 GiB, lo que da una idea del margen necesario.
- No cabe en GPUs de consumo convencionales: con 320B de parámetros totales, incluso a 4,64 bits por peso, requiere del orden de 186 GB de memoria, muy por encima de los 24 GB de una RTX 4090 o los 80 GB de una A100/H100.
- Despliegue: la librería es mlx, por lo que el destino natural es Apple Silicon con oMLX. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta build.
- Ajustes recomendados por el autor: MTP activado, `mtp_adaptive_max_depth` en 3, caché KV nativa (TurboQuant KV no es compatible con este modelo) y `max_context_window` en 1048576.
- Latencia y throughput: ver tabla de benchmarks; en una sola petición se sitúa en torno a 50-54 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (GLM-5.3-Flash UNC oQ4e MTP) | ~320B totales, ~18B activos | 1M | MIT | MLX, Apple Silicon |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 (modelo base) | ~320B totales, ~18B activos | 1M | MIT | FP8, 328,4 GB |
| zai-org/GLM-5.3-Flash (original) | ~320B totales, ~18B activos | 1M | no disponible | safetensors |
| pxleng/GLM-5.3-Flash-UNCENSORED-oQ4e-mtp (build previa) | ~320B totales, ~18B activos | 1M | MIT | MLX, cabecera MTP sin calibrar |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la suite interna del autor, que no publica cifras absolutas de calidad.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): los pesos han sido modificados para reducir los rechazos, lo que implica un mayor riesgo de generar contenido inapropiado, ofensivo o dañino. No es recomendable para aplicaciones de cara al público sin capas de moderación adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como todo modelo generativo de gran tamaño, puede producir información falsa con aparente seguridad.
- Idiomas: la model card no declara la lista de idiomas soportados, por lo que el rendimiento multilingüe no está verificado.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la legalidad del contenido que pueda generar la variante sin censura.
- Dependencia de hardware: la build está empaquetada para mlx y probada únicamente en Apple Silicon; no hay evidencia de funcionamiento en otras plataformas.
- La corrección de la cabecera MTP y la mejora de calidad se basan en pruebas internas del autor (suite de 950 preguntas y A/B de velocidad) que no se publican en detalle.
- La compatibilidad con tool calling y agentes no está documentada en esta build.
- El contexto de 1M tokens es teórico; el rendimiento real en ventanas muy largas no se ha medido en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timeistruevalue/timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp
- Modelo base (FP8, uncensored): https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Build previa de la comunidad: https://huggingface.co/pxleng/GLM-5.3-Flash-UNCENSORED-oQ4e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
- Issue de oMLX sobre la calibración MTP: https://github.com/jundot/omlx/issues/4173
- DFlash2 (alternativa de decodificación especulativa): https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
