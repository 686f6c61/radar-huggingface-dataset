# ued520/GLM-5.3-Flash-CompressTeam

## Resumen

GLM-5.3-Flash-CompressTeam es una copia comprimida del modelo zai-org/GLM-5.3-Flash (305,8 GiB, licencia MIT), publicada por el usuario ued520. La compresion la realizo un equipo de agentes denominado CompressTeam (un lider y ocho ingenieros, 144 horas de trabajo) y reduce el peso de 305,8 GiB a 88,0 GiB mediante cuantizacion con anchos de bit por experto.

El modelo conserva la arquitectura de mezcla de expertos (MoE) del original: 288 expertos enrutados, cada uno con su propia matriz cuantizada en un tipo de bloque ggml distinto, elegido segun la importancia de ese experto para texto general y codigo. El promedio de los expertos enrutados es de aproximadamente 2,3 bits por peso. Los pesos se distribuyen en cinco ficheros GGUF divididos (94,5 GB en total) con un formato propio denominado cq-gguf-v1.

Es relevante porque demuestra que es posible reducir un modelo MoE de mas de 300.000 millones de parametros a un tamano manejable (88 GiB) con una perdida moderada de calidad (perplejidad +7,4%, media de tres benchmarks del 95,0% respecto al original). Su principal limitacion es que requiere un motor de inferencia especifico (FreeToken con el loader de CompressTeam), que no es publico todavia, y que llama.cpp estandar no puede ejecutarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 288 expertos enrutados; transformer (segun el modelo base GLM-5.3-Flash) |
| Parametros totales | 313.326.811.966 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Por experto: tipos de bloque ggml entre IQ1_S e IQ4_XS; promedio aproximado de 2,3 bits por peso en expertos enrutados; formato cq-gguf-v1 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dividido en 5 ficheros (00001-of-00005 a 00005-of-00005), 94,5 GB en total |

## Arquitectura y entrenamiento

El modelo base es GLM-5.3-Flash, de zai-org, con arquitectura de mezcla de expertos (MoE) y 288 expertos enrutados. La innovacion de esta version es la cuantizacion por experto: cada matriz de cada experto enrutado recibe su propio tipo de bloque ggml, seleccionado segun la relevancia de ese experto para texto general y para codigo. Las matrices se almacenan como tensores independientes (`blk.<layer>.ffn_gate_up_exps.<expert>.weight` y `blk.<layer>.ffn_down_exps.<expert>.weight`, 24.192 tensores), mientras que la parte compartida (atencion, routers, embeddings y expertos compartidos) mantiene 1.257 tensores en formato GGUF ordinario. La clave `compressteam.format = cq-gguf-v1` identifica el layout.

No se han publicado datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion disponible. El proceso de compresion fue realizado por un equipo de agentes (CompressTeam) durante 144 horas. El fichero `route_freq.json` contiene la tabla de frecuencias de enrutamiento que el motor de Mac usa para precargar su almacen de expertos. Una version anterior del repositorio (commit `81ad51b`) contenia los mismos pesos como `base.gguf` mas `experts/<E>.safetensors`; el script `scripts/compressteam_gguf.py unpack` del motor permite recuperar esos ficheros byte a byte.

## Capacidades

- Generacion de texto y respuesta a preguntas: evaluado en TriviaQA con un 83,6% de acierto (97,5% del original).
- Razonamiento matematico: evaluado en GSM8K con un 90,5% (97,2% del original).
- Generacion de codigo: evaluado en HumanEval con un 78,0% (90,1% del original; el autor indica un margen de 87 a 94% por variabilidad).
- Conversacional: la etiqueta `conversational` y la plantilla de chat del modelo original estan presentes.
- Compatible con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Despliegue en una sola GPU de gama alta: el modelo completo cabe en una H200 (141 GB o mas) con el motor FreeToken, lo que permite servir un MoE de 313.000 millones de parametros en una unica tarjeta con un primer token de 0,56 s y 10,3 ms por token a peticion unica.
- Servicio de generacion de codigo en produccion: con un 78,0% en HumanEval (90,1% del original) y un formato compatible con la API de OpenAI, puede integrarse en pipelines internos de autocompletado o revision de codigo.
- Asistente de resolucion de problemas matematicos: el 90,5% en GSM8K lo hace adecuado para tutoria y resolucion de problemas de aritmetica de varios pasos.
- Sistemas de preguntas y respuestas sobre conocimiento general: el 83,6% en TriviaQA permite usarlo como backend de bots de consulta factual.
- Ejecucion local en un Mac de 128 GB de RAM unificada: el motor Metal de FreeToken mantiene el modelo completo en memoria, lo que permite inferencia local sin servidor externo.
- Ejecucion en Mac de 24 GB con lectura de expertos desde SSD: el autor estima (sin medir) entre 3 y 4 tokens por segundo, adecuado para pruebas y prototipos locales con 88 GiB de disco libre.
- Evaluacion comparativa de tecnicas de cuantizacion por experto: el repositorio publica perplejidad y benchmarks frente al original, por lo que sirve como referencia para investigacion en compresion de MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre texto y preguntas no vistas durante el trabajo:

