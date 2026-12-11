# ZeroByte-ai/Qwen3.5-4B-antislop-es

## Resumen

Qwen3.5-4B-antislop-es es un ajuste fino del modelo Qwen/Qwen3.5-4B de Alibaba, publicado por el desarrollador independiente ZeroByte-ai. Su objetivo es concreto y acotado: reducir el "slop" o prosa de relleno generica que los modelos de lenguaje producen al escribir ficcion en castellano, sin degradar el resto de capacidades del modelo base. El ajuste elimina muletillas recurrentes ("un escalofrio le recorrio la espalda", "eterno", "temblaba", "el aire olia a ozono"), la construccion "no era X, sino Y" y la tendencia a repetir nombres de personaje como Elena o Kael.

El modelo conserva la arquitectura y el contexto del Qwen3.5-4B original (4.659.865.088 parametros segun los pesos en safetensors) y mantiene la torre de vision intacta: el entrenamiento solo toco el modelo de lenguaje. Se distribuye como modelo completo en bf16, como adaptador LoRA de aproximadamente 85 MB y como GGUF en el repositorio hermano, lo que facilita su despliegue tanto en servidores como en hardware de consumo.

Su relevancia actual es metodologica: demuestra que con DPO sobre pares minimos y un termino SFT, entrenado con QLoRA en una sola GPU de 16 GB, se puede corregir un sesgo estilistico medible sin destruir la fluidez. La model card reporta que la tasa de cliches de la lista de entrenamiento baja de 1,39 a 0,29 por relato y la construccion "no era X, sino Y" desaparece por completo (0,97 a 0,00), mientras la sorpresa del modelo original leyendo las salidas apenas cambia (1,11 a 1,14 nats/token).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; ajuste DPO + SFT sobre el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (modelo completo); GGUF Q8_0, Q5_K_M y Q4_K_M en repositorio hermano |
| Idiomas soportados | Espanol (declarado en la model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo completo), adaptador LoRA (~85 MB), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con pipeline image-text-to-text que procesa imagenes y texto. El ajuste se realizo exclusivamente sobre el modelo de lenguaje: la torre de vision no fue modificada, por lo que las capacidades visuales son identicas a las del modelo base. El entrenamiento combino DPO sobre pares minimos con un termino SFT, ejecutado con QLoRA en una unica GPU de 16 GB.

El proceso de construccion es notable por su economia de medios. El propio Qwen3.5-4B genero 4.800 relatos (6 por prompt, a partir de 800 prompts de escritura traducidos al castellano). A partir de ahi se construyeron pares minimos donde el relato rechazado es una variante con cliches inyectados. La evaluacion se hizo con 200 relatos generados desde 100 prompts no vistos en entrenamiento, con muestreo fijo (temperatura 0.9, top-p 0.95, top-k 20) y thinking desactivado. El conjunto de cliches se dividio en entrenados y retenidos (held-out) para medir si el modelo aprendio a esquivar una lista concreta o a variar el estilo de forma mas general.

## Capacidades

- Generacion de texto y ficcion en castellano con estilo por defecto menos formulaico.
- Razonamiento, aritmetica, logica y resumenes practicamente identicos al modelo base segun las pruebas deterministas del autor.
- Generacion de codigo y traduccion, heredadas del Qwen3.5-4B original.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con la torre de vision sin modificar.
- Modo thinking (etiquetas think) disponible y con comportamiento equivalente al original en longitud de respuesta.
- Escritura de prosa recargada bajo peticion explicita: el cambio afecta al estilo por defecto, no a la capacidad.
- Uso correcto de "sino" en contextos gramaticales (completa "no solo... sino tambien" y corrige "si no" a "sino").
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ficcion y relato corto en castellano: es el caso disenado. Con thinking desactivado y el muestreo recomendado (temperatura 0.9, top-p 0.95, top-k 20) produce textos con una media de 0,29 cliches por relato frente a 1,39 del original, lo que reduce la edicion posterior.
- Escritura de dialogos y guiones: la eliminacion de la construccion "no era X, sino Y" y de nombres repetidos evita patrones reconocibles que delatan texto generado.
- Correccion y reescritura estilistica: el modelo conserva el conocimiento gramatical del "sino", por lo que puede usarse para revisar usos incorrectos sin caer en el tic al escribir libremente.
- Despliegue local en hardware de consumo: con los GGUF Q4_K_M (repositorio hermano) cabe en GPU de gama media y mantiene el efecto antislop (0,28 cliches por relato en Q4_K_M).
- Prototipado de asistentes de escritura en espanol: el adaptador LoRA de ~85 MB permite experimentar sobre Qwen3.5-4B sin descargar el modelo completo.
- Tareas multimodales basicas: al conservar la torre de vision, sirve para describir imagenes o responder preguntas sobre ellas, aunque el ajuste no se evaluo en ese dominio.
- Investigacion sobre alineacion estilistica: los pares minimos y los informes del repositorio de GitHub sirven como referencia reproducible para experimentos de DPO con presupuesto reducido.

