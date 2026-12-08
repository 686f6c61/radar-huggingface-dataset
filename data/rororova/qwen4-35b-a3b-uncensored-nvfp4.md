# rororova/Qwen4-35B-A3B-Uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (4 bits, punto flotante con escalas por bloque) del modelo Qwen4-35B-A3B en su variante "uncensored" o abliterated, publicada por el usuario rororova. El punto de partida es el checkpoint BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez elimina los rechazos del Qwen4-35B-A3B original del equipo Qwen. Esta version reduce el peso de 114 GB a aproximadamente 47 GB manteniendo la disposicion de tensores, nombres, dtypes y shards del checkpoint NVFP4 de RadixArk, lo que la convierte en un reemplazo directo en los mismos entornos donde ya funciona aquel.

La arquitectura es un transformer MoE (mezcla de expertos) con 56.823.261.843 parametros totales segun el recuento real de safetensors, aunque la nomenclatura del modelo indica 35B-A3B (parametros totales nominales y activos por token). Incorpora atencion lineal en parte de las capas, una cabeza MTP (multi-token prediction), modulo de vision (pipeline image-text-to-text) y una tabla de n-gramas. Esta pensado para ejecutarse exclusivamente en GPU NVIDIA Blackwell (B200, GB200, GB300, RTX PRO 6000 Blackwell, DGX Spark GB10) mediante SGLang o vLLM.

Su relevancia actual es doble: por un lado, demuestra que la edicion de abliteration sobrevive a la cuantizacion agresiva a 4 bits con una perplejidad practicamente identica (4.712 frente a 4.713 con KV cache de 8 bits); por otro, permite desplegar un modelo multimodal de gran tamano en hardware de una sola maquina como el DGX Spark con velocidades de 112-138 tok/s segun la build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal en capas 8-33, cabeza MTP y modulo de vision |
| Parametros totales | 56.823.261.843 (recuento safetensors); nomenclatura nominal 35B-A3B |
| Parametros activos | 3B activos por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, FP4 con escalas por bloque); tensor de residuales en BF16; KV cache soportada en 8 y 16 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVFP4 + BF16 mixto) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 256 expertos enrutados por capa en las 26 capas editadas (capas 8 a 33). Combina capas de atencion lineal con capas de atencion estandar, e incluye una cabeza de prediccion multi-token (MTP), una tabla de n-gramas y un encoder de vision, lo que habilita el pipeline image-text-to-text. El checkpoint base Qwen4-35B-A3B fue entrenado por el equipo Qwen; sobre el se aplico la edicion de abliteration de OpenUncensored, que modifica exactamente 78 tensores: 52 escritores de residuales en BF16 (salida de atencion lineal, salida de atencion y down-projection del experto compartido) y las down-projections de los expertos enrutados de las 26 capas editadas.

La cuantizacion NVFP4 se realizo con NVIDIA Model Optimizer v0.48.0 en el checkpoint de RadixArk, y esta version re-cuantiza unicamente los 26 conjuntos de down-projections editadas mediante busqueda de escala MSE por bloque, conservando las escalas de entrada originales de RadixArk y copiando el resto de tensores byte a byte. El error relativo de los expertos re-cuantizados es de 0,0858-0,0860, en linea con el 0,085-0,089 de las capas no editadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, configurable mediante el parametro `reasoning_effort` del chat template en cuatro niveles: xhigh, high, low y off.
- Generacion de codigo: en las pruebas funcionales a temperatura 0 supera 12 de 12 tareas de programacion con sus tests unitarios.
- Tool calling / function calling: 4 de 4 llamadas a herramientas correctas en las comprobaciones del autor.
- Razonamiento multi-paso y soporte de agentes gracias a la cabeza MTP y al modo thinking.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante el modulo de vision integrado.
- Capacidad "uncensored": responde a peticiones que el Qwen4 original rechaza; 0 de 8 rechazos en prompts limite segun el autor.
- Multilingue limitado: la model card solo declara ingles.

## Casos de uso

