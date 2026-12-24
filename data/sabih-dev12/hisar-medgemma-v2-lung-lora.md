# sabih-dev12/hisar-medgemma-v2-lung-lora

## Resumen

`hisar-medgemma-v2-lung-lora` es un ajuste fino (LoRA) realizado por el usuario sabih-dev12 sobre el modelo base `google/medgemma-1.5-4b-it`, un modelo multimodal de dominio medico desarrollado por Google derivado de la familia Gemma 3. El nombre del repositorio sugiere una especializacion en tareas pulmonares, aunque la model card no documenta explicitamente el conjunto de datos, el dominio clinico concreto ni la metodologia de entrenamiento. El modelo se distribuye con licencia Apache 2.0 y esta etiquetado unicamente para ingles.

El modelo es relevante para la comunidad porque representa un ejemplo de adaptacion de bajo coste de un modelo medico de 4.000 millones de parametros mediante tecnicas de eficiencia de memoria (Unsloth y TRL), lo que permite a desarrolladores individuales especializar modelos clinicos sin acceso a infraestructura de entrenamiento a gran escala. El repositorio pesa 0,2 GB, coherente con un adaptador LoRA en lugar de pesos completos, y se publica en formato safetensors compatible con `transformers` y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3), ajuste mediante LoRA sobre `google/medgemma-1.5-4b-it` |
| Parametros totales | 4.000 millones (aproximado, segun el modelo base; no detallado en la model card) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MedGemma 1.5 4B IT, un modelo de la familia Gemma 3 de Google orientado al dominio sanitario, con version instruct (IT). El ajuste se realizo con Unsloth y TRL, segun las etiquetas y el texto de la model card, lo que implica un entrenamiento de adaptador LoRA con optimizaciones de memoria y velocidad (el autor declara "entrenado 2x mas rapido con Unsloth"). El repositorio ocupa 0,2 GB, consistente con un adaptador de rango bajo y no con pesos fusionados completos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card no describe el procedimiento de evaluacion ni hyperparametros del ajuste.

## Capacidades

- Generacion de texto en ingles con el modelo base MedGemma 1.5 4B IT subyacente.
- Capacidades de razonamiento clinico y comprension de literatura medica heredadas del modelo base.
- Posible procesamiento de imagenes medicas (el modelo base MedGemma es multimodal), aunque la model card no confirma explicitamente las modalidades activas tras el ajuste LoRA.
- Compatibilidad con `transformers`, text-generation-inference y endpoints compatibles (`endpoints_compatible`).
- No se confirma soporte de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Clasificacion o triaje de informes radiologicos de torax: el nombre del repositorio ("lung") sugiere especializacion pulmonar; el modelo podria usarse para etiquetar hallazgos en informes en texto y priorizar revisiones.
- Asistencia en redaccion de resumenes clinicos en ingles: el modelo base MedGemma esta orientado a resumen de historia clinica y consultas medicas.
- Punto de partida para experimentacion en ajuste fino medico: el adaptador LoRA de 0,2 GB permite reproducir el flujo Unsloth/TRL en una GPU consumer.
- Educacion medica y generacion de material divulgativo en ingles sobre patologia pulmonar, con revision humana obligatoria.
- Evaluacion comparativa de LoRA sobre MedGemma: util en investigacion academica para medir el efecto de adaptadores especificos frente al modelo base.
- Integracion prototipica en pipelines de procesamiento de datos clinicos anonimizados mediante `text-generation-inference`.
- Base para tareas de question answering sobre guias clinicas respiratorias en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; dependera del modelo base de 4B parametros y del formato final (adaptador LoRA o modelo fusionado). Como referencia general para un modelo de 4B, la inferencia en fp16 ronda los 8-10 GB y en cuantizacion de 4 bits los 3-4 GB.
- GPU recomendadas: no especificadas. Un modelo de 4B cabe en GPUs consumer de gama alta y media con cuantizacion.
- Opciones de despliegue: `transformers`, text-generation-inference (etiquetado), endpoints compatibles; el uso de llama.cpp, Ollama o vLLM no se confirma en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hisar-medgemma-v2-lung-lora | ~4B (modelo base) | No disponible | Apache 2.0 | Hugging Face |
| google/medgemma-1.5-4b-it | ~4B | No disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores comunitarios sobre Gemma 3 4B | ~4B | No disponible | Variable | Hugging Face |

La informacion disponible no permite comparar rendimiento frente a alternativas equivalentes; el diferenciador principal de este repositorio es ser un adaptador LoRA ligero (0,2 GB) sobre MedGemma 1.5 4B IT.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; heredados en parte del modelo base MedGemma y de los datos de entrenamiento medico.
- Riesgo de alucinacion clinica: alto en contextos medicos si no se acompania de validacion profesional; la model card no incluye evaluacion de seguridad clinica.
- La model card es muy escasa: no documenta dataset, metricas, hiperparametros ni evaluacion.
- Limitacion de idioma: solo ingles etiquetado; no se garantiza rendimiento en castellano.
- Uso clinico real: no recomendado sin validacion externa y supervision medica; no sustituye diagnostico profesional.
- La licencia Apache 2.0 no impone restricciones comerciales permisivas, pero el autor no detalla requisitos adicionales.
- Con 0 descargas y 0 likes y una fecha de creacion reciente, no hay evidencia publica de uso ni validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/sabih-dev12/hisar-medgemma-v2-lung-lora
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Unsloth: https://github.com/unslothai/unsloth
