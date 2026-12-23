# strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF

## Resumen

pplx-decider-flash-v1.3-IQ4_XS-GGUF es una cuantizacion en formato GGUF (IQ4_XS) del modelo perplexity-ai/pplx-decider-flash-v1.3, publicada por el usuario strangelab en Hugging Face. Se trata de un modelo de clasificacion de texto e intenciones, etiquetado por el autor como "decider" o "decision model", orientado a tareas de enrutamiento, clasificacion de intenciones y clasificacion multimodal de capturas de pantalla.

El modelo base cuenta con 4.841.450.496 parametros (aproximadamente 4,84 mil millones) y el repositorio cuantizado ocupa 2,9 GB. La cuantizacion IQ4_XS reduce el peso del fichero a 2.906.068.096 bytes, manteniendo, segun los datos declarados por el autor, la misma precision que Q4_K_M y Q8_0 en las pruebas realizadas sobre Banking77.

Su relevancia actual radica en que permite ejecutar un modelo de decision de casi 5 mil millones de parametros en hardware consumer mediante llama.cpp, con latencias medianas de unos 522 ms por peticion tras la primera solicitud en un Apple M4, lo que lo hace adecuado para pipelines de enrutamiento y clasificacion en produccion con requisitos de coste y privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta publicacion); el autor referencia tambien Q4_K_M y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base perplexity-ai/pplx-decider-flash-v1.3 en los datos proporcionados. Los metadatos del Hub indican un modelo de 4.841.450.496 parametros, etiquetado como modelo de decision ("decider", "systemone") con capacidades de clasificacion de intenciones, enrutamiento y clasificacion multimodal de capturas de pantalla.

Tampoco se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del autor de la cuantizacion se centra en la evaluacion empirica de la cuantizacion IQ4_XS frente a Q4_K_M y Q8_0, no en la descripcion del entrenamiento del modelo base.

## Capacidades

- Clasificacion de texto e intenciones (pipeline text-classification).
- Enrutamiento y toma de decisiones ("decision model", "routing").
- Clasificacion multimodal de capturas de pantalla (segun los tags del modelo).
- Clasificacion de sentimiento y puntuacion de resenas (evaluado sobre SST5).
- Clasificacion de intenciones bancarias (evaluado sobre Banking77).
- Clasificacion de tareas y peticiones de calendario (evaluado sobre CLINC150).
- Compatibilidad con endpoints (tag endpoints_compatible) y uso conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: el modelo clasifica la intencion del usuario (por ejemplo, entre categorias bancarias de Banking77) para dirigir la conversacion al flujo o agente adecuado, con una precision declarada de 298/320 en la prueba de ocho intenciones.
- Clasificacion de tickets de soporte: en la prueba de tickets de transferencia de Banking77, el modelo IQ4_XS obtiene 271/320 aciertos directos, adecuado para triaje automatico de incidencias.
- Analisis de sentimiento y puntuacion de resenas: sobre SST5, el modelo presenta un error absoluto medio de 0,568 en 100 resenas y 77/80 aciertos en resenas no neutrales, util para moderacion y priorizacion de opiniones.
- Clasificacion de peticiones de calendario y tareas: sobre CLINC150, el modelo IQ4_XS logra 237/240 aciertos en ocho categorias de prueba, adecuado para asistentes de productividad que deban distinguir entre crear eventos, consultar agenda o fijar recordatorios.
- Clasificacion de capturas de pantalla: segun los tags del modelo (screenshot-classification), puede emplearse para categorizar imagenes de interfaz en flujos de automatizacion o auditoria de aplicaciones.
- Enrutamiento hibrido con modelo pequeno: los datos del autor muestran que encadenar un modelo pequeno ("Kev", 529.597.984 bytes) y recurrir a IQ4_XS solo por debajo de un umbral de 0,80 mantiene 271/320 aciertos en tickets de transferencia reduciendo el tiempo total de 164,3 s a 121,32 s, lo que permite disenar pipelines de dos etapas con coste controlado.
- Procesamiento local en hardware Apple Silicon: con latencias medianas de 522,16 ms por peticion en un M4, es viable para clasificacion en tiempo casi real en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por el Hub):

