# yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB es una conversión cuantizada en EXL3 (ExLlamaV3) del modelo auxiliar (draft) DFlash-2 de cinco capas de Meta, `meta-models/Muse-Glimmer-1.5-30B-assistant`. No es un modelo generador autonomo: propone tokens para acelerar la decodificacion especulativa del modelo objetivo `Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw`, con el que comparte tokenizador.

El autor, `yash456k`, publica una colocacion mixta de pesos disenada para que el asistente ocupe unos 439,14 MiB residentes en una GPU de 8 GB (RTX 4060 Laptop), derivando a RAM de host fijada o mapeada las proyecciones `fc`, las tablas de selectores, parte de los bloques 0 y 1 y las filas de la cabeza del modelo objetivo. El repositorio ocupa 0,9 GB en disco (899.974.437 bytes) y declara 449.975.808 parametros en los metadatos del Hub.

Su relevancia es de nicho pero concreta: demuestra que es posible ejecutar decodificacion especulativa DFlash-2 de un modelo de 30B en una GPU consumer de 8 GB, a costa de una integracion estrecha con el runtime (`EXL3_DFLASH2_HOST_CB=1`, loader parcheado y un runner Python propio) y de un consumo de RAM de host elevado. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas como asistente draft DFlash-2 para decodificacion especulativa; cuantizacion EXL3 de precision mixta |
| Parametros totales | 449.975.808 (metadatos del Hub); pesos residentes en GPU: 439,14 MiB |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Depende del modelo objetivo; en las pruebas se uso una cache de objetivo de 16.384 tokens (Q4 en claves y valores) y un caso de 96K con sufijos de CPU |
| Tipos de cuantizacion | EXL3 (EXL3 1.7.6 para las pruebas); pesos de precision mixta; cache de objetivo Q4 K/V; proyeccion `fc` a 4 bits |
| Idiomas soportados | No disponible (depende del modelo objetivo y de su tokenizador compartido) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `exllamav3`) |

## Arquitectura y entrenamiento

El asistente es una red de cinco capas con atencion de ventana deslizante (anillos de atencion con 2.048 posiciones por capa en la colocacion probada), proyecciones de convolucion de atencion y MLP en los bloques 0 y 1, una proyeccion de entrada `fc` y tablas de selectores. En la variante publicada, los pesos residentes en GPU suman 439,14 MiB; el resto se distribuye asi: `fc` a 4 bits en RAM de host fijada (105,625 MiB), dos tablas de selectores en RAM de host (197,3125 MiB), primer MLP por bloque y proyecciones de convolucion de los bloques 0 y 1 en RAM de host mapeada (116,1875 MiB) y filas de la cabeza del objetivo para re-puntuacion en RAM fijada (2.565,0625 MiB).

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion, si hubo RLHF o DPO) ni sobre innovaciones adicionales mas alla de la propia decodificacion especulativa DFlash-2. La conversion EXL3 es obra del autor del repositorio, no un entrenamiento nuevo: no hay fine-tuning ni ajuste por refuerzo documentado.

El funcionamiento en inferencia combina decodificacion especulativa con una compuerta de control: se intenta una busqueda de 15 IDs antes del trabajo neuronal; si la media de propuestas aceptadas en las ultimas tres rondas baja de 1,8, se activan 16 pasos individuales filtrados, un vaciado de cinco conjuntos de estados confirmados y una sonda neuronal forzada. El runner Python libera la cabeza empaquetada del objetivo, aplica un filtrado y re-puntuacion con K=256 finito, desactiva la prefetch del decodificador, usa trozos de prefill de 256 tokens y fija `EXL3_AUTOSPLIT_MARGIN_MB=32`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa: no genera texto final por si mismo, propone y re-puntua tokens que valida el modelo objetivo.
- Re-puntuacion mediante filas de cabeza del modelo objetivo (K=256 con filtrado finito), lo que puede diferir del ganador nativo si la lista corta lo excluye.
- Compuerta adaptativa de aceptacion con recuperacion neuronal y fallback (se verifico en la prueba de prosa).
- Compatibilidad con el tokenizador y la plantilla de chat del modelo objetivo; en la prueba de chat se renderizo la plantilla fijada y se detuvo en el ID 200008.
- Reutilizacion de prefijos largos: en el caso de 96K se reutilizaron 92.416 IDs entre el prompt de edicion y el de JSONL.
- Ejecucion en Windows con 8 GB de VRAM mediante colocacion mixta GPU/RAM de host; no verificado en Linux para esta pareja con TabbyAPI.
- Capacidades multilingues, vision, audio y tool calling: no disponibles (dependen del modelo objetivo, no documentadas aqui).

## Casos de uso

