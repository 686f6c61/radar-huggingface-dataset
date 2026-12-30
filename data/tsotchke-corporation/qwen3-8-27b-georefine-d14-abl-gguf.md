# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-D14-abl-GGUF

## Resumen

Qwen3.8-27B-GeoRefine-D14-abl-GGUF es una cuantizacion experimental de precision mixta en formato GGUF del modelo Huihui-Qwen3.8-27B-abliterated, a su vez derivado del Qwen/Qwen3.8-27B de Alibaba. El artefacto lo publica Tsotchke-Corporation dentro de su linea GeoRefine Archive y esta orientado a ejecucion local en llama.cpp, LM Studio y Ollama. El modelo base tiene 27.320.697.856 parametros y 64 cabezas de atencion, con una longitud de contexto nativa de 262.144 tokens y 9.216 tokens por consulta en modo lineal, ademas de atencion completa hasta 4.096 tokens; la ficha del autor indica 250 idiomas a traves de mRoPE.

La variante "abl" procede de un proceso de abliteracion heredado de la organizacion huihui-ai, cuyo efecto es la eliminacion de direcciones de rechazo del modelo para reducir la censura en las respuestas. La cuantizacion resultante ocupa 13,22 GiB (14.199.740.480 bytes) en 866 tensores GGUF v3, con un layout de precision mixta dominado por IQ4_XS (292 tensores), F32 (360 tensores), Q8_0 (128), IQ3_S (76), Q4_K (9) y Q5_K (1). La licencia declarada es Apache 2.0.

Es relevante ahora como opcion de inferencia local para usuarios que necesitan un 27B con ventana de contexto muy amplia en GPUs de consumo, pero el propio autor la califica como experimental y no certificada: la identidad del artefacto ha sido verificada por SHA-256, mientras que la calidad conductual, la certificacion SAE y la cualificacion de runtime estan sin probar (UNTESTED). Para releases certificados de la misma familia, el autor remite a Selenite-Qwen3.8-27B-Abliterated-Facet y Selenite-Qwen3.8-27B-Abliterated-Clear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8), atencion completa hasta 4.096 tokens y modo de atencion lineal con 9.216 tokens por consulta; la informacion de 64 cabezas de atencion procede de la model card del autor |
| Parametros totales | 27.320.697.856 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativo); la model card indica atencion completa hasta 4.096 tokens y atencion lineal con 9.216 tokens por consulta |
| Tipos de cuantizacion | Mezcla de precision variable: IQ4_XS (292 tensores), F32 (360), Q8_0 (128), IQ3_S (76), Q4_K (9), Q5_K (1); el nombre del archivo refleja el tipo cuantizado mas frecuente por numero de tensores |
| Idiomas soportados | Ingles, chino y multilingue (la ficha del autor indica 250 idiomas mediante mRoPE) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (866 tensores, 51 entradas de metadatos, alineacion de 32 bytes, 13,22 GiB) |

Otros datos del artefacto: commit padre 739e3c5b89849f6c238ce1e5b70008612ae42cdd de huihui-ai/Huihui-Qwen3.8-27B-abliterated; SHA-256 del peso principal afe9e0cb33a232fe4735635e9cbb95a2f3fa4d8de2990de0d5fdb9e8a979299d; archivo canonico Qwen3.8-27B-GeoRefine-D14-abl-MIXED-IQ4_XS.gguf; sidecars incluidos (config.json, generation_config.json, tokenizer_config.json, chat_template.jinja) fijados a la misma revision.

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3.8 de 27.320.697.856 parametros, con 64 cabezas de atencion y una estrategia de contexto hibrida: atencion completa en bloques de hasta 4.096 tokens y un modo de atencion lineal que procesa 9.216 tokens por consulta. Esta combinacion, junto con la codificacion posicional rotatoria multidimensional (mRoPE), es la que permite alcanzar los 262.144 tokens de contexto y la cobertura de hasta 250 idiomas que declara el autor. La cuantizacion IQ4_XS permitida en los tensores de mayor huella lo deja en 13,22 GiB, compatible con GPUs de consumo de 16 GB.

