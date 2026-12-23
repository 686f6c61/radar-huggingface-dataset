# thepatch/ACE-Music-V1-Flash-GGUF

## Resumen

ACE-Music-V1-Flash-GGUF es una conversión a formato GGUF del modelo ACE Music v1 Flash, un sistema de generación de música desarrollado por ACE Music (acemusic.ai) y convertido de forma independiente por el usuario thepatch para el runtime acemusic.cpp. No se trata de un modelo de lenguaje al uso, sino de un pipeline completo de síntesis musical compuesto por un modelo de lenguaje en bucle, dos codificadores de texto, un modelo de flujo y un decodificador espectral.

La relevancia de esta conversión radica en que empaqueta todo el pipeline en ficheros GGUF ejecutables mediante acemusic.cpp, una alternativa ligera a los stacks habituales de difusión para audio. El repositorio ocupa 10,8 GB e incluye pesos cuantizados (Q8_0 para el modelo de lenguaje, FP16 para el resto de componentes), además de dos codificadores opcionales de HoppouAI que permiten continuar una grabación existente.

La licencia es comunitaria y restrictiva (ace-music-v1-flash-community), con limitaciones explícitas para servicios de generación musical y uso comercial. El modelo base es ACE-Music/ACE-Music-V1-Flash, checkpoint 24af681.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de generacion musical: modelo de lenguaje en bucle (looped LM) + dos codificadores de texto + embeddings musicales + modelo de flujo + decodificador espectral |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 con escalas FP16 (lm-int8.gguf); FP16 (dit.gguf, decoder.gguf) |
| Idiomas soportados | no disponible (prompts de texto para condicionamiento musical; idiomas no declarados) |
| Licencia | ace-music-v1-flash-community (licencia comunitaria con restricciones) |
| Formato de pesos | GGUF (multifichero: lm-int8.gguf, dit.gguf, decoder.gguf, mas tokenizers y encoders opcionales) |

## Arquitectura y entrenamiento

El sistema se organiza en etapas que el runtime carga de forma secuencial. El fichero lm-int8.gguf contiene un modelo de lenguaje en bucle («looped language model») cuyas matrices agrupadas W8 se reempaquetan como Q8_0 con escalas FP16. El fichero dit.gguf agrupa los dos codificadores de texto, los embeddings musicales y el modelo de flujo, con almacenamiento de matrices en FP16. El fichero decoder.gguf contiene el decodificador espectral, con diseños de convolución convertidos y matrices en FP16. Los dos ficheros tokenizer.json conservan las rutas relativas y el contenido del modelo original.

La conversión renombra tensores, cambia la precisión de almacenamiento y adapta los diseños de kernel, pero preserva los parámetros sin entrenamiento adicional. No se incluyen audio, pesos de SheetSage2 ni modelos de transcripción. Para la continuación de audio se ofrecen dos codificadores opcionales de HoppouAI: flash-tokenizer.gguf (1,7 GB), que convierte audio en tokens musicales de Flash y deriva de WannabeTokenizer V3, y flash-translator.gguf (171 MB), que traduce latentes del VAE de YuE2 a latentes de Flash y requiere el VAE de YuE2 (no incluido).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Generación de música a partir de prompts de texto en lenguaje natural (por ejemplo, «piano trio with brushed drums»), con control de duración en segundos.
- Condicionamiento por tempo y tonalidad solicitados en el prompt, aunque el autor advierte de que pueden desviarse.
- Renderizado de audio mediante el decodificador espectral incluido en el pipeline.
- Continuación de audio: los encoders opcionales de HoppouAI permiten prolongar una grabación existente convirtiendo audio a tokens musicales y latentes de Flash.
- Dos codificadores de texto integrados en dit.gguf para procesar el condicionamiento textual.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la continuación descrita.

## Casos de uso

