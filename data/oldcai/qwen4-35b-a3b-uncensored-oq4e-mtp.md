# oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario oldcai. Se trata de una variante "abliterated" (sin censura) que conserva la cabeza MTP (multi-token prediction) y el codificador de vision del modelo original, empaquetada en formato MLX para su ejecucion en Macs con Apple silicon mediante el runtime oMLX. No esta desarrollada ni respaldada por el equipo de Qwen.

El modelo base es un transformer de tipo MoE (mixture of experts) con arquitectura denominada `qwen4_moe`, 56.823.261.843 parametros totales segun los pesos safetensors del repositorio y una ventana de contexto que, a juzgar por las pruebas del autor, admite prompts de al menos 102.000 tokens. La cuantizacion oQ4e reduce el peso de descarga a 35,2 GB y permite ejecutarlo con unos 23 GB de memoria unificada cuando se activa la descarga de la tabla n-gram a SSD.

Su relevancia es doble: por un lado demuestra que un MoE de este tamano puede correr en un portatil Apple de gama alta con velocidades de decodificacion superiores a 100 tok/s; por otro, ofrece una version sin rechazos (0 de 16 peticiones danadas rechazadas, segun el autor) manteniendo, siempre segun sus mediciones, el rendimiento del modelo oficial en MMLU-Pro, GSM8K y HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con cabeza MTP y vision encoder |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado con prompts de 102k tokens) |
| Tipos de cuantizacion | oQ4e (4 bits, receta oMLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion de tipo transformer y una cabeza de prediccion multi-token (MTP) que acelera la decodificacion especulativa. Esta version anade, respecto al modelo oficial, una edicion de rango 2 publicada por el autor para eliminar los rechazos (abliteration), aplicada antes de la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO.

La innovacion tecnica principal de este repositorio es la cuantizacion oQ4e combinada con dos optimizaciones del runtime oMLX: la descarga de la tabla n-gram a SSD (SSD N-gram Offload), que libera unos 11 GB de memoria, y Lightning MTP, que activa la cabeza de prediccion multi-token. El autor incluye una carpeta `evidence/` con la trazabilidad de los pesos, reconstruidos a partir de los pesos oficiales BF16 mas la edicion de rango 2.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" configurable (off, low, high).
- Generacion de codigo, validada con HumanEval ejecutado (93,3% en la cuantizacion).
- Razonamiento matematico, con GSM8K del 95,7% con thinking off.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), ya que conserva el vision encoder.
- Decodificacion especulativa mediante la cabeza MTP.
- Comportamiento sin rechazos: 0 de 16 peticiones danadas rechazadas tanto con thinking on como off, segun el autor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac: el modelo cabe en un MacBook Pro con 48 GB o mas de memoria unificada y decodifica a mas de 100 tok/s, lo que permite un asistente conversacional privado sin conexion a servicios en la nube.
- Analisis de documentos largos: con prompts de hasta 102.000 tokens y 29 GB de memoria en ese escenario, puede resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo en local: su 93,3% en HumanEval y los 153-156 tok/s en prompts de codigo lo hacen util para autocompletado y generacion de funciones dentro de un IDE en macOS.
- Investigacion sobre alineacion y seguridad: la version abliterated sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo oficial bajo la misma cuantizacion.
- Procesamiento de imagenes con descripcion textual: al conservar el vision encoder, puede emplearse para captioning, extraccion de datos de capturas o analisis de documentos escaneados.
- Razonamiento matematico asistido: con GSM8K cercano al 96%, es adecuado para tutoria y resolucion paso a paso de problemas, activando el modo thinking cuando se requiera.
- Despliegue de bajo coste en hardware Apple: con descarga de tabla n-gram a SSD, el modelo ocupa 23 GB tras la carga, lo que reduce el coste frente a GPUs dedicadas para prototipos y demos.

## Benchmarks y rendimiento

Mediciones del autor sobre esta cuantizacion exacta, comparadas con la cuantizacion oQ4e oficial del mismo modelo base:

