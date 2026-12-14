# thepatch/ACE-Music-V1-Flash-GGUF

## Resumen

ACE Music V1 Flash es un modelo de generación musical desarrollado por ACE Music (acemusic.ai) que convierte descripciones textuales en audio musical. Esta ficha cubre la conversión GGUF publicada por el usuario thepatch, pensada específicamente para el runtime acemusic.cpp, una implementación independiente en C++ que reproduce la arquitectura original del modelo. No se trata de un transformer de texto convencional: el sistema combina un modelo de lenguaje "looped", dos codificadores de texto, un modelo de flujo (flow matching) y un decodificador espectral.

La relevancia de esta conversión radica en que permite ejecutar un modelo de generación musical en hardware de consumo mediante cuantización, algo poco habitual en esta categoría. El autor reporta pruebas cortas en una GPU de portátil con 8 GiB de VRAM, lo que sitúa el modelo en un rango accesible frente a alternativas que requieren GPUs de datacenter.

El repositorio ocupa 8,9 GB y contiene tres ficheros GGUF con distintas precisiones de almacenamiento. La licencia es la "ace-music-v1-flash-community", con restricciones específicas sobre servicios de generación musical y uso comercial que deben revisarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: modelo de lenguaje "looped" + dos codificadores de texto + embeddings musicales + modelo de flujo (flow matching) + decodificador espectral |
| Parametros totales | no disponible (el recuento del repo figura como no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | lm-int8.gguf (matrices W8 agrupadas repackadas como Q8_0 con escalas FP16); dit.gguf y decoder.gguf en FP16 |
| Idiomas soportados | no disponible (la entrada es texto descriptivo; el idioma de los prompts no se especifica) |
| Licencia | ace-music-v1-flash-community (license: other) |
| Formato de pesos | GGUF (tres ficheros) + tokenizer.json |
| Runtime requerido | acemusic.cpp (la arquitectura no funciona en otros runners) |
| Checkpoint base | ACE-Music/ACE-Music-V1-Flash, revision 24af681 |
| Tamano del repo | 8,9 GB |

## Arquitectura y entrenamiento

El modelo original no es un transformer monolítico. Según la model card de la conversión, el sistema se compone de un modelo de lenguaje con estructura "looped" (capas recurrentes sobre el mismo bloque), dos codificadores de texto, un conjunto de embeddings musicales y un modelo de flujo que genera la representación latente del audio, seguido de un decodificador espectral que la convierte en señal. Esta separación en etapas explica que el runtime cargue los componentes de forma secuencial.

La conversión no añade entrenamiento: renombra tensores, cambia la precisión de almacenamiento y adapta los layouts de kernels al runtime acemusic.cpp. El modelo de lenguaje se guarda en int8 con matrices W8 agrupadas repackadas como Q8_0 y escalas en FP16, mientras que el modelo de flujo y el decodificador mantienen matrices FP16. No se incluyen pesos de SheetSage2 ni modelos de transcripción, y no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO.

## Capacidades

- Generación de audio musical a partir de descripciones textuales (por ejemplo, "piano trio with brushed drums").
- Control de duración de la generación mediante el parámetro de segundos.
- Condicionamiento por tempo y tonalidad, aunque el autor advierte que pueden desviarse respecto a la petición.
- Renderizado de la salida a fichero de audio mediante la opción de render del runtime.
- Generación instrumental; no se documenta soporte de voz cantada ni letras.
- No se documenta tool calling, function calling ni comportamiento de agente.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado musical rápido: un compositor escribe una descripción de instrumentación y estilo y obtiene un clip de pocos segundos para evaluar ideas antes de producir en un DAW. La generación corta encaja con el flujo de trabajo iterativo.
- Bandas sonoras para prototipos de videojuegos: generar loops instrumentales breves para maquetas jugables, con la ventaja de ejecutarse en una GPU de portátil de 8 GiB.
- Pruebas de concepto en investigación de audio: usar el modelo como referencia reproducible en experimentos sobre generación condicionada por texto, gracias a la disponibilidad de los pesos en GGUF y al runtime abierto.
- Generación de jingles y cortinillas: clips cortos con instrumentación especificada, útiles para demos internas o contenido de baja criticidad.
- Educación y divulgación: demostrar en un taller cómo un pipeline de flow matching más decodificador espectral produce audio, ejecutándolo en hardware asequible.
- Evaluación de runtimes: comparar el rendimiento de acemusic.cpp frente a otras implementaciones, ya que la conversión está pensada como referencia para ese runtime concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona pruebas cortas en CUDA sobre una GPU de portátil con 8 GiB y advierte que el consumo de memoria y los tiempos varían según dispositivo, longitud del prompt y compilación.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el autor reporta pruebas en una GPU de portátil con 8 GiB de VRAM. El repo pesa 8,9 GB, por lo que se necesita espacio en disco y memoria suficiente para cargar las etapas de forma secuencial.
- GPU recomendadas: no disponibles de forma oficial. Por las pruebas citadas, una GPU consumer con 8 GiB o más es el mínimo razonable; GPUs de datacenter (A100, H100) no están documentadas para este runtime.
- Cabe en GPU consumer: sí, según la prueba del autor en 8 GiB, aunque sin margen confirmado.
- Opciones de despliegue: exclusivamente acemusic.cpp (compilación de binarios más scripts de Python para descarga y generación). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura requiere ese runtime.
- Latencia y throughput: no disponibles; dependen del dispositivo, la longitud del prompt y la compilación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| ACE Music V1 Flash (esta conversión) | no disponible | no disponible | GGUF | ace-music-v1-flash-community | acemusic.cpp |
| Modelos de generación musical comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La licencia ace-music-v1-flash-community impone restricciones específicas sobre servicios de generación musical y uso comercial; es obligatorio leer LICENSE y NOTICE antes de usar los pesos. La licencia MIT del repositorio de código no cubre los pesos.
- El modelo solo funciona con el runtime acemusic.cpp; no puede cargarse en herramientas estándar de GGUF.
- El tempo y la tonalidad son peticiones de condicionamiento y pueden desviarse de lo solicitado.
- No se incluyen pesos de SheetSage2 ni modelos de transcripción, por lo que no hay capacidades de transcripción musical.
- No hay información sobre sesgos, idiomas de prompt soportados ni tasas de alucinación en la documentación disponible.
- El recuento de parámetros figura como no verificado; no debe inferirse el tamaño del modelo a partir de los pesos ni estimar VRAM con ese dato.
- Las pruebas de rendimiento son anecdóticas (una GPU de 8 GiB) y no constituyen una garantía para otros dispositivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thepatch/ACE-Music-V1-Flash-GGUF
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Checkpoint base (revision 24af681): https://huggingface.co/ACE-Music/ACE-Music-V1-Flash/tree/24af681c6be59f85cca8213a898de2e0b854ea04
- Runtime acemusic.cpp: https://github.com/betweentwomidnights/acemusic.cpp
- Sitio del proyecto: https://acemusic.ai
