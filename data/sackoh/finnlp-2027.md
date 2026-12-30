# sackoh/finnlp-2027

## Resumen

`sackoh/finnlp-2027` es un archivo de investigacion publicado en Hugging Face que reune artefactos de una serie de estudios sobre deteccion de informacion personal identificable (PII) en documentos financieros, bajo el paraguas de una tarea de `token-classification` con fines de privacidad. Lo firma el usuario `sackoh` y se apoya en cinco modelos base de terceros: `openai/privacy-filter`, `jhu-clsp/mmBERT-base`, `jhu-clsp/mmBERT-small`, `FacebookAI/xlm-roberta-base` y `microsoft/Multilingual-MiniLM-L12-H384`.

El autor declara explicitamente que no se trata de un unico modelo desplegable, sino de un repositorio canonico con versiones, pesos de adaptadores y cabezas clasificadoras, predicciones numericas, fixtures sinteticos y registros de ejecucion de experimentos sucesivos (`rq123-v2`, `rq123-v3`, `rq123-v4` y `rq123-v5`). La ultima iteracion documentada, `rq123-v5`, contiene ejecuciones emparejadas para OPF y mmBERT-base con adaptadores que anaden un cuello de botella residual de 16 unidades tras cada bloque y un clasificador de 33 estados sobre ocho categorias BILOU mas la etiqueta exterior.

Su relevancia es metodologica mas que operativa: sirve como evidencia reproducible de investigacion sobre filtrado de privacidad (comparacion de proyecciones de etiquetas, funciones de perdida como cross-entropy emparejada, variantes `Protect` y `Weighted`, controles de retencion de espacios en blanco), pero no como componente listo para produccion. El repositorio ocupa 94,0 GB e incluye pesos en archivos `.tar` y `.tar.zst` con manifiestos JSON que dan recuentos de bytes y hashes SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con adaptadores (cuello de botella residual de 16 unidades tras cada bloque) y cabeza de clasificacion de 33 estados sobre 8 categorias BILOU mas fuera; modelos base: `openai/privacy-filter`, `jhu-clsp/mmBERT-base`, `jhu-clsp/mmBERT-small`, `FacebookAI/xlm-roberta-base`, `microsoft/Multilingual-MiniLM-L12-H384` |
| Parametros totales | No disponible (el repositorio no publica el conteo; los pesos son adaptadores y cabezas, sin backbone completo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (los estudios usan seleccion de ventanas, sin longitud maxima declarada) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen como `.tar` con safetensors de adaptador y cabeza, y `.tar.zst` con evidencia numerica) |
| Idiomas soportados | en, zh, ja, es, ko |
| Licencia | `other` / `per-artifact-upstream-terms` (terminos de los modelos base: Apache 2.0 para OPF, MIT para mmBERT, MiniLM y XLM-R; datasets con CC BY 4.0 y Apache 2.0) |
| Formato de pesos | Safetensors dentro de archivos `.tar` y `.tar.zst`; no se incluye tokenizer ni backbone completo |
| Tamano del repositorio | 94,0 GB |
| Pipeline | `token-classification` |
| Descargas / likes | 0 descargas, 0 likes en el momento de la consulta |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

El repositorio agrupa varios disenos experimentales. En la iteracion mas reciente (`rq123-v5`) se entrenan adaptadores emparejados sobre `openai/privacy-filter` (OPF) y `jhu-clsp/mmBERT-base`. Estos adaptadores insertan un cuello de botella residual de 16 unidades despues de cada bloque del transformer y anaden una cabeza clasificadora de 33 estados que cubre ocho categorias BILOU mas la etiqueta exterior. Los archivos `.tar` contienen los pesos safetensors de adaptador y cabeza; los `.tar.zst` contienen evidencia numerica y registros de las ejecuciones, acompanados de un manifiesto JSON con recuentos de bytes y hashes SHA-256 para verificar integridad.

El entrenamiento se realiza sobre paneles sinteticos derivados de `nvidia/Nemotron-PII`, `ai4privacy/pii-masking-openpii-1.5m` y `gretelai/synthetic_pii_finance_multilingual`, con paneles `F` (finanzas sinteticas en ingles) y `G` (generales). El autor documenta variantes de funcion de perdida: `Mixed` (cross-entropy emparejada por token), `Protect` (anade la perdida en trayectorias legales que satisfacen cobertura y retencion en la vista mas dificil) y `Weighted` (penaliza violaciones por token individual). Tambien existen controles separados que cambian la agregacion, el requisito de retencion y el tratamiento de espacios en blanco recortados. Las semillas `pilot` estiman la varianza y las semillas principales se usan para las estimaciones de resultado.

