# voodooquant/Inkling-2-Mini-DSpark-PTQR-W8A8-G128

## Resumen

Inkling-2-Mini DSpark PTQR W8A8 G128 es un modelo borrador (draft model) cuantizado a INT8 para decodificacion especulativa, derivado de los pesos DSpark que Thinking Machines Lab incluye en el fichero `mtp.safetensors` de su modelo Inkling-2-Mini. Lo publica el usuario voodooquant bajo licencia Apache 2.0 y su proposito no es generar texto de forma autonoma, sino acelerar la inferencia del modelo objetivo Inkling-2-Mini INT4 PTQR prediciendo varios tokens por ronda que el modelo grande verifica despues.

La pieza tecnica diferencial es PTQR (post-training quantization with rounding-dither retraining): un procedimiento de cuantizacion post-entrenamiento que reajusta los pesos cuantizados y las escalas de grupo bajo la misma cuantizacion de activaciones que se usara en inferencia, partiendo del draft teacher en BF16 y de trayectorias reales del modelo objetivo. El resultado es un decoder DSpark de tres capas y siete propuestas por ronda, con las 27 matrices de atencion y MLP en INT8 con grupo de 128, escalas FP16 y cabecera Markov recurrente en BF16.

El modelo esta pensado para despliegue en vLLM sobre GPUs AMD MI100 con ROCm, en configuracion de multiples tarjetas conectadas por XGMI. Su relevancia es practica: demuestra que un drafter cuantizado a INT8 puede igualar la tasa de aceptacion de un drafter BF16 en decodificacion especulativa, reduciendo el coste de memoria y de ancho de banda del componente especulativo sin degradar el rendimiento del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder DSpark de 3 capas (draft model para decodificacion especulativa) con cabecera Markov recurrente |
| Parametros totales | no disponible (fichero de pesos de 378.018.080 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo; se midieron prompts de ~2k y ~33k tokens) |
| Tipos de cuantizacion | INT8 W8A8 con grupo de 128 para proyecciones; BF16 para embedding y cabecera Markov; KV cache del draft en `int8_block_g128` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un drafter DSpark de tres capas que emite siete propuestas por ronda y consume los estados ocultos del modelo objetivo, compartiendo con el su cabecera de vocabulario. No es un modelo generativo independiente: su salida solo tiene sentido emparejada con el target Inkling-2-Mini INT4 PTQR y el metodo de serving `dspark` en vLLM. Las 27 matrices de proyeccion de atencion y MLP usan pesos INT8 con signo y activaciones INT8 cuantizadas dinamicamente con tamano de grupo 128; las escalas de pesos se almacenan en FP16, mientras que el embedding de tokens y la cabecera Markov recurrente permanecen en BF16.

El entrenamiento PTQR parte del draft teacher en BF16 y utiliza log-probabilidades del target y etiquetas de siguiente token extraidas de trayectorias reales del modelo objetivo. La ejecucion descrita en la model card empleo 32 secuencias de entrenamiento, ocho secuencias independientes reservadas y 60 pasos de entrenamiento. En las 56 posiciones de propuesta reservadas, el draft exportado coincidio con la eleccion top del drafter original en 55 posiciones, y ambos coincidieron con la eleccion top del target en 40. Los programas de captura y entrenamiento son `scripts/calibrate_inkling2mini_dspark.py` y `scripts/ptqr_inkling2mini_dspark.py` dentro del fork de vLLM del autor.

## Capacidades

- Generacion especulativa de tokens: propone hasta siete tokens por ronda que el modelo objetivo verifica, acelerando la decodificacion sin alterar la distribucion de salida del target.
- Consumo de estados ocultos del target: opera sobre las representaciones internas de Inkling-2-Mini INT4 PTQR y comparte su cabecera de vocabulario.
- Cache KV cuantizada en INT8 con bloques de 128, lo que reduce el coste de memoria del componente especulativo.
- Compatibilidad con decodificacion muestreada: las mediciones de aceptacion se realizaron con temperatura 1.0, top-p 0.95 y top-k 20.
- Soporte de prefijos compartidos calentados: la aceptacion mejora con prefijos largos ya procesados (2,34 frente a 2,28 propuestas aceptadas de 7 en el drafter BF16).
- No soporta tool calling, agentes, vision ni audio por si mismo: esas capacidades, si existen, residen en el modelo objetivo.
- No es un modelo de chat ni de instrucciones: su unica funcion es servir como drafter en el pipeline de vLLM.

## Casos de uso

- Aceleracion de inferencia en produccion: desplegado junto al target Inkling-2-Mini INT4 PTQR en vLLM con el metodo `dspark`, reduce el numero de pasos de decodificacion necesarios al aceptar varias propuestas por ronda, lo que se traduce en menor latencia por token generado.
- Servicio de chat de alto throughput: con 12 streams concurrentes medidos sobre cuatro MI100, el drafter mantiene una aceptacion de 1,97 a 2,34 propuestas de 7, lo que permite sostener cargas multi-usuario sin degradar la calidad del target.
- Procesamiento de documentos largos: en prompts de unos 33k tokens con prefijo compartido calentado la aceptacion sube a 2,34, por lo que es adecuado para resumir o extraer informacion de contratos, informes o expedientes extensos.
- Generacion de codigo asistida: al reducir la latencia de decodificacion del target, mejora la experiencia en autocompletado y generacion de parches en entornos de desarrollo integrado.
- Despliegue en hardware AMD: es una de las pocas rutas documentadas para decodificacion especulativa cuantizada sobre MI100 con ROCm, util en clusters con GPUs AMD ya amortizadas.
- Investigacion en cuantizacion: sirve como referencia reproducible de PTQR, con scripts de calibracion y entrenamiento publicados, para estudiar el impacto de la cuantizacion W8A8 en la tasa de aceptacion de drafters.
- Reduccion de huella de memoria en nodos limitados: el fichero de pesos de 378 MB permite alojar el drafter junto al target en GPUs con poca memoria libre, algo inviable con un drafter BF16 de mayor tamano.

