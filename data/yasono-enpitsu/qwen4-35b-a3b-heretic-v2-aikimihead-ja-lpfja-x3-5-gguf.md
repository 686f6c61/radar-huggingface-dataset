# yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF es una derivacion no oficial del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario yasono-enpitsu en formato GGUF. El objetivo declarado es doble: reducir la tasa de rechazos (comportamiento "uncensored") y disminuir la mezcla de palabras en ingles y chino dentro de respuestas en japones. Se distribuye como un unico archivo de pesos cuantizados UD-Q4_K_XL acompanado de un segundo archivo de tablas y un proyector multimodal opcional.

Tecnicamente es un ensamblaje de cuatro artefactos publicados bajo Apache-2.0: la base Heretic-v2 sin censura de OS-Software, la cabeza de salida japonesa de Aikimi, el parche de vocabulario japones de mattyatea y una LoRA de correccion multilingue de LPFchan ampliada a factor 3.5. El resultado se empaqueta sobre la cuantizacion UD-Q4_K_XL de Unsloth. No hay entrenamiento desde cero ni ajuste supervisado propio: es una sustitucion y escalado de tensores concretos.

La relevancia es acotada y practica: para desarrolladores que necesitan un modelo Qwen4 en japones con menos fugas de otros idiomas y menos negativas, en un unico GGUF listo para llama.cpp u Ollama. El autor advierte explicitamente de que es una modificacion personal sin respaldo de los autores originales y de que los resultados deben verificarse antes de usarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen4 con mezcla de expertos (MoE), segun el modelo base Qwen4-35B-A3B; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 35B nominales segun el nombre del modelo base; el campo safetensors del repo indica 446.571.248 (no coherente con el nombre, probablemente recuento parcial) |
| Parametros activos | A3B segun el nombre del modelo base (aproximadamente 3B activos); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica cuantizacion publicada en este repo); proyector multimodal en BF16 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos divididos: 00001-of-00002 y 00002-of-00002) mas mmproj-BF16.gguf opcional |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B original, un transformer con mezcla de expertos segun la nomenclatura A3B del nombre. No se dispone en la informacion proporcionada de detalles sobre numero de capas, dimension oculta, numero de expertos, atencion (completa o lineal) ni estrategia de decodificacion. El autor no aporta ficha arquitectonica propia.

El proceso de construccion no implica entrenamiento. Se compone de cuatro pasos documentados: primero se toma la cuantizacion UD-Q4_K_XL de OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF, que ya incorpora modificaciones en capas intermedias para reducir rechazos; segundo, se sustituyen los cuatro tensores de la cabeza de salida por los de Aikimi/Qwen4-35B-A3B-JP-GGUF, orientados a japones; tercero, se aplica el script patch_qwen4_ja.py de mattyatea para impedir la seleccion de kanjis fuera de JIS, hangul y palabras funcionales chinas; cuarto, se integra en la cabeza de salida la componente de la LoRA LPFchan v2.0 que penaliza palabras en ingles en contexto japones, escalada a factor 3.5. El segundo archivo GGUF (tablas n-gram/PLE) y el mmproj se copian sin cambios de la publicacion de Unsloth.

## Capacidades

- Generacion de texto en japones e ingles, con supuesta reduccion de mezcla de ingles y chino en respuestas japonesas respecto al modelo base.
- Razonamiento con modo de pensamiento (el autor indica que las evaluaciones se hicieron "con pensamiento activado"), aunque no se detalla el mecanismo.
- Capacidad multimodal de imagen, heredada del modelo base y habilitada mediante el archivo mmproj-BF16.gguf opcional.
- Menor tasa de rechazo que el modelo original, por la base Heretic-v2 y por la sustitucion de la cabeza de salida.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; probablemente heredado del modelo base, pero sin verificacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Multilingue limitado a japones e ingles de forma declarada; el resto de idiomas no se ha evaluado.

## Casos de uso

