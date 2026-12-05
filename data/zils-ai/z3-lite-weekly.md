# zils-ai/z3-lite-weekly

## Resumen

z3-lite weekly soup, 2026-w49 (identificador `zils-ai/z3-lite-weekly`) es un modelo de extracción de características publicado por la organización zils-ai. No se trata de un modelo entrenado desde cero, sino de un *model soup*: una media aritmética de pesos de dos cuerpos (checkpoints) que mineros independientes entrenaron y publicaron a partir de la base de minería z3-lite. El autor lo describe explícitamente como la base de minería de la semana posterior a 2026-w49, seleccionada por el juez semanal del validador sobre un conjunto privado y sellado, y aclara que no es una release de z3-lite ni el modelo que se usa para entrenamiento y servicio de clientes.

El modelo parte de la familia Qwen3.5 (tag `qwen3_5`) y cuenta con 852.985.920 parámetros totales según los pesos en safetensors, con un repositorio de 1,7 GB. La arquitectura concreta, la longitud de contexto y los idiomas no se detallan en la información disponible. Su función principal es servir como punto de partida reproducible para que otros mineros entrenen y publiquen nuevas variantes, con verificación criptográfica del *soup hash*.

La relevancia de esta ficha es acotada: se trata de un artefacto interno de un ecosistema de minería distribuida, con 0 descargas y 0 likes en el momento de la consulta, y con una licencia Apache-2.0 que facilita su reutilización. Es útil para quien participe en el circuito de mineros de z3-lite, no como modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag `qwen3_5`); detalles de arquitectura no disponibles |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El modelo es un *model soup*: una media simple de pesos (weight average) de dos cuerpos publicados por el minero `joamCriff123`, concretamente `zils-lite-l1125a` en el commit `c1fbdb0` y `zils-lite-l1123q` en el commit `ee390fb`. No hay un proceso de entrenamiento propio documentado para este artefacto; el "entrenamiento" consiste en la combinación de los pesos de sus ingredientes, cada uno de los cuales conserva su licencia permisiva (Apache-2.0, MIT o BSD, requisito del validador). El pipeline declarado es `feature-extraction` y la librería es `transformers` con código personalizado (`custom_code`), lo que implica que la carga requiere confiar en el código del repositorio.

La model card documenta metadatos de control reproducibilidad: un *soup hash* (`a3a33d6d5f521e4ecf64bc0546075bee705658726277d5f099c4cdfcfd719459`), una temperatura ajustada de 0,891250938133746 sobre el conjunto sellado y la ronda `d3-lite-2026-11-30`. La descarga se realiza con la herramienta `zils-miner weekly-base --pool d3-lite --week 2026-w49`, que verifica el hash. No se especifican número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Extracción de características (`feature-extraction`), que es el pipeline declarado en la model card.
- Base de minería: sirve como punto de partida para que otros mineros entrenen y publiquen nuevas variantes.
- Reproducibilidad verificable mediante *soup hash* y temperatura ajustada en los metadatos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Minería distribuida en el ecosistema z3-lite: un minero descarga esta base semanal con `zils-miner weekly-base --pool d3-lite --week 2026-w49`, verifica el *soup hash* y entrena a partir de ella para publicar su propio cuerpo en la siguiente ronda.
- Reproducción de evaluaciones del validador: el *soup hash* y la temperatura ajustada permiten reconstruir exactamente el artefacto que el juez semanal seleccionó, algo útil para auditar decisiones del validador.
- Auditoría de linaje de pesos: los hashes de cuerpo de cada ingrediente permiten rastrear de qué checkpoints concretos proviene la media y verificar que cada uno cumple el requisito de licencia permisiva.
- Investigación sobre *model soups*: al ser una media simple de dos cuerpos de la familia Qwen3.5, sirve como caso de estudio reproducible de combinación de pesos sin reentrenamiento.
- Integración en pipelines de extracción de características: con 853 M de parámetros y 1,7 GB en safetensors, puede cargarse en `transformers` para tareas de embeddings, siempre que se valide previamente el código personalizado del repositorio.
- Punto de control intermedio para experimentos de *fine-tuning*: equipos que trabajen sobre Qwen3.5 pueden usar esta base como inicialización alternativa frente a los pesos originales, comparando el efecto de la media de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 853 M de parámetros, una estimación orientativa en fp16 sería de aproximadamente 1,7 GB de pesos más overhead de activaciones y contexto; en cuantización de 8 bits rondaría 0,9 GB y en 4 bits unos 0,5 GB, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 853 M de parámetros, si bien no hay confirmación oficial.
- Opciones de despliegue: `transformers` es la librería declarada; al requerir `custom_code`, herramientas como vLLM, llama.cpp, Ollama o TGI no están confirmadas y podrían no soportar el modelo sin adaptaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-ai/z3-lite-weekly (este) | 852.985.920 | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, 0 descargas |
| joamCriff123/zils-lite-l1125a (ingrediente) | no disponible | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) | Hugging Face |
| joamCriff123/zils-lite-l1123q (ingrediente) | no disponible | no disponible | no disponible | permisiva (Apache-2.0, MIT o BSD) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de la misma categoría fuera del ecosistema zils.

## Limitaciones y advertencias

- No es una release de z3-lite: el autor indica explícitamente que el entrenamiento y servicio de clientes permanecen en el modelo publicado, por lo que este artefacto no debe usarse en producción de cliente.
- Artefacto de minería semanal: su validez está acotada a la ronda `d3-lite-2026-11-30` y al conjunto sellado del validador; no hay garantía de rendimiento fuera de ese circuito.
- Requiere `custom_code`: la carga con `transformers` implica ejecutar código del repositorio, lo que supone un riesgo de seguridad que debe evaluarse antes de usarlo.
- Sin benchmarks ni documentación de capacidades: no hay evidencia publicada de rendimiento en tareas concretas, lo que impide evaluar su calidad frente a alternativas.
- Idiomas, contexto y cuantizaciones no documentados: no se puede planificar su uso multilingüe ni de contexto largo con la información disponible.
- Riesgo de alucinación y sesgos: no evaluados ni documentados por el autor.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero cada ingrediente mantiene su propia licencia permisiva y debe verificarse por separado en su repositorio.
- 0 descargas y 0 likes: sin validación comunitaria observable en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zils-ai/z3-lite-weekly
- Ingrediente 1: https://huggingface.co/joamCriff123/zils-lite-l1125a/tree/c1fbdb0d84486356bf6094749d17c06255b5ef71
- Ingrediente 2: https://huggingface.co/joamCriff123/zils-lite-l1123q/tree/ee390fb1ac176ed3f8594e1174d7d839dddc20ad
- Repositorio de la base semanal: https://huggingface.co/zils-ai/z3-lite-weekly
