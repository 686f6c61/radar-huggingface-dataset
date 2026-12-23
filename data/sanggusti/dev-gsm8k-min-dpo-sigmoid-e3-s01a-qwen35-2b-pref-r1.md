# sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion sigmoide, segun el nombre del run) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti`. Forma parte de un estudio de investigacion sobre ajuste fino por preferencias nativo (`s01a_language_medium`) orientado a idiomas de bajos recursos, en concreto el idioma `min` (minangkabau, Indonesia).

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, dropout=0.05) sobre el transformer de texto de Qwen3.5 de 2.000 millones de parametros, en formato safetensors y compatible con la libreria `transformers`. Su relevancia es acotada: se trata de un checkpoint de desarrollo (pilot/smoke run) con fines de investigacion, no de un modelo listo para produccion. El autor lo etiqueta explicitamente como `research` y advierte de que los hiperparametros mas alla de la configuracion del adaptador no estan registrados en el repositorio.

La evaluacion publicada se limita a un scorer de coincidencia numerica (`numeric_match_locale`) sobre GSM8K en dos idiomas: 0,2722 de exactitud en `min` y 0,7998 en `en`, sin referencia del modelo base disponible. El repositorio ocupa 3,9 GB y acumula 72 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), adaptador LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau); el estudio evalua tambien `en` |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA) |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-2B |
| Configuracion LoRA | r=16, alpha=32, dropout=0.05 |
| Modulos objetivo LoRA | gate_proj, o_proj, out_proj, in_proj_a, in_proj_z, up_proj, down_proj, in_proj_b, v_proj, in_proj_qkv, k_proj, q_proj |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de texto de `Qwen/Qwen3.5-2B` y anade un adaptador LoRA de rango 16 con alpha 32 y dropout 0.05 aplicado sobre doce modulos de proyeccion (atencion y MLP, incluidos `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`, lo que indica proyecciones internas de atencion propias de la familia Qwen3.5). El ajuste se realizo mediante un metodo de preferencias con funcion sigmoide, segun el identificador del run (`dpo-sigmoid`), dentro de la serie `s01a_language_medium` del estudio de ajuste fino por preferencias nativo del autor.

No se registran en el repositorio los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases previas de SFT o RLHF. Tampoco se documenta la estrategia de decodificacion empleada en la evaluacion. El autor indica que los hiperparametros mas alla de la configuracion del adaptador no estan recogidos, y que se trata de un checkpoint de desarrollo (pilot/smoke run). La trazabilidad del estudio se apoya en ficheros externos al repositorio (`configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md`, seccion 3).

## Capacidades

- Generacion de texto conversacional en el idioma `min` (minangkabau) y en ingles, segun la evaluacion publicada.
- Razonamiento aritmetico de nivel escolar, medido con GSM8K (problemas de matematicas de primaria en varios pasos).
- Ajuste por preferencias para alinear respuestas con un criterio de preferencia, mediante DPO con funcion sigmoide.
- Capacidad multilingue limitada al par `min`/`en` documentado; no hay evidencia publicada de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades de vision o audio.
- No se documenta soporte de etiquetas think ni de modos de pensamiento extendido.

## Casos de uso

- Investigacion sobre ajuste fino por preferencias en idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar metodos de preferencias (DPO sigmoide frente a otras variantes) sobre un modelo base de 2B en minangkabau, con la ventaja de que el adaptador LoRA es ligero y la licencia MIT permite redistribucion en publicaciones.
- Evaluacion comparativa de GSM8K multilingue: el autor publica exactitud en `min` (0,2722) y `en` (0,7998) con intervalos de Wilson al 95 % y n=1319, lo que permite usar el checkpoint como linea base en estudios de transferencia entre idiomas de alto y bajo recurso.
- Experimentos de adaptacion de bajo coste: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede cargar sobre el modelo base con `peft` y entrenar o fusionar variantes en una unica GPU de consumo, lo que resulta adecuado para laboratorios con presupuesto reducido.
- Docencia y formacion en alineacion de modelos: el repositorio documenta la configuracion LoRA completa y la metodologia de evaluacion con intervalos de confianza, lo que lo convierte en un ejemplo practico para explicar DPO y la evaluacion rigurosa de modelos pequenos.
- Analisis de brecha linguistica: la diferencia de 52,8 puntos porcentuales entre `en` y `min` en la misma tarea y tamano de muestra sirve para cuantificar el coste de rendimiento al operar en un idioma de bajos recursos con un modelo de 2B.
- Pruebas de inferencia en local con `transformers`: al ser safetensors y estar etiquetado como `endpoints_compatible`, puede desplegarse en un endpoint de inferencia gestionado o en un entorno local para validar el comportamiento del adaptador antes de escalar el estudio.

