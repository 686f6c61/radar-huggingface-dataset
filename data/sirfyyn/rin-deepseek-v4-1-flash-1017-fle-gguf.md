# sirfyyn/Rin-Deepseek-V4.1-Flash-1017-FLE-GGUF

## Resumen

Rin-DeepSeek-V4.1-Flash-1017-FLE-GGUF es una cuantización GGUF de 2 bits del modelo DeepSeek V4.1 Flash, publicada por el usuario sirfyyn bajo licencia MIT. No es una cuantización convencional: el autor la ha dividido en dos mitades ("hot" y "cold") segun la frecuencia de uso de los expertos, de forma que la mitad caliente se carga en la GPU y la mitad fria se sirve desde RAM. Esta tecnica, denominada FLE (FastLocalExperts), permite ejecutar un modelo MoE de 751.325.829.744 parametros totales en una unica GPU de 32 GB a unos 53 tokens/s.

El modelo base es DeepSeek V4.1 Flash 1017, desarrollado por DeepSeek, y los pesos cuantizados proceden de los quants GSQ-RCO de ISTA DASLab. Rin se construye a partir de dos de sus variantes: IQ2_XXS para la mitad caliente y una mezcla de IQ2_XXS y un build de 1,75 bpw para la mitad fria. El resultado es una version con perdida (lossy) que es ligeramente peor que el quant del que se deriva, pero un 6 % mas rapida en la configuracion medida.

La relevancia actual del modelo reside en que demuestra una via practica para servir modelos MoE de gran tamano en hardware de consumo o de gama profesional de 32 GB, mediante offloading selectivo de expertos y decodificacion especulativa con un drafter dedicado (DSpark). Requiere un motor especifico, FLE v1.2.6 o superior, y no puede cargarse con llama.cpp estandar debido al layout dividido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; cuantizacion FLE con split hot/cold |
| Parametros totales | 751.325.829.744 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la receta de referencia (`-c 65536`) |
| Tipos de cuantizacion | 2 bits; IQ2_XXS (mitad caliente y parte de la fria) y 1,75 bpw (47 de 120 tensores frios) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 partes) mas drafter GGUF y perfil de uso `.prof` |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE). Rin no reentrena ni modifica los pesos: parte de los quants GSQ-RCO de ISTA DASLab y reorganiza la distribucion de bits segun un perfil de uso de expertos. La mitad caliente (1.860 expertos, entre 35 y 58 por capa, con un presupuesto de 15,5 GiB) es byte-identica al IQ2_XXS de ISTA y se carga en la GPU. La mitad fria (el resto de expertos) se sirve desde RAM y usa por tensor IQ2_XXS o el build de 1,75 bpw, eligiendo entre ambos por ganancia por coste; 47 de los 120 tensores frios emplean el build de 1,75 bpw.

El split sigue el plan de presupuesto propio de FLE, de modo que el motor carga la mitad caliente en GPU y la fria en RAM sin replanificar. Las claves de layout son `fle.expert_split.*`. La distribucion de bits se deriva de un perfil de uso obtenido con textos mixtos; en cargas de trabajo distintas (documentos largos, codigo) se tocan mas expertos frios (proporcion de 0,73 frente a 0,37 en el perfil), por lo que el ahorro disminuye. La decodificacion especulativa se realiza con un drafter DSpark (Q2K/Q8) incluido en el repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el uso de `--jinja` en la receta indican soporte de plantillas de chat.
- Razonamiento con modo thinking: la receta incluye `--reasoning-budget 8000`, lo que confirma que el modelo base dispone de modo de razonamiento con etiquetas think.
- Razonamiento multi-paso y tareas de agente: el autor evalua el modelo con un texto de tipo "agent" en sus metricas de calidad.
- Generacion de codigo: el autor menciona tareas de prueba con three.js y advierte de que las cargas de codigo tocan mas expertos frios.
- Decodificacion especulativa: soportada mediante el drafter DSpark incluido, con `--spec-type draft-dspark`.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con APIs compatibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas.
- Vision y audio: no disponible; no se mencionan.

## Casos de uso

- Despliegue de un MoE de gran tamano en una unica GPU de 32 GB: la division hot/cold permite ejecutar 751.000 millones de parametros totales en una RTX PRO 4500 de 32 GB, algo inviable con una cuantizacion convencional del mismo modelo.
- Asistentes conversacionales de contexto largo: con 65.536 tokens de ventana y plantilla Jinja, el modelo puede mantener conversaciones multi-turno extensas en un servidor local.
- Razonamiento con presupuesto controlado: el flag `--reasoning-budget 8000` acota el gasto de tokens de pensamiento, util en tareas de analisis donde se quiere evitar que el modelo divague (el autor documenta un caso de 60.000 tokens sin respuesta en tareas de three.js sin ese limite).
- Prototipado de agentes en local: el drafter DSpark y la decodificacion especulativa permiten iterar sobre flujos de agente con latencia aceptable sin depender de la nube.
- Evaluacion de tecnicas de offloading de expertos: util para investigadores que quieran medir el impacto de la distribucion de bits por frecuencia de uso en la calidad (KLD, top-1, PPL) frente al quant original.
- Servicio de inferencia en estaciones de trabajo con mucha RAM: la receta asume 120 GB de DDR5 y un store de expertos de 90 GB (`FLE_MOE_STORE_GB=90`), adecuado para equipos de desarrollo con GPU de 32 GB y memoria del sistema abundante.
- Generacion de codigo en pipelines locales: el modelo base es capaz de generar codigo, aunque el autor advierte de que en cargas de codigo la proporcion de expertos frios aumenta y el rendimiento del split se resiente.

