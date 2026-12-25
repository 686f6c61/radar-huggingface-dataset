# wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw

## Resumen

Hy4.1-flash FITQ2 4bpw es una cuantizacion lineal de pocos bits del modelo tencent/Hy4.1-flash, una arquitectura de mezcla de expertos (MoE) multimodal imagen-texto-a-texto que el autor del paquete identifica como procedente de Tencent. El paquete lo publica el repositorio wrldsuksgo2mars en formato FITQ 2.0 a 4,01 bits por peso de media sobre las matrices codificadas del modelo de lenguaje, con los expertos enrutados a 3,86 bits de media. El objetivo es reducir la huella de memoria de un modelo de 88.302.187.897 parametros de peso completo (211,3 GB de repositorio) hasta un tamano de 208,44 GB en 27 archivos safetensors, de los que 126,72 GB corresponden a las tablas Engram, almacenadas sin cambios.

Su relevancia es de tipo ingenieril y de nicho: demuestra que es posible cargar un modelo MoE de gran tamano con casi 97% de coincidencia en la primera eleccion de token respecto al original en los textos que el propio modelo genera, a cambio de una degradacion notable cuando el texto es solo una entrada (KL media de 0,35 a 0,46 frente a 0,006 en respuestas propias). Todas las cifras de calidad y velocidad proceden de las pruebas del autor del paquete, no de evaluaciones independientes.

La advertencia central es operativa: el paquete esta construido para el motor CuteAFD y ninguna version publicada de ese motor lo carga todavia; segun la model card, Transformers, vLLM y otros runtimes no pueden cargar este repositorio. Requiere una build de desarrollo de la rama `dev` de CuteAFD posterior a v9.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), multimodal imagen-texto-a-texto, con tablas Engram |
| Parametros totales | 88.302.187.897 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el motor asigna el resto de VRAM a la cache KV: 1,38 millones de tokens con drafter en una RTX PRO 6000) |
| Tipos de cuantizacion | FITQ 2.0, 4,01 bits por peso de media (expertos enrutados a 3,86 bits); matrices codificadas en INT8 en prefill y decode, atencion en BF16, cache KV en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Other (tencent-hy-license) |
| Formato de pesos | safetensors (27 archivos, 208,44 GB; de ellos 126,72 GB son tablas Engram sin cuantizar) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades de entrada de imagen y texto, que genera texto. El paquete no es un reentrenamiento: es una cuantizacion post-entrenamiento generada con FITQ (autor: Morrow), en una version de desarrollo del 24 de diciembre de 2026, poco antes de la publicacion de la version 2.0.0. Las matrices codificadas se almacenan a una media de 4,01 bits por peso y los expertos enrutados a 3,86 bits; la variante de la rama `l3k2` eleva los expertos de las capas 1 a 3 a 2 bits o mas en lugar de 0,5 a 1,75, a cambio de 1,43 GB adicionales.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta el proceso de cuantizacion: las tablas Engram se leen sin redondear desde disco a traves de memoria host, y el paquete incorpora un drafter para decodificacion especulativa cuyo uso queda opcional. En las pruebas del autor, con el drafter activo se acepto el 46,3% de los tokens redactados y 8 textos de 256 tokens a temperatura 0 dieron resultados identicos con y sin el.

## Capacidades

