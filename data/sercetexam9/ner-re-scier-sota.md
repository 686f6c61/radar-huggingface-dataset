# sercetexam9/ner-re-scier-sota

## Resumen

El modelo `sercetexam9/ner-re-scier-sota` es un checkpoint publicado en Hugging Face por el usuario sercetexam9 que aborda de forma conjunta dos tareas de procesamiento de lenguaje natural cientifico sobre el corpus SciERC: reconocimiento de entidades nombradas (NER) y extraccion de relaciones (RE). El autor lo presenta como un resultado de estado del arte (SOTA) en el conjunto de test completo de SciERC, con un numero de evaluacion de 551 ejemplos y unas metricas declaradas de Rel=0.4649, Rel+=0.3501 y NER=0.6697, obtenidas mediante un pipeline denominado `full_r2_wp8_p0_postproc_refit`.

El repositorio no contiene un unico modelo Transformer convencional, sino un paquete de artefactos: un checkpoint NER basado en SciBERT (directorio `ner_model/`) y un modelo de extraccion de relaciones jerarquico basado en marcadores (directorio `re_model_v3/`, con pesos `hierarchical_re.pt` y ficheros de configuracion, tokenizer y calibracion). El repositorio pesa 21 GB, muy por encima de lo habitual para un modelo de este tamano, lo que sugiere que incluye pesos en precision completa y posiblemente copias o artefactos intermedios del pipeline.