## Benchmarks y rendimiento

El autor publica metricas de calidad frente a los pesos originales (referencia Q8/MXFP4) y velocidad frente al quant IQ2_XXS de ISTA.

| Texto | Quant | KLD | Top-1 | PPL ratio |
|---|---|---|---|---|
| Mixto | ISTA IQ2_XXS | 0,248 | 83,5 % | 1,171 |
| Mixto | Rin | 0,292 | 82,1 % | 1,220 |
| Agente | ISTA IQ2_XXS | 0,210 | 85,2 % | 1,013 |
| Agente | Rin | 0,234 | 84,4 % | 1,021 |

| Metrica de velocidad | Valor |
|---|---|
| Hardware | RTX PRO 4500 32 GB, Ryzen 9950X3D, 120 GB DDR5, Linux, FLE v1.2.6 |
| Rin con DSpark | 53,4 tok/s (mediana de tres arranques en frio) |
| ISTA IQ2_XXS con DSpark | 50,4 tok/s |
| Mejora | +6 % |
| Rin sin perfil de uso | 30,9 tok/s en los primeros minutos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB para la mitad caliente (presupuesto de 15,5 GiB de expertos mas KV cache y overhead); la receta fija `--fit-target 1115` y `-ngl 99 -cmoe`.
- RAM: 120 GB DDR5 en la configuracion medida, con un store de expertos de 90 GB (`FLE_MOE_STORE_GB=90`).
- GPU recomendadas: RTX PRO 4500 32 GB (medida por el autor); cualquier GPU con 32 GB o mas de VRAM deberia ser compatible, aunque no se han publicado mediciones en otras.
- GPU de consumo: cabe en tarjetas de 32 GB como la RTX 5090; no se ha verificado en GPUs de 24 GB.
- Motor de despliegue: FLE v1.2.6 o superior (obligatorio; llama.cpp estandar no puede cargar el layout dividido). La app FLE Link automatiza la receta.
- Drafter: DSpark Q2K/Q8 incluido en el repositorio, cargado con `-md` y `--spec-type draft-dspark`.
- Latencia y throughput: 53,4 tok/s con DSpark activado; 30,9 tok/s en los primeros minutos si no se usa el perfil de uso `.prof`. El autor indica que el mejor rendimiento se obtiene en Linux.
- KV cache: cuantizado a q8_0 tanto en K como en V (`-ctk q8_0 -ctv q8_0`).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Calidad (KLD mixto) | Velocidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Rin (este modelo) | 751.325.829.744 | 65.536 | 0,292 | 53,4 tok/s | MIT | GGUF FLE |
| ISTA IQ2_XXS | 751.325.829.744 (mismo base) | no disponible | 0,248 | 50,4 tok/s | MIT | GGUF |
| ISTA 1,75 bpw | 751.325.829.744 (mismo base) | no disponible | no disponible | no disponible | MIT | GGUF |

La unica comparacion publicada es contra los quants de ISTA DASLab del mismo modelo base. No se dispone de datos frente a otros modelos de tamano o categoria similares.

## Limitaciones y advertencias

- Cuantizacion con perdida: Rin es peor que el quant del que se deriva (KLD 0,292 frente a 0,248 en texto mixto; PPL ratio 1,220 frente a 1,171). El autor lo declara explicitamente.
- Dependencia de carga de trabajo: la distribucion de bits se optimizo con textos mixtos; en documentos largos y codigo la proporcion de expertos frios sube a 0,73 frente a 0,37, y el ahorro de velocidad se reduce.
- Dependencia de motor: requiere FLE v1.2.6 o superior; no funciona con llama.cpp estandar. Esto limita la portabilidad y el ecosistema de herramientas disponibles.
- Necesidad del perfil de uso: sin `fle-usage-profile-ista-iq2_xxs.prof` el rendimiento cae de 53 a 30,9 tok/s en los primeros minutos.
- Riesgo de razonamiento sin fin: sin `--reasoning-budget 8000`, el autor observo 60.000 tokens de pensamiento sin respuesta en tareas de three.js.
- Restriccion de memoria: la receta asume 90 GB de store de expertos en RAM y 120 GB de DDR5; en equipos con menos memoria el rendimiento o la viabilidad se degradan.
- Idiomas: no se documentan los idiomas soportados, lo que impide garantizar calidad multilingue.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al derivar de un modelo de razonamiento con modo thinking, el riesgo de respuestas no verificadas persiste.
- Licencia: MIT permite uso comercial y redistribucion tanto del modelo base como de los quants de origen, segun el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirfyyn/Rin-Deepseek-V4.1-Flash-1017-FLE-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Quants de origen (ISTA DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Drafter DSpark: https://huggingface.co/sirfyyn/DeepSeek-V4.1-Flash-1017-DSpark-FLE-GGUF
- Motor FLE: https://github.com/sirfyyn/FastLocalExperts
- App FLE Link: https://flelink.run
- Codigo de FLE Link: https://github.com/sirfyyn/flelink
