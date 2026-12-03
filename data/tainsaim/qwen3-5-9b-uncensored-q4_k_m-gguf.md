# TainSaim/Qwen3.5-9B-Uncensored-Q4_K_M-GGUF

## Resumen

TainSaim/Qwen3.5-9B-Uncensored-Q4_K_M-GGUF es una cuantizacion en formato GGUF (tipo Q4_K_M) del modelo Felldude/Qwen3.5-9B-Uncensored, un ajuste fino sin censura de la familia Qwen3.5 de 9 mil millones de parametros. El repositorio lo publica el usuario TainSaim y su unico proposito es ofrecer los pesos en un formato optimizado para inferencia local con llama.cpp, reduciendo el peso del modelo hasta unos 5,6 GB de repositorio frente a los aproximadamente 18 GB que ocuparian los pesos en bf16.

El modelo subyacente es un transformer denso de 8.953.803.264 parametros (segun los tensores en safetensors del modelo base), etiquetado en Hugging Face con la pipeline image-text-to-text, lo que indica capacidades multimodales de entrada imagen-texto. La variante "Uncensored" implica que el ajuste fino ha reducido o eliminado las capas de rechazo y alineamiento del modelo original, algo relevante para investigadores que estudian comportamiento de modelos, generacion creativa sin restricciones o evaluacion de sesgos.

La relevancia practica de esta ficha es doble: por un lado documenta un artefacto listo para desplegar en hardware de consumo mediante llama.cpp u Ollama; por otro, advierte de que la informacion publicada por el autor es minima (la model card es la plantilla automatica de GGUF-my-repo) y de que el modelo base no es oficial de Alibaba, sino un ajuste de terceros. Todo dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), multimodal imagen-texto segun pipeline_tag; detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (dato real de safetensors del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de servidor usa -c 2048, que es solo un valor de arranque) |
| Tipos de cuantizacion | Q4_K_M (este repo); otras cuantizaciones del mismo base no confirmadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo qwen3.5-9b-uncensored-q4_k_m.gguf); el base en safetensors |
| Tamano del repositorio | 5,6 GB |
| Libreria declarada | transformers (tags), ejecucion real via llama.cpp |
| Modelo base | Felldude/Qwen3.5-9B-Uncensored |
| Descargas / likes | 350 / 0 (en el momento de la consulta) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer denso de aproximadamente 9B parametros. El pipeline_tag image-text-to-text sugiere que el modelo base incorpora un codificador visual y acepta entradas de imagen junto con texto, aunque la model card de esta cuantizacion no documenta la configuracion exacta (numero de capas, dimension oculta, cabezas de atencion ni mecanismo de atencion). Tampoco se detalla si emplea atencion lineal, decodificacion especulativa u otras optimizaciones propias de la generacion Qwen3.5.

