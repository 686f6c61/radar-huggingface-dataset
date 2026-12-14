# strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF

## Resumen

pplx-decider-flash-v1.3-IQ4_XS-GGUF es una cuantizacion en formato GGUF del modelo perplexity-ai/pplx-decider-flash-v1.3, publicada por el usuario strangelab. Se trata de un modelo "decider" orientado a la clasificacion de intenciones y al enrutamiento de peticiones, no a la generacion libre de texto. Su funcion principal es tomar una entrada (texto de usuario o captura de pantalla) y asignarla a una de un conjunto cerrado de categorias o intenciones, devolviendo ademas una distribucion de probabilidad sobre las opciones.

El modelo base cuenta con aproximadamente 4.841 millones de parametros (4,84 B) y esta pensado para tareas de decision rapida dentro de pipelines: clasificacion de intenciones en atencion al cliente, enrutamiento de tickets, seleccion de herramientas o agentes, y clasificacion multimodal de capturas de pantalla. La version IQ4_XS ocupa unos 2,9 GB en disco y esta disenada para ejecutarse en llama.cpp, lo que permite desplegarla en hardware de consumo.

La relevancia de esta ficha radica en que documenta una cuantizacion concreta (IQ4_XS) de un modelo de decision, con mediciones empiricas del autor sobre conjuntos como Banking77, SST5 y CLINC150, incluyendo latencias y perdida de Brier. Es util para quien necesite un clasificador local de baja latencia y quiera evaluar el compromiso entre tamano, precision y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base perplexity-ai/pplx-decider-flash-v1.3); no se detalla mas en la informacion disponible |
| Parametros totales | 4.841.450.496 (4,84 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (esta publicacion); el autor compara tambien Q4_K_M y Q8_0 (Verdict) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que se trata de un transformer de aproximadamente 4,84 B de parametros. El modelo esta especializado en clasificacion de intenciones y decision (pipeline text-classification), y admite entradas multimodales segun las etiquetas de la model card (multimodal, screenshot-classification). No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La publicacion concreta que nos ocupa es una cuantizacion IQ4_XS realizada con llama.cpp. El autor reporta mediciones comparativas frente a Q4_K_M y Q8_0, con acuerdos del 100 % entre IQ4_XS y Q4_K_M (320/320) y entre IQ4_XS y Q8_0 (320/320) en el conjunto de prueba de Banking77, lo que sugiere que la cuantizacion IQ4_XS preserva las decisiones del modelo en ese dominio.

## Capacidades

- Clasificacion de intenciones (intent-classification) sobre texto de entrada.
- Enrutamiento y decision (routing, decision-model) entre opciones predefinidas.
- Clasificacion multimodal de capturas de pantalla (screenshot-classification) segun las etiquetas del modelo.
- Clasificacion de texto generica (text-classification).
- Salida con distribucion de probabilidad sobre las clases (se infiere del uso de perdida de Brier multiclase en las metricas).
- Capacidad conversacional segun la etiqueta "conversational".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles (en).
- Modo thinking, vision o audio: no disponible salvo la mencion a multimodal/screenshot en etiquetas.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: el modelo clasifica el mensaje del usuario en una de las intenciones predefinidas (por ejemplo, las ocho categorias de Banking77) y deriva la conversacion al agente o flujo adecuado. Su baja latencia (mediana de 522 ms en IQ4_XS sobre M4) lo hace apto para preprocesado en linea.
- Clasificacion de tickets de soporte: permite etiquetar automaticamente tickets entrantes en categorias de transferencia (segun las pruebas del autor sobre Banking77 transfer tickets), reduciendo el trabajo manual de triaje.
- Seleccion de herramienta o agente en pipelines de IA: actua como "decider" que elige entre varias herramientas o subagentes en funcion de la intencion detectada, con salida probabilistica para umbralizar decisiones.
- Analisis de sentimiento y puntuacion de resenas: las pruebas sobre SST5 muestran un error absoluto medio de 0,568 en la puntuacion de resenas, util para priorizar resenas negativas o moderar contenido.
- Clasificacion de capturas de pantalla: segun las etiquetas multimodal y screenshot-classification, puede categorizar imagenes de pantalla en flujos de automatizacion o soporte.
- Despliegue local en hardware de consumo: al ocupar 2,9 GB en IQ4_XS y ejecutarse en llama.cpp, permite clasificacion en portatiles o equipos sin GPU dedicada de gran tamano, con latencias de centenares de milisegundos.
- Prefiltrado en cascada: combinado con un modelo pequeno (Kev) para descartar casos faciles y reservar el decider para los dificiles, reduciendo el tiempo total (de 164,3 s a 121,32 s en 320 peticiones segun el autor).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados de forma independiente).