Una innovacion tecnica relevante es la proyeccion de etiquetas: las variantes con sufijo `legacy` corresponden a una proyeccion anterior que puede asignar secuencias objetivo inconsistentes cuando un token tiene un desplazamiento vacio dentro de una entidad. La proyeccion por defecto de `rq123-v5` corrige estas lagunas internas en entrenamiento y validacion, mientras los snapshots historicos se conservan para auditoria. No se documenta en la informacion disponible el uso de RLHF, DPO ni otros metodos de alineacion.

## Capacidades

- Etiquetado de tokens (token classification) orientado a deteccion y enmascarado de PII en documentos financieros y generales.
- Clasificacion en 8 categorias BILOU mas la etiqueta exterior mediante una cabeza de 33 estados.
- Trabajo sobre textos en ingles, chino, japones, espanol y coreano, heredado de los modelos base multilingues.
- Aplicacion de un contrato de liberacion que exige ocultar caracteres objetivo designados en ambas vistas y retener estado y marca temporal sinteticos.
- Evaluacion emparejada de dos backbones (OPF y mmBERT-base) con las mismas condiciones de datos y semillas.
- Soporte de diagnostico de flujos de trabajo sobre benchmarks sinteticos como AgentDojo y tau-bench, segun la model card.
- Capacidades de generacion de texto, razonamiento, codigo, matematicas, vision o tool calling: no disponible; es un modelo de clasificacion de tokens, no un modelo generativo.

## Casos de uso