Sobre el entrenamiento no hay informacion verificable: se desconoce el volumen de tokens, la composicion del dataset, si hubo RLHF, DPO u otra fase de alineamiento, y en que consistio exactamente el proceso de "uncensoring" aplicado por Felldude. La unica innovacion documentada en este repositorio es la conversion a GGUF mediante el espacio GGUF-my-repo de ggml.ai, que genera el archivo Q4_K_M listo para llama.cpp. Cualquier afirmacion sobre datos de entrenamiento del modelo base debe consultarse en su model card original, que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que permite describir imagenes, responder preguntas sobre ellas o extraer informacion visual.
- Razonamiento y respuesta a instrucciones heredados del modelo Qwen3.5 base; el nivel concreto no esta documentado en esta ficha.
- Generacion de codigo y matematicas: probable por la familia base, pero sin datos de benchmark que lo confirmen en esta variante.
- Modo "sin censura": el ajuste fino elimina o reduce los rechazos del modelo original, permitiendo respuestas sobre temas que el base bloquearia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en el repositorio).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local en hardware de consumo: con 5,6 GB en Q4_K_M, el modelo cabe en GPUs con 8 GB de VRAM o incluso en CPU con suficiente RAM, lo que permite ejecutarlo en un portatil o en una RTX 3060/4060 mediante llama.cpp u Ollama.
- Experimentacion en investigacion sobre alineamiento y censura: al ser una variante "uncensored", sirve para comparar el comportamiento del modelo base frente al ajustado en tareas de rechazo, sesgo y seguridad, siempre en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles donde el modelo original aplicaria filtros; el contexto de 2048 tokens del ejemplo de servidor es limitado, por lo que conviene ajustar -c segun la VRAM disponible.
- Descripcion y analisis de imagenes en local: gracias al pipeline image-text-to-text, puede usarse para etiquetado automatico de imagenes, accesibilidad (texto alternativo) o extraccion de informacion de capturas y documentos escaneados sin enviar datos a la nube.
- Prototipado rapido de asistentes conversacionales: el tag conversational y la compatibilidad con endpoints permiten montar un servidor llama-server y conectarlo a una interfaz tipo OpenAI para pruebas de producto.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse totalmente offline con llama.cpp, es adecuado para procesar datos sensibles (informes medicos, documentos internos) en maquinas locales sin conexion externa.
- Evaluacion de cuantizacion: util para medir la perdida de calidad de Q4_K_M frente al base en bf16 en tareas concretas, comparando respuestas del GGUF con el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 5,6 GB para los pesos Q4_K_M; con overhead de contexto y cache KV, calcular entre 6 y 8 GB para ventanas moderadas (2048-4096 tokens).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, A100 o H100 para mayor throughput. En GPUs de 8 GB (RTX 3070, 4060) cabe con contexto corto.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas de VRAM; en 6 GB puede requerir offloading parcial a CPU.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), LM Studio y cualquier frontend compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de contexto configurada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TainSaim/Qwen3.5-9B-Uncensored-Q4_K_M-GGUF | 8,95B | No disponible | GGUF Q4_K_M | Apache 2.0 | Variante sin censura, multimodal, 5,6 GB |
| Felldude/Qwen3.5-9B-Uncensored (base) | 8,95B | No disponible | Safetensors | Apache 2.0 | Pesos completos, sin cuantizar; referencia para comparar calidad |
| Qwen3.5-9B oficial (familia Qwen) | ~9B | No disponible | Safetensors | Apache 2.0 | Modelo original con alineamiento completo; referencia de comportamiento censurado |
| Llama 3.1 8B Instruct (referencia de tamano) | 8B | 128K | Safetensors/GGUF | Llama 3.1 Community | Alternativa densa de tamano similar, solo texto |

La comparativa se limita a parametros, formato y licencia porque no hay datos de rendimiento publicados para esta variante. Cualquier comparacion de calidad requeriria ejecutar los modelos en las mismas tareas.

## Limitaciones y advertencias

- La model card es la plantilla automatica de GGUF-my-repo: no documenta contexto, idiomas, datos de entrenamiento ni comportamiento esperado. Toda la informacion tecnica del modelo subyacente debe obtenerse del repositorio de Felldude.
- El ajuste "uncensored" elimina filtros de seguridad: puede generar contenido ofensivo, ilegal o peligroso. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion propia.
- Riesgo de alucinacion no cuantificado: al no haber benchmarks, se desconoce la fiabilidad factual del modelo en tareas de conocimiento.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a bf16; el impacto en tareas de razonamiento o codigo no esta medido.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles o chino, habituales en la familia Qwen.
- El ejemplo de servidor usa -c 2048; si el modelo soporta contextos mayores, habra que configurarlo explicitamente y vigilar el consumo de VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado por una variante sin censura.
- Repositorio con 0 likes y 350 descargas: sin validacion comunitaria significativa; conviene verificar la integridad del GGUF antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TainSaim/Qwen3.5-9B-Uncensored-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Felldude/Qwen3.5-9B-Uncensored
- Modelo Qwen3.5-9B oficial (referencia de licencia): https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
