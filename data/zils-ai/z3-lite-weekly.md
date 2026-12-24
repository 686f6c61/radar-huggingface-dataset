# zils-ai/z3-lite-weekly

## Resumen

z3-lite-weekly es una "weekly soup" (media ponderada de pesos) publicada por zils-ai el 3 de diciembre de 2026 y actualizada el 21 de diciembre del mismo año. Se trata de un modelo de extracción de características y toma de decisiones construido a partir de la arquitectura Qwen3.5 mediante la técnica de model soup: la combinación directa de los pesos de tres modelos candidatos entrenados y publicados por distintos mineros (woofwoof61/zils-lite-m12a, lilypond/zils-lite-r2 y joamCriff123/zils-lite-l1218a).

El modelo no es una release oficial de z3-lite: la model card indica explícitamente que los mineros entrenan a partir de él, mientras que el entrenamiento de clientes y el serving en producción permanecen sobre el modelo publicado. Su función es servir como base de minería para la semana posterior a 2026-w52 (etiqueta `weekly-2026-w52` del repositorio zils-ai/z3-lite-weekly), seleccionada por el juez semanal del validador mediante un conjunto privado sellado.

Con 852.985.920 parámetros totales, un repositorio de 3,4 GB en formato safetensors y licencia Apache-2.0, el modelo resulta relevante para experimentación en pipelines de minería y evaluación de fusiones de pesos, pero no para despliegues directos en producción. El caso de uso principal es permitir que los mineros reentrenen a partir de una base combinada que sintetiza lo mejor de tres candidatos evaluados en un conjunto sellado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag `qwen3_5`), con `custom_code` en transformers |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (cada ingrediente mantiene su licencia permisiva propia: Apache-2.0, MIT o BSD) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un model soup: no se ha entrenado desde cero, sino que sus pesos son una media aritmética simple de los pesos de tres modelos base (woofwoof61/zils-lite-m12a en el commit `0862b1e`, lilypond/zils-lite-r2 en el commit `4e29e91` y joamCriff123/zils-lite-l1218a en el commit `519c952`). La arquitectura subyacente corresponde al linaje Qwen3.5, según el tag `qwen3_5` del Hub, con 852.985.920 parámetros totales y pesos en safetensors. El pipeline declarado es `feature-extraction` y los tags adicionales incluyen `decision-model`, `merge` y `model-soup`.

La selección de los ingredientes la realizó el juez semanal del validador, que eligió la combinación sobre un conjunto privado sellado (sealed set). La temperatura de decisión (1.1659144011798324) se ajustó también sobre ese conjunto sellado y se almacena en los metadatos del modelo. Cada ingrediente fue publicado por mineros independientes y cumple con la requisito del validador de tener una licencia permisiva (Apache-2.0, MIT o BSD). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, ya que al ser una fusión de pesos hereda las propiedades de sus componentes sin detalle público.

## Capacidades

