# SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v3

## Resumen

SZL-Nemotron-Mini-4B-Estate-v3 es un ajuste fino (fine-tune) del modelo base NVIDIA-Nemotron-3-Nano-4B-BF16, publicado por SZLHOLDINGS bajo la licencia NVIDIA Nemotron Open Model License. Se trata de un modelo de aproximadamente 4.000 millones de parametros orientado a tareas de la vertical "estate" (gestion de propiedades, segun los tags del repositorio), generado mediante una pila de SFT y DPO sobre el modelo base de NVIDIA.

Segun la model card, el ajuste consistio en un entrenamiento de 500 pasos ("RUNG3 500-STEP EVOLVE") ejecutado el 8 de diciembre de 2026, con una duracion aproximada de 8,5 minutos y una banda de perdida de 20-21 sin valores NaN ni Inf. El adaptador resultante tiene un hash SHA-256 registrado (b7e567a31146de8d34b067245bffe698f9e5b541084a2189ec679d681f7f7dcf), aunque los binarios del adaptador no se alojan en Hugging Face por restricciones de cuota de almacenamiento de la organizacion.

El modelo es relevante como ejemplo de derivado especializado de la familia Nemotron 3 Nano de NVIDIA, pero la informacion publica disponible es muy limitada: la model card esta dominada por referencias a gobernanza interna y trazabilidad de recibos, sin datos tecnicos detallados sobre el ajuste, los datos de entrenamiento o los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del base NVIDIA-Nemotron-3-Nano-4B-BF16; no se detalla en la model card) |
| Parametros totales | ~4B (segun el nombre del modelo y el base Nemotron-3-Nano-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | nvidia-nemotron-open-model-license (etiquetada como "other") |
| Formato de pesos | No disponible (los binarios del adaptador residen en almacenamiento interno, no en HF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. Se sabe que parte de NVIDIA-Nemotron-3-Nano-4B-BF16, un modelo de ~4B parametros de NVIDIA en precision BF16, pero no se detallan detalles de arquitectura (transformer, MoE, hibrido, atencion lineal, etc.) en la informacion proporcionada.

El entrenamiento del ajuste consistio en una pila de SFT + DPO ("Estate SFT + DPO stack", con reward_acc 1.0) ejecutada en un unico disparo de 500 pasos mediante el script `train_nemotron.py`, con un entrenador cuyo hash SHA-256 parcial es 24624ccd. El esquema de ejecucion ("lap141 evolve schema v2.1") incluyo una prueba de humo previa de 20 pasos con perdida descendente de 25,66 a 22,39. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como RLHF o decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del base Nemotron-3-Nano-4B, no verificadas especificamente para este ajuste.
- Especializacion vertical "estate": los tags `szl-estate` sugieren orientacion a tareas del sector inmobiliario o de gestion de propiedades, aunque no se documentan capacidades concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Clasificacion y extraccion de datos de propiedades: dado el tag `szl-estate`, el modelo podria usarse para extraer campos estructurados (precio, superficie, ubicacion) de anuncios inmobiliarios, aunque no hay evaluacion publicada que lo respalde.
- Generacion de descripciones de inmuebles: redaccion automatizada de fichas y textos comerciales para listados, aprovechando el ajuste SFT sobre el dominio.
- Asistencia en consultas de atencion al cliente inmobiliaria: conversaciones multi-turno sobre disponibilidad, precios o condiciones, siempre que el contexto del base Nemotron-3-Nano-4B lo permita (longitud de contexto no disponible).
- Puntuacion y ranking de leads: uso del ajuste DPO para ordenar candidatos o propiedades segun preferencias, aunque no hay datos que confirmen su eficacia.
- Prototipado de agentes internos de SZL: el modelo forma parte del ecosistema de gobernanza de SZLHOLDINGS y podria emplearse en pipelines internos de la organizacion.
- Investigacion sobre ajuste eficiente: como caso de estudio de SFT+DPO de 500 pasos sobre un modelo de 4B, util para reproducir metodologias de ajuste rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (banda de perdida 20-21, reward_acc 1.0 en DPO, perdida de la prueba de humo 25,66 -> 22,39), sin evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de ~4B parametros en BF16, se requeririan aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, pero estos valores son estimaciones genericas no confirmadas por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamano (~4B) seria plausible en GPUs con 8 GB o mas en cuantizacion, pero no hay datos del autor.
- Opciones de despliegue: no disponible. Los binarios del adaptador no estan alojados en Hugging Face (residen en el "Blackwell box" de la organizacion), por lo que no se puede descargar ni desplegar directamente desde el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZL-Nemotron-Mini-4B-Estate-v3 | ~4B | No disponible | No disponible | NVIDIA Nemotron Open Model License | Solo metadatos en HF; binarios no publicos |
| NVIDIA-Nemotron-3-Nano-4B-BF16 (base) | ~4B | No disponible en esta ficha | No disponible en esta ficha | NVIDIA Nemotron Open Model License | Disponible en HF |
| Otros modelos de ~4B (p. ej. familia Qwen/Llama de 3-4B) | ~3-4B | Variable | No comparable sin datos | Variable | Disponible en HF |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste sobre un base de NVIDIA, hereda los sesgos del modelo original, no evaluados aqui.
- Riesgo de alucinacion: no evaluado; no hay benchmarks que midan la fidelidad factual del ajuste.
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas ni longitud de contexto.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License es una licencia "other" con terminos especificos de NVIDIA; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- Disponibilidad de pesos: los binarios del adaptador no estan publicados en Hugging Face por restricciones de cuota de almacenamiento de la organizacion, lo que impide su descarga y reproduccion directa.
- Documentacion insuficiente: la model card esta centrada en gobernanza interna y trazabilidad de recibos, sin datos tecnicos utiles para evaluacion (dataset, hiperparametros, evaluaciones).
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por terceros.
- Fecha de creacion inusual (2026-12-08): conviene verificar la autenticidad y procedencia del repositorio antes de considerarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Nemotron-Mini-4B-Estate-v3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Dataset de gobernanza (commander-bridge): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Organizacion en GitHub: https://github.com/szl-holdings
