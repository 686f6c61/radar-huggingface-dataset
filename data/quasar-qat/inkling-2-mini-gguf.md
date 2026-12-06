# QUASAR-QAT/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por Thinking Machines, distribuido en este repositorio como una coleccion de cuantizaciones GGUF por el publicador QUASAR-QAT. El modelo base emplea una arquitectura MoE (mixture of experts) con aproximadamente 26.070 millones de parametros totales segun los pesos en safetensors del modelo original. Esta ficha se centra en la version GGUF, pensada para ejecucion local en llama.cpp, Ollama y LM Studio, incluyendo equipos Apple Silicon mediante Metal.

El interes principal de esta publicacion es la calidad de sus cuantizaciones: el autor reporta menor divergencia KL que otros publicadores ampliamente conocidos (bartowski, mudler, ISTA-DASLab, entre otros) a igual tamano de archivo, manteniendo velocidades de decodificacion dentro del 3% de las de bartowski. Todos los tensores usan tipos GGUF clasicos (K-quants e I-quants, sin NVFP4), de modo que ningun tensor cae a CPU en builds antiguos de llama.cpp.

La relevancia actual radica en que permite ejecutar un modelo multimodal de 26B parametros con vision en GPUs de consumo desde 10 GB de VRAM (IQ1_S) y en Macs desde 16 GB de memoria unificada, con una degradacion de calidad medida y documentada archivo por archivo. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer; multimodal con proyector de vision |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M, IQ4_XS, Q4_K_M (por defecto), Q4_K_XL, Q5_K_M, Q6_K, Q8_0; proyectores de vision Q8_0 y F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con vision, disenado para conversacion e instrucciones (pipeline image-text-to-text). La model card de esta cuantizacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card del modelo original thinkingmachines/Inkling-2-Mini y no estan incluidos en la informacion disponible. El modelo incorpora un modo de "esfuerzo de pensamiento" configurable mediante la plantilla de chat (nivel 0-1), lo que sugiere un entrenamiento orientado a razonamiento con control de profundidad.

La innovacion tecnica destacable de esta publicacion es la cuantizacion: el autor aplica una metodologia de cuantizacion asistida por quantizacion (QAT) que reduce la divergencia KL frente a otros publicadores a igual tamano, con todos los tensores en tipos clasicos de GGUF y sin dependencia de kernels NVFP4. Se incluyen proyectores de vision separados (mmproj) en Q8_0 (0,35 GB) y F16 (0,64 GB), que llama.cpp descarga automaticamente al usar `-hf`.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat.
- Razonamiento con nivel de esfuerzo de pensamiento ajustable (0-1) y etiquetas think.
- Vision: procesamiento de imagenes junto a texto mediante proyector mmproj.
- Codigo: evaluado en HumanEval+ y MBPP+ con resultados altos en las cuantizaciones grandes.
- Matematicas: evaluado en GSM8K con puntuaciones superiores al 96 en varios tamanos.
- Instrucciones y formato estricto: evaluado en IFEval (prompt strict).
- Razonamiento cientifico de nivel avanzado: evaluado en GPQA-D.
- Compatibilidad con tool calling y function calling a traves de llama.cpp con `--jinja`, segun el ecosistema del modelo base (no confirmado explicitamente en la model card).
- Ejecucion en Metal (Apple Silicon), CUDA, Vulkan y CPU con llama.cpp estandar desde b12600.

## Casos de uso

