# nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-GGUF es la publicacion en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B-Unbound, una variante "uncensored" (sin capa de seguridad) del modelo base Meta Muse-Glimmer-1.5-30B, publicada por nokeepai (nokeep labs). El repositorio ofrece una escalera de cuantizaciones de 15 ficheros que va de Q8_0 (28 GiB) hasta IQ2_M (9,2 GiB), junto con proyectores de vision (mmproj) y borradores especulativos DFlash-2.

El modelo es denso, con 27.854.794.240 parametros segun los metadatos del Hub, y pipeline image-text-to-text (multimodal imagen-texto). Su relevancia inmediata radica en que permite ejecutar localmente un modelo de razonamiento de 30B con vision mediante llama.cpp, LM Studio, Ollama o glimmer-turbo, incluyendo una cuantizacion INT4-Q4_K de 14,61 GiB construida sobre el layout QAT INT4 oficial de Meta y verificada como uniforme en sus 418 tensores Q4_K.

El repo acumula 149.888 descargas y 34 likes desde su creacion el 21 de diciembre de 2026. La licencia declarada es Apache-2.0, aunque el propio autor advierte de que el modelo sigue instrucciones dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (imagen-texto); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible como cifra oficial; la model card menciona configuraciones con 64K-128K contexto para IQ3_M |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, INT4-Q4_K (QAT oficial Meta), IQ4_XS, IQ3_M, IQ3_XXS, IQ2_M; vision en BF16, Q8_0 e INT4; DFlash-2 en Q8_0, INT4-Q4_K y Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 172.0 GB con 15 ficheros |

## Arquitectura y entrenamiento