Banking77 test, ocho intenciones de tarjeta, 320 peticiones, M4, llama.cpp b13171:

| Metrica | IQ4_XS | Q4_K_M | Q8_0 (Verdict) | Kev Q4_K_M |
|---|---|---|---|---|
| Tamano (bytes) | 2.906.068.096 | 3.816.314.208 | 5.157.833.856 | 529.597.984 |
| Aciertos / 320 | 298 | 298 | 298 | 284 |
| Brier multiclase medio | 0,11922 | 0,11876 | 0,11914 | 0,18138 |
| Mediana (ms) | 522,16 | 547,09 | 504,33 | 93,08 |

SST5, filas 41-60 por etiqueta, 100 resenas:

| Metrica | IQ4_XS | Q4_K_M | Q8_0 (Verdict) | Kev Q4_K_M |
|---|---|---|---|---|
| MAE medio | 0,56835 | 0,568 | 0,56897 | 0,68691 |
| Aciertos / 80 no neutras | 77 | 77 | 77 | 71 |

Banking77 transfer tickets, ocho categorias, 320 peticiones:

| Metrica | IQ4_XS directo | Kev + IQ4_XS (<0,80) | Kev solo | fxoz Q4_K_M |
|---|---|---|---|---|
| Aciertos / 320 | 271 | 271 | 256 | 272 |
| Tiempo total (s) | 164,3 | 121,32 | 31,46 | no disponible |
| Percentil 95 (ms) | 585,77 | 669,24 | 121,63 | no disponible |

CLINC150, tareas y calendario, 240 peticiones:

| Metrica | IQ4_XS directo | Kev + IQ4_XS (<0,80) | Kev solo |
|---|---|---|---|
| Aciertos / 240 | 237 | 237 | 181 |
| Tiempo total (s) | 110,32 | 118,65 | 19,94 |
| Percentil 95 (ms) | 491,33 | 576,4 | no disponible |

Acuerdos reportados: IQ4_XS coincide con Q4_K_M en 320/320 y con Q8_0 (Verdict) en 320/320 en Banking77.

## Requisitos de hardware

- VRAM estimada: el archivo IQ4_XS ocupa 2.906.068.096 bytes (unos 2,9 GB); la inferencia requiere espacio adicional para contexto y buffers de llama.cpp, por lo que se recomienda al menos 4 GB de memoria disponible.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o superiores. Tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM; el autor realizo las mediciones en un Apple M4 (CPU/GPU integrada).
- Opciones de despliegue: llama.cpp (b13171 segun el autor) y Verdict 0.17.0 para la variante Q8_0; al ser GGUF, es compatible con el ecosistema llama.cpp (Ollama, servidores basados en llama.cpp). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: mediana de 522,16 ms por peticion en IQ4_XS sobre M4; percentil 95 de 585,77 ms en Banking77 transfer tickets; 237/240 aciertos en CLINC150 con 110,32 s para 240 peticiones (unos 460 ms por peticion de media).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3 IQ4_XS (este) | 4,84 B | no disponible | apache-2.0 | GGUF | 298/320 en Banking77; 2,9 GB |
| pplx-decider-flash-v1.3 Q4_K_M | 4,84 B | no disponible | apache-2.0 | GGUF | 298/320 en Banking77; 3,8 GB |
| pplx-decider-flash-v1.3 Q8_0 (Verdict) | 4,84 B | no disponible | apache-2.0 | GGUF | 298/320 en Banking77; 5,2 GB |
| Kev Q4_K_M | no disponible | no disponible | no disponible | GGUF | 284/320 en Banking77; 0,53 GB; mucho mas rapido (93 ms) |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en clasificacion y decision; no es un modelo generativo de proposito general.
- Solo soporta ingles (en); el rendimiento en otros idiomas no esta documentado.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- Las metricas de benchmarks son declaradas por el autor y no han sido verificadas de forma independiente (verified: false en la model card).
- Las mediciones de latencia se realizaron en un Apple M4; el rendimiento en otras plataformas puede diferir.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible; al ser un clasificador, el riesgo principal es la asignacion erronea de categoria, no la generacion de texto libre.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (perplexity-ai/pplx-decider-flash-v1.3) antes de desplegar en produccion.
- El modelo base no detalla su dataset de entrenamiento ni procesos de alineacion, lo que dificulta evaluar sesgos sistematicos.
- La cuantizacion IQ4_XS puede degradar ligeramente la calibracion probabilistica frente a Q8_0, aunque el autor reporta Brier muy similar (0,11922 frente a 0,11914).

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/strangelab/pplx-decider-flash-v1.3-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset SST5: https://huggingface.co/datasets/SetFit/sst5
- Dataset CLINC150: https://huggingface.co/datasets/clinc/clinc_oos
- llama.cpp: https://github.com/ggml-org/llama.cpp