- Asistente multimodal local en portatil Apple Silicon: con el archivo Q4_K_M (16,61 GB) o Q2_K (9,14 GB) se puede ejecutar en un Mac de 16-32 GB de memoria unificada para responder preguntas sobre imagenes y documentos escaneados sin conexion.
- Atencion al cliente con imagenes: el modelo puede procesar capturas de pantalla o fotos de productos junto a texto, adecuado para soporte tecnico que requiera interpretar imagenes del usuario.
- Generacion de codigo en pipelines locales: HumanEval+ de hasta 95,7 en Q4_K_M permite integrar el modelo en entornos de desarrollo con llama.cpp como servidor compatible con API, sin depender de servicios en la nube.
- Razonamiento matematico en entornos educativos: GSM8K de 96,4-97,3 en tamanos de 11,7 a 21,8 GB lo hace viable para tutoria automatica de problemas aritmeticos con verificacion paso a paso.
- Analisis de documentos cientificos: GPQA-D en torno a 80 en las cuantizaciones de 16-22 GB permite responder preguntas de nivel experto en fisica, quimica y biologia con razonamiento extendido.
- Despliegue en GPUs de consumo para prototipado: IQ1_S (7,76 GB) e IQ2_XXS (8,49 GB) caben en GPUs de 10-12 GB (RTX 3060, 4070) y permiten probar el modelo completo con vision en hardware asequible.
- Servidor de inferencia autoalojado: llama-server con `-hf` y `--jinja` ofrece una API compatible con endpoints para integrar el modelo en aplicaciones internas con licencia Apache 2.0.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y benchmarks por archivo permiten elegir el tamano optimo segun la VRAM disponible con criterio medido, no estimado.

## Benchmarks y rendimiento

Resultados zero-shot con plantilla de chat, esfuerzo de pensamiento 0,7, hasta 8.192 tokens por pregunta y la misma semilla por pregunta para todos los archivos. Media ± error estandar.

| Archivo | Tamano | GSM8K | MMLU-Pro | IFEval (prompt strict) | HumanEval+ | MBPP+ | GPQA-D (5 semillas) |
|---|---|---|---|---|---|---|---|
| Q6_K | 21,83 GB | 96,5 ± 0,5 | 82,1 ± 1,0 | 91,7 ± 1,2 | 93,9 ± 1,9 | 82,5 ± 2,0 | 79,9 ± 2,4 |
| Q5_K_M | 19,37 GB | 96,4 ± 0,5 | 82,0 ± 1,0 | 91,1 ± 1,2 | 93,9 ± 1,9 | 81,0 ± 2,0 | 80,7 ± 2,3 |
| Q4_K_XL | 17,63 GB | 97,0 ± 0,5 | 82,3 ± 1,0 | 91,3 ± 1,2 | 92,7 ± 2,0 | 83,6 ± 1,9 | 80,2 ± 2,4 |
| Q4_K_M | 16,61 GB | 96,7 ± 0,5 | 80,7 ± 1,0 | 92,2 ± 1,2 | 95,7 ± 1,6 | 81,5 ± 2,0 | 80,8 ± 2,2 |
| IQ4_XS | 15,68 GB | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de la model card: el archivo IQ3_XXS (11,66 GB) obtiene 96,8 en GSM8K, frente a 96,9 de Q8_0 (27,82 GB), es decir, 2,4 veces mas pequeno con practicamente el mismo resultado. Siete tamanos entre 11,7 y 21,8 GB puntuan entre 96,4 y 97,3 en GSM8K.

Comparativa de divergencia KL frente a otros publicadores a igual tamano (dentro de 0,7 GB):

| Publicador | Pares a igual tamano | Reduccion de KLD de esta publicacion |
|---|---|---|
| Atomic Chat | 12 | 6-56% |
| bartowski | 6 | 8-56% |
| mudler | 6 | 22-66% |
| ISTA-DASLab | 4 | 13-46% |
| prithivMLmods | 4 | 26-61% |
| IsValorum | 2 | 50-65% |
| Lucebox | 2 | 60-82% |
| InterpreticAI | 1 | 56-61% |
| LM Studio | 1 | 56-61% |

Velocidad de decodificacion en RTX A6000: 62,4 tok/s (IQ1_S), 56,7 tok/s (Q4_K_M), 50,5 tok/s (Q8_0).

## Requisitos de hardware

