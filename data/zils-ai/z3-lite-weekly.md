# zils-ai/z3-lite-weekly

## Resumen

z3-lite-weekly es el repositorio de "sopas semanales" (model soups) de la línea z3-lite de zils-ai. La versión 2026-w53 es una media aritmética simple de pesos (model soup) de los modelos presentados por los mineros de la red, seleccionados por el juez semanal del validador sobre un conjunto sellado privado. No es una release oficial de z3-lite: se distribuye como base de minado semanal para que los mineros entrenen a partir de ella, mientras que el entrenamiento y el servicio de clientes permanecen en el modelo publicado.

El artefacto está orientado a `feature-extraction` y etiquetado como `decision-model`, construido sobre la arquitectura `qwen3_5` con 852.985.920 parámetros totales en pesos completos (unos 853 M) y 5,1 GB de tamaño de repositorio. La versión 2026-w53 contiene un único ingrediente, `joamCriff123/zils-lite-l1226a` (hash `f340f0a`), del que hereda su licencia permisiva (Apache-2.0 en este caso). El interés actual radica en que expone el mecanismo de agregación de pesos de la red de minado con hashes verificables, temperatura de calibración ajustada y trazabilidad completa de ingredientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, según el tag de arquitectura) |
| Parametros totales | 852.985.920 (852.985 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del ingrediente; el autor exige licencias permisivas Apache-2.0, MIT o BSD) |
| Formato de pesos | safetensors |
| Libreria / pipeline | transformers, `feature-extraction` |
| Tipo de artefacto | model soup (media de pesos) / decision-model |
| Tamano del repositorio | 5,1 GB |
| Hash de la sopa | `2e19b207d3646236f96d274c1779c06a68e7faa2ec21bc0a4b26d7d2deaed8e4` |
| Temperatura | 1,6468978654828692 (ajustada sobre el conjunto sellado) |
| Ronda | d3-lite-2026-12-28 |
| Fecha de creacion / actualizacion | 2026-12-03 / 2026-12-28 |

## Arquitectura y entrenamiento

La versión 2026-w53 es una model soup: una media simple de los pesos de los modelos que los mineros entrenaron y publicaron durante la semana posterior a 2026-w53, seleccionados por el juez semanal del validador sobre un conjunto sellado privado. En esta semana la sopa solo tiene un ingrediente, `joamCriff123/zils-lite-l1226a` en el commit `f340f0a` (hash de cuerpo `9fb48b694a9e`), por lo que en la práctica los pesos equivalen a ese modelo. La arquitectura subyacente declarada por los tags es `qwen3_5`, sin más detalles de capas, atención o datos de entrenamiento en la información disponible (no se indican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO).

La innovación operativa del repositorio es el protocolo de agregación y verificación: cada sopa se publica como un tag de `zils-ai/z3-lite-weekly` (`main` es la última), el hash de la sopa (`zils.soup.soup_hash` sobre los pesos) se comprueba en la descarga con `zils-miner weekly-base --pool d3-lite` (con `--week 2026-w53` para esta versión), y la temperatura (1,6468978654828692) se ajusta sobre el conjunto sellado y se guarda en los metadatos. El validador exige que cada ingrediente mantenga una licencia permisiva (Apache-2.0, MIT o BSD).

## Capacidades

- Extracción de características (`feature-extraction`), pipeline principal del repositorio; apto para embeddings y representaciones vectoriales.
- Modelo de decisión (`decision-model`): uso previsto como base para minado y para tareas de decisión/evaluación dentro de la red zils.
- No se declara en la información disponible generación de texto instructiva, razonamiento explícito, código, matemáticas, visión, audio ni modo de pensamiento.
- El autor indica explícitamente que no es una release de z3-lite: sirve como base de entrenamiento para mineros, no como modelo de atención a cliente.
- Soporte multilingüe: no disponible (no se declaran idiomas).
- Compatibilidad con endpoints y librería transformers (`custom_code` en los tags).

## Casos de uso