- Generacion de texto conversacional multimodal: el pipeline declarado es image-text-to-text, aunque la model card indica que la entrada de imagen no fue probada.
- Razonamiento multi-turno con ventanas muy largas: el motor puede dedicar hasta 1,38 millones de tokens de cache KV en una tarjeta de 96 GB.
- Codigo y matematicas: el autor reporta rendimiento diferenciado por tipo de contenido (234 tokens/s en matematicas y 206 en codigo con drafter, frente a 82 en prosa).
- Decodificacion especulativa con drafter integrado, con una tasa de aceptacion del 46,3%.
- Uso con etiquetas think (la model card menciona que las pruebas se hicieron con pensamiento desactivado, lo que implica que dispone de modo de pensamiento).
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento en varios pasos: la model card menciona sesiones de agente y salida estructurada entre los casos que degradan la fidelidad de la cuantizacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Ejecucion local de un MoE de gran tamano en hardware de estacion de trabajo: con una unica RTX PRO 6000 de 96 GB el modelo cabe practicamente entero (96.910 MiB con drafter) y sirve para experimentar con un MoE de casi 90.000 millones de parametros en escritorio, aunque con un motor experimental.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye cifras de fidelidad (KL, coincidencia de primera eleccion) comparadas con su referencia en F32, por lo que es util como material para validar el impacto de FITQ 2.0 a 4 bits frente a BF16.
- Generacion de codigo en local: el modelo rinde mejor en codigo y matematicas con el drafter activo; un equipo con una tarjeta profesional puede servir complementos de codigo o pruebas de CI sin posterior a la descarga de 208,44 GB desde almacenamiento rapido.
- Procesado de documentos largos: la cache KV admite entorno a 1,38 millones de tokens, lo que permite analizar repositorios o expedientes extensos en un unico contexto, siempre que se disponga de disco local rapido para las tablas Engram.
- Investigacion sobre decodificacion especulativa: el drafter integrado y los datos de aceptacion por dominio (codigo, matematicas, prosa) permiten estudiar cuando compensa la especulacion segun el tipo de contenido.
- Sesiones de agente y salida estructurada: son casos de uso plausibles para el modelo base, pero la model card advierte que la cuantizacion degrada precisamente estos escenarios (KL 0,46 en decode frente a 0,006 en respuestas propias), por lo que solo son viables si se mide la calidad antes de produccion.
- Inferencia concurrente de baja latencia: el autor reporta 587 a 597 tokens/s agregados con 16 peticiones simultaneas, adecuado para prototipos de servicio que no requieran un runtime soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas publicadas son de fidelidad respecto al modelo original y de velocidad, medidas por el autor del paquete en CuteAFD con una RTX PRO 6000:

| Texto | Fase | Posiciones | KL media | Misma primera eleccion |
|---|---|---:|---:|---:|
| Respuestas escritas por Hy4.1-flash | Decode | 11.667 | 0,0060 | 97,0% |
| Respuestas escritas por Hy4.1-flash | Prefill | 11.549 | 0,0061 | 97,0% |
| Texto solo dado al modelo | Decode | 6.253 | 0,46 | 87,8% |
| Texto solo dado al modelo | Prefill | 6.371 | 0,35 | 89,1% |

Prueba adicional con texto plano frente a las mismas entradas como respuestas:

| | Textos | Posiciones | KL media | KL mediana | Misma primera eleccion |
|---|---:|---:|---:|---:|---:|
| Textos planos | 10 | 5.955 | 0,043 | 0,023 | 95,2% |
| Los mismos textos como respuestas | 10 | 5.955 | 0,0055 | 0,0046 | 97,3% |
| Respuestas escritas por el modelo | 5 | 5.121 | 0,0033 | 0,0020 | 97,9% |

Variante `l3k2` frente a `main`: KL media 0,0251 frente a 0,0425 en 10 textos planos, y perdida sobre el token real 2,854 frente a 2,836 (original: 2,833), sin mejora medible en prediccion.

Rendimiento en tokens por segundo:

| | Con drafter | Sin drafter |
|---|---:|---:|
| 1 peticion, 8 tipos de contenido, 256 tokens | 125 | 92 |
| 16 peticiones simultaneas, 160 tokens cada una | 587 | 597 |

Prefill con drafter: de 4.862 a 8.733 tokens/s segun longitud de prompt (de 1.047 a 130.665 tokens); un prompt de exactamente 8.192 tokens alcanzo 7.206 tokens/s.

## Requisitos de hardware

