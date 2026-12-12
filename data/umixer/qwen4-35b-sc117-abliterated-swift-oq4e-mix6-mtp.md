# umixer/Qwen4-35B-SC117-abliterated-swift-oq4e-mix6-mtp

## Resumen

Qwen4-35B-SC117-abliterated-swift-oq4e-mix6-mtp es una cuantizacion comunitaria del modelo Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (image-text-to-text) de 35B parametros totales con 3B activos por token, publicado por el usuario umixer. Sobre el checkpoint base se aplican dos ediciones de pesos simultaneas: la ablacion de la direccion de rechazo SC117 (abliterated) y la reduccion de tokens de pensamiento del proyecto ukisai/Swift-Qwen4-35B-A3B. El resultado se empaqueta en formato MLX con la escalera de cuantizacion oQ4e-mix6 del cuantizador oQ.

El paquete ocupa 43,10 GB en disco (40,12 GiB, 10 shards, 3.260 claves) con un promedio efectivo de 6,065 bits por peso en el checkpoint completo y 5,377 bits por peso en el backbone de lenguaje. La escalera combina expertos enrutados en 4 bits con grupo de 64 en las capas 6 a 33, bordes y backbone en 6 bits, esqueleto en 8 bits, n-gram en 6 bits con grupo de 32 y un drafter MTP con la edicion Swift. El safetensors declara 56.823.261.843 parametros reales.

