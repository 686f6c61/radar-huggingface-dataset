# turintech/Qwen3-VL-4B-Instruct-Artemis-GGUF

## Resumen

Qwen3-VL-4B-Instruct-Artemis-GGUF es una cuantizacion en formato GGUF del modelo vision-lenguaje Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por TurinTech bajo el nombre de su pipeline de compresion Artemis. El modelo original resuelve tareas de imagen-a-texto (image-text-to-text): descripcion de escenas, lectura de texto en imagenes, interpretacion de graficos y comprension de documentos, y esta pensado para ejecutarse en llama.cpp con soporte de vision mediante un proyector multimodal (mmproj). La version Artemis mantiene el rendimiento del original en BF16 con un peso notablemente menor: el fichero Q4_K_M ocupa 2.487,7 MB y obtiene 79,61 en TextVQA frente a 79,44 del BF16 original, segun la model card.

La relevancia de esta ficha esta en que permite desplegar un VLM de 4.022 millones de parametros en hardware de consumo: la model card indica 4,46 GiB de memoria de GPU con imagenes cargadas. El modelo base Qwen3-VL-4B-Instruct pertenece a la familia Qwen3-VL, con arquitectura transformer multimodal y licencia Apache 2.0, lo que facilita su uso comercial. TurinTech publica tambien variantes en Ollama y LM Studio, lo que reduce la friccion de adopcion para equipos que no quieren gestionar llama.cpp a mano.

El repositorio tiene 3,8 GB, 596 descargas y 2 likes en el momento de la consulta, y se actualizo por ultima vez el 3 de diciembre de 2026. La informacion disponible no detalla la composicion del dataset de entrenamiento del modelo base ni los idiomas soportados, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) del modelo base Qwen3-VL-4B-Instruct; pesos cuantizados en GGUF |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia de la model card (`-c 8192`); el maximo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M (fichero principal); proyector multimodal Q8_0 y F16 disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF Q8_0 y F16 |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal de la familia Qwen3-VL que combina un codificador visual con un decodificador de lenguaje, y se distribuye como modelo image-text-to-text. TurinTech no reentrena el modelo: aplica su pipeline de compresion Artemis sobre los pesos originales y los exporta a GGUF para llama.cpp, manteniendo el proyector multimodal de Qwen (mmproj) como componente separado. La model card indica que el fichero Q4_K_M pesa 2.487,7 MB y que el conjunto con imagenes requiere 4,46 GiB de memoria de GPU en la configuracion de referencia.

La innovacion tecnica de esta publicacion es la compresion Artemis: segun la model card, el Q4_K_M iguala o supera ligeramente al BF16 original en TextVQA (79,61 frente a 79,44) sobre 1.506 imagenes de validacion, con el proyector F16 en todos los ficheros excepto el predeterminado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto e imagen-a-texto: responde preguntas sobre imagenes, describe escenas y extrae informacion visual.
- Lectura de texto en imagenes (scene text / OCR): evaluado en TextVQA con 79,61 en la version Artemis Q4_K_M.
- Comprension de documentos: evaluado en DocVQA segun la model card, orientado a paginas escaneadas y formularios.
- Interpretacion de graficos: evaluado en ChartQA, con respuestas de una sola palabra o frase corta en la configuracion de referencia.
- Conversacion multi-turno: pipeline conversational con plantilla de chat compatible con la API `/v1/chat/completions` de llama-server.
- Integracion con herramientas: los tags incluyen `endpoints_compatible`, lo que indica compatibilidad con endpoints tipo OpenAI; el soporte nativo de tool calling del modelo base no se detalla en la informacion disponible.
- Despliegue local: funciona en llama.cpp, Ollama y LM Studio, con ficheros GGUF y proyector multimodal separado.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo lee paginas completas y responde preguntas sobre titulos, campos y contenido. La model card cita una pagina de 5325 x 7138 que consume unos 1.047 tokens de prompt con la configuracion recomendada, lo que permite procesar documentos grandes con 8192 tokens de contexto.
- Extraccion de datos de graficos e informes: con ChartQA como referencia, se puede usar para transformar graficos de barras o lineas en valores textuales, util en pipelines de analisis financiero o de reporting automatizado.
- Lectura de texto en entornos reales (scene text): carteles, etiquetas de producto, matriculas o paneles, gracias al rendimiento medido en TextVQA sobre 1.506 imagenes de validacion.
- Asistente de accesibilidad: descripcion de imagenes para usuarios con discapacidad visual, ejecutandose en local en una GPU de consumo con 4,46 GiB de memoria.
- Procesamiento por lotes en CPU: la model card reporta que, solo con CPU, las respuestas coincidieron con las de GPU en 56 de 61 elementos con proyector Q8_0 y en 58 de 61 con F16, lo que habilita despliegues sin GPU para volumenes moderados.
- Prototipado rapido con Ollama o LM Studio: `ollama run turintech/qwen3-vl-4b-instruct-artemis` permite validar casos de uso visuales sin escribir codigo de servidor, adecuado para equipos de producto que evaluan viabilidad.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en aplicaciones, con inferencia local para evitar enviar datos a terceros.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de la model card y cubren TextVQA sobre 1.506 imagenes de validacion:

| Metrica | Artemis Q4_K_M | BF16 original |
|---|---|---|
| TextVQA | 79,61 | 79,44 |
| Tamano del fichero | 2.487,7 MB | No disponible |
| Memoria de GPU con imagenes | 4,46 GiB | No disponible |

La model card menciona evaluaciones en ChartQA y DocVQA, pero no incluye sus cifras numericas en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,46 GiB con imagenes cargadas, segun la model card, usando el fichero Q4_K_M y el proyector Q8_0 con `-ngl 99`.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para dejar margen al contexto y al proyector; una RTX 3060 de 12 GB o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias por el tamano del modelo, pero permiten mas concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060, RTX 4060 Ti, RTX 4070, entre otras).
- Opciones de despliegue: llama.cpp (probado con el build b12110 o superior), llama-server con `-hf`, Ollama (`turintech/qwen3-vl-4b-instruct-artemis`) y LM Studio (engine 2.66.0, llmster 0.0.27-1). No se mencionan vLLM ni TGI para este formato GGUF.
- Configuracion de referencia: `-c 8192 -np 1 -fa on --no-cache-prompt --image-min-tokens 256 --image-max-tokens 1024`.
- Latencia y throughput: la model card indica que midio la velocidad con llama-bench, pero no incluye las cifras en la informacion proporcionada. Mas tokens de imagen implican mas tiempo y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TextVQA | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Artemis-GGUF (este) | 4B | 8192 en config. de referencia | 79,61 (Q4_K_M) | Apache 2.0 | GGUF |
| Qwen3-VL-4B-Instruct (BF16 original) | 4B | No disponible | 79,44 | Apache 2.0 | Safetensors |
| Otros VLM de 4B en GGUF | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar con el modelo base BF16. No se dispone de datos de benchmarks de alternativas como otros VLM de tamano similar en la informacion disponible, por lo que la comparativa con terceros queda marcada como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al heredar el modelo base Qwen3-VL, es previsible que arrastre los sesgos de su dataset de entrenamiento, no detallado aqui.
- Riesgo de alucinacion: como todo VLM, puede inventar texto o valores en imagenes de baja calidad o con grafias ambiguas; la model card recomienda respuestas de una sola palabra para reducir variabilidad en las evaluaciones.
- Limitaciones de contexto: la configuracion de referencia usa 8192 tokens; imagenes grandes consumen muchos tokens de prompt (una pagina de 5325 x 7138 consume unos 1.047 tokens con `--image-max-tokens 1024`), lo que reduce el espacio disponible para el historial de conversacion.
- Diferencias entre interfaces: con reutilizacion de prompt activada, la respuesta de `/v1/chat/completions` difirio de la de `/completion` en 2 de 61 elementos con proyector Q8_0 y en 1 de 61 con F16; `--no-cache-prompt` desactiva esa reutilizacion.
- Diferencias entre runners: Ollama y LM Studio dimensionan las imagenes de forma distinta a la configuracion de la model card; Ollama 0.40.19 asigna al menos 1.024 tokens por imagen, lo que afecta a memoria y latencia.
- Requiere un build reciente de llama.cpp: la model card indica el build b12110 o superior; versiones anteriores pueden no cargar el proyector correctamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-VL-4B-Instruct enlazada en la model card por si hubiera terminos adicionales.
- Idiomas: no se dispone de la lista de idiomas soportados en la informacion proporcionada, lo que impide garantizar calidad multilingue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turintech/Qwen3-VL-4B-Instruct-Artemis-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct/blob/ebb281ec70b05090aa6165b016eac8ec08e71b17/README.md
- TurinTech: https://www.turintech.ai
- Otros modelos de TurinTech: https://huggingface.co/turintech
- Ollama: https://ollama.com/turintech/qwen3-vl-4b-instruct-artemis
- LM Studio: https://lmstudio.ai/turintech/qwen3-vl-4b-instruct-artemis
- Discord de TurinTech: https://discord.gg/5mCDSyU9sT
- LinkedIn de TurinTech: https://www.linkedin.com/company/turintechai
- Paper referenciado (arXiv 2505.09388): https://arxiv.org/abs/2505.09388
- Paper referenciado (arXiv 2502.13923): https://arxiv.org/abs/2502.13923