- Generación de fragmentos musicales cortos para prototipado: con el comando `generate.py "piano trio with brushed drums" --seconds 8 --render` se obtiene un render de 8 segundos, adecuado para maquetas rápidas en un portátil con GPU de 8 GiB.
- Continuación de grabaciones existentes: usando flash-tokenizer.gguf y flash-translator.gguf junto con el VAE de YuE2, el modelo puede prolongar una pista de audio previa, útil para demos o ideas musicales incompletas.
- Investigación en síntesis musical ligera: el pipeline en GGUF permite ejecutar todo el sistema en acemusic.cpp sin depender de stacks de difusión pesados, facilitando experimentos reproducibles en equipos modestos.
- Evaluación de modelos de generación musical en entornos de laboratorio: la conversión preserva parámetros del original y permite comparar salidas frente al checkpoint base en condiciones controladas.
- Educación y aprendizaje sobre pipelines multimodales de audio: la separación en LM, codificadores de texto, modelo de flujo y decodificador espectral sirve para estudiar cómo se compone un sistema de generación musical por etapas.
- Uso personal y proyectos creativos no comerciales: la licencia comunitaria permite investigación, aprendizaje y proyectos personales, por lo que encaja en flujos de creación musical amateur siempre que se respeten las restricciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 10,8 GB en disco y el autor menciona pruebas cortas con CUDA en una GPU de portátil de 8 GiB, lo que sugiere que el pipeline puede ejecutarse en ese rango de memoria con los ficheros cuantizados.
- GPU recomendadas: no se especifican modelos concretos; el autor solo reporta pruebas en una GPU de portátil con 8 GiB y CUDA.
- Cabe en GPU de consumo: sí, según la única referencia del autor (8 GiB con CUDA), aunque el rendimiento y la memoria varían según dispositivo, longitud del prompt y compilación.
- Opciones de despliegue: acemusic.cpp (runtime obligatorio según el autor, ya que la arquitectura lo requiere), con binarios compilados y entorno Python activo para los scripts `tools/download_models.py` y `tools/generate.py`.
- Latencia y throughput: no disponibles; el autor indica que la memoria y los tiempos varían por dispositivo, longitud de prompt y build.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar este modelo con alternativas concretas (parámetros, contexto, rendimiento o licencia de otros sistemas de generación musical). El único punto de referencia documentado es el modelo base ACE-Music/ACE-Music-V1-Flash, del que esta conversión deriva y cuyos parámetros preserva.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Music-V1-Flash-GGUF | no disponible | no disponible | no disponible | ace-music-v1-flash-community | GGUF en Hugging Face |
| ACE-Music-V1-Flash (base) | no disponible | no disponible | no disponible | ace-music-v1-flash-community | checkpoint 24af681 en Hugging Face |
| Alternativas de generacion musical | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia comunitaria ace-music-v1-flash-community incluye un Acuerdo de licencia y una Política de uso aceptable con restricciones explícitas sobre servicios de generación musical y uso comercial. La licencia MIT del repositorio de código no cubre estos pesos.
- Los encoders opcionales de HoppouAI se comparten bajo la misma licencia comunitaria y solo para investigación, aprendizaje y proyectos personales; WannabeTokenizer y los modelos derivados tienen sus propias licencias, y las partes de YuE2 (incluido el VAE) son CC BY-NC 4.0.
- El VAE de YuE2 no está incluido en el repositorio y es necesario para usar flash-translator.gguf.
- La arquitectura requiere el runtime acemusic.cpp; no es un GGUF estándar ejecutable en llama.cpp, Ollama o vLLM.
- El tempo y la tonalidad son peticiones de condicionamiento y pueden desviarse respecto a lo solicitado.
- No se incluyen audio, pesos de SheetSage2 ni modelos de transcripción.
- El recuento de parámetros del repositorio no está verificado, por lo que no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de lo indicado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/thepatch/ACE-Music-V1-Flash-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Checkpoint base (24af681): https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/tree/24af681c6be59f85cca8213a898de2e0b854ea04
- Runtime acemusic.cpp: https://github.com/betweentwomidnights/acemusic.cpp
- Web de ACE Music: https://acemusic.ai
- Audio tokenizer de HoppouAI: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Latent encoder de HoppouAI: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Latent-Encoder
- WannabeTokenizer V3: https://huggingface.co/ManyOtherFunctions/Yue2-WannabeTokenizer
- YuE2 VAE: https://huggingface.co/m-a-p/YuE2-Vae