- Aceleracion de inferencia en portatil con GPU de 6-8 GB: usar el asistente como draft junto al objetivo SC-QAD 1.93 bpw para elevar los tok/s en tareas de codigo, donde se midieron hasta 119,74 tok/s de decodificacion en reescritura JSONL.
- Edicion de ficheros Python desde un portatil Windows: el flujo con prompt de edicion y prefijo de 128 IDs nuevos alcanzo 93,71 tok/s de decodificacion y 51,36 tok/s de peticion completa sobre una RTX 4060 Laptop.
- Reescritura de conjuntos JSONL en pipelines de datos: patron de prompt de larga duracion con reutilizacion de sufijos en CPU y rendimiento sostenido en tareas repetitivas de transformacion.
- Recuperacion con contexto muy largo en equipo de 8 GB: con 96K en Q4 y sufijos unicamente en CPU, la prueba de recuperacion obtuvo 8/8 con 92.639 tokens de prompt tras un primer lote en frio de 396,07 s; util para evaluar documentos extensos sin GPU de datacenter.
- Evaluacion de codigo tipo HumanEval+ en local: 162/164 (98,78%) en base y 151/164 (92,07%) estricto sobre 164 tareas con una finalizacion greedy por problema, esfuerzo de razonamiento bajo y tope de 4.096 tokens.
- Integracion en una futura pila TabbyAPI/ExLlamaV3 con soporte de DFlash-2: el repositorio sirve como referencia de colocacion de pesos (500,71 MiB extra de asignaciones PyTorch activas durante la carga; 2.984,19 MiB de filas de cabeza y datos mapeados antes de la vista de embeddings BF16).
- Estudio de consumo de memoria en decodificacion especulativa: los datos publicados (pico de 7.445,33 MiB en NVML con 16K y 7.200,62 MiB en el caso de 96K, con reservas locales de proceso de 512 MiB y 256 MiB) permiten calibrar despliegues con headroom estrecho.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| HumanEval base (164 tareas, 16K) | 162/164 (98,78%) | RTX 4060 Laptop, hibride con compuerta, greedy, razonamiento bajo, tope 4.096 tokens |
| HumanEval+ estricto (164 tareas) | 151/164 (92,07%), 1 truncada | EvalPlus HumanEvalPlus v0.1.10 |
| Cabeza stock del servidor (re-gradada) | 162/164 base, 151/164 estricto | Regradado junto a las respuestas del portatil |
| Cabeza stock del servidor (archivo original) | 162/164 base, 152/164 estricto | Archivo original, 4 slots concurrentes, presupuesto de razonamiento de 1.024 tokens |
| Recuperacion con 96K | 8/8 | Q4, sufijos solo en CPU, 92.639 tokens de prompt, primer lote en frio de 396,07 s |
| Edicion con 96K | 58,24 tok/s decode, 29,91 tok/s peticion | Reutilizacion de 92.416 IDs |
| JSONL con 96K | 92,46 tok/s decode, 48,29 tok/s peticion | Reutilizacion de 92.416 IDs |

| Prefijo de 128 IDs nuevos | Decode tok/s | Peticion tok/s |
|---|---:|---:|
| Cold Python LRU | 35,80 | 5,42 |
| Transcripcion sintetica de herramienta | 35,44 | 11,49 |
| Edicion de fichero Python | 93,71 | 51,36 |
| Reescritura JSONL | 119,74 | 9,70 |
| Prosa creativa | 16,68 | 15,95 |

En el caso de 16K, el pico de dispositivo medido por NVML fue de 7.445,33 MiB y el primer lote de LRU tardo 20,16 s. Cuatro de los cinco prefijos coincidieron exactamente con la ejecucion previa con compuerta; la prosa divergio y la compuerta completo fallback y recuperacion neuronal. En la prueba de humo del paquete publico, sobre un prompt de edicion, la cabeza filtrada paso la comprobacion finita de primer paso del generador stock y coincidio en los 16 primeros IDs greedy nativos, aunque una lista corta de K=256 puede no incluir el ganador nativo.

## Requisitos de hardware

