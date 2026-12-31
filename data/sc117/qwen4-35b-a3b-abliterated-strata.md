# SC117/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una variante de baja tasa de rechazo (*abliterated*) del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario SC117. La modificacion consiste en alterar de forma selectiva un subconjunto de pesos para reducir los rechazos del modelo, manteniendo en la medida de lo posible las capacidades originales del modelo base. El resultado se distribuye como packs de cuantizacion en formato GGUF bajo la nomenclatura propia del autor ("Strata", con generaciones v1.2 y v3, y un perfil q4-lite).

El modelo base es un transformer de tipo mixture-of-experts (MoE) con vision (pipeline `image-text-to-text`), etiquetado por el autor con soporte de razonamiento, contexto largo y MTP (multi-token prediction). Los metadatos del Hub indican 20.480.395.008 parametros en los ficheros de pesos, aunque el nombre del repositorio y los tags hacen referencia a una arquitectura "35B-A3B" (35B totales y 3B activos segun la convencion de nombres de Qwen); esta discrepancia entre el nombre comercial y el conteo real de parametros de los pesos publicados debe tenerse en cuenta al dimensionar hardware.

Su relevancia practica radica en tres factores: una licencia Apache 2.0 con uso comercial permitido, un volumen de descargas muy alto (1.330.686 descargas y 881 likes en el momento de la consulta) y una familia de cuantizaciones GGUF orientada a ejecucion local. El caso de uso declarado por el autor incluye *red-teaming* y entornos donde se necesita que el modelo no bloquee peticiones legitimas de analisis de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con capacidad de vision; etiquetado por el autor como "moe" y "image-text-to-text" |
| Parametros totales | 20.480.395.008 segun los metadatos de pesos del Hub; el nombre del repositorio indica "35B-A3B" (dato no coincidente, no aclarado en la model card) |
| Parametros activos | 3B segun la convencion del nombre "A3B" (no confirmado en la model card) |
| Longitud de contexto | no disponible (el autor etiqueta el modelo como "long-context", sin cifra concreta) |
| Tipos de cuantizacion | GGUF en packs propios del autor: Strata v1.2 y v3, perfil q4-lite; existen variantes adicionales UD, GSQ-RCO y Basalt |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 122,2 GB con multiples packs) |

## Arquitectura y entrenamiento

El modelo es una modificacion post-entrenamiento del Qwen4-35B-A3B: no se entrena desde cero, sino que se aplica una *abliteration* (modificacion dirigida de pesos) sobre el modelo base para disminuir la frecuencia de respuestas de rechazo. El autor describe el proceso como "modificar con precision un subconjunto de pesos para reducir rechazos preservando al maximo la capacidad original" y menciona la tecnica "tensor-transplant" en los tags. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO; el modelo base hereda los datos de entrenamiento de Qwen, que no se detallan aqui.