- Extracción de características (pipeline declarado `feature-extraction`).
- Toma de decisiones (tag `decision-model`), orientada a la minería y evaluación semanal dentro del ecosistema zils.
- Generación de texto y razonamiento general, heredados de la base Qwen3.5 (no confirmado explícitamente en la model card).
- Soporte de tool calling y function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponibles (idiomas no indicados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- **Minería semanal en zils**: los mineros descargan esta soup con `zils-miner weekly-base --pool d3-lite --week 2026-w52` y reentrenan a partir de ella. Es el uso previsto según la model card y verifica el hash de la soup (`ad1d51a1c2d311443a5c1dca57df64177d1caeb025ead5592e3b597dd16227d1`).
- **Evaluación de fusiones de pesos**: el modelo sirve como referencia para comparar el rendimiento de la fusión frente a cada ingrediente individual en tareas de decisión, dado que se seleccionó sobre un conjunto sellado.
- **Prototipado de extracción de características**: al declarar `feature-extraction` y arquitectura Qwen3.5, puede usarse en pipelines locales de embeddings o representaciones para pruebas de concepto.
- **Validación de cadenas de custodia**: dado que la model card publica hashes de los cuerpos ingredientes y de la soup, se puede auditar la trazabilidad de la fusión en pipelines de CI.
- **Investigación sobre model soups**: caso académico para estudiar el efecto de medias simples de pesos en modelos Qwen3.5 de ~853M parámetros.
- **Entrenamiento incremental de candidatos**: como base para que mineros produzcan nuevos candidatos en semanas posteriores, comparando el impacto del rendimiento frente a la base publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: con 852.985.920 parámetros en safetensors (fp16/bf16), el peso ocupa aproximadamente 1,7 GB; el repositorio de 3,4 GB incluye además ficheros auxiliares. La inferencia en fp16 requiere del orden de 2-3 GB de VRAM incluyendo overhead de activaciones y KV cache, aunque no se han publicado cifras oficiales.
- **GPU recomendadas**: no disponible (no se documentan requisitos). Un modelo de ~853M parámetros cabe con holgura en GPUs consumer como RTX 3060/4070/4090, pero no hay confirmación oficial.
- **Cabe en consumer GPU**: sí, por tamaño de parámetros, aunque no está verificado en la documentación disponible.
- **Opciones de despliegue**: al ser un modelo de transformers con `custom_code`, el despliegue estándar es mediante `transformers` y descarga del repositorio. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso | Disponibilidad |
|---|---|---|---|---|---|
| z3-lite-weekly (este) | 852.985.920 | no disponible | Apache-2.0 | Base de minería semanal, no release de cliente | Hub HF, 122 descargas |
| woofwoof61/zils-lite-m12a | no disponible | no disponible | permisiva (Apache-2.0/MIT/BSD) | Ingrediente individual de la soup | Hub HF |
| lilypond/zils-lite-r2 | no disponible | no disponible | permisiva (Apache-2.0/MIT/BSD) | Ingrediente individual de la soup | Hub HF |
| joamCriff123/zils-lite-l1218a | no disponible | no disponible | permisiva (Apache-2.0/MIT/BSD) | Ingrediente individual de la soup | Hub HF |

No hay datos de rendimiento ni de tamaño de contexto de los ingredientes individuales en la información disponible, por lo que la comparativa cuantitativa no es posible. Como alternativa de categoría (modelos Qwen3.5 de ~850M parámetros) no se dispone de datos en la información proporcionada.

## Limitaciones y advertencias

- **No es una release oficial**: la model card advierte que z3-lite-weekly es una base de minería semanal y no un lanzamiento de z3-lite; el entrenamiento de clientes y el serving en producción deben permanecer sobre el modelo publicado.
- **Ausencia de benchmarks**: no hay resultados publicados que permitan evaluar calidad, sesgos o rendimiento frente a los ingredientes.
- **Idiomas y contexto desconocidos**: no se documentan idiomas ni ventana de contexto.
- **Restricciones de licencia**: la soup es Apache-2.0, pero cada ingrediente conserva su licencia (Apache-2.0, MIT o BSD); es necesario verificar las licencias individuales en los repositorios de cada ingrediente antes de uso comercial.
- **Disponibilidad de code custom**: el tag `custom_code` implica que la carga requiere `trust_remote_code=True` o revisión previa del código, con el riesgo de seguridad asociado.
- **Sesgos y alucinación**: no evaluados oficialmente; al ser una media de pesos de tres modelos distintos, pueden persistir sesgos heredados de cada uno, no detectables sin evaluación propia.
- **Evolución semanal**: el repositorio `zils-ai/z3-lite-weekly` publica cada semana como etiqueta, y `main` apunta al último; la versión 2026-w52 puede quedar obsoleta rápidamente y no debe tratarse como estable.
- **Verificación de integridad**: cualquier descarga debe comprobar el soup hash `ad1d51a1c2d311443a5c1dca57df64177d1caeb025ead5592e3b597dd16227d1`; descargas no verificadas pueden no corresponder a la evaluación sellada.

## Enlaces

- Repositorio principal: https://huggingface.co/zils-ai/z3-lite-weekly
- Ingrediente woofwoof61/zils-lite-m12a: https://huggingface.co/woofwoof61/zils-lite-m12a/tree/0862b1e9d76f16b5d01e04bddc00c32c66059c61
- Ingrediente lilypond/zils-lite-r2: https://huggingface.co/lilypond/zils-lite-r2/tree/4e29e916cd3b77d4f3a1dc93902ad56a42284bd2
- Ingrediente joamCriff123/zils-lite-l1218a: https://huggingface.co/joamCriff123/zils-lite-l1218a/tree/519c952c8ef6ac0a442ac1b9b3138aebb3096342