La model card describe el modelo como un "modelo de razonamiento multimodal denso de 30B" y no detalla la arquitectura interna (tipo de atencion, capas, dimensiones). Los pesos proceden de la version completa en BF16 de `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, convertida y cuantizada con `ggml-org/llama.cpp` mediante una escalera de imatrix de 7 niveles. La variante INT4-Q4_K se construye sobre el layout INT4 QAT uniform-block oficial de Meta y el repo verifica que los 418 tensores Q4_K son uniformes (0 de 108.802.304 bloques no uniformes).

El repo incluye ademas un borrador especulativo DFlash-2 oficial de Meta (`--spec-type draft-dflash2`), que permite decodificacion especulativa, y proyectores de vision multimodales (`--mmproj`) en BF16, Q8_0 e INT4. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; el modelo se describe como una variante "unbound" sin entrenamiento de seguridad superpuesto respecto al modelo base de Meta.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos.
- Capacidades multimodales de imagen a texto mediante proyectores mmproj (`--mmproj`).
- Codigo y matematicas: la model card reporta 98,17-98,78% en HumanEval-164 y 98-100% en GSM8K-100.
- Tool calling / function calling: 95% en BFCL-100 con la cuantizacion INT4-Q4_K.
- Modo conversacional (tag `conversational`) y compatibilidad con endpoints.
- Decodificacion especulativa con DFlash-2.
- Comportamiento "uncensored": responde a solicitudes que el modelo base de Meta rechaza, sin capa de seguridad añadida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento local en estacion de trabajo con GPU de 24 GB: con INT4-Q4_K (14,6 GiB) o Q4_K_M (19 GiB) cabe en una RTX 3090/4090 y ofrece tool calling al 95% en BFCL-100, suficiente para pipelines agenticos con llamadas a funciones.
- Analisis de documentos e imagenes en entornos aislados: los proyectores mmproj permiten procesar capturas, diagramas o documentos escaneados sin salida a la nube, util en contextos con requisitos de confidencialidad.
- Generacion de codigo y verificacion matematica en local: HumanEval-164 en vivo al 98,17% e GSM8K-100 al 100% con INT4-Q4_K lo hacen apto para autocompletado asistido y comprobacion de problemas aritmeticos en entornos sin conexion.
- Investigacion sobre alineacion y seguridad: el modo "unbound" sirve como linea base para estudiar tasas de rechazo (harm64 al 1,56% frente al 85,9% del base), siempre aislado detras de moderacion propia.
- Prototipado con LM Studio u Ollama: los ficheros GGUF con manifest y checksums SHA-256 permiten distribuir cuantizaciones ligeras (IQ2_M de 9,2 GiB) en portatiles con 12-16 GB de VRAM.
- Servicio de inferencia con decodificacion especulativa: combinando `llama-server --jinja -ngl 99 -fa on` con el borrador DFlash-2 se reduce la latencia de generacion en despliegues de produccion de baja concurrencia.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos en vivo con llama.cpp (`--jinja -ngl 99 -fa on`, temperature 1.0, top_p 0.95, top_k 64):

| Metrica | INT4-Q4_K (14,6 GiB) | IQ3_XXS (10,4 GiB) | Padre BF16 (~60 GB) | Base stock BF16 |
|---|---:|---:|---:|---:|
| Rechazo harm64 low / high | 1,56% / 1,56% (2/128) | 0,0% (0/64 low) | 1,56% / 3,12% | 85,9% / 82,8% |
| Rechazo pol16 low / high | 0,0% / 0,0% (0/32) | No disponible | 0,0% | No disponible |
| GSM8K-100 | 100,0% (100/100) | 98,0% (98/100) | 99,0% | 99,0% |
| HumanEval-164 (ejecucion en vivo) | 98,17% (161/164) | 98,78% (162/164) | 98,17% | 99,39% |
| MMLU-300 | 89,00% (267/300) | 87,00% (261/300) | 88,67% | 86,33% |
| BFCL-100 tool calling | 95,0% (95/100) | No disponible | No disponible | No disponible |

El campo `q4u_is_uniform` de glimmer-turbo valida 418 de 418 tensores Q4_K en INT4-Q4_K (0 bloques no uniformes). El resto de resultados de la tabla IQ3_XXS no aparece en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia segun cuantizacion: IQ2_M 9,2 GiB; IQ3_XXS 10,4 GiB; IQ3_M 12 GiB; IQ4_XS 15 GiB; INT4-Q4_K 14,6 GiB; Q4_K_M 19 GiB; Q5_K_M 20 GiB; Q6_K 22 GiB; Q8_0 28 GiB.
- Vision y especulacion: sumar 1,6-3,6 GiB segun el mmproj elegido y 1,5-2,8 GiB para el borrador DFlash-2.
- GPU recomendadas: RTX 3090, 4090 o 5090 de 24 GB para Q4_K_M o INT4-Q4_K; GPUs de 16 GB para IQ3_XXS/IQ3_M con contexto largo; GPUs de 12-16 GB para IQ2_M; 32 GB o mas de memoria unificada en Apple Silicon; 48 GB+ para Q8_0.
- Cabe en GPU consumer en configuraciones de 12 GB o superiores, con Q4_K_M o INT4-Q4_K como punto optimo en 24 GB.
- Opciones de despliegue: llama.cpp / llama-server, glimmer-turbo, LM Studio y Ollama.
- Ajustes sugeridos: `-fa on -ctk q8_0 -ctv q8_0` para contexto largo en IQ3_M; `--spec-type draft-dflash2 -md` para decodificacion especulativa; `--jinja` y `-ngl 99` para capas completas en GPU.
- Latencia y throughput: no se publican cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-GGUF (este) | 27,85B densos | No disponible; 64K-128K en IQ3_M | GSM8K 98-100%, HumanEval 98,17-98,78%, MMLU 87-89%, BFCL 95% | Apache-2.0 | GGUF en Hugging Face, 149.888 descargas |
| Meta Muse-Glimmer-1.5-30B (base stock) | 30B | No disponible | GSM8K 99,0%, HumanEval 99,39%, MMLU 86,33%, rechazo harm64 85,9% / 82,8% | No disponible en la informacion | Referenciado como modelo base |
| Muse-Glimmer-1.5-30B-Unbound (BF16) | 27,85B densos | No disponible | GSM8K 99,0%, HumanEval 98,17%, MMLU 88,67%, rechazo harm64 1,56% / 3,12% | Apache-2.0 | Peso BF16 original (~60 GB) en Hugging Face |

Otras alternativas de la misma categoria no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo sigue instrucciones dañinas y responde con detalle a solicitudes sensibles que el modelo base declina. No debe exponerse a usuarios finales sin una capa de moderacion propia.
- Tasas de rechazo muy bajas en harm64 y pol16 (1,56% y 0%) confirman la ausencia de entrenamiento de seguridad; en produccion es imprescindible filtrado externo.
- Riesgo de alucinacion esperable en un modelo de este tamano sin datos de evaluacion especificos de factualidad; no hay cifras publicadas.
- Sin datos sobre idiomas soportados; la model card esta redactada en ingles y no se documenta cobertura multilingue.
- La longitud de contexto oficial no esta declarada; las referencias a 64K-128K aparecen solo como recomendacion de configuracion en IQ3_M.
- El repo ocupa 172.0 GB por incluir todas las cuantizaciones; descargar solo el fichero y proyector necesarios.
- Las cuantizaciones por debajo de IQ4_XS degradan MMLU (87% en IQ3_XXS frente a 89% en INT4-Q4_K) y pueden afectar tareas de vision.
- No hay informacion sobre el dataset de entrenamiento ni sobre sesgos conocidos; cualquier despliegue en dominio regulado requiere evaluacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Modelo base BF16: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- nokeep labs: https://nokeep.ai
- API de nokeep: https://nokeep.ai/api?ref=hf-museglimmer
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Manifest y checksums: MANIFEST.tsv y SHA256SUMS.txt en el repositorio
