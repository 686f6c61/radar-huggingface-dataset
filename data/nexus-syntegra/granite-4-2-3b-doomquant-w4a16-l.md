# nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L

## Resumen

Granite-4.2-3B-DoomQuant-W4A16-L es una version cuantizada en formato W4A16 del modelo base ibm-granite/granite-4.2-3b de IBM, publicada por el usuario nexus-syntegra dentro de la familia de cuantizaciones DoomQuant. El modelo original tiene 3.659.737.600 parametros y una ventana de contexto de 131.072 tokens, y esta variante comprime los pesos hasta un total de 2,43 GB de descarga (un 67% menos que los 7,32 GB del original), con una media de 5,31 bits por parametro.

La cuantizacion esta pensada para vLLM: se distribuye en safetensors con el formato compressed-tensors y etiqueta de libreria vllm, de modo que el servidor la carga directamente. El autor reporta que, en una NVIDIA GeForce RTX 5090, esta version genera a 409 tokens por segundo con una sola conversacion (frente a 191 del original) y a 16.914 tokens por segundo agregados con 128 conversaciones simultaneas, manteniendo la misma siguiente palabra en el 92,7% de los casos.

Su relevancia radica en que permite desplegar un modelo de 3B con contexto de 128K en GPU de consumo de la serie RTX 30 o superior, con licencia Apache 2.0 y soporte de 12 idiomas (entre ellos espanol), sin necesidad de instalar extensiones adicionales en vLLM. Es, por tanto, una opcion practica para inferencia local y para servicios de generacion de texto con requisitos de memoria ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base ibm-granite/granite-4.2-3b); no se detalla en la informacion disponible |
| Parametros totales | 3.659.737.600 (los mismos que el original) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | W4A16-L (DoomQuant), media de 5,31 bits por parametro; formato compressed-tensors |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (12 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), para vLLM |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es el proceso de cuantizacion DoomQuant aplicado por nexus-syntegra: se parte de ibm-granite/granite-4.2-3b y se genera una version W4A16-L que conserva los 3.659.737.600 parametros del original, con un peso medio de 5,31 bits por parametro y un tamano de descarga de 2,43 GB.

El autor indica que la cuantizacion se disena "calidad primero, luego velocidad, luego tamano", con ajuste especifico por modelo y por motor de ejecucion. La evaluacion se realizo cargando la version cuantizada y probandola sobre 274.050 tokens de texto no visto durante la cuantizacion, comparandola con el original y con versiones estandar. El resultado reportado es que la siguiente palabra coincide con la del original en el 92,7% de los casos, con una puntuacion de "drift" de 78,1 (0 seria una copia perfecta). No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation y etiqueta conversational).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte multilingue en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Carga nativa en vLLM como modelo compressed-tensors, sin dependencias adicionales.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Servicio de chat local en GPU de consumo: con 2,43 GB de pesos y soporte para RTX 30 o superior, el modelo se puede servir en vLLM en un equipo de escritorio o workstation para asistencia conversacional en espanol, con 131.072 tokens de contexto.
- Procesamiento de documentos largos: la ventana de 128K permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos sin trocear el texto, con hasta 32.841 tokens por segundo de lectura reportados en RTX 5090.
- Atencion al cliente multilingue: el soporte de 12 idiomas, incluido espanol, permite atender conversaciones multi-turno en distintos idiomas con un unico modelo desplegado servido por la API compatible con OpenAI de vLLM.
- Generacion de texto en lote de alta concurrencia: el rendimiento agregado reportado de 16.914 tokens por segundo con 128 conversaciones simultaneas en una RTX 5090 encaja en tareas de generacion masiva de contenido, clasificacion o reescritura por lotes.
- Entornos con memoria limitada: frente a los 7,32 GB del original, los 2,43 GB de esta version permiten desplegar el modelo en GPUs donde el modelo completo no cabria junto al contexto y el motor de inferencia.
- Prototipado e investigacion en local: al cargarse directamente en vLLM sin pasos adicionales, es practico para evaluar respuestas en espanol o en otros idiomas de la lista antes de decidir una version distinta (W4A16 o NVFP4) o el modelo original.
- Comparativa de cuantizaciones: el autor ofrece tres variantes con distinto equilibrio entre tamano, velocidad y fidelidad (W4A16, W4A16-L y NVFP4), lo que permite seleccionar segun el hardware y el caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen metricas de rendimiento y fidelidad frente al modelo original:

