# T0X1N/repro-2512.05325-lynx-probe-1.5b

## Resumen

LYNX probe para DeepSeek-R1-Distill-Qwen-1.5B es un artefacto de investigacion publicado por el usuario T0X1N en Hugging Face, consistente en tres sondas de confianza (seeds 0, 1 y 2) que reproducen a escala reducida el metodo de early-exit LYNX para modelos de razonamiento descrito en el paper arXiv 2512.05325. No es un modelo de lenguaje generativo en si, sino un clasificador auxiliar que lee el estado oculto del modelo base en palabras senal ("hmm", "wait", "alternatively") dentro de su cadena de pensamiento y emite un logit que estima la probabilidad de que una respuesta forzada en ese punto sea correcta.

El objetivo es ahorrar tokens de generacion en tareas de razonamiento: si la sonda considera que el modelo ya "sabe" la respuesta, se fuerza el cierre del razonamiento y se emite la respuesta final, reduciendo coste computacional. Los umbrales se calibran sobre el dataset MATH con un criterio de cobertura conformal y se aplican despues sobre GSM8K.

El veredicto declarado por el autor es INCONCLUSIVE: en esta reproduccion a escala reducida (35% de los problemas del paper) no se encontro ningun valor de confianza c que produjese ahorros en la franja del 50-60% que el paper reporta. El repositorio pesa 0,0 GB y contiene unicamente los pesos de las sondas en safetensors y un `config.json` con la especificacion de caracteristicas y calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas: Linear(4608, 256) -> GELU -> Linear(256, 64) -> GELU -> Linear(64, 1); sonda de clasificacion sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B (28 capas, hidden size 1536) |
| Parametros totales | Aproximadamente 1,2 M por sonda (4608x256 + 256x64 + 64x1 mas sesgos); no disponible el dato exacto publicado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica a la sonda; hereda la del modelo base DeepSeek-R1-Distill-Qwen-1.5B (no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible; los pesos se guardan en float32 |
| Idiomas soportados | No disponibles; las palabras senal son inglesas ("hmm", "wait", "alternatively") |
| Licencia | MIT |
| Formato de pesos | safetensors (tres ficheros: `probe-seed0.safetensors`, `probe-seed1.safetensors`, `probe-seed2.safetensors`) mas `config.json` |

## Arquitectura y entrenamiento

La sonda opera sobre caracteristicas extraidas del modelo base: el estado oculto en el primer sub-token de la palabra senal, tomado de los indices [9, 16, 28] de `output_hidden_states` (0 es el embedding y 28 la capa final) y concatenado en ese orden, produciendo un vector de 4608 dimensiones. La extraccion se hace con un forward en bf16 y se castea a fp32. Las caracteristicas se normalizan con z-scoring usando `input_mean` e `input_std` (longitud 4608, estadisticas de la particion de entrenamiento, con +1e-6 ya incluido en la desviacion).

Los datos de entrenamiento consisten en 140 problemas de entrenamiento y 70 de calibracion por categoria de MATH (7 categorias, 1.470 problemas en total, frente a los 4.200 del paper), con 7.667 senales de calibracion (47,1% con respuesta forzada correcta) y hasta 25 senales por rollout. Las tres semillas se entrenaron 6-7 epocas. La calibracion usa la regla del paper: k = ceil((m0+1)c), salida si el logit supera estrictamente el k-esimo menor logit entre las senales incorrectas de calibracion, con +inf si k > m0 (m0 = 4.057 senales incorrectas). El autor advierte que esta regla es una reimplementacion desde el texto del paper, sin codigo upstream, y que la garantia de cobertura exige intercambiabilidad entre calibracion (MATH) y uso (GSM8K), condicion que no se cumple en este montaje.

## Capacidades

- Clasificacion binaria de confianza: dado un vector de caracteristicas de 4608 dimensiones, devuelve un logit de probabilidad de acierto.
- Decision de early-exit en cadenas de razonamiento mediante umbral calibrado por nivel de confianza c.
- Deteccion de palabras senal ("hmm", "wait", "alternatively") en texto de pensamiento decodificado, con coincidencia de palabra completa e insensible a mayusculas.
- Tres variantes de sonda (seeds 0, 1 y 2) con umbrales calibrados independientes; la seed 0 es la que decide el veredicto.
- No genera texto, no hace tool calling, no soporta agentes ni capacidades multilingues propias.
- No dispone de modo thinking, vision ni audio: es un componente auxiliar que se acopla a un modelo de razonamiento externo.

## Casos de uso

- Investigacion en early-exit para modelos de razonamiento: permite replicar y auditar el metodo LYNX sobre un modelo pequeno (1.5B) antes de escalar a modelos mayores, con protocolo preregistrado y datos publicados.
- Analisis de calibracion de cadenas de pensamiento: la sonda cuantifica en que punto del razonamiento la respuesta forzada ya es correcta, util para estudiar como emerge la certeza en modelos destilados de R1.
- Reduccion de coste en inferencia de razonamiento: en produccion, si la sonda supera el umbral, se puede truncar la generacion y ahorrar tokens; en esta reproduccion los ahorros observados van del 65% al 90% con caidas de precision del 81% al 52%, por lo que solo seria viable con c alto y validacion adicional.
- Benchmarking de tecnicas de conformal prediction aplicadas a LLM: el repositorio incluye la implementacion de la regla de cobertura y los umbrales por c, sirviendo como referencia para comparar metodos de calibracion.
- Docencia y formacion: ejemplo compacto y reproducible de extraccion de caracteristicas de estados ocultos, entrenamiento de sondas y evaluacion con criterios estadisticos.
- Auditoria de reproducibilidad: el Space asociado y el dataset de salidas permiten verificar cada numero del veredicto y contrastarlo con el paper original.
- Filtrado de respuestas en pipelines de evaluacion: el logit puede usarse como senal de confianza para marcar respuestas de baja certeza en conjuntos tipo GSM8K o MATH.

## Benchmarks y rendimiento

Resultados de la seed 0 (la que decide el veredicto) sobre GSM8K test con 1.319 problemas y decodificacion greedy, obtenidos de la repeticion de las trazas guardadas:

| c | Ahorro de tokens (pp) | Precision (%) | Tasa de salida (%) |
|---|---|---|---|
| 0,97 | 65,10 | 81,35 | 88,2 |
| 0,95 | 70,04 | 80,97 | 91,5 |
| 0,90 | 78,27 | 77,94 | 95,2 |
| 0,80 | 86,80 | 68,01 | 98,2 |
| 0,70 | 90,64 | 52,24 | 98,9 |

Umbrales calibrados por seed para cada nivel de confianza:

| Seed | c=0,97 | c=0,95 | c=0,90 | c=0,80 | c=0,70 |
|---|---|---|---|---|---|
| 0 | 2,504 | 2,197 | 1,705 | 0,787 | 0,038 |
| 1 | 1,921 | 1,510 | 0,944 | 0,204 | -0,351 |
| 2 | 2,166 | 1,788 | 1,145 | 0,181 | -0,510 |

El veredicto de la reproduccion es INCONCLUSIVE: no se hallo ningun c con ahorros en la franja del 50-60% del paper. No se han publicado comparaciones con otros metodos de early-exit en la informacion disponible.

## Requisitos de hardware

- La sonda en si es minima: aproximadamente 1,2 M de parametros en float32, unos pocos MB de VRAM, ejecutable en CPU.
- El coste real esta en el modelo base DeepSeek-R1-Distill-Qwen-1.5B: requiere cargarlo con transformers para extraer los estados ocultos de las capas 9, 16 y 28.
- GPU recomendadas para el modelo base: cualquier GPU consumer con al menos 4-6 GB de VRAM en bf16 (RTX 3060, RTX 4060, RTX 4090) o GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer sin problema; la sonda adicional no altera los requisitos.
- Despliegue: la sonda se carga con `safetensors` y `torch`; el modelo base con `transformers` (`AutoModelForCausalLM`). No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, ya que la sonda necesita acceso a `output_hidden_states`, no expuesto por defecto en muchos servidores de inferencia optimizados.
- Latencia y throughput: no disponibles en la informacion proporcionada; el overhead de la sonda es despreciable frente al forward del modelo base.

## Comparativa con modelos similares

No disponible. No se han publicado en la informacion proporcionada comparaciones con otras sondas de early-exit, metodos de conformal prediction para LLM ni implementaciones alternativas del metodo LYNX. El unico punto de referencia es el paper original arXiv 2512.05325, que reporta ahorros del 50-60% que esta reproduccion no ha podido confirmar a escala reducida.

## Limitaciones y advertencias

- Veredicto INCONCLUSIVE declarado por el autor: no es una refutacion del paper, sino un resultado no concluyente a escala reducida (35% de los problemas del paper).
- La regla de salida es una reimplementacion desde el texto del paper, sin codigo upstream; puede diferir de la implementacion original.
- La garantia de cobertura conformal exige intercambiabilidad entre calibracion (MATH) y uso (GSM8K); esta condicion no se cumple, por lo que la cobertura nominal no esta garantizada.
- Las tres semillas difieren visiblemente entre si, lo que indica alta varianza en el entrenamiento de las sondas.
- Solo se evaluo un modelo base, una ejecucion y decodificacion greedy en GSM8K; no hay validacion en otros dominios ni en modelos mayores.
- Las palabras senal son inglesas y la deteccion es por palabra completa; el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de falsos positivos de salida: con c=0,70 la precision cae al 52,24%, lo que hace inviable su uso en produccion sin umbrales altos y validacion adicional.
- Licencia MIT: permite uso comercial, pero al ser un artefacto de investigacion sin garantias, no se recomienda su despliegue en produccion sin evaluacion propia.
- El repositorio pesa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/T0X1N/repro-2512.05325-lynx-probe-1.5b
- Space con resultados completos y protocolo preregistrado: https://huggingface.co/spaces/T0X1N/repro-2512.05325-lynx
- Dataset de salidas: https://huggingface.co/datasets/T0X1N/repro-2512.05325-lynx-outputs
- Paper LYNX: https://arxiv.org/abs/2512.05325
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Dataset de calibracion: https://huggingface.co/datasets/EleutherAI/hendrycks_math