- Base de entrenamiento semanal para mineros: los mineros descargan la sopa de la semana con `zils-miner weekly-base --pool d3-lite --week 2026-w53`, verifican el hash y continúan su entrenamiento desde ella, aprovechando que la sopa fue seleccionada por el juez del validador sobre un conjunto sellado.
- Reproducibilidad y auditoría de pesos: el hash de la sopa y el hash de cada cuerpo permiten verificar que el modelo descargado coincide con lo publicado y que los ingredientes usaron licencias permisivas.
- Experimentación con agregación de modelos (peso medio): útil para estudiar si la media de checkpoints mejora o degrada tareas de `feature-extraction`/decisión frente a un único ingrediente.
- Extracción de características en pipelines internos: con 852.985 M parámetros y hasta 5,1 GB de pesos en safetensors, puede cargarse en `transformers` para generar embeddings de documentos o representaciones vectoriales en entornos de investigación.
- Calibración de temperatura: el valor ajustado (1,6469) sobre el conjunto sellado sirve como referencia para calibrar la confianza del modelo de decisión en evaluación.
- Comparación con la release oficial de z3-lite: al no ser una release, puede usarse como línea base semanal para medir la evolución de los modelos mineros respecto al modelo publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16: ~1,7 GB de pesos (852.985 M × 2 bytes) más overhead de activaciones; en BF16 el tamaño de repositorio (5,1 GB) apunta a pesos y ficheros adicionales, pero no se detalla.
- Cabe en GPUs de consumo con 8-16 GB (por ejemplo, RTX 4070, RTX 4080, RTX 4090) con holgura para un modelo de 853 M en FP16.
- GPU de centro de datos (A100, H100) no son necesarias para inferencia; pueden usarse para entrenamiento continuado de mineros.
- Opciones de despliegue: `transformers` (librería declarada, con `custom_code`); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Descarga y verificación: `zils-miner weekly-base --pool d3-lite` (hash de sopa comprobado automáticamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| z3-lite-weekly (2026-w53) | 852.985.920 | no disponible | model soup / feature-extraction | apache-2.0 (ingrediente) | Hub, 165 descargas |
| joamCriff123/zils-lite-l1226a @ f340f0a | no disponible | no disponible | modelo ingrediente | permisiva (Apache-2.0/MIT/BSD según validador) | Hub (ingrediente de esta sopa) |
| Release de z3-lite | no disponible | no disponible | modelo publicado | no disponible en la información | servicio de clientes |
| Modelos `qwen3_5` de ~850 M | no disponible | no disponible | transformer | no disponible | no disponible |

No hay datos comparativos de rendimiento ni de otros ingenios de la red en la información disponible; los ingredientes de otras semanas se publican como tags de `zils-ai/z3-lite-weekly` (`main` es el más reciente).

## Limitaciones y advertencias

- No es una release oficial de z3-lite: la model card indica que el entrenamiento y el servicio de clientes permanecen en el modelo publicado; usar esta sopa en producción de cliente no está previsto.
- Sesgos conocidos: no disponibles; no se documenta composición de datos ni evaluación de sesgos.
- Riesgo de alucinación: el modelo está orientado a `feature-extraction`/decisión y no se le atribuyen capacidades generativas; el riesgo concreto en tareas de decisión no está documentado.
- Limitaciones de contexto e idioma: no disponibles (no se declara ventana de contexto ni idiomas).
- Licencia: los pesos de esta sopa heredan la licencia del ingrediente (apache-2.0), pero el autor exige que todos los ingredientes sean Apache-2.0, MIT o BSD; conviene revisar la licencia de cada ingrediente porque la sopa contiene pesos de varios.
- Metadatos incompletos: 0 likes, 165 descargas y ausencia de specs de cuantización, contexto y evaluación; no hay evidencia pública de rendimiento más allá de la selección del juez sobre el conjunto sellado.
- Dependencia de `custom_code` y de la librería `transformers`: requiere confianza en el código personalizado del repositorio.
- La versión 2026-w53 tiene un único ingrediente, por lo que el efecto de la media de pesos no es observable en esta semana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zils-ai/z3-lite-weekly
- Ingrediente de la sopa: https://huggingface.co/joamCriff123/zils-lite-l1226a/tree/f340f0a7c694d7347b9d3586ae2d92280e3a8069
- Repositorio de ingredientes (permisos y otras semanas): https://huggingface.co/zils-ai/z3-lite-weekly
- Comando de descarga y verificación: `zils-miner weekly-base --pool d3-lite --week 2026-w53` (sin URL pública adicional en la información disponible)
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
