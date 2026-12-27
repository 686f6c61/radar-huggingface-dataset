# RationallyPrime/h3-native-qwen-encoder-nvfp4

## Resumen

RationallyPrime/h3-native-qwen-encoder-nvfp4 es un repositorio de pesos derivado del modelo Qwen3-VL-32B (en su variante Heretic-MiniMax-H3-NVFP4 de czb2010), publicado por el usuario RationallyPrime como componente especifico del proyecto ConceptStudio. No se trata de un modelo nuevo entrenado desde cero, sino de un cache de encoder de texto y vision en cuantizacion NVFP4, extraido sin modificaciones del modelo base y empaquetado para su uso en el worker autonomo de ConceptStudio.

El repositorio contiene exclusivamente el encoder de Qwen, con 15.683.129.587 bytes de pesos (aproximadamente 15,7 GB), cuantizados a 4 bits en formato NVFP4. El modelo base sobre el que se apoya es Qwen3-VL-32B, un modelo vision-language de 32.000 millones de parametros de la familia Qwen3-VL de Alibaba, afinado posteriormente por czb2010 mediante la tecnica Heretic y convertido a NVFP4. El uso previsto es servir como encoder de prompt para un pipeline de generacion de video/medios (MiniMax H3 en ConceptStudio).

Su relevancia actual es limitada en terminos generales: se trata de un artefacto muy especifico, con cero descargas y cero likes en el momento de la consulta, orientado a un flujo de trabajo concreto y no a un uso general. El interes tecnico esta en mostrar como se empaquetan pesos NVFP4 de un encoder Qwen3-VL para despliegue en inferencia eficiente en GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only vision-language (Qwen3-VL) |
| Parametros totales | 32B (modelo base Qwen3-VL-32B); pesos empaquetados ~15,7 GB en NVFP4 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (formato de 4 bits nativo de NVIDIA, con escalas FP8) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (aplicable al encoder); los pesos de generacion MiniMax H3 tienen terminos separados y no estan incluidos |
| Formato de pesos | safetensors / pesos cuantizados NVFP4 (inventario con SHA-256 en inventory.json) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-VL-32B que actua como encoder multimodal de texto y vision dentro del pipeline de ConceptStudio. La arquitectura subyacente es la de Qwen3-VL: un transformer decoder-only de 32.000 millones de parametros con capacidad vision-language, donde las imagenes se codifican mediante un vision encoder y se incorporan como tokens al espacio de embeddings del LLM. El autor indica que el archivo de encoder esta "unmodified" respecto al modelo base czb2010/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4.

El modelo base de czb2010 integra tres etapas que no se detallan en la informacion disponible: un afinado "Heretic" sobre Qwen3-VL-32B, una conversion ConvRot (rotacion de pesos para mejorar la cuantizacion) y una cuantizacion NVFP4 posterior. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones especificas mas alla de la cuantizacion NVFP4. La copia publicada por RationallyPrime no modifica los pesos: su valor anadido es el inventario (revisions, filenames, checksums SHA-256) y la exclusion explicita de los pesos de generacion de MiniMax H3.

## Capacidades

- Codificacion de texto y vision para modelos Qwen3-VL (rol de encoder en pipelines multimodales).
- Comprension de imagenes y texto combinados, propia de la familia Qwen3-VL.
- Generacion de texto autoregresiva (capacidad heredada del LLM Qwen3-VL-32B, aunque el uso previsto en este repo es solo encoder).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Modo de razonamiento extendido: no disponible.
- Almacenamiento de metadatos de integridad (SHA-256 y hashes de revisiones) para verificacion reproducible.

## Casos de uso