| Metrica | W4A16-L (este modelo) | Original |
|---|---|---|
| Descarga | 2,43 GB | 7,32 GB |
| Misma siguiente palabra, de 100 | 92,7 | 100 |
| Drift | 78,1 | 0 |
| Generacion, 1 chat (tokens/s, RTX 5090) | 409 | 191 |
| Generacion, 128 chats simultaneos (tokens/s totales) | 16.914 | 13.907 |
| Lectura (tokens/s) | 32.841 | 30.686 |
| Bits por parametro (media) | 5,31 | 16 |
| Contexto (tokens) | 131.072 | 131.072 |

El autor afirma que, comparando tamano a tamano, esta version se acerca mas al original que las cuatro versiones estandar que probo, y que su velocidad de escritura es el 100,9% de la de otros archivos del mismo tamano (mediana de 2 pares en una NVIDIA GeForce RTX 5090). La evaluacion de fidelidad se hizo sobre 274.050 tokens no vistos durante la cuantizacion.

## Requisitos de hardware

- VRAM estimada: el tamaño del repositorio es de 2,4 GB; el autor indica que la version W4A16 es la opcion "mas ajustada en memoria", un 7% menor que W4A16-L. Debe reservarse memoria adicional para el contexto de hasta 131.072 tokens y la cache KV; no se proporcionan cifras concretas de VRAM total.
- GPU recomendadas: NVIDIA RTX 30 o superior (el autor prueba en una GeForce RTX 5090 y confirma compatibilidad con serie 30 en adelante).
- Compatibilidad con GPU de consumo: si, en RTX 30 y posteriores; tambien existe la variante GGUF para llama.cpp, Ollama y LM Studio, y la variante MLX para Apple Silicon (M1 o superior).
- Opciones de despliegue: vLLM (probado con la version 0.36.0rc1.dev475+g83481a0be), con el comando:
  `vllm serve nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L --kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`
  Tambien existe soporte para GGUF (llama.cpp, Ollama, LM Studio) y MLX (mlx-lm, LM Studio) en repos separados.
- Latencia y throughput: 409 tokens/s con un chat y 16.914 tokens/s agregados con 128 chats simultaneos en RTX 5090; 32.841 tokens/s de lectura. No se reportan latencias en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Descarga | Licencia | Fidelidad / rendimiento |
|---|---|---|---|---|---|
| W4A16-L (este) | 3,66B | 131.072 | 2,43 GB | Apache 2.0 | 92,7% misma palabra; 409 tok/s generacion (1 chat) |
| W4A16 (misma familia) | 3,66B | 131.072 | 2,27 GB | Apache 2.0 | 90,8% misma palabra; 423 tok/s generacion |
| NVFP4 (misma familia) | 3,66B | 131.072 | 2,43 GB | Apache 2.0 | 88,9% misma palabra; 269 tok/s generacion; 75.122 tok/s lectura |
| Original (granite-4.2-3b) | 3,66B | 131.072 | 7,32 GB | Apache 2.0 | 100% fidelidad; 191 tok/s generacion |

No se dispone de datos de otros modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al original: en el 7,3% de las palabras la prediccion difiere de la del modelo base, y la puntuacion de drift es 78,1 frente a 0 del original.
- Requiere vLLM 0.36.0rc1 o posterior segun el autor; versiones antiguas pueden no reconocer el formato.
- La carga requiere un flag adicional en vLLM (`--kernel-config` con `linear_backend_per_quant`), por lo que algunos despliegues automatizados pueden necesitar ajustes.
- La evaluacion de fidelidad y velocidad se realizo con una sola GPU (NVIDIA GeForce RTX 5090) y 274.050 tokens; el comportamiento en otros hardware no esta medido en la informacion disponible.
- No se han publicado resultados de benchmarks estandar, por lo que el rendimiento en tareas concretas (razonamiento, codigo, matematicas) no esta verificado de forma independiente.
- Riesgo de alucinacion: no se detalla en la informacion disponible; aplica el comportamiento del modelo base, no documentado aqui.
- Sesgos: no se documentan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero el uso del modelo base ibm-granite/granite-4.2-3b deberia verificarse contra su model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe historial de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
- Variante W4A16: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- Variante NVFP4: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-NVFP4
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante MLX: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