La relevancia del modelo es doble. Por un lado, ataca un problema clasico y dificil en NLP cientifico: extraer entidades y relaciones del texto de articulos de investigacion. Por otro, la model card hace un esfuerzo explicito por documentar la validez metodologica de las metricas, advirtiendo de que tarjetas anteriores con cifras mas altas (Rel≈0.55, NER≈0.82) podrian reflejar filtraciones de datos de test y no serian comparables. Esa advertencia sobre fuga de informacion es un punto importante a la hora de evaluar cualquier uso del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: NER basado en SciBERT (encoder Transformer) + extraccion de relaciones jerarquica basada en marcadores (`hierarchical_re.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos como `.pt` y safetensors en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | `.pt` (PyTorch) para RE; safetensors y checkpoints de transformers para NER |

## Arquitectura y entrenamiento

La arquitectura no es un modelo generativo unico, sino un pipeline de dos etapas. La etapa NER emplea un checkpoint SciBERT afinado para etiquetado de entidades sobre el esquema de SciERC (que incluye tipos como Task, Method, Material, Metric, OtherScientificTerm y Generic). La etapa RE utiliza un modelo jerarquico "basado en marcadores" (`hierarchical marker RE`) que, segun la nomenclatura del autor, probablemente inserta marcadores de entidad en la secuencia para clasificar la relacion entre pares de entidades, un enfoque habitual en extraccion de relaciones supervisada.

Los datos de entrenamiento declarados son el split completo de SciERC en la variante `data/SciERC/LLM`, con aproximadamente 1861 ejemplos de entrenamiento, 275 de desarrollo y 551 de test. El autor subraya que la seleccion del modelo se hizo exclusivamente sobre desarrollo (`dev-only`) y que la evaluacion en test se realizo una sola vez. La etapa se identifica como `full_r2_wp8_p0_postproc_refit`, con pasos de postprocesado y reajuste (`refit`). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en una tarea discriminativa de este tipo).

Un aspecto tecnico destacable es la insistencia del autor en la "validez libre de oro" (`gold-free`): no se inyectan spans de oro ni se ajusta el modelo con informacion de test. Esto contrasta con revisiones anteriores que, segun la propia model card, podrian haber usado datos de test de forma indebida, inflando las metricas.

## Capacidades

- Reconocimiento de entidades nombradas cientificas sobre texto en ingles, con el esquema de tipos de SciERC.
- Extraccion de relaciones entre pares de entidades (por ejemplo, relaciones de uso, comparacion o pertenencia entre metodos, materiales y metricas).
- Clasificacion conjunta NER+RE como pipeline, con calibracion incluida en el checkpoint de RE.
- Procesamiento de texto cientifico de articulos de investigacion (dominio SciERC).
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.
- No se documenta soporte de tool calling ni de agentes multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingue limitada al ingles (`en`).

## Casos de uso

- Construccion de grafos de conocimiento cientifico: el pipeline extrae entidades y relaciones de articulos para poblar una base de datos de metodos, materiales y metricas, permitiendo consultas estructuradas sobre literatura.
- Busqueda semantica sobre corpus de papers: indexar entidades y relaciones mejora la recuperacion de articulos que mencionan un metodo concreto y sus resultados asociados.
- Revision sistematica asistida: automatizar la extraccion de pares (metodo, metrica) de cientos de articulos para apoyar revisiones de literatura, reduciendo el trabajo manual de cribado.
- Enriquecimiento de repositorios academicos: anadir metadatos estructurados (entidades y relaciones) a plataformas como arXiv o Semantic Scholar para mejorar la navegacion.
- Analisis de tendencias de investigacion: agregar relaciones extraidas a lo largo del tiempo para detectar que metodos se asocian con que metricas y en que periodos.
- Preprocesado para sistemas de pregunta-respuesta cientifica: usar las entidades y relaciones como contexto estructurado que alimente un modulo de recuperacion o un LLM generativo posterior.
- Evaluacion comparativa de extractores: servir como referencia SOTA reproducible (con las salvedades de la model card) para comparar nuevos pipelines NER+RE en SciERC.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de test declaradas por el autor sobre el split completo de SciERC (n=551):

| Metrica | Valor |
|---|---|
| Rel (relacion) | 0.4649 |
| Rel+ (relation_plus) | 0.3501 |
| NER | 0.6697 |

La model card advierte que cifras anteriores de Rel≈0.55 y NER≈0.82 podrian provenir de etapas con filtracion de datos de test y no deben considerarse validas. No se proporcionan comparaciones directas con otros modelos en la informacion disponible; cualquier comparacion con la literatura SciERC debe hacerse con cautela y verificando la metodologia de evaluacion de cada trabajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un checkpoint SciBERT (del orden de cientos de millones de parametros) mas un modelo de RE, la inferencia cabe probablemente en GPUs de consumo, pero el tamano del repositorio (21 GB) incluye artefactos adicionales y no refleja el peso real de inferencia.
- GPU recomendadas: no disponible. Por el perfil de SciBERT, una GPU con 8-16 GB de VRAM deberia ser suficiente para el checkpoint NER; el modelo RE requiere verificacion empirica.
- Compatibilidad con GPU de consumo: probable, pero no confirmada en la informacion disponible.
- Opciones de despliegue: la carga documentada es mediante `torch.load` sobre `re_model_v3/hierarchical_re.pt` y el checkpoint de `transformers` para NER. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos alternativos sobre el mismo split de SciERC que permitan una comparacion rigurosa. A modo orientativo, los pipelines NER+RE para SciERC suelen basarse en SciBERT o en modelos tipo LUKE/SpERT, pero no se han publicado aqui sus metricas comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sercetexam9/ner-re-scier-sota | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas SciERC (p. ej. SpERT, LUKE) | no disponible | no disponible | variable | no disponible en esta ficha |

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre SciERC, por lo que su rendimiento fuera del texto cientifico en ingles puede degradarse notablemente.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Riesgo de alucinacion: al ser un modelo discriminativo (clasificacion de entidades y relaciones) el riesgo de "alucinacion" generativa es bajo, pero puede producir falsos positivos y relaciones espurias.
- Advertencia de filtracion: la propia model card senala que revisiones anteriores con metricas mas altas podrian haber usado datos de test; conviene verificar la revision concreta descargada (`rel0p4649_relp0p3501_ner0p6697_full_r2_wp8_p0_postproc_refit`) antes de citar resultados.
- Tamano del repositorio: 21 GB, lo que complica el despliegue en entornos con almacenamiento limitado.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la validez de las metricas fuera del split evaluado.
- Falta de documentacion sobre contexto maximo, cuantizacion y latencia, lo que dificulta el dimensionamiento de infraestructura.
- Ausencia de pipeline declarado en Hugging Face (`Pipeline: no disponible`), por lo que la integracion requiere carga manual de los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sercetexam9/ner-re-scier-sota
- Repositorio del autor: https://github.com/lenguyen2592004/ner-re-scier
- Documentacion de suelo SOTA (referenciada en la model card): `docs/scierc_sota/full/FULL_SOTA_FLOOR.md`
- Informe de pipeline (referenciado): `docs/scierc_sota/LATEST.md` y `SOTA_rel0p4649_relp0p3501_ner0p6697_full_r2_wp8_p0_postproc_refit_20261101_041629.md`
- Paper companion (referenciado): `docs/scierc_sota/PIPELINE_PAPER.md` / `SOTA_*_PAPER.md`
