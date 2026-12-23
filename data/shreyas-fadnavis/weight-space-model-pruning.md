# shreyas-fadnavis/weight-space-model-pruning

## Resumen

Repositorio de artefactos asociado al artículo *Weight-Space Model Pruning* (Fadnavis, Rayas, Kanakaraj y Wyss, Bioscope AI, 2026). No es un modelo generativo único, sino una colección de 60 redes podadas —diez modelos docentes de voz, visión y lenguaje, cada uno podado por seis agentes LLM distintos— con los pesos exactamente en el estado en que los evaluó el conjunto de test sellado.

La técnica de poda en espacio de pesos trata cada capa de una red entrenada como un problema independiente: un agente LLM lee el código, los pesos y las activaciones del modelo, decide qué capas modificar y cómo, y escribe una edición en forma cerrada (factorización de bajo rango, eliminación de canales que casi nunca se activan, reajuste por mínimos cuadrados de los pesos restantes) sin gradientes ni reentrenamiento. De las 60 presentaciones, 34 superan el test sellado; las fallidas también se publican, marcadas con ✗.

La relevancia actual reside en que la poda en espacio de pesos fue el único método del estudio que superó el test sellado con menos multiplica-acumula ejecutadas que el docente en las diez redes, abarcando dominios tan distintos como verificación de hablante, clasificación de imagen y generación de texto, incluido un modelo de mezcla de expertos (OLMoE-1B-7B).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (colección de 10 arquitecturas docentes: ResNet, MobileNetV3, DeiT, EfficientViT, ECAPA-TDNN, ReDimNet, Qwen2.5, Llama 3.2, OLMoE) |
| Parámetros totales | Variable por submodelo; se reporta el porcentaje de parámetros eliminados respecto al docente (2,7 % a 30,2 %) |
| Parámetros activos | No disponible (OLMoE-1B-7B es MoE; el repo cuenta solo los expertos enrutados en las MAC ejecutadas) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en float32 según la model card; se almacenan también buffers de índices enteros) |
| Idiomas soportados | No disponible |
| Licencia | other (per-model; enlace a LICENSES/README.md en el repositorio) |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: parte de diez docentes preentrenados de tres modalidades (voz: ReDimNet-B1, ResNet34, ECAPA-TDNN; imagen: ResNet-18, MobileNetV3-L, DeiT-S, EfficientViT-B1; lenguaje: Qwen2.5-0.5B, Llama 3.2 3B, OLMoE-1B-7B). Cada docente se poda una vez por cada uno de seis agentes LLM (Opus 5.5, Sonnet 5.5, Haiku 5.5 y otros no identificados en la información disponible).

El procedimiento es training-free: el agente inspecciona código, pesos y activaciones, y aplica ediciones en forma cerrada capa a capa (factorización de bajo rango, poda de canales con activación casi nula, reajuste por mínimos cuadrados). Cada agente pudo comprobar sus ediciones en un pequeño conjunto de desarrollo un número limitado de veces; después cada modelo podado se evaluó una sola vez en un test sellado no visto, contra un umbral fijado en relación al docente sin podar. Las MAC ejecutadas se cuentan a la forma que ejecuta un kernel denso (por token en lenguaje, solo expertos enrutados en OLMoE).

## Capacidades

- Poda de modelos de voz para verificación de hablante (ReDimNet-B1, ResNet34, ECAPA-TDNN).
- Poda de modelos de clasificación de imagen (ResNet-18, MobileNetV3-L, DeiT-S, EfficientViT-B1).
- Poda de modelos de lenguaje generativos (Qwen2.5-0.5B, Llama 3.2 3B) y de mezcla de expertos (OLMoE-1B-7B).
- Edición en forma cerrada sin gradientes ni reentrenamiento.
- Reducción verificada de MAC ejecutadas y bytes almacenados respecto al docente.
- Evaluación contra umbral sellado con margen de desarrollo reportado por submission.
- No disponible: soporte de tool calling, agentes, capacidades multilingües o modos de razonamiento (el repositorio no documenta capacidades de inferencia más allá de las heredadas de cada docente).

## Casos de uso

- Compresión de modelos de verificación de hablante en producción: usar `wsp.load("ECAPA-TDNN", "Haiku 5.5")` para reducir las MAC ejecutadas al 81,2 % y los bytes al 84,3 % del docente manteniendo el umbral sellado (0,99).
- Despliegue de clasificadores de imagen en dispositivos con presupuesto de cómputo ajustado: DeiT-S podado por Sonnet 5.5 ejecuta el 81,8 % de las MAC del docente con el 82,5 % de los bytes, adecuado para pipelines de inferencia en borde.
- Reducción de huella de modelos de lenguaje pequeños: Qwen2.5-0.5B podado por Opus 5.5 elimina el 18,8 % de parámetros y ejecuta el 81,2 % de las MAC, útil para servir en GPU de gama media.
- Investigación sobre poda training-free: el repositorio publica también los 26 modelos fallidos (marcados ✗) para estudiar los modos de fallo de la poda en espacio de pesos.
- Comparación de agentes LLM como podadores: los mismos diez docentes se podaron por seis agentes, permitiendo medir qué agente produce mejores ediciones por modalidad.
- Servicio de modelos de lenguaje con presupuesto de memoria: Llama 3.2 3B podado por Opus 5.5 conserva perplejidad 8,4 frente a 7,8 del docente con el 97,4 % de las MAC.