| Prueba | Metrica | IQ4_XS | Q4_K_M | Q8_0 (Verdict) | Kev Q4_K_M |
|---|---|---|---|---|---|
| Banking77 (8 intenciones, 320 peticiones) | Aciertos / 320 | 298 | 298 | 298 | 284 |
| Banking77 | Brier multiclase medio | 0,11922 | 0,11876 | 0,11914 | 0,18138 |
| Banking77 | Mediana ms tras primera peticion | 522,16 | 547,09 | 504,33 | 93,08 |
| Banking77 | Tamano fichero (bytes) | 2.906.068.096 | 3.816.314.208 | 5.157.833.856 | 529.597.984 |
| SST5 (100 resenas) | Error absoluto medio | 0,56835 | 0,568 | 0,56897 | 0,68691 |
| SST5 (80 no neutrales) | Aciertos / 80 | 77 | 77 | 77 | 71 |
| Banking77 tickets transferencia | Aciertos directos / 320 | 271 | no disponible | no disponible | 256 |
| Banking77 tickets transferencia | Tiempo total 320 peticiones (s) | 164,3 | no disponible | no disponible | 31,46 |
| Banking77 tickets transferencia | Percentil 95 (ms) | 585,77 | no disponible | no disponible | 121,63 |
| CLINC150 (8 categorias, 240 peticiones) | Aciertos directos / 240 | 237 | no disponible | no disponible | 181 |
| CLINC150 | Tiempo total 240 peticiones (s) | 110,32 | no disponible | no disponible | 19,94 |
| CLINC150 | Percentil 95 (ms) | 491,33 | no disponible | no disponible | no disponible |

Datos adicionales declarados: acuerdo de IQ4_XS con Q4_K_M de 320/320 y con Q8_0 de 320/320 en Banking77; en el esquema escalonado de Banking77 se omitieron 147 de 320 peticiones y el resultado final fue identico (271/320); en CLINC150 se omitieron 24 de 240 y el resultado final fue identico (237/240). El modelo fxoz Q4_K_M obtuvo 272/320 en tickets de transferencia frente a 271/320 de IQ4_XS.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero IQ4_XS ocupa 2,9 GB, por lo que se necesita al menos ese espacio mas la memoria de contexto y el overhead de llama.cpp; con contexto moderado, entre 3,5 y 4,5 GB es un rango razonable (estimacion, no dato del autor).
- GPU recomendadas: no disponible en la informacion proporcionada; los datos de rendimiento del autor se obtuvieron en un Apple M4 (CPU/GPU integrada).
- Cabe en GPU consumer: si, dado que el fichero pesa 2,9 GB; deberia caber en tarjetas con 6 GB o mas de VRAM, aunque no hay datos de rendimiento publicados para GPU dedicadas.
- Opciones de despliegue: llama.cpp (probado por el autor con la build b13171), Verdict 0.17.0 para Q8, y cualquier runtime compatible con GGUF (Ollama, entre otros) al estar en formato estandar.
- Latencia y throughput estimados: mediana de 522,16 ms por peticion en M4 tras la primera solicitud; percentil 95 de 585,77 ms en tickets de transferencia y 491,33 ms en CLINC150. El modelo pequeno "Kev" alcanza medianas de 93,08 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3 IQ4_XS | 4.841.450.496 | no disponible | apache-2.0 | GGUF en HF | 298/320 Banking77; 237/240 CLINC150 |
| pplx-decider-flash-v1.3 Q4_K_M | 4.841.450.496 | no disponible | apache-2.0 | GGUF | 298/320 Banking77; fichero 3,82 GB |
| pplx-decider-flash-v1.3 Q8_0 (Verdict) | 4.841.450.496 | no disponible | apache-2.0 | GGUF | 298/320 Banking77; fichero 5,16 GB |
| Kev Q4_K_M | no disponible | no disponible | no disponible | GGUF | 284/320 Banking77; 181/240 CLINC150; fichero 530 MB |
| fxoz Q4_K_M | no disponible | no disponible | no disponible | GGUF | 272/320 en tickets de transferencia |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Todos los benchmarks son declarados por el autor y no estan verificados por el Hub; las metricas de latencia dependen de un Apple M4 concreto y de la build b13171 de llama.cpp.
- El modelo esta disenado para clasificacion y enrutamiento, no para generacion libre de texto; su uso fuera de tareas de decision puede degradar la calidad.
- No se dispone de informacion sobre longitud de contexto, arquitectura ni datos de entrenamiento, lo que dificulta evaluar su comportamiento en entradas largas.
- Riesgo de alucinacion en tareas de decision: no se han publicado analisis de calibracion mas alla del Brier medio (0,11922 en Banking77), que indica una calibracion moderada pero no perfecta.
- Aunque la licencia es apache-2.0, el modelo base pertenece a perplexity-ai; conviene revisar las condiciones del modelo base antes de un uso comercial.
- En el esquema escalonado se omitieron 147 de 320 peticiones en Banking77; en produccion, el umbral de 0,80 debe calibrarse con datos propios.
- No hay informacion sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset SST5: https://huggingface.co/datasets/SetFit/sst5
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- llama.cpp: https://github.com/ggml-org/llama.cpp