- VRAM: 96.910 MiB (94,6 GiB) con drafter y 96.344 MiB sin drafter en una tarjeta de 96 GB; ocupa casi toda la grafica, y el espacio restante se dedica a la cache KV (1,38 millones de tokens con drafter).
- GPU recomendadas: RTX PRO 6000 de 96 GB, unica configuracion probada. Dos tarjetas no fueron probadas.
- Consumer GPU: no cabe en tarjetas de 24 GB o 48 GB segun los datos disponibles; no hay configuraciones de cuantizacion mas agresivas documentadas.
- Almacenamiento: los pesos ocupan 208,44 GB en 27 safetensors; las tablas Engram (126,72 GB) se leen desde disco a traves de memoria host sin redondear, por lo que el autor recomienda disco local rapido.
- Despliegue: exclusivamente CuteAFD en una build de desarrollo de la rama `dev` posterior a v9.0.0; segun la model card, Transformers, vLLM y otros runtimes no pueden cargar este repositorio.
- Latencia y throughput: 125 tokens/s con drafter y 92 sin el en una peticion; hasta 587-597 tokens/s agregados con 16 peticiones; prefill de 4.000 a 8.700 tokens/s. El limite de potencia fluctuo entre 390 y 600 W con drafter (474 W de media) y entre 395 y 425 W sin el (422 W de media), con otra carga en la misma maquina, por lo que son cifras orientativas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash FITQ2 4bpw | 88.302.187.897 (pesos completos) | no disponible; cache KV de hasta 1,38 M tokens en 96 GB | KL 0,006 en respuestas propias; 125 tokens/s en una peticion | tencent-hy-license | solo CuteAFD en rama `dev` |
| tencent/Hy4.1-flash (original BF16) | 88.302.187.897 | no disponible | referencia de fidelidad (F32) | tencent-hy-license | Transformers oficial; requiere mucho mas espacio que el paquete cuantizado |
| Hy4.1-flash-FITQ2 4bpw, rama `l3k2` | 88.302.187.897 | no disponible | KL 0,0251 en textos planos; 1,43 GB mas grande | tencent-hy-license | solo CuteAFD en rama `dev` |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: la model card afirma explicitamente que Transformers, vLLM y otros runtimes no pueden cargar el repositorio; se necesita una build de desarrollo de CuteAFD posterior a v9.0.0 y ninguna version publicada lo soporta todavia.
- Solo se ha probado un escenario: una RTX PRO 6000 sin Sparks y con entrada de texto. No se han probado dos tarjetas, Sparks ni la entrada de imagen, a pesar de que el pipeline declarado es image-text-to-text.
- Degradacion en texto de entrada: la fidelidad cae de KL 0,006 en respuestas propias a 0,35-0,46 en texto dado al modelo; la model card atribuye la mayor parte a texto en sesiones de agente y alrededor de salida estructurada.
- Muestra pequena en la prueba de texto plano: solo 10 textos, uno de ellos (un registro de chat) concentra el 43% del KL total; sin el, la media baja a 0,027.
- Metodologia de fidelidad: parte de las mediciones se hicieron usando los expertos elegidos por el original, no los del paquete; con la eleccion propia del paquete el KL medio sube a 0,14 en textos planos, 0,014 en esos textos como respuestas y 0,010 en respuestas propias (el original sin cuantizar en BF16 ya alcanza 0,055, 0,005 y 0,003).
- Riesgo de alucinacion: no hay evaluacion de alucinacion ni de sesgos; la degradacion medida en entradas es un indicio de riesgo, no una medicion directa.
- Dependencia de disco: las tablas Engram se leen sin redondear desde disco a traves de memoria host; un disco lento penaliza la inferencia.
- Licencia: tencent-hy-license, una licencia "other" con condiciones definidas por Tencent; hay que revisarla antes de cualquier uso comercial. El autor del paquete no concede permisos adicionales.
- Idiomas: no disponibles; no se documenta cobertura multilingue.
- Repositorio recien creado (25 de diciembre de 2026), con 0 descargas y 0 likes, lo que implica ausencia de validacion de terceros.
- Medio de cuantizacion: FITQ en version de desarrollo del 24 de diciembre de 2026; el formato puede cambiar antes de la version 2.0.0 estable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw
- Rama `l3k2`: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw/tree/l3k2
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/0db369642c550cab91645d0c4a6bc1739da2ac0c/LICENSE
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
- Guia del modelo en CuteAFD: https://github.com/tpurtell/cuteafd/blob/dev/docs/models/hy4_flash.md#hy41-flash
- FITQ (Morrow): https://github.com/Morrowmake/fitq
- Dataset de fidelidad: https://huggingface.co/datasets/wrldsuksgo2mars/cuteafd-fidelity