- Investigacion reproducible en privacidad: el repositorio permite descargar cada archivo `.tar` o `.tar.zst` por separado, verificar hashes SHA-256 y reproducir las comparaciones emparejadas entre OPF y mmBERT-base. Es adecuado porque el autor preserva manifiestos, semillas y versiones de proyeccion para auditoria.
- Enmascarado de PII en documentos financieros sinteticos: la cabeza de 33 estados y las ocho categorias BILOU estan entrenadas sobre paneles financieros (`F`) y generales (`G`), por lo que se puede usar en experimentos de redaccion de entidades sobre corpus controlados.
- Analisis de riesgos de fuga de datos en flujos con agentes: la model card menciona diagnosticos sobre AgentDojo y tau-bench; el modelo sirve para medir cuantos identificadores designados se ocultan y cuanta informacion de estado se conserva en escenarios controlados.
- Estudio comparado de tokenizadores multilingues: con modelos base que cubren en, zh, ja, es y ko, se pueden evaluar diferencias de rendimiento entre tokenizadores (OPF frente a mmBERT y XLM-R) al proyectar etiquetas de spans sobre tokens con desplazamientos vacios.
- Validacion de funciones de perdida para privacidad: las variantes `Mixed`, `Protect` y `Weighted`, junto con los controles de retencion y de espacios en blanco, permiten disenar experimentos para comparar objetivos de entrenamiento en tareas de redaccion.
- Referencia para ingenieria de contratos de liberacion: el contrato descrito exige ocultar caracteres designados en ambas vistas y retener estado y marca temporal, lo que sirve como plantilla de especificacion tecnica en proyectos de anonimizacion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona registros numericos y mediciones de flujos de trabajo en los archivos `.tar.zst`, pero no incluye en la informacion proporcionada tablas de MMLU, HumanEval, GSM8K ni metricas comparativas. Tampoco se documentan estimaciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica el tamano del backbone efectivo en inferencia; los pesos distribuidos son adaptadores y cabezas sobre modelos base de terceros, de modo que la memoria necesaria dependera del backbone seleccionado (OPF, mmBERT-base, mmBERT-small, XLM-R base o Multilingual MiniLM-L12-H384) y del formato de carga.
- GPU recomendadas: no disponible en la informacion proporcionada. Los modelos base son encoders de tamano moderado (mmBERT-small y MiniLM-L12-H384 en el rango de decenas de millones de parametros; mmBERT-base y XLM-R base en el rango de cientos de millones; OPF sin datos publicados en esta ficha), por lo que la eleccion de backbone determinara si basta una GPU de consumo.
- Compatibilidad con GPU de consumo: no confirmada por el autor; depende del backbone elegido.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI no estan documentados; el autor indica que se requiere un loader de investigacion especifico y el modelo base publico exacto correspondiente. No se incluye tokenizer ni backbone completo en el repositorio.
- Almacenamiento: el repositorio ocupa 94,0 GB, aunque cada archivo `.tar` o `.tar.zst` puede descargarse por separado; habra que prever espacio adicional para los modelos base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sackoh/finnlp-2027` | Archivo de investigacion con adaptadores y cabezas de deteccion de PII | No disponible (adaptadores y cabezas; no incluye backbone) | No disponible | `other` / terminos upstream | Hugging Face, 0 descargas, 0 likes |
| `openai/privacy-filter` | Modelo base usado por el autor para deteccion de PII | No disponible | No disponible | Apache 2.0 | Publico en Hugging Face |
| `jhu-clsp/mmBERT-base` | Modelo base multilingue usado por el autor | No disponible | No disponible | MIT | Publico en Hugging Face |
| `jhu-clsp/mmBERT-small` | Variante pequena del modelo base multilingue | No disponible | No disponible | MIT | Publico en Hugging Face |
| `FacebookAI/xlm-roberta-base` | Modelo base multilingue usado por el autor | No disponible | No disponible | MIT | Publico en Hugging Face |
| `microsoft/Multilingual-MiniLM-L12-H384` | Modelo base multilingue de 12 capas | No disponible | No disponible | MIT | Publico en Hugging Face |

No se dispone en la informacion proporcionada de resultados de rendimiento comparativos entre estos modelos ni de otras alternativas de deteccion de PII. La comparativa se limita a rol, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor afirma explicitamente que el repositorio no es un modelo desplegable unico: contiene artefactos de experimentos sucesivos y no se deben combinar sus ejecuciones como evidencia independiente.
- No se garantiza que todos los identificadores queden ocultos, que se preserve otro material ni que un banco real permitiria la misma liberacion de datos; el contrato de liberacion solo cubre caracteres objetivo designados y la retencion de estado y marca temporal sinteticos.
- Los archivos numericos y los ejemplos sinteticos son material de investigacion y no deben utilizarse para identificar personas.
- Los adaptadores no incluyen tokenizer ni backbone completo; requieren el modelo base publico exacto y un loader de investigacion, con correspondencia por digest.
- La proyeccion `legacy` puede asignar secuencias objetivo inconsistentes cuando un token tiene desplazamiento vacio dentro de una entidad, lo que afecta tambien al estudio historico de `rq123-v4` para los tokenizadores de OPF y mmBERT.
- La licencia es `other` con terminos por artefacto (`per-artifact-upstream-terms`); el uso comercial depende de los terminos de cada modelo base (Apache 2.0 o MIT) y de las condiciones de los datasets (CC BY 4.0 y Apache 2.0). No se implica aval de los publicadores upstream.
- No se documentan sesgos conocidos ni tasas de alucinacion, aunque al ser un clasificador de tokens la nocion de alucinacion aplica como falsos positivos o negativos en la deteccion de entidades.
- Los resultados de diagnosticos de flujos de trabajo sobre AgentDojo y tau-bench describen escenarios controlados y no permiten estimar la prevalencia de incidentes reales.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-29, por lo que carece de validacion externa en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sackoh/finnlp-2027
- Terminos y atribucion del repositorio: https://huggingface.co/sackoh/finnlp-2027#attribution-and-terms
- Base model: https://huggingface.co/openai/privacy-filter
- Base model: https://huggingface.co/jhu-clsp/mmBERT-base
- Base model: https://huggingface.co/jhu-clsp/mmBERT-small
- Base model: https://huggingface.co/FacebookAI/xlm-roberta-base
- Base model: https://huggingface.co/microsoft/Multilingual-MiniLM-L12-H384
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset: https://huggingface.co/datasets/ai4privacy/pii-masking-openpii-1.5m
- Dataset: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset de documentos financieros sinteticos: https://data.mendeley.com/datasets/tzrjx692jy/1
- Benchmark AgentDojo: https://github.com/ethz-spylab/agentdojo
- Benchmark tau-bench: https://github.com/sierra-research/tau-bench
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