- VRAM estimada para inferencia (archivo + overhead de contexto):
  - IQ1_S (7,76 GB): GPU de 10 GB o Mac de 16 GB.
  - IQ1_M, IQ2_XXS, Q2_K (8,02-9,14 GB): GPU de 12 GB o Mac de 16 GB.
  - IQ3_XXS, Q3_K_M (11,66-13,63 GB): GPU de 16 GB o Mac de 24 GB.
  - IQ4_XS, Q4_K_M, Q4_K_XL (15,68-17,63 GB): GPU de 20 GB o Mac de 32 GB.
  - Q5_K_M, Q6_K (19,37-21,83 GB): GPU de 24 GB o Mac de 32-36 GB.
  - Q8_0 (27,82 GB): GPU de 32 GB o Mac de 48 GB.
- GPU recomendadas: RTX A6000 (datos de throughput publicados), RTX 4090 (24 GB, admite hasta Q6_K), RTX 3090, RTX 4070 Ti (16 GB, hasta Q3_K_M), RTX 3060 12 GB (hasta Q2_K). Para Q8_0 se requiere A100 40 GB, H100 o similar.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q2_K o IQ2_XXS.
- Opciones de despliegue: llama.cpp (b12600 o superior), llama-server con `-hf` y `--jinja`, LM Studio (runtime b12600+), Ollama 0.40.18 o superior. No se mencionan vLLM ni TGI para esta version GGUF.
- Latencia y throughput: 62,4 tok/s en IQ1_S y 50,5 tok/s en Q8_0 sobre RTX A6000; en Metal, CUDA, Vulkan y CPU el autor indica velocidad normal de llama.cpp, sin cifras adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini (esta publicacion) | 26B (MoE) | no disponible | GGUF | Apache 2.0 | Vision incluida; KLD menor que otros publicadores a igual tamano |
| Cuantizaciones de bartowski de Inkling 2 Mini | 26B (MoE) | no disponible | GGUF | Apache 2.0 | Velocidad similar (dentro del 3%); KLD entre 8% y 56% superior segun el par |
| Cuantizaciones de mudler de Inkling 2 Mini | 26B (MoE) | no disponible | GGUF | Apache 2.0 | KLD entre 22% y 66% superior segun el par |
| Cuantizaciones de ISTA-DASLab de Inkling 2 Mini | 26B (MoE) | no disponible | GGUF | Apache 2.0 | KLD entre 13% y 46% superior segun el par |

La comparativa se limita a otras cuantizaciones del mismo modelo base, ya que la informacion disponible no incluye datos de modelos alternativos de tamano o tarea comparable. No disponible para comparaciones con modelos de otros desarrolladores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la model card; como en cualquier modelo generativo, el riesgo existe y debe mitigarse con verificacion externa.
- Idiomas soportados: no especificados; el rendimiento multilingue no esta documentado.
- Longitud de contexto: no indicada; el limite practico dependera de la configuracion de llama.cpp y de la VRAM disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base thinkingmachines/Inkling-2-Mini por si impone condiciones adicionales.
- Calidad variable segun cuantizacion: los archivos IQ1_S e IQ1_M presentan KLD de 0,1199 y 0,1102 en wikitext y una coincidencia de top-1 del 86,2% y 86,5%; para produccion se recomienda Q4_K_M o superior.
- El modelo base usa temperatura 1.0 y nivel de esfuerzo de pensamiento configurable; es necesario fijar un limite de tokens de salida para evitar generaciones excesivamente largas.
- Requiere llama.cpp b12600 o superior para todas las funciones; builds antiguos pueden no reconocer algunos tipos de cuantizacion I-quant.
- Los benchmarks reportados son del publicador de la cuantizacion, no evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Instalador de llama.cpp: https://llama.app/install.sh
- Grafico de divergencia KL: kld_vs_size.png (incluido en el repositorio)
- Archivo por defecto Q4_K_M: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF/blob/main/Inkling-2-Mini-Q4_K_M.gguf