## Benchmarks y rendimiento

Las unicas metricas publicadas son las de aceptacion del draft, medidas con el target W4A8 emparejado, 12 streams concurrentes, cuatro MI100 sobre XGMI a 105 W por tarjeta y 256 tokens de salida por stream, agrupando propuestas aceptadas en tres ejecuciones de texto real a temperatura 1.0, top-p 0.95 y top-k 20. El token propio del target se excluye del numerador.

| Longitud de prompt | PTQR INT8 aceptados de 7 | Stock BF16 aceptados de 7 |
|---|---:|---:|
| Unos 2k tokens | 1,97 | 1,99 |
| Unos 33k tokens, prefijo compartido calentado | 2,34 | 2,28 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que es coherente con la naturaleza del modelo: al ser un drafter, su calidad se mide por la aceptacion respecto al target y no por tareas generativas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 378 MB para los pesos en INT8, mas la cache KV del draft en `int8_block_g128` y los estados ocultos que comparte con el target; el total depende de la longitud de contexto y del numero de streams.
- GPU validadas: AMD MI100 con ROCm, en configuracion de cuatro tarjetas conectadas por XGMI a 105 W por tarjeta.
- GPU consumer: no hay validacion publicada en GPUs consumer; el modelo requiere el metodo `dspark` del fork de vLLM y un target emparejado, por lo que no es un despliegue autonomo en una RTX.
- Opciones de despliegue: vLLM con el fork `curvedinf/int8-vllm`, revision de serving probada `4e51068a8d31f2fb71f07abda0ac558abea7a98e`; el launcher de MI100 selecciona DSpark con siete propuestas y KV del draft en INT8. Las peticiones a la API usan el ID del modelo objetivo, `inkling-2-mini`.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; solo se documenta la tasa de aceptacion por ronda.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini DSpark PTQR W8A8 G128 (este) | Drafter DSpark INT8 | no disponible (378 MB de pesos) | no disponible | INT8 W8A8 G128 | Apache 2.0 | Hugging Face, vLLM fork |
| Inkling-2-Mini DSpark stock BF16 | Drafter DSpark BF16 | no disponible | no disponible | BF16 | Apache 2.0 (upstream) | Incluido en `mtp.safetensors` del target |
| Inkling-2-Mini INT4 PTQR | Modelo objetivo | no disponible | no disponible | INT4 | Apache 2.0 | Hugging Face (voodooquant) |

La comparativa relevante es interna al ecosistema Inkling-2-Mini: el drafter INT8 iguala al BF16 en prompts cortos (1,97 frente a 1,99) y lo supera ligeramente en prompts largos con prefijo calentado (2,34 frente a 2,28), con una huella de pesos notablemente menor. No se dispone de datos para comparar con drafters de otros ecosistemas (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el target Inkling-2-Mini INT4 PTQR y el metodo `dspark` del fork de vLLM; no funciona con vLLM estandar ni con llama.cpp, Ollama o TGI.
- El campo `inference: false` de la model card indica que el repositorio no esta pensado para inferencia directa a traves del pipeline estandar de Hugging Face.
- La validacion experimental es muy acotada: 60 pasos de entrenamiento, 32 secuencias de entrenamiento y ocho de validacion, con mediciones sobre cuatro MI100; no hay datos de robustez en otras configuraciones de hardware o de carga.
- La tasa de aceptacion depende del muestreo: las cifras publicadas usan temperatura 1.0, top-p 0.95 y top-k 20; con decodificacion greedy u otros parametros el comportamiento puede diferir y no esta documentado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion del drafter, porque su salida siempre se verifica contra el target; cualquier sesgo proviene del modelo objetivo.
- La licencia Apache 2.0 cubre los pesos del draft modificados por PTQR; los pesos originales son de Thinking Machines Lab y conviene revisar la licencia del modelo base antes de un uso comercial.
- El repositorio tiene un historial muy reciente y pocas descargas (61) y ningun like, por lo que no cuenta con validacion independiente de la comunidad.
- El rendimiento en GPUs NVIDIA no esta documentado; el autor solo valida MI100 con ROCm.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voodooquant/Inkling-2-Mini-DSpark-PTQR-W8A8-G128
- Modelo objetivo emparejado: https://huggingface.co/voodooquant/Inkling-2-Mini-INT4-PTQR
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision upstream de los pesos: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/b85c3cfa615fc413cc9af3379f491b963f3b586a
- Fork de vLLM con soporte INT8: https://github.com/curvedinf/int8-vllm
- Registro de entrenamiento PTQR: `ptqr-training.json` en el repositorio
- Licencia: `LICENSE` en el repositorio
