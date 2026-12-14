# synsetai/medgemma-1.5-4b-mednli-synrise

## Resumen

medgemma-1.5-4b-mednli-synrise es un adaptador LoRA publicado por synsetai sobre el modelo base google/medgemma-1.5-4b-it, la variante de 4.000 millones de parametros de la familia MedGemma de Google especializada en dominios clinicos. El adaptador se ha entrenado para la tarea de inferencia de lenguaje natural medica (MedNLI), es decir, determinar si una hipotesis clinica se deduce, contradice o es neutral respecto a una premisa dada. Se trata, por tanto, de un ajuste fino orientado a una tarea concreta de clasificacion de relaciones textuales en el ambito sanitario, no de un modelo conversacional general.

El repositorio tiene un caracter marcadamente experimental: registra cero descargas y cero interacciones, un tamano de repo de 0,0 GB (lo que sugiere que los pesos del adaptador podrian no estar efectivamente alojados o que el conteo no se ha actualizado), y el acceso esta restringido mediante gating, por lo que es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. La licencia declarada es hai-def, una licencia de uso sanitario que impone restricciones adicionales respecto a las licencias open source habituales.

Su relevancia es limitada pero acotada: sirve como ejemplo de adaptacion de un modelo medico de Google a una tarea NLI concreta mediante LoRA, y puede resultar util para investigadores que quieran reproducir o comparar estrategias de ajuste fino sobre MedGemma en tareas de inferencia clinica. No debe confundirse con un modelo listo para produccion ni con una alternativa generalista a MedGemma base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre google/medgemma-1.5-4b-it (transformer decoder-only multimodal) |
| Parametros totales | 4.000 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | hai-def (Health AI Developer Foundations); acceso restringido con gating |
| Formato de pesos | safetensors |
| Tarea | Inferencia de lenguaje natural medica (MedNLI): entailment, contradiction, neutral |
| Modelo base | google/medgemma-1.5-4b-it |
| Region | us |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre MedGemma 1.5 4B IT, la variante instruida de 4.000 millones de parametros de la familia MedGemma de Google, construida a su vez sobre la arquitectura Gemma 3 con capacidades multimodales (texto e imagen). El adaptador congela los pesos del modelo base e introduce matrices de bajo rango entrenables en las capas de atencion y proyeccion, lo que reduce drasticamente el coste de ajuste fino y el tamano del artefacto resultante. El entrenamiento se ha orientado especificamente a la tarea MedNLI, un corpus de inferencia de lenguaje natural en el dominio clinico derivado de notas de alta hospitalaria del conjunto MIMIC-III y anotado por profesionales medicos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango del adaptador, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA. El campo base_model:adapter en las etiquetas confirma que se trata de un adaptador y no de un modelo completo, por lo que su uso requiere cargar primero el modelo base y superponer los pesos del adaptador.

## Capacidades

- Clasificacion de relaciones de inferencia en textos clinicos: entailment, contradiction y neutral sobre pares premisa-hipotesis de ambito medico.
- Razonamiento sobre lenguaje natural clinico heredado del modelo base MedGemma 1.5 4B IT.
- Capacidades multimodales potenciales (texto e imagen) heredadas del modelo base, aunque el adaptador esta especializado en una tarea textual.
- Soporte de tool calling y function calling: no documentado para este adaptador; el modelo base podria soportarlo, pero no se confirma en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en NLI clinica: el adaptador permite reproducir y comparar resultados de inferencia de lenguaje natural medica sobre MedGemma, sirviendo como linea base para experimentos academicos sobre entailment en notas clinicas.
- Evaluacion de estrategias de ajuste fino: al ser un LoRA sobre un modelo medico conocido, resulta util para estudiar como responde MedGemma a tecnicas de bajo rango en tareas de clasificacion restringida.
- Deteccion de contradicciones en historiales clinicos: el modelo puede aplicarse a pares de afirmaciones extraidas de informes para identificar inconsistencias, siempre en un entorno de investigacion y con supervision humana.
- Verificacion de hipotesis diagnosticas: dado un fragmento de historia clinica (premisa) y una hipotesis, el modelo clasifica si esta se deduce, contradice o es neutral, como componente de un sistema de apoyo a la decision.
- Filtrado de pares textuales en pipelines de datos medicos: util para descartar pares de frases contradictorias en la construccion de corpus clinicos anotados.
- Prototipado de sistemas de pregunta-respuesta verificable: el componente NLI puede integrarse en arquitecturas de retrieval-augmented generation para validar que la respuesta generada se deduce de las fuentes recuperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros requiere aproximadamente 8-9 GB en precision fp16 y en torno a 4-5 GB en cuantizacion de 4 bits; el adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con margen; RTX 4090, RTX 3090 o RTX 4080 para inferencia en consumer con cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 y 6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM o TGI para servir el modelo fusionado, llama.cpp u Ollama si se convierte a GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-1.5-4b-mednli-synrise | 4B (base) + LoRA | no disponible | NLI clinica (MedNLI) | hai-def (gated) | Restringida, 0 descargas |
| google/medgemma-1.5-4b-it | 4B | no disponible | Multimodal medica general | Gemma terms | Publica |
| Modelos NLI clinicos especializados (p. ej. BioBERT o PubMedBERT ajustados a MedNLI) | 110M-340M | 512 tokens tipicamente | NLI clinica | MIT / Apache 2.0 (segun variante) | Publica |

La comparativa con alternativas especializadas en MedNLI como BioBERT o PubMedBERT resulta relevante porque estos modelos, mucho mas pequenos, suelen obtener resultados competitivos en la tarea especifica con un coste computacional muy inferior. No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de investigacion: el repositorio lo etiqueta explicitamente como research y no documenta validacion en produccion.
- Cero descargas y cero likes: no hay evidencia de uso real ni de validacion por parte de la comunidad.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que limita su uso en pipelines automatizados y en entornos corporativos.
- Licencia hai-def: impone restricciones de uso sanitario que deben revisarse antes de cualquier aplicacion comercial; no es una licencia open source permisiva.
- Idioma: solo ingles, lo que limita su aplicacion directa en castellano sin traduccion o ajuste adicional.
- Riesgo de alucinacion: aunque la tarea NLI es de clasificacion cerrada, el modelo base puede generar texto libre si no se restringe la salida.
- Sesgos: el corpus MedNLI procede de MIMIC-III, con sesgos demograficos y de practica clinica propios de un unico sistema hospitalario estadounidense.
- No apto para uso clinico directo: cualquier aplicacion en decision medica requiere validacion externa, supervision profesional y cumplimiento normativo.
- Tamano del repo de 0,0 GB: conviene verificar que los pesos del adaptador esten efectivamente disponibles antes de planificar su uso.

## Enlaces

- Hugging Face: https://huggingface.co/synsetai/medgemma-1.5-4b-mednli-synrise
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Paper de MedGemma (Google): no disponible en la informacion proporcionada
- Paper de MedNLI: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible
- Demo: no disponible
