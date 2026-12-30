# SEAS-AI/LION

## Resumen
LION-4B-V1.0 (Lightweight Input-to-Option Network) es un modelo de decision desarrollado por SEAS-AI que, dado un estado, una instruccion y un conjunto finito de alternativas, devuelve una probabilidad para cada alternativa. No es un modelo generativo autoregresivo: utiliza el backbone de texto Qwen3.5-4B con una cabecera de lectura de opciones compacta y puertas aprendidas.

La release V1.0 empaqueta el checkpoint original de LION con una interfaz orientada a JevBench, manteniendo intactos los pesos, el tokenizador y la implementacion de inferencia original. Es relevante porque propone un patron distinto al de los LLM generativos para tareas de seleccion y puntuacion, con un limite de 32.768 tokens por prompt y soporte directo para hasta 255 candidatos.

El modelo se distribuye bajo licencia Apache-2.0 y requiere un motor de inferencia incluido en el repositorio, con GPU NVIDIA compatible con BF16. El repositorio ocupa 8,4 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto Qwen3.5-4B con cabecera de lectura de opciones y puertas aprendidas; sin generacion autoregresiva |
| Parametros totales | 4B (derivado de Qwen/Qwen3.5-4B); numero exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens de prompt como limite; presupuesto de lote de 8.192 tokens; entrenamiento hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible (inferencia descrita en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (runtime con componentes MIT) |
| Formato de pesos | safetensors, con codigo personalizado (custom-code) |

## Arquitectura y entrenamiento
LION emplea el backbone de texto Qwen3.5-4B como codificador y anade una cabecera de lectura compacta para opciones junto con puertas aprendidas. Cada pregunta se codifica de forma independiente. La configuracion por defecto es de dos pasadas: las capas de decodificador 12 a 23 se ejecutan dos veces y el resto una sola vez, con temperatura 1,0 y promedio de orden de candidatos desactivado. El motor de Decision Index tambien expone inferencia de una sola pasada.

La lectura de opciones admite directamente hasta 255 candidatos. Para conjuntos mayores se aplica una eliminacion por grupos con semilla, tamano de grupo 16, retencion de 2 y semilla 0. Si un prompt obligatorio no cabe, el motor rechaza la solicitud completa y nunca trunca la entrada. El entrenamiento se realizo con hasta 8.192 tokens; no se especifica el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se ha establecido la precision en entradas mas largas que el maximo de entrenamiento.

## Capacidades
- Puntuacion de alternativas: devuelve una probabilidad para cada candidato dado un estado, una instruccion y un conjunto finito de opciones.
- Preguntas de tipo choice, noul y ordered score a traves del servidor incluido.
- Soporte de hasta 255 candidatos directos y eliminacion por grupos para conjuntos mayores.
- Procesamiento de prompts de hasta 32.768 tokens, con ejecucion individual para los que superan el presupuesto de lote de 8.192 tokens.
- Integracion con JevBench mediante el CLI oficial (ruta `remote_inproc` en `http://127.0.0.1:8777`) y con Decision Index a traves de `lion_engine:LIONEngine`.
- No realiza generacion autoregresiva de texto, tool calling, agentes ni razonamiento multi-paso generativo.

## Casos de uso
- Seleccion entre opciones en pipelines de decision: el modelo puntua cada alternativa y permite escoger la de mayor probabilidad, con hasta 255 candidatos directos y eliminacion por grupos para conjuntos mayores.
- Evaluacion reproducida con JevBench: el servidor expone `/v1/systemone` y la ruta `/run` del CLI, de modo que se pueden ejecutar los formatos de peticion del benchmark sobre el checkpoint publicado.
- Ranking de respuestas candidatas: las preguntas de tipo ordered score permiten ordenar alternativas generadas por otro sistema antes de devolver la final.
- Filtrado de opciones en entornos de laboratorio: con el limite de 32.768 tokens por prompt se pueden incluir contextos largos siempre que no se supere el presupuesto de lote de 8.192 tokens sin ejecucion individual.
- Revision de prompts demasiado largos: el motor rechaza la peticion en lugar de truncar, lo que lo hace util como control de calidad previo en sistemas donde el truncado silencioso es inaceptable.
- Reproduccion de resultados: la release incluye metadatos de version, hashes de ficheros y la ejecucion publica de Decision Index para replicar la evaluacion en una maquina con GPU BF16.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una ejecucion publica de Decision Index Public 0.3 para reproducibilidad, pero advierte de que su puntuacion publica no debe interpretarse como una estimacion independiente de generalizacion. Los resultados oficiales de JevBench y la puntuacion privada de Decision Index Full corresponden a los mantenedores de cada benchmark.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el autor indica que la ejecucion se probo en una RTX 4090 de 24 GiB en BF16.
- GPU recomendadas: NVIDIA con soporte BF16; el unico equipo documentado es RTX 4090.
- GPU de consumo: si, segun el autor cabe en una RTX 4090 con 24 GiB.
- Opciones de despliegue: motor de inferencia incluido en el repositorio (`serve_jevbench.py`, `lion_engine:LIONEngine`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entorno: host Linux, con `HF_HUB_OFFLINE=1`, `TOKENIZERS_PARALLELISM=false` y `OMP_NUM_THREADS=1` en el ejemplo de arranque; el servidor escucha solo en loopback.

## Comparativa con modelos similares
No disponible. En la informacion proporcionada no se identifican modelos comparables de la misma categoria (modelos de decision con lectura de opciones sobre un backbone de texto).

## Limitaciones y advertencias
- No es un modelo generativo: no produce texto libre ni soporta tool calling o flujos de agentes.
- El limite de contexto es de 32.768 tokens y el presupuesto de lote de 8.192; el entrenamiento solo llego a 8.192 tokens y la precision en entradas mas largas no esta establecida.
- El motor rechaza la peticion completa si un prompt obligatorio no cabe; no hay truncado.
- La puntuacion publica de Decision Index no debe tomarse como estimacion independiente de generalizacion.
- Idiomas soportados no disponibles; no se documenta cobertura multilingue.
- Tipos de cuantizacion no disponibles; la inferencia documentada es en BF16.
- Requiere el motor de inferencia incluido y codigo personalizado (custom-code), con dependencias propias descritas en INFERENCE.md.
- Licencia Apache-2.0 para los pesos; el runtime incluye componentes MIT, con avisos en NOTICE.md y LICENSES/.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.

## Enlaces
- Hugging Face: https://huggingface.co/SEAS-AI/LION
- Version metadata: version.json (en el repositorio)
- File hashes: LION.release.json (en el repositorio)
- Instrucciones de inferencia: INFERENCE.md
- Instrucciones de JevBench: JEVBENCH.md
- Referencias de evaluacion: SUBMISSION.md
- Avisos de licencia: NOTICE.md y LICENSES/
- Decision Index Public 0.3 run: https://huggingface.co/datasets/SEAS-AI/LION-decision-index-results/blob/d2f9560bed5ceb62add5ddef0101028deaf064a6/runs/LION/scores.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