- Generacion de contenido en japones para publicaciones o documentacion: el parche de vocabulario y la cabeza japonesa reducen la aparicion de caracteres chinos y hangul no deseados, lo que disminuye la correccion manual en textos largos.
- Asistentes conversacionales en japones con menor tasa de rechazo: util en escenarios de ficcion, role-play o redaccion creativa donde el modelo base tiende a negarse; el autor advierte de que las salidas deben revisarse.
- Traduccion y reescritura ingles-japones: la LoRA escalada a 3.5 penaliza el uso de palabras inglesas en contexto japones, lo que puede mejorar la naturalidad de la salida si se valida por muestreo.
- Procesamiento por lotes en local con llama.cpp u Ollama: al ser un GGUF UD-Q4_K_XL de unos 24,7 GB para el primer archivo, cabe en GPUs de consumo con 24 GB o mas y permite despliegues sin infraestructura en la nube.
- Analisis de imagenes con texto en japones: usando el mmproj-BF16, se puede emplear para descripcion de imagenes o extraccion de texto en japones, aunque el autor no ha evaluado la comprension de imagen.
- Evaluacion comparativa de tecnicas de mitigacion de fugas linguisticas: sirve como referencia practica de como afectan la sustitucion de cabeza y el escalado de LoRA a la mezcla de idiomas en un modelo MoE.
- Prototipado de aplicaciones de investigación en PLN japones: con las limitaciones de licencia y la advertencia de no usar en produccion sin validacion.

## Benchmarks y rendimiento

El autor publica dos mediciones propias, con modo de pensamiento activado, 100 preguntas por tarea, sobre Strata 0.2.28 y una RTX 5090. No se aportan comparaciones con el modelo base ni con alternativas.

| Tarea | Resultado |
|---|---|
| JCommonsenseQA | 96 / 100 |
| MGSM (japones) | 91 / 100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El autor indica que no ha medido suficientemente contexto largo, comprension de imagen ni idiomas distintos de japones e ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el primer archivo GGUF pesa 24,7 GB; con overhead de contexto y cache KV, se recomienda al menos 28-32 GB de VRAM para contexto moderado. El segundo archivo y el mmproj anaden espacio adicional.
- GPU recomendadas: RTX 5090 (usada por el autor), RTX 4090 (24 GB, ajustada), A100 40 GB, H100 80 GB. Para contexto largo, preferir 40 GB o mas.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 5090 con cuantizacion Q4_K_XL y contexto contenido; en GPUs de 16 GB no cabe sin offload a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; requeririan conversion a safetensors, no disponible en este repo.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (yasono-enpitsu) | 35B nominales, ~3B activos (MoE) | no disponible | Apache-2.0 | GGUF UD-Q4_K_XL | Derivacion japonesa sin censura, sin benchmarks estandar |
| Qwen/Qwen4-35B-A3B | 35B nominales, ~3B activos | no disponible | Apache-2.0 | safetensors y GGUF (via Unsloth) | Modelo base oficial; mas rechazos y mas mezcla de idiomas en japones |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF | 35B nominales | no disponible | Apache-2.0 | GGUF | Base sin censura, sin ajuste japones |
| Aikimi/Qwen4-35B-A3B-JP-GGUF | 35B nominales | no disponible | Apache-2.0 | GGUF | Enfoque japones, sin la capa Heretic ni la LoRA escalada |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el autor advierte de que rechaza menos que el original; las salidas deben tratarse como no confiables y verificarse antes de cualquier uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modo de pensamiento activado no garantiza correccion.
- Mezcla de idiomas reducida pero no eliminada: el propio autor indica que la mezcla disminuye pero no desaparece.
- Contexto largo, comprension de imagen e idiomas distintos de japones e ingles no han sido evaluados suficientemente.
- El campo safetensors del repo (446.571.248 parametros) no es coherente con el nombre del modelo (35B); puede tratarse de un recuento parcial o erroneo, lo que impide confirmar el tamano real.
- Licencia Apache-2.0, pero los datos de entrenamiento de la cabeza japonesa de Aikimi incluyen JaQuAD (CC BY-SA 3.0, derivado de Wikipedia japonesa); revisar las obligaciones de atribucion en notices/NOTICE-Aikimi.txt antes de uso comercial.
- Modelo no oficial: no esta respaldado por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan; sin garantias de ningun tipo.
- Sin soporte confirmado de tool calling ni de flujos de agente; no verificado en la informacion disponible.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Base sin censura: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Cabeza japonesa: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche de vocabulario japones: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Aviso de atribucion de Aikimi: notices/NOTICE-Aikimi.txt (incluido en el repo)
- Aviso legal del modelo: NOTICE (incluido en el repo)