## Benchmarks y rendimiento

Evaluacion publicada por el autor con el scorer `numeric_match_locale` (metrica primaria), intervalos de Wilson al 95 %, n=1319. No hay referencia del modelo base disponible (`Base: ?`, `Delta: ?`).

| Benchmark | Idioma | Condicion | Exactitud | IC 95 % | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|---|---|
| GSM8K | min | dev eval (fuera de la matriz) | 0,2722 | [0,249, 0,297] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| GSM8K | en | dev eval (fuera de la matriz) | 0,7998 | [0,777, 0,821] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible. La estrategia de decodificacion no esta registrada, por lo que los numeros no son directamente comparables con evaluaciones que usen otra configuracion de muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente de que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el tamano del repositorio (3,9 GB) incluye el adaptador y artefactos, no solo pesos en precision de inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre un modelo base de 2B, el despliegue requiere cargar primero `Qwen/Qwen3.5-2B` completo, cuyo requisito de VRAM no se detalla en la ficha.
- Cabe en GPU de consumo: no confirmado; depende del modelo base y de la cuantizacion aplicada, datos no disponibles.
- Opciones de despliegue: `transformers` (libreria declarada) con `peft` para cargar el adaptador LoRA; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni parametros verificados, ni contexto, ni resultados de benchmarks de alternativas). La unica referencia interna es el propio modelo base `Qwen/Qwen3.5-2B`, para el que la model card indica que no hay evaluacion base disponible en la matriz del estudio (`Base: ?`).

| Modelo | Parametros | Contexto | GSM8K (min) | GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1 | no disponible | no disponible | 0,2722 | 0,7998 | MIT | Hugging Face (72 descargas) |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el propio autor lo declara, y los hiperparametros mas alla de la configuracion del adaptador no estan registrados en el repositorio.
- Datos de entrenamiento no registrados: no se conoce el dataset, su composicion, el numero de tokens ni el proceso de filtrado, lo que impide auditar sesgos o contaminacion.
- Sin referencia del modelo base: los valores de exactitud (0,2722 en `min`, 0,7998 en `en`) no permiten calcular la ganancia atribuible al ajuste por preferencias.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo no incluye documentacion sobre tasas de alucinacion ni sobre calibracion.
- Cobertura linguistica muy limitada: solo se documenta `min` (minangkabau) y `en`; el rendimiento en `min` es 52,8 puntos inferior al de `en` en la misma tarea.
- Sesgos conocidos: no documentados; al ser un ajuste por preferencias sobre un dataset no publicado, no hay analisis de sesgos disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; sin embargo, el modelo base `Qwen/Qwen3.5-2B` puede tener condiciones propias que deben verificarse antes de un uso comercial.
- Decodificacion no registrada: los resultados de evaluacion no especifican la estrategia de decodificacion, lo que dificulta la reproducibilidad exacta.
- No apto para produccion sin validacion adicional: no hay evidencia publicada de tool calling, agentes, contexto largo ni robustez en dominios fuera de GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion (min): `sanggusti/gsm8k-min@d468efb6`
- Dataset de evaluacion (en): `sanggusti/gsm8k-en@7b1298ef`
- No se han encontrado en la busqueda web papers, blogs, repositorios de codigo ni demos adicionales asociados a este modelo.