No se dispone de detalles sobre los datos de entrenamiento: no se informa del numero de tokens, la composicion del dataset, ni si hubo RLHF, DPO o entrenamiento con refuerzo. Lo que si esta documentado es el post-procesado: el modelo pasa por una abliteracion realizada por huihui-ai, que elimina las direcciones de rechazo del espacio de activaciones, y despues por una cuantizacion de precision mixta de Tsotchke-Corporation, calibrada con la matriz de importancia (imatrix) historica del Qwen3.8-27B original, con SHA-256 0405bcb37a6ab0b7bb94ccb98d0fb4d8e87fd53daf9750eb4bb331aceabbc7a3 (calibracion v1). El autor advierte que este artefacto D14-abl no comparte resultados con el artefacto de investigacion D14, en particular con su fallo historico de SAE.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat incluida en el GGUF.
- Razonamiento (los tags del Hub incluyen reasoning) y codigo (tag coding), con soporte de contexto muy largo: 262.144 tokens.
- Capacidad multilingue: ingles, chino y hasta 250 idiomas segun la model card del autor.
- Modo "uncensored": la abliteracion reduce los rechazos del modelo base; el autor la etiqueta explicitamente como abliterated.
- Compatible con endpoints y con las interfaces de llama.cpp, LM Studio y Ollama (el autor no ha cualificado el runtime).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento agente en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 262.144 tokens de contexto, el modelo puede cargar varios ficheros de codigo y responder preguntas de arquitectura o refactorizacion sin trocear el prompt en exceso.
- Asistente de desarrollo con ventana larga: para revisiones de cambios, generacion de tests y explicacion de errores en proyectos medianos, aprovechando el modo lineal de 9.216 tokens por consulta que reduce el coste de atencion en prompts extensos.
- Procesamiento de documentacion tecnica extensa: resumen y extraccion de requisitos de manuales o normativas de decenas de miles de tokens en una sola pasada.
- Conversacion multilingue en local: atencion a usuarios en ingles, chino y otros idiomas sin depender de servicios en la nube, con la plantilla de chat del modelo base.
- Prototipado de chatbots sin filtros: escenarios de investigacion sobre comportamiento de modelos abliterated, red teaming o generacion creativa en los que se busca evaluar respuestas sin rechazos.
- Inferencia en estacion de trabajo con GPU de consumo: despliegue via Ollama o LM Studio en una GPU de 16 GB, con el archivo de 13,22 GB y cuantizaciones adicionales del repositorio segun presupuesto de VRAM.
- Evaluacion comparativa de cuantizaciones: usar el par de ficheros (artefacto experimental frente al certificado) para medir deriva de calidad en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la calidad conductual y la certificacion SAE estan sin probar (UNTESTED) y que no se reclama ningun PASS conductual.

## Requisitos de hardware

- VRAM estimada: el fichero IQ4_XS de 13,22 GiB entra en una GPU de 16 GB; con cache KV para 262.144 tokens habria que recurrir a atencion lineal o a quantizacion de la cache KV. Alternativa en cuantizaciones inferiores (Q2_K, Q3_K, Q4_K_M, Q5_K_M, Q6_K, Q8_0) segun la cuantizacion elegida.
- GPUs recomendadas: modelos con 24-48 GB (RTX 4090, RTX A6000, L40S) para contexto muy largo; una RTX 5090 o Apple Silicon con 32 GB o mas como minimo holgado.
- En GPU de consumo cabe en las de 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5060 Ti 16 GB, RTX 5080 y 5090 con 24-32 GB), siempre que la ventana de contexto se ajuste al presupuesto de cache KV.
- Despliegue: llama.cpp, LM Studio y Ollama son los runtimes indicados en el repositorio; no se han cualificado en runtime. El autor referenciado para releases certificados es georefine-runtime >=3.9.0.
- Latencia y throughput: no disponibles; la model card indica solo 866 tensores y la distribucion de tipos de cuantizacion (292 IQ4_XS, 128 Q8_0, 76 IQ3_S, 9 Q4_K, 1 Q5_K, 360 F32).
- Para una GPU de 16 GB, el ajuste seria 13,22 GB de pesos mas cache KV y buffers, por lo que conviene limitar n_ctx o usar cache KV en 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GeoRefine-D14-abl-GGUF | 27,3B | 262.144 tokens | No disponible (UNTESTED) | Apache 2.0 | GGUF en Hub (1054 descargas, 2 likes) |
| Qwen/Qwen3.8-27B | 27,3B | 262.144 tokens | No disponible en esta informacion | Apache 2.0 | Modelo base en el Hub |
| Huihui-Qwen3.8-27B-abliterated | 27,3B | 262.144 tokens | No disponible en esta informacion | Apache 2.0 | Modelo padre en el Hub |
| Selenite-Qwen3.8-27B-Abliterated-Facet / Clear | 27,3B | 262.144 tokens | No disponible | Apache 2.0 | Releases certificados del mismo autor |

La comparativa se limita a las variantes de la misma familia; no se dispone de datos de rendimiento ni de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental y no certificado: el autor declara la identidad del artefacto como PASS pero la calidad conductual, la certificacion SAE y la cualificacion en runtime como UNTESTED.
- La abliteracion modifica el comportamiento del modelo y puede aumentar respuestas inapropiadas o inseguras; no se recomienda su despliegue directo en produccion sin una evaluacion propia.
- Riesgo de alucinacion: no hay evaluacion de calidad publicada, por lo que no se puede garantizar el comportamiento en razonamiento o codigo.
- La cuantizacion es de precision mixta, con 360 tensores en F32 y una mezcla de IQ4_XS, IQ3_S, Q8_0, Q4_K y Q5_K; el nombre IQ4_XS no implica una cuantizacion uniforme.
- El contexto maximo de 262.144 tokens requiere recursos de cache KV y puede no ser asequible en GPUs de 16 GB.
- Los resultados de investigacion del artefacto D14 de la misma porfolio no son transferibles a este fichero, segun el propio autor.
- Licencia Apache 2.0 del artefacto y de su padre, heredada del Qwen3.8 base; el uso comercial esta permitido por licencia, pero la calidad y seguridad no estan validadas.
- No se documentan limitaciones por idioma especificas, mas alla de que la ficha del autor declara 250 idiomas mediante mRoPE.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-D14-abl-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo padre abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Selenite-Qwen3.8-27B-Abliterated-Facet: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Selenite-Qwen3.8-27B-Abliterated-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Ficheros citados en el repositorio: verify_artifact.py, artifact-manifest.json, NOTICE, Qwen3.8-27B-GeoRefine-D14-abl-MIXED-IQ4_XS.gguf, chat_template.jinja