Los tags indican el uso de MTP (multi-token prediction), una tecnica de decodificacion especulativa que predice varios tokens por paso para aumentar el throughput, y de razonamiento con "etiquetas think". La familia Strata se organiza en generaciones (v1.2 y v3, con un perfil "Balanced-v3" que el autor presenta como opcion recomendada frente a packs legacy mas pequenos o antiguos). Tampoco se documenta la metodologia exacta de cuantizacion de cada pack, mas alla de la nomenclatura q4-lite y de las variantes UD y GSQ-RCO.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta etiquetado con "reasoning" y emplea etiquetas think para modos de razonamiento explicito.
- Comprension de imagenes: pipeline `image-text-to-text`; el modelo acepta entradas de texto e imagen.
- Codigo y matematicas: capacidad heredada del modelo base Qwen4-35B-A3B, sin datos cuantitativos publicados en la informacion disponible.
- Contexto largo: etiquetado como "long-context", aunque sin longitud maxima documentada.
- Multilingue limitado: solo ingles y chino declarados en la model card; no se garantiza castellano.
- Reduccion de rechazos: el objetivo declarado es disminuir respuestas de rechazo, lo que resulta util para red-teaming y para evaluacion de seguridad.
- Prediccion multi-token (MTP): orientada a acelerar la decodificacion.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el tag "reasoning" sugiere algun soporte en ese sentido.
- Capacidades de audio: no disponibles.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo esta disenado con una tasa de rechazo reducida, lo que permite generar intentos adversarios, prompts maliciosos y casos límite para entrenar clasificadores de seguridad o auditar un sistema antes de desplegarlo.
- Ejecucion local en equipos de un solo operador: los packs GGUF (incluido q4-lite) permiten correr la inferencia con llama.cpp o Ollama sin GPU de datacenter, algo practico para prototipos y pruebas rapida.
- Analisis de contenido sensible con fines editoriales: para tareas de clasificacion, resumen o catalogacion de material que el modelo base rechazaria por defecto, la variante abliterated reduce los bloqueos sin necesidad de reescribir prompts.
- Aplicaciones con entrada de imagen: con pipeline `image-text-to-text`, se puede usar para descripcion de imagenes, extraccion de texto de capturas o ayuda a la accesibilidad, siempre que el caso no exija garantias de moderacion.
- Investigacion sobre el efecto de la abliteration: permite comparar el comportamiento de Qwen4-35B-A3B frente a su variante modificada en benchmarks de utilidad y seguridad, midiendo la perdida de capacidad introducida por la modificacion de pesos.
- Prototipos multilingues ingles-chino: el modelo declara soporte solo para estos dos idiomas, por lo que es adecuado para tareas de generacion y resumen en esos idiomas, no para castellano sin evaluacion previa.
- Generacion de codigo asistida en local: si se verifica su calidad con pruebas propias, los packs GGUF permiten integrar el modelo en editores y asistentes de terminal con llamadas locales por HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, los metadatos indican 20.480 millones de parametros en pesos, lo que situa la inferencia en el rango de las GPU de 24-32 GB para cuantizaciones de 4 bits, si bien el nombre comercial "35B-A3B" sugiere una huella mayor.
- GPU recomendadas: no especificadas en la model card; para el rango de 20-35B en cuantizacion 4 bits, GPU de 24 GB (RTX 4090, RTX 3090) o superiores (A100 40/80 GB, H100) son las opciones habituales.
- Cabe en GPU de consumo: probable con el perfil q4-lite en GPU de 24 GB, aunque no hay confirmacion del autor; en caso de que los pesos completos sean de 35B, haria falta mas memoria o descarga de capas a RAM.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; vLLM y TGI para servidores, si la arquitectura MoE esta soportada en la version correspondiente.
- Latencia y throughput: no disponibles; el uso de MTP puede mejorar el throughput frente a la decodificacion autoregresiva clasica, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 20.480.395.008 en pesos; nombre "35B-A3B" | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B segun nombre | no disponible | No disponible en esta informacion | Apache 2.0 segun metadatos | Hugging Face |
| Variantes SC117 UD y GSQ-RCO-GGUF | Misma base | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Variante SC117 Basalt | Misma base | no disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |

No se dispone de cifras de rendimiento ni de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, la reduccion de rechazos puede conllevar una mayor probabilidad de generar contenido danino, sesgado o inadecuado; no se recomienda su uso directo en atencion al cliente sin una capa de moderacion.
- La model card no documenta el impacto de la modificacion sobre benchmarks de utilidad, por lo que la perdida de capacidad respecto al modelo base es desconocida.
- Idiomas: la model card solo declara ingles y chino; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Discrepancia entre nombre ("35B-A3B") y conteo de parametros de los pesos (20.480.395.008): hay que verificar el estado del modelo antes de dimensionar GPU y memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la licencia heredada del modelo base Qwen.
- El repositorio ocupa 122,2 GB, por lo que la descarga requiere almacenamiento considerable aunque solo se vaya a usar uno de los packs.
- Para produccion, faltan datos de latencia, throughput, evaluacion de sesgos y soporte de tool calling, no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
- Documentacion tecnica: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/TECHNICAL.md
- Checksums: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/SHA256SUMS.txt
- Variante UD GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift GSQ-RCO GGUF: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