## Benchmarks y rendimiento

Resultados del test sellado (porcentajes relativos al docente; "worst check" > 1 indica fallo):

| Docente | Agente | Params eliminados | MAC ejecutadas | Bytes almacenados | Worst check | Margen desarrollo |
|---|---|---:|---:|---:|---:|---:|
| ReDimNet-B1 | Opus 5.5 | 11,6 % | 94,7 % | 88,8 % | 0,95 | +0,71 |
| ResNet34 | Sonnet 5.5 | 4,1 % | 98,8 % | 95,9 % | 0,95 | +1,80 |
| ECAPA-TDNN | Haiku 5.5 | 15,7 % | 81,2 % | 84,3 % | 0,99 | +0,86 |
| ResNet-18 | Opus 5.5 | 30,2 % | 89,0 % | 69,7 % | 0,68 | +2,29 |
| MobileNetV3-L | Opus 5.5 | 12,6 % | 99,7 % | 87,0 % | 0,98 | +2,24 |
| DeiT-S | Sonnet 5.5 | 17,5 % | 81,8 % | 82,5 % | 0,88 | +1,08 |
| EfficientViT-B1 | Sonnet 5.5 | 5,5 % | 95,3 % | 94,5 % | 0,93 | +1,87 |
| Qwen2.5-0.5B | Opus 5.5 | 18,8 % | 81,2 % | 81,2 % | 0,988 | +1,43 |
| Llama 3.2 3B | Haiku 5.5 | 2,7 % | 97,3 % | 97,3 % | 0,993 | +1,31 |
| OLMoE-1B-7B | Sonnet 5.5 | 14,0 % | 89,8 % | 86,0 % | 0,995 | +0,57 |

Perplejidad WikiText-2 reportada: Llama 3.2 3B con Haiku 5.5 alcanza 52 083 frente a 7,8 del docente (conserva solo un prefijo del vocabulario); el subcampeón Opus 5.5 obtiene 8,4 con el 97,4 % de las MAC.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; el repositorio ocupa 217,2 GB en total. Por submodelo, el tamaño depende del docente y del porcentaje de bytes almacenados (entre el 69,7 % y el 97,3 % del docente).
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante `wsp.load(<docente>, <agente>)`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Weight-space model pruning (repo) | Variable (docentes 0,5B–7B) | No disponible | 34/60 submissions superan test sellado | other (per-model) | Hugging Face |
| Docentes sin podar (Qwen2.5-0.5B, Llama 3.2 3B, OLMoE-1B-7B, etc.) | 0,5B–7B | No disponible | Referencia (100 % MAC) | Según docente | Hugging Face |
| Alternativas de poda training-free (p. ej. Wanda, SparseGPT) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Algunos modelos que superan el test sellado degradan gravemente la generación de texto: Llama 3.2 3B con Haiku 5.5 tiene perplejidad WikiText-2 de 52 083 frente a 7,8 del docente; la model card recomienda Opus 5.5 para generación.
- 26 de las 60 submissions fallan el test sellado; se publican como referencia y no deben desplegarse.
- El umbral de aceptación es relativo al docente; superar el test no implica calidad absoluta.
- Licencia "other" con términos por modelo; es necesario revisar LICENSES/README.md antes de uso comercial.
- Idiomas soportados no disponibles; el repo no documenta cobertura multilingüe.
- Tamaño del repositorio: 217,2 GB, lo que complica su descarga y almacenamiento.
- No se documentan sesgos, riesgos de alucinación ni latencias de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shreyas-fadnavis/weight-space-model-pruning
- Licencias: https://huggingface.co/shreyas-fadnavis/weight-space-model-pruning/blob/main/LICENSES/README.md
- Submodelos de voz: https://huggingface.co/shreyas-fadnavis/weight-space-model-pruning/tree/main/models/speech
- Submodelos de imagen: https://huggingface.co/shreyas-fadnavis/weight-space-model-pruning/tree/main/models/image
- Submodelos de lenguaje: https://huggingface.co/shreyas-fadnavis/weight-space-model-pruning/tree/main/models/language
- Artículo *Weight-Space Model Pruning* (Fadnavis, Rayas, Kanakaraj y Wyss, Bioscope AI, 2026): no disponible enlace directo en la información proporcionada.