| Benchmark | Oficial oQ4e | Este modelo | Diferencia (IC 95%) |
|---|---|---|---|
| MMLU-Pro (700 preguntas, thinking off) | 80,6% | 81,6% | +1,0 pp [−1,4, +3,4] |
| GSM8K (300, thinking off) | 93,7% | 95,7% | +2,0 pp [+0,4, +3,6] |
| GSM8K (300, reasoning effort low) | 95,0% | 94,7% | −0,3 pp [−1,8, +1,1] |
| HumanEval (164, thinking off, ejecutado) | 92,1% | 93,3% | +1,2 pp [−2,2, +4,6] |

El autor advierte que las diferencias estan dentro del ruido entre ejecuciones y deben interpretarse como "sin cambio" de capacidad. En texto neutro ambos modelos eligen el mismo siguiente token el 76% de las veces.

Rendimiento en un MacBook Pro M5 Max de 128 GB con oMLX 0.8.5:

| Medicion | Resultado |
|---|---|
| Decodificacion, una peticion, thinking off | 108 tok/s (codigo 153-156, prosa 77-109) |
| Decodificacion, una peticion, reasoning high | 74 tok/s |
| Prefill, prompt en frio de 16k-62k tokens | 3,3k-4,4k tok/s |
| 8 peticiones en paralelo, decodificacion total | 251 tok/s |
| Memoria tras la carga | 23 GB |
| Memoria con prompt de 102k tokens | 29 GB |

Tras un minuto de decodificacion continua el equipo limita la frecuencia y la mediana baja a 68 tok/s con thinking off.

## Requisitos de hardware

- Plataforma: Mac con Apple silicon, macOS 15 o superior y oMLX 0.8.5 o posterior. No funciona en GPUs NVIDIA ni AMD.
- Descarga: 35,2 GB de disco libre (unos 36 GB recomendados).
- Memoria: 23 GB tras la carga con SSD N-gram Offload activado; 29 GB con un prompt de 102k tokens; 34 GB si la tabla n-gram se mantiene residente en memoria.
- Memoria unificada recomendada por el autor: 48 GB o mas. Solo se ha probado en un M5 Max de 128 GB.
- En un Mac de 36 GB podria funcionar con offload y prompts cortos, pero el autor no lo ha probado y lo considera ajustado.
- Despliegue: exclusivamente mediante oMLX (app DMG o Homebrew `brew install jundot/omlx/omlx`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion recomendada: Trust Remote Code activado, SSD N-gram Offload, Lightning MTP, temperatura 1.0, top_p 0.95, top_k 20.
- Throughput: 108 tok/s en decodificacion individual y 251 tok/s agregados con 8 peticiones paralelas (M5 Max, 128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,8B totales | no disponible (probado 102k) | apache-2.0 | Apple silicon (MLX) | Sin rechazos, vision y MTP conservados |
| Qwen/Qwen4-35B-A3B (oficial BF16) | 56,8B totales | no disponible | apache-2.0 | NVIDIA/AMD (BF16) | Modelo base con alineacion estandar |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales | no disponible | apache-2.0 | Apple silicon (MLX) | Misma cuantizacion sin edicion de abliteration; referencia de los benchmarks |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: no rechaza peticiones danadas (0 de 16 en la prueba del autor), lo que lo hace inadecuado para aplicaciones de cara al publico sin capas de seguridad adicionales.
- Sesgos: no disponible en la informacion proporcionada; la edicion de abliteration puede alterar el comportamiento en temas sensibles de forma no medida.
- Riesgo de alucinacion: no cuantificado por el autor; aplica el riesgo habitual de los modelos generativos.
- Idiomas soportados: no documentados en el repositorio.
- Contexto maximo: no se especifica la ventana oficial; solo se ha probado con prompts de hasta 102k tokens.
- Restriccion de plataforma: solo funciona en Apple silicon con oMLX; no hay pesos GGUF ni soporte para GPUs NVIDIA o AMD.
- Requiere Trust Remote Code: el tokenizer y el renderizado de chat son codigo Python del repositorio, lo que implica ejecutar codigo de terceros.
- Rendimiento termico: tras un minuto de decodificacion continua el equipo limita la frecuencia (68 tok/s de mediana con thinking off).
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y la trazabilidad de los pesos en la carpeta `evidence/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oldcai/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion oficial de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Releases de oMLX: https://github.com/jundot/omlx/releases/latest