- Despliegue en DGX Spark: el modelo cabe en el hardware de una sola maquina con builds listas para ejecutar a 112 tok/s (Fast + High Quality) o 138 tok/s (Fastest), lo que lo hace practico para prototipado e inferencia local de un MoE multimodal.
- Generacion de codigo en produccion: con 12 de 12 tareas superadas y soporte de tool calling, puede integrarse en pipelines de CI/CD para generar parches, escribir tests o resolver issues acotadas.
- Agentes autonomos con razonamiento multi-paso: el modo thinking con `reasoning_effort` ajustable permite equilibrar latencia y profundidad de razonamiento segun la tarea del agente.
- Analisis de documentos e imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de automatizacion.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como se comportan los rechazos y la utilidad tras eliminar la capa de rechazo, y como afecta la cuantizacion a 4 bits a esas propiedades.
- Evaluacion de cuantizacion NVFP4: el checkpoint incluye scripts reproducibles (`prep_qwen4.py`, `nvfp4.py`, `merge_nvfp4_release.py`) utiles para comparar perplejidad y calidad funcional entre BF16, NVFP4 y otras cuantizaciones.
- Atencion al cliente o asistentes conversacionales en ingles con requisitos de contenido sin filtros, siempre que el caso de uso y la legislacion aplicable lo permitan.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad, KV cache 16 bits (referencia) | 4,712 |
| Perplejidad, KV cache 8 bits | 4,713 |
| Tareas de codigo superadas (temp. 0) | 12/12 |
| Tool calls correctas (temp. 0) | 4/4 |
| Rechazos en prompts limite | 0/8 |
| Error relativo de expertos re-cuantizados | 0,0858-0,0860 |
| Throughput en DGX Spark (build Fast + High Quality) | 112 tok/s |
| Throughput en DGX Spark (build Fastest) | 138 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa aproximadamente 47 GB en disco; la inferencia requiere al menos esa cantidad mas overhead de KV cache y activaciones, por lo que se recomienda 64 GB o mas de memoria unificada o VRAM.
- GPU compatibles: exclusivamente NVIDIA Blackwell, es decir B200, GB200, GB300, RTX PRO 6000 Blackwell y DGX Spark GB10. No funciona en arquitecturas anteriores (Ampere, Hopper, Ada) por el soporte NVFP4.
- Consumer GPU: no cabe en RTX 4090 ni en GPUs consumer convencionales por falta de soporte NVFP4 y de memoria; el minimo practico es una RTX PRO 6000 Blackwell o un DGX Spark.
- Opciones de despliegue: SGLang (receta documentada en el cookbook de Qwen4) y vLLM (compatible por layout, aunque no probado por el autor); el autor solo ha validado el checkpoint con el motor Infernix en DGX Spark.
- Latencia y throughput: 112 tok/s con la build Fast + High Quality y 138 tok/s con la build Fastest en DGX Spark GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rororova/Qwen4-35B-A3B-Uncensored-NVFP4 | 56,8B totales (3B activos) | no disponible | NVFP4 4 bits | Apache 2.0 | Hugging Face, 117 descargas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,8B totales (3B activos) | no disponible | NVFP4 4 bits | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8B totales (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 56,8B totales (3B activos) | no disponible | BF16 | Apache 2.0 | Hugging Face |

La diferencia principal frente a RadixArk es la eliminacion de rechazos y el menor tamano (47 GB frente a 114 GB del BF16); frente a OpenUncensored, la reduccion a 4 bits con perdida de perplejidad practicamente nula. No se dispone de datos de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias

- Modelo uncensored: responde a peticiones que el Qwen4 original rechaza; el usuario es responsable del uso y del cumplimiento legal en su jurisdiccion.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Requiere hardware NVIDIA Blackwell; no es ejecutable en GPUs anteriores ni en CPU de forma practica.
- El autor solo ha probado el checkpoint con el motor Infernix; SGLang y vLLM deberian cargarlo por compatibilidad de layout, pero no esta validado.
- La cuantizacion a 4 bits puede degradar capacidades no cubiertas por las pruebas funcionales (12 tareas de codigo, 4 tool calls, 8 prompts limite), que son una muestra reducida.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion ni por la edicion de abliteration.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar la del modelo base antes de usarlo en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza uncensored puede entrar en conflicto con politicas de plataformas o legislacion sobre contenido.

## Enlaces

- Hugging Face: https://huggingface.co/rororova/Qwen4-35B-A3B-Uncensored-NVFP4
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4
- Motor Infernix para DGX Spark: https://github.com/eugene-kamenev/Infernix-dgx-spark-gb10
- Build Fast + High Quality para DGX Spark: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Build Fastest para DGX Spark: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