- Encoder de prompt para la generacion de video con MiniMax H3 en ConceptStudio: el repositorio esta disenado para alimentar el worker autonomo de ConceptStudio con embeddings de texto y vision del prompt del usuario, usando la cuantizacion NVFP4 para reducir huella de memoria en GPU Blackwell.
- Verificacion de integridad reproducible: el archivo inventory.json permite auditar las revisiones originales y los checksums SHA-256 de cada tensor, util en pipelines de investigacion que requieren trazabilidad de pesos.
- Despliegue de consulta multimodal en GPU de 16 GB: al ocupar ~15,7 GB en NVFP4, permite ejecutar el encoder Qwen3-VL-32B en una RTX 4080/4090 o RTX 5080/5090 (NVFP4 requiere Blackwell nativa para latencia optima; en Ada funciona via de cuantizacion emulada).
- Investigacion sobre cuantizacion NVFP4: sirve como ejemplo de referencia de un encoder de 32B cuantizado a 4 bits sin perdida de arquitectura, para comparar fidelidad frente a Qwen3-VL-32B en BF16.
- Reproduccion de resultados de czb2010: los hashes permiten comprobar que los pesos extraidos coinciden exactamente con los del modelo base, algo relevante en estudios de ablacion sobre Heretic y ConvRot.
- Base para afinar o destilar tareas especificas de vision-lenguaje sobre un encoder compacto en memoria, partiendo de un checkpoint ya cuantizado.
- Integracion en flujos de trabajo automatizados de generacion de medios que separan el encoder del generador (MiniMax H3), permitiendo reutilizar el encoder entre distintos generadores sin recargar pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,7 GB solo para pesos; para contexto largo (p. ej. 32k tokens) el consumo de KV cache anade varios GB adicionales, por lo que hay que reservar al menos 20-24 GB en el rol de encoder con prompts extensos.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 5090, RTX 5080, RTX PRO 6000 Blackwell) para ejecutar NVFP4 de forma nativa; en Ada (RTX 4090/4080) o Ampere (A100, H100) la cuantizacion NVFP4 funciona con dequantizacion o kernels no nativos, con mayor coste.
- Cabe en consumer GPU: si, en RTX 4090 24GB, RTX 5090 32GB y L40S 48GB; en RTX 5080 16GB solo con prompts cortos y gestion cuidadosa de KV cache.
- Opciones de despliegue: inferencia directa con pesos NVFP4 (TensorRT-LLM o transformers con kernels NVFP4); no se proporcionan recetas para vLLM, llama.cpp, Ollama o TGI, y NVFP4 no es compatible con GGUF/llama.cpp en el momento de la consulta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RationallyPrime/h3-native-qwen-encoder-nvfp4 | 32B (encoder Qwen3-VL) | no disponible | NVFP4 (~15,7 GB) | Apache 2.0 | Solo encoder; 0 descargas |
| czb2010/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4 | 32B | no disponible | NVFP4 | no disponible | Modelo base completo |
| Alibaba Qwen3-VL-32B (original) | 32B | no disponible | BF16/FP8 | Apache 2.0 (familia Qwen) | Version oficial |
| MiniMax H3 (generador) | no disponible | no disponible | no disponible | terminos separados | Pesos no incluidos en este repo |

## Limitaciones y advertencias

- El repositorio contiene unicamente el encoder Qwen3-VL-32B; los pesos de generacion MiniMax H3 no estan incluidos y tienen terminos de licencia separados.
- Con cero descargas y cero likes, no existe validacion comunitaria que acredite el funcionamiento en produccion.
- El recorte de contexto y la longitud maxima efectiva dependen del modelo base Qwen3-VL-32B, cuyos datos no estan en la informacion disponible.
- La cuantizacion NVFP4 de 4 bits implica una perdida de precision frente a BF16 que debe verificarse en la tarea concreta antes de uso en produccion.
- El rol especifico para ConceptStudio (worker autonomo y snapshot completo de MiniMax H3 en otro repo) implica que este artefacto no es autonomo: requiere el resto del pipeline para funcionar.
- Los sesgos y el riesgo de alucinacion son heredados de Qwen3-VL-32B y del ajuste Heretic; no se documentan en la informacion disponible.
- No se incluyen datos del proyecto ni medios generados, segun el autor.
- La licencia Apache 2.0 se aplica al encoder; cualquier uso de los pesos de generacion MiniMax H3 queda sujeto a los terminos de ese modelo.

## Enlaces

- Hugging Face: https://huggingface.co/RationallyPrime/h3-native-qwen-encoder-nvfp4
- Modelo base: https://huggingface.co/czb2010/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4
- Proyecto ConceptStudio: https://github.com/RationallyPrime/concept-studio
- Snapshot completo del worker: https://huggingface.co/RationallyPrime/h3-native-ref2va-v2-int8/tree/7d5c0838587ae55d44e61c91244103015f81550e
- Inventario de pesos: inventory.json (incluido en el repositorio)