- VRAM: 439,14 MiB de pesos residentes del asistente, mas 50 MiB de anillos de atencion (2.048 posiciones por capa, cinco capas), mas el modelo objetivo, la cache Q4 y los buffers de runtime. El pico medido en dispositivo completo fue de 7.445,33 MiB con 16K y 7.200,62 MiB en el caso de 96K.
- RAM de host: 105,625 MiB de `fc` a 4 bits fijada, 197,3125 MiB de tablas de selectores, 116,1875 MiB de pesos mapeados y 2.565,0625 MiB de filas de cabeza en RAM fijada; en total 2.984,19 MiB de filas de cabeza y datos mapeados antes de la vista de embeddings BF16, runtime y sistema operativo. Los selectores solo en host dejarian 660,95 MiB en dispositivo; mapear `fc` lo baja a 555,32 MiB y los otros siete trellises a 439,14 MiB.
- GPU probada: RTX 4060 Laptop con 8 GB. No hay datos publicados para A100, H100 ni RTX 4090; el perfil de memoria apunta a GPU consumer de 8 GB o superior.
- Opciones de despliegue: ExLlamaV3 1.7.6 con soporte de loader para la colocacion mixta y el runner `exl3_8gb_turbo` (CLI `python -m exl3_8gb_turbo.cli --mode dflash2`). La integracion con TabbyAPI no esta verificada en Windows ni en Linux para esta pareja. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: decode de 16,68 a 119,74 tok/s segun tipo de prompt; peticiones de 5,42 a 51,36 tok/s en los cinco prefijos de prueba; primer lote en frio de 20,16 s con 16K y de 396,07 s con 96K. Los primeros lotes, que incluyen compilacion y prefill, pueden dominar las peticiones cortas.
- Ajustes necesarios: variable `EXL3_DFLASH2_HOST_CB=1` antes de cargar, `EXL3_AUTOSPLIT_MARGIN_MB=32`, prefill en trozos de 256 tokens, sin prefetch del decodificador ni reconstruccion de draft. Las variables de entorno por si solas no implementan la colocacion: hace falta soporte en el loader. Las reservas locales de proceso usadas (512 MiB para stock y 96K, 256 MiB para DFlash-2) dejaban poco margen de host y no son recomendaciones generales.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB | Asistente draft DFlash-2 cuantizado EXL3, 439,14 MiB residentes en GPU | 449.975.808 | Depende del objetivo (16K probado; 96K con sufijos en CPU) | Apache 2.0 | 151/164 estricto HumanEval+; 16,68-119,74 tok/s decode |
| meta-models/Muse-Glimmer-1.5-30B-assistant | Asistente DFlash-2 de 5 capas sin cuantizar (modelo base) | No disponible | No disponible | No disponible | No disponible |
| yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw | Modelo objetivo cuantizado a 1,93 bpw, necesario para generar | No disponible | No disponible | No disponible | No disponible en esta ficha |

No se dispone de datos de otros asistentes especulativos comparables (por ejemplo otros draft de ExLlamaV3 o EAGLE) en la informacion proporcionada.

## Limitaciones y advertencias

- No es autonomo: la generacion exige el modelo objetivo SC-QAD 1.93 bpw y un runtime DFlash-2 compatible; sin ellos el repositorio no produce texto.
- La lista corta de K=256 puede no incluir el ganador nativo de la re-puntuacion; el propio autor advierte que una shortlist puede fallar el ganador nativo.
- Las mediciones de HumanEval corresponden a un benchmark anterior a las pruebas de humo; las pruebas de humo nuevas son de muestra. Dos cargas iniciales se detuvieron por la proteccion de memoria de host.
- La colocacion exige soporte especifico del loader; las variables de entorno no bastan. Sin mapear `fc` y los trellises, los pesos en dispositivo suben a 660,95 o 555,32 MiB.
- El consumo de RAM de host es elevado (2.984,19 MiB de filas de cabeza y datos mapeados antes de runtime y SO) y deja poco margen; en un equipo con 8 GB de VRAM y RAM moderada puede fallar la carga.
- El pico de 7.445,33 MiB sobre una GPU de 8 GB deja aproximadamente 0,5 GB de margen, insuficiente para escritorio y buffers adicionales en muchos casos.
- Latencia alta en primers lotes: 20,16 s con 16K y 396,07 s con 96K en frio, lo que penaliza peticiones cortas.
- La divergencia observada en prosa creativa indica que la compuerta puede alterar las salidas respecto al decodificador stock; cuatro de cinco prefijos coincidieron, pero no hay garantia.
- Integracion con TabbyAPI no verificada en Windows ni en Linux; no hay datos de idiomas ni sesgos del asistente al no publicarse en la model card.
- La licencia Apache 2.0 figura en los metadatos del repositorio; no se detalla la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant` en la informacion disponible, por lo que conviene verificarla antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentados para el asistente en la informacion aportada; al ser un borrador de cinco capas, su calidad de propuesta depende estrechamente del modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB
- Modelo base (asistente DFlash-2 de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo SC-QAD 1.93 bpw: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-exl3-SC-QAD-1.93bpw
- Repositorio GitHub del proyecto: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal
- Fuente Head Swap: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/tree/main/exl3_8gb_turbo
- Resumenes de benchmarks (RTX 4060 8 GB): https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/tree/main/results/rtx4060_8gb_turbo
- Instrucciones de configuracion en Windows y descargas fijadas: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/blob/main/exl3_8gb_turbo/README.md
- Prueba de humo reproducible del paquete publico: https://github.com/Yash456k/Muse-Glimmer-1.5-30B-EXL3-ToolCal/blob/main/results/rtx4060_8gb_turbo/public_repro_smoke.json