Su relevancia es doble: por un lado demuestra una tecnica de cuantizacion mixta por capas que mantiene el tamano en disco identico al del paquete base (delta de 0 MiB) mientras reduce los tokens generados; por otro, es un ejemplo de modificacion de comportamiento (eliminacion de rechazos) sobre un modelo multimodal grande. Requiere el runtime oMLX 0.8.5 o superior y Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), vision-language, con drafter MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el nombre del modelo base, Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e-mix6: 4 bits/g64 en expertos enrutados (L6-33), 6 bits en bordes y backbone, 8 bits en esqueleto, 6 bits/g32 en n-gram; promedio 6,065 bits/peso (5,377 en backbone de lenguaje) |
| Idiomas soportados | no disponible (la model card no los enumera; incluye un ajuste opcional para forzar salida en chino tradicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 43,10 GB / 40,12 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades de vision y lenguaje, identificado en la libreria como qwen4_moe y en el pipeline como image-text-to-text. La variante aqui descrita no reentrena el modelo: parte del checkpoint Qwen/Qwen4-35B-A3B y aplica dos ediciones de pesos. La primera es la ablacion de la direccion de rechazo derivada de los vectores del proyecto SC117 (modelo abliterated). La segunda es la reduccion de tokens de pensamiento de ukisai/Swift-Qwen4-35B-A3B, cuyo delta de pesos (ΔW) se lee del GGUF Q8_K_XL de Swift frente al UD-Q8_K_XL de unsloth.

La cuantizacion se realiza con el cuantizador oQ del proyecto jundot/omlx, que asigna precision distinta por tipo de tensor: los expertos enrutados de las capas intermedias van en 4 bits con grupo de 64, los bordes y el backbone en 6 bits, el esqueleto en 8 bits y el n-gram en 6 bits con grupo de 32. Se reencuantizaron 89 grupos de claves sobre sus escaleras originales, manteniendo el tamano en disco identico al del paquete base. El modelo incluye un drafter MTP (multi-token prediction) con la edicion Swift, usado como ruta de decodificacion especulativa en las pruebas.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entrada de imagen y texto (pipeline image-text-to-text) y produce texto.
- Modo de pensamiento (thinking): la model card menciona thinking on y un esfuerzo de razonamiento configurable (xhigh en las pruebas), con etiquetas think en la generacion.
- Reduccion de tokens de razonamiento: la edicion Swift reduce el numero de tokens generados en tareas de codigo y razonamiento.
- Generacion de codigo: evaluado en MBPP con 41/43 respuestas correctas.
- Comportamiento sin rechazos: la ablacion SC117 elimina la direccion de rechazo, lo que reduce las negativas del modelo.
- Salida opcional en chino tradicional: incluye generation_config-zh.json con una lista de 27.663 tokens suprimidos para bloquear caracteres de chino simplificado y otros no zh-TW.
- Tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion mixta: sirve para estudiar como una escalera de precision variable por capas (4/6/8 bits) afecta a la calidad y al numero de tokens generados frente al paquete base, con el mismo tamano en disco.
- Generacion de codigo en local sobre Apple Silicon: con MBPP a 41/43 y un runtime MLX, es adecuado para asistentes de codigo en estaciones de trabajo con chip M-series y memoria unificada amplia.
- Investigacion sobre reduccion de tokens de razonamiento: permite medir el efecto de la edicion Swift comparando la ruta MTP frente al drafter DFlash en tareas de codigo corto.
- Estudio de alineacion y seguridad: la ablacion de rechazo lo convierte en objeto de analisis para investigar como se comporta un modelo multimodal sin la direccion de rechazo y que riesgos introduce.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede usarse para extraer y razonar sobre contenido visual combinado con instrucciones textuales.
- Despliegue en local con MLX: integrable mediante la API de omlx (load) en entornos macOS con memoria unificada suficiente (la prueba se hizo en un M5 Max de 128 GB).
- Ajuste de salida en chino tradicional: el generation_config-zh.json permite forzar variantes regionales de escritura en aplicaciones de edicion o publicacion.

## Benchmarks y rendimiento

La model card reporta una comparacion A/B en MBPP (exam 20261024-63218, n=43, esfuerzo xhigh, thinking on, tope de 8.192 tokens por pregunta) sobre oMLX en un Apple M5 Max de 128 GB:

| Metrica | SC117-abliterated-swift-oq4e-mix6 | SC117-abliterated-oq4e-mix6 |
|---|---|---|
| Correctas | 41 / 43 | 41 / 43 |
| Tokens generados (suma) | 35.443 | 38.544 |
| Media / mediana por pregunta | 806 / 224 | 896 / 285 |
| Preguntas en el tope de 8.192 | 2 | 2 |
| Tiempo de pared | 203,5 s | 227,2 s |

Hallazgos declarados: reduccion del 8,1 % en tokens generados con la misma puntuacion, mediana un 21,4 % menor y mismas dos preguntas limitadas por el tope. La reduccion de pensamiento reportada por el autor (mediana -54,2 % en Terminal-Bench 2.1) se mide aqui en aproximadamente dos quintos de esa cifra. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Memoria: el paquete pesa 43,10 GB; la inferencia requiere al menos esa cantidad de memoria unificada o VRAM, mas overhead de runtime. La prueba oficial se ejecuto en un Apple M5 Max con 128 GB.
- GPU: al ser formato MLX, esta pensado para Apple Silicon (M-series). No hay datos de ejecucion en A100, H100 ni RTX 4090 en la informacion disponible.
- Consumer GPU: no se confirma compatibilidad con GPU de consumo NVIDIA; el runtime indicado es oMLX, no llama.cpp ni vLLM.
- Despliegue: oMLX 0.8.5 o superior, con qwen4_moe y Trust Remote Code activado. No hay soporte documentado para vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: en la prueba MBPP, 203,5 s de tiempo de pared para 43 preguntas con 35.443 tokens generados; no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP (n=43) | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (swift-oq4e-mix6-mtp) | 56,8B declarados / 3B activos | no disponible | 41/43, 35.443 tokens | Apache 2.0 | MLX safetensors |
| umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp | mismo base | no disponible | 41/43, 38.544 tokens | Apache 2.0 | MLX safetensors |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | safetensors |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | no disponible | GGUF |

La comparativa se limita a la familia del propio modelo base; no se dispone de datos de benchmarks de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazo elimina la direccion de rechazo del modelo, lo que puede producir respuestas ante solicitudes que el modelo original rechazaria; no es apto para despliegues sin moderacion externa.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita.
- Dependencia de un runtime especifico (oMLX 0.8.5+) y del formato MLX; no es portable directamente a ecosistemas CUDA.
- Los datos de rendimiento provienen de una unica prueba A/B con n=43 en MBPP, muestra pequena y no representativa de otras tareas.
- La reduccion de tokens de pensamiento medida (8,1 %) es menor que la reportada por el autor del ajuste Swift en Terminal-Bench 2.1; no extrapolar.
- El ajuste de chino tradicional suprime 27.663 tokens, lo que puede degradar la calidad en otros idiomas o contextos que requieran esos caracteres.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del modelo Qwen4-35B-A3B y de los pesos derivados (SC117, Swift) para uso comercial.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; estos datos deben validarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umixer/Qwen4-35B-SC117-abliterated-swift-oq4e-mix6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete base del autor: https://huggingface.co/umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp
- Ajuste Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- GGUF de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fuente de los vectores de ablacion: https://huggingface.co/SC117
- Runtime y cuantizador oMLX: https://github.com/jundot/omlx
- Packs de cuantizacion mlx-community: https://huggingface.co/mlx-community
- Fuente de la tecnica zh-TW: https://huggingface.co/KaedeTai/Qwen3.8-Flash-Next-Uncensored-oQ4e-mtp-zhTW