| Metrica | Original | Este checkpoint | Retencion |
|---|---|---|---|
| Tamano | 305,8 GiB | 88,0 GiB | 28,8% del tamano |
| Perplejidad (texto oculto) | 3,207 | 3,445 | +7,4% |
| Perplejidad (texto publico de evaluacion) | 3,160 | 3,391 | +7,3% |
| GSM8K (1.319 preguntas) | 0,931 | 0,905 | 97,2% |
| HumanEval (164) | 0,866 | 0,780 | 90,1% |
| TriviaQA (2.000) | 0,858 | 0,836 | 97,5% |
| Media de los tres benchmarks | 0,885 | 0,841 | 95,0% |

El autor advierte que HumanEval varia unos 3,7 puntos entre modelos casi identicos (37 de 164 respuestas cambian), por lo que la cifra de codigo debe leerse como 87-94%. Una version anterior, con 0,1 puntos mas de perplejidad, obtenia un 96,5% en los mismos benchmarks.

Rendimiento en una NVIDIA H200 con el motor FreeToken, prompt de 1.400 tokens, decodificacion greedy:

| Peticiones simultaneas | Primer token | Por token | Tokens por segundo (todas) |
|---|---|---|---|
| 1 | 0,56 s | 10,3 ms | 80 |
| 2 | 0,57 s | 15,5 ms | 108 |
| 4 | 0,59 s | 25,1 ms | 148 |
| 8 | 0,61 s | 44,2 ms | 189 |

## Requisitos de hardware

- VRAM: el modelo comprimido ocupa 88 GiB; el autor indica que se necesita una tarjeta NVIDIA con al menos 141 GB (H200) para mantenerlo completo en GPU.
- Apple Silicon: cabe completo en un Mac de 128 GB de memoria unificada; en equipos menores los expertos se leen desde el SSD interno en cada token, con una estimacion (no medida) de 3 a 4 tokens por segundo en un Mac de 24 GB.
- Almacenamiento: 88 GiB de disco libre; la descarga completa son 94,5 GB desde Hugging Face (reanudable, con `HF_HOME` apuntando a un disco con espacio).
- GPU consumer (RTX 4090, etc.): no es viable cargar el modelo completo; no se mencionan opciones de descarga parcial a GPU consumer en la informacion disponible.
- Motores de despliegue: exclusivamente FreeToken con el loader de CompressTeam (rama `compressteam` en el commit `5d80a82` o posterior; paquete Metal para Mac `metal-0.0.2-compressteam.g5d80a82`). llama.cpp estandar no lo soporta porque espera todos los expertos de una capa en un unico tensor apilado de un solo tipo. vLLM, Ollama y TGI no se mencionan como opciones.
- Latencia y throughput: ver tabla de benchmarks (80 a 189 tokens por segundo en H200 segun concurrencia).
- Arranque: `ft serve --model ued520/GLM-5.3-Flash-CompressTeam --port 8000` en Linux con NVIDIA; `ftm serve --model ued520/GLM-5.3-Flash-CompressTeam --port 8000` en Mac. Tambien se puede servir desde ruta local pasando el primer fichero GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash (original) | 305,8 GiB | no disponible | Perplejidad 3,207; GSM8K 0,931; HumanEval 0,866; TriviaQA 0,858 | MIT | Publico en Hugging Face |
| GLM-5.3-Flash-CompressTeam | 313.326.811.966 (88,0 GiB) | no disponible | Perplejidad 3,445; GSM8K 0,905; HumanEval 0,780; TriviaQA 0,836 | MIT | GGUF en Hugging Face; motor FreeToken no publico |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Stock llama.cpp no ejecuta estos ficheros: espera todos los expertos de una capa en un tensor apilado de un tipo unico, lo que impide una precision distinta por experto.
- El motor necesario (FreeToken con la rama `compressteam`) no es publico todavia; la version estandar de FreeToken tampoco lee este layout. Sin acceso a ese motor, el modelo no se puede inferir.
- Perdida de calidad medida: +7,4% de perplejidad y 95,0% de la media del original en los tres benchmarks; HumanEval baja al 90,1% con una variabilidad de 3,7 puntos entre modelos casi identicos.
- Riesgo de alucinacion: no se ha evaluado de forma especifica; el aumento de perplejidad sugiere una mayor probabilidad de respuestas imprecisas respecto al original.
- Cuantizacion agresiva: los expertos enrutados promedian unos 2,3 bits por peso, con tensores tan bajos como IQ1_S, lo que afecta especialmente a tareas que dependen de esos expertos.
- Software y herramientas en fase temprana: el repositorio cambio de layout el 30 de diciembre de 2026 (de `base.gguf` + safetensors a GGUF dividido); los despliegues deben fijar la version del motor y del modelo.
- Datos ausentes: no hay informacion sobre contexto maximo, idiomas soportados, parametros activos, tool calling ni sesgos conocidos.
- Licencia MIT heredada del modelo base: permite uso comercial y modificacion, pero el modelo base es de zai-org; conviene revisar la licencia del original ante cualquier duda.
- Tamanos de descarga elevados: 189,0 GB de repositorio (94,5 GB de ficheros GGUF activos); requiere planificar el almacenamiento y el tiempo de descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ued520/GLM-5.3-Flash-CompressTeam
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Commit anterior con el layout base.gguf + safetensors: commit `81ad51b` en el mismo repositorio
- Paquete Metal para Mac: `metal-0.0.2-compressteam.g5d80a82`
- Motor FreeToken (repositorio no publico segun la model card): no disponible
- Papers, blogs y demos adicionales: no disponible