## Benchmarks y rendimiento

Evaluacion del autor sobre 200 relatos generados desde 100 prompts no vistos en entrenamiento, con muestreo identico para ambos modelos (temperatura 0.9, top-p 0.95, top-k 20, thinking desactivado):

| Metrica | Qwen3.5-4B | antislop-es |
|---|---|---|
| Cliches de la lista de entrenamiento por relato | 1,39 ± 0,11 | 0,29 ± 0,05 |
| Relatos sin ninguno de esos cliches | 25 % | 77 % |
| Cliches held-out (lista no entrenada) por relato | 0,22 ± 0,04 | 0,22 ± 0,04 |
| "No era X, sino Y" por relato | 0,97 ± 0,09 | 0,00 |
| Relatos con nombres de la lista entrenada (Elena, Kael, Elias, Leo...) | 34 % | 3 % |
| Relatos con nombres held-out (Thorne, Arthur, Aris...) | 7 % | 4 % |
| Fluidez: tokens que el original no habria escrito (fuera de su top-20) | 0,03 % | 0,16 % |
| Fluidez: sorpresa del original al leer (nats/token) | 1,11 | 1,14 |
| Relatos con bucles o demasiado cortos | 9 de 200 | 3 de 200 |
| Longitud media (tokens) | 1.028 | 958 |

En el GGUF Q4_K_M el autor reporta 0,28 cliches por relato frente a 1,09 del Q4 del original, y cero ocurrencias de "no era X, sino Y". No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,4 GB de pesos mas overhead de activaciones; una GPU de 16 GB es suficiente (el autor entreno con QLoRA en una de 16 GB).
- VRAM estimada en GGUF Q8_0: en torno a 5-6 GB; Q5_K_M: 3,5-4 GB; Q4_K_M: 3-3,5 GB.
- GPU recomendadas para bf16: A100, H100, L40S o RTX 4090; para cuantizaciones GGUF basta una RTX 3060 de 12 GB o similar.
- Cabe en GPU de consumo: si, con los GGUF del repositorio hermano y tambien en bf16 en tarjetas de 16 GB o mas.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama y LM Studio mediante GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroByte-ai/Qwen3.5-4B-antislop-es | 4,66 B | no disponible | Antislop en espanol (DPO + SFT) | Apache 2.0 | HF, GGUF, LoRA |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no disponible | Modelo multimodal generalista | Apache 2.0 | HF |
| ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es | 4,66 B | no disponible | Antislop sobre modelo decensurado | no disponible | HF (hermano) |

El modelo heretico hermano aplica el mismo tratamiento antislop sobre una variante decensurada, pensada para ficcion oscura sin rechazos innecesarios. Frente al base, la diferencia medible esta en la tasa de cliches y en la eliminacion del tic "no era X, sino Y", con un coste minimo de fluidez (0,16 % de tokens anomalos frente a 0,03 %).

## Limitaciones y advertencias

- Los cliches held-out no mejoran: la tasa se mantiene en 0,22 por relato, lo que sugiere que el modelo aprende a evitar la lista concreta mas que a diversificar el estilo de forma general.
- La fluidez se degrada ligeramente: el 0,16 % de tokens que el original no habria escrito equivale a 1 de cada 600, aceptable pero no nulo.
- La longitud media de los relatos baja de 1.028 a 958 tokens y se observan menos bucles (3 de 200 frente a 9 de 200), aunque el efecto sobre textos largos no esta documentado.
- El ajuste solo toca el modelo de lenguaje: las capacidades de vision no fueron evaluadas tras el entrenamiento.
- El autor no reporta evaluaciones estandar (MMLU, HumanEval, GSM8K), por lo que el impacto en tareas no creativas se basa en pruebas deterministas cualitativas.
- El modelo esta orientado al espanol; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B hereda los del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Para produccion, fijar thinking desactivado y el muestreo recomendado; otros ajustes pueden alterar el efecto antislop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es
- GGUF: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-antislop-es-GGUF
- Modelo hermano heretico: https://huggingface.co/ZeroByte-ai/Qwen3.5-4B-heretic-antislop-es
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Codigo, datos e historial de intentos: https://github.com/aitorp99/LLMs_modifications
- Informes de evaluacion: https://github.com/aitorp99/LLMs_modifications/tree/main/results
