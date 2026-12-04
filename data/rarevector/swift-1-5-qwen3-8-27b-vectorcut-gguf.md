# rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-GGUF

## Resumen

Swift-1.5-Qwen3.8-27B-VectorCut-GGUF es una cuantizacion GGUF de un modelo multimodal de tipo image-text-to-text derivado de la familia Qwen3, publicado por el autor independiente rarevector (Rare Vector Labs). El modelo parte de un checkpoint BF16 maestro al que se le ha aplicado un proceso de "alineacion quirurgica" (VectorCut) para eliminar los mecanismos de rechazo (refusals) sin degradar el resto de capacidades. Con 27.320.697.856 parametros, es un modelo denso de gran tamano orientado a conversacion, vision y razonamiento multilingue.

La propuesta tecnica central es la preservacion de integridad: segun la model card, de los 1.199 tensores del modelo original, 1.094 permanecen identicos bit a bit tras la modificacion, incluyendo los 333 tensores del codificador visual y los 15 tensores de decodificacion especulativa (MTP). Solo se habrian alterado 105 tensores de proyecciones gated-MLP asociados a los "interruptores de rechazo". Esto lo diferencia de las ablaciones globales convencionales, que suelen degradar vision, velocidad o razonamiento.

El modelo se distribuye en cuantizaciones Q8_0, Q6_K y Q4_K_M junto con un proyector visual mmproj en BF16, y esta pensado para despliegue local mediante llama.cpp u Ollama. Su relevancia actual radica en ofrecer una alternativa "uncensored" con preservacion declarada de capacidades multimodales y de velocidad, algo poco habitual en builds de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Qwen3), con codificador visual y cabezas MTP de decodificacion especulativa |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (GGUF); BF16 en el checkpoint maestro; MLX 8bit, 6bit y 4bit en la familia |
| Idiomas soportados | en, zh, ja, ko, pt, ru, ar, fr, de, es (multilingue) |
| Licencia | swift-open-license-1.0 (categoria "other") |
| Formato de pesos | GGUF (repo actual); safetensors BF16 en el maestro; MLX en la familia |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.320.697.856 parametros de la familia Qwen3, con pipeline image-text-to-text, lo que implica un codificador visual acoplado (333 tensores `visual.*`) y un proyector multimodal (`mmproj-BF16.gguf`). Incorpora ademas 15 tensores `mtp.*` correspondientes a decodificacion especulativa multi-token, una tecnica que acelera la generacion prediciendo varios tokens por paso.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion documentada es el pipeline VectorCut: en lugar de una ablacion global del residual stream, se intervienen unicamente proyecciones gated-MLP localizadas, manteniendo intactos attention, layer norms, embeddings, LM head, vision y MTP. El autor declara una auditoria de checksums SHA-256 byte a byte sobre los 1.199 tensores del maestro BF16, con 0 tensores protegidos alterados.

## Capacidades

- Generacion de texto conversacional multilingue en diez idiomas declarados (en, zh, ja, ko, pt, ru, ar, fr, de, es).
- Comprension de imagenes y texto combinados (image-text-to-text) mediante el codificador visual y el proyector mmproj.
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3.
- Decodificacion especulativa MTP preservada, orientada a reducir latencia de generacion.
- Comportamiento "uncensored": ausencia de rechazos en dominios que el modelo original filtraria.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con texto y responder preguntas sobre su contenido, gracias al codificador visual preservado al 100% en los tensores `visual.*`.
- Asistencia conversacional multilingue: adecuado para atender usuarios en espanol, ingles, chino, japones, arabe o ruso en un mismo despliegue, sin cambiar de modelo.
- Procesamiento de contenido sensible para investigacion: al eliminar los rechazos, sirve para estudiar sesgos, seguridad y comportamiento de modelos sin la interferencia de filtros, en entornos controlados.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q6_K permiten ejecutarlo con llama.cpp u Ollama en hardware de gama alta de consumo, manteniendo vision y MTP.
- Generacion acelerada en produccion: la preservacion de los 15 tensores MTP habilita decodificacion especulativa, util en servicios de chat con requisitos de baja latencia.
- Descripcion y etiquetado de imagenes a escala: el pipeline image-text-to-text permite generar metadatos o alt-text en varios idiomas para catalogos y repositorios multimedia.
- Prototipado en Apple Silicon: las variantes MLX 4/6/8 bit de la familia permiten probar el modelo en Macs con memoria unificada antes de pasar a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 29 GB en Q8_0, 23 GB en Q6_K y 17-18 GB en Q4_K_M para los pesos, mas el proyector visual mmproj en BF16 y la cache KV (que depende del contexto, no disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones altas con contexto largo; RTX 4090 (24 GB) viable en Q4_K_M y ajustado en Q6_K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con Q4_K_M; en GPUs de 16 GB no es viable sin offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; el repo esta etiquetado como `endpoints_compatible`. Para el maestro BF16, frameworks tipo vLLM o TGI si el modelo base lo soporta (no confirmado).
- Latencia y throughput: no disponible en la informacion proporcionada; la presencia de MTP sugiere mejoras frente a decodificacion autoregresiva estandar, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27B-VectorCut (este) | 27,3 B | no disponible | si (333 tensores preservados) | swift-open-license-1.0 | GGUF, BF16, MLX |
| Qwen3 base de 27B (upstream) | ~27 B | no disponible | segun variante | licencia Qwen original | safetensors |
| Builds "uncensored" por abliteracion global | variable | variable | frecuentemente degradada o eliminada | variable | GGUF habitual |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas con alternativas; la comparacion disponible se limita a alcance de intervencion, preservacion de vision/MTP y formatos de distribucion.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o inseguro; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de 27B, agravado por la ausencia de benchmarks publicados que validen su calidad tras la ablacion.
- La licencia swift-open-license-1.0 es de categoria "other": es imprescindible revisar sus terminos antes de uso comercial, ya que no se detallan en la informacion disponible.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos largos sin verificacion empirica.
- La ablacion, aunque localizada, puede alterar sutilmente el comportamiento en dominios cercanos a los tensores modificados (105 tensores gated-MLP); no hay evaluacion independiente de la perdida de capacidades.
- El autor es independiente y el modelo tiene 0 likes y ~1.000 descargas: ecosistema de validacion limitado frente a releases oficiales.
- La verificacion SHA-256 es una garantia de integridad de pesos, no de calidad ni de seguridad del comportamiento.
- Idiomas declarados limitados a diez; el rendimiento en otros idiomas no esta garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-GGUF
- Checkpoint BF16 maestro: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-BF16
- Variante MLX 8bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-8bit
- Variante MLX 6bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-6bit
- Variante MLX 4bit: https://huggingface.co/rarevector/Swift-1.5-Qwen3.8-27B-VectorCut-MLX-4bit
- Modelo upstream de referencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Licencia: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b/blob/main/LICENSE
- Pagina del autor: https://huggingface.co/RareVector
- Apoyo al proyecto: https://ko-fi.com/rarevector
