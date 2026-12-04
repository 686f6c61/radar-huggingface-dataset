# William-WSDS/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es una conversión a formato GGUF del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario William-WSDS para su uso en embraOS, un sistema operativo que ejecuta modelos de forma nativa sobre la CPU de la máquina mediante la versión de llama.cpp integrada en la imagen del sistema. No se trata de un modelo nuevo ni de un ajuste fino: es el modelo original de Qwen convertido a GGUF y cuantizado a Q4_K_M con llama.cpp 1.0.0, sin cambios en la plantilla de chat ni en los pesos más allá de la cuantización.

El modelo base es un transformer multimodal de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) con capacidad de entrada de imagen y texto (pipeline image-text-to-text) y una ventana de contexto de 262.144 tokens. El repositorio incluye dos ficheros: el modelo cuantizado a Q4_K_M y el proyector multimodal (mmproj) en F16, necesario para procesar imágenes.

La relevancia de esta ficha es doble: por un lado documenta una cuantización práctica de un modelo de ~9B con contexto muy largo y visión, lista para ejecutarse en CPU con llama.cpp; por otro, ilustra un caso de empaquetado de modelos para un sistema operativo concreto, con verificación por sha256 y ficheros fijados por revisión. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (entrada de imagen y texto); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q4_K_M (modelo); F16 (proyector multimodal) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo y mmproj) |
| Tamano del modelo Q4_K_M | 5.831.992.608 bytes (~5,4 GiB) |
| Tamano del proyector F16 | 918.165.952 bytes (~875 MiB) |
| Tamano total del repo | 7,7 GB |
| Revision del modelo base | c202236235762e1c871ad0ccb60c8ee5ba337b9a |
| Herramienta de conversion | llama.cpp v1.0.0 (convert_hf_to_gguf.py + llama-quantize) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-9B es un transformer multimodal que acepta texto e imágenes como entrada. La model card del repositorio GGUF no describe la arquitectura interna del modelo original (número de capas, atención, etc.), por lo que esos detalles no están disponibles en la información proporcionada. Sí se confirma que el modelo fue entrenado para una ventana de contexto de 262.144 tokens y que incorpora un mecanismo de predicción de varios tokens a la vez: el convertidor escribe el bloque `qwen35.nextn_predict_layers = 1` (144 MiB del fichero), que llama.cpp 1.0.0 no utiliza y reporta al cargar como "model has unused tensor".

La conversión se realizó en dos pasos: primero se convirtió el modelo a BF16 con `convert_hf_to_gguf.py`, y después se cuantizó a Q4_K_M con `llama-quantize`. El fichero resultante contiene 394 tensores: 175 en Q4_K (3.593 MiB), 35 en Q6_K (1.954 MiB) y 184 en F32 (4 MiB). El proyector multimodal se generó aparte con la opción `--mmproj` en F16, con 334 tensores (112 en F16, 864 MiB; 222 en F32, 12 MiB) y tipo de proyector `qwen3vl_merger`. La elección de F16 en lugar de BF16 para el proyector responde a que llama.cpp 1.0.0 tiene código vectorial para F16 tanto en Arm como en x86, pero para BF16 solo en x86; con BF16, codificar una imagen tardaba entre 11 y 14 minutos en cuatro núcleos de Apple Silicon. La diferencia entre ambos formatos afecta a 157.673 de los 456.010.480 valores del proyector (0,03 %), con una desviación máxima de 3e-8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, más allá de lo que pueda contener la model card original de Qwen, que no se incluye en la información proporcionada.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como "conversational" y mantiene una plantilla de chat propia del modelo original, sin modificar.
- Comprensión de imágenes: el pipeline es image-text-to-text y el proyector `qwen3vl_merger` permite procesar imágenes; llama.cpp 1.0.0 lee imágenes a través de él, pero no vídeo.
- Contexto largo: ventana de 262.144 tokens, adecuada para documentos extensos o conversaciones multi-turno prolongadas.
- Razonamiento y matemáticas: capacidad esperable en un modelo de la familia Qwen3.5, aunque no se aportan benchmarks que la cuantifiquen en la información disponible.
- Modo de pensamiento (thinking): la model card remite a la card de Qwen para el interruptor de pensamiento y el muestreo; el modelo base dispone de etiquetas think, pero su comportamiento exacto no se detalla aquí.
- Tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información proporcionada.
- Multilingüismo: los idiomas soportados figuran como no disponibles en los metadatos del repositorio.

## Casos de uso

- Procesamiento de documentos con imágenes en local: el modelo puede recibir una página escaneada o una captura y generar texto descriptivo o extractado, gracias a su entrada multimodal y a su contexto de 262.144 tokens, que permite encadenar varias páginas en una sola petición.
- Asistente conversacional en CPU sin GPU: al estar cuantizado a Q4_K_M (5,4 GiB) y ejecutarse con llama.cpp, puede desplegarse en equipos sin acelerador dedicado, lo que encaja en entornos de escritorio o servidores modestos.
- Análisis de imágenes en flujos de accesibilidad: describir el contenido de imágenes para generar texto alternativo o resúmenes, usando el proyector F16 y el servidor llama.cpp con `--image-min-tokens 1024 --image-max-tokens 1024`.
- Resumen de conversaciones o hilos largos: la ventana de 262.144 tokens permite resumir hilos de correo, transcripciones o documentación extensa sin truncar el contexto.
- Prototipado de aplicaciones multimodales en embraOS: al ser un modelo nativo del sistema operativo, sirve para probar integraciones de visión y texto dentro de esa plataforma con ficheros verificados por sha256.
- Extracción de información estructurada a partir de capturas o formularios: combinar la entrada de imagen con instrucciones de texto para obtener campos concretos en formato JSON, siempre que se valide la salida por el riesgo de alucinación.
- Evaluación comparativa de cuantizaciones: el repositorio conserva en su historial la versión BF16 del proyector, lo que permite comparar el comportamiento de F16 frente a BF16 en tareas de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas multimodales, y tampoco se aportan datos de latencia o throughput más allá de la observación cualitativa sobre el tiempo de codificación de una imagen con el proyector en BF16 (11 a 14 minutos en cuatro núcleos de Apple Silicon), que motivó el cambio a F16.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero del modelo Q4_K_M ocupa 5.831.992.608 bytes (~5,4 GiB) y el proyector F16 918.165.952 bytes (~875 MiB); hay que sumar la memoria para el contexto KV, que crece con la longitud de contexto y no se cuantifica en la información disponible.
- GPU recomendadas: no se especifican en la información proporcionada; el caso de uso documentado es ejecución en CPU con llama.cpp.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño, el modelo Q4_K_M podría caber en GPUs con 8 GB o más de VRAM, pero no hay validación en la información disponible.
- Despliegue: llama.cpp 1.0.0 con `llama-server`, usando el comando documentado: `llama-server -m Qwen3.5-9B-Q4_K_M.gguf --mmproj mmproj-Qwen3.5-9B-F16.gguf --image-min-tokens 1024 --image-max-tokens 1024`.
- Otras opciones de despliegue (vLLM, Ollama, TGI): no documentadas en la información proporcionada; el formato GGUF es compatible con llama.cpp y con herramientas que lo consumen, pero no se confirma su funcionamiento.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de codificación de imagen con el proyector en BF16 (11-14 minutos en cuatro núcleos de Apple Silicon) y se indica que F16 es más rápido en Arm, sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparación rigurosa. Como referencia estructural, el propio modelo base Qwen/Qwen3.5-9B (Apache-2.0, 9,2B parámetros, contexto de 262.144 tokens, multimodal) es la alternativa directa en formato safetensors/BF16, mientras que esta ficha describe su versión GGUF Q4_K_M para llama.cpp; no se dispone de datos para comparar con otras familias.

## Limitaciones y advertencias

- La cuantización Q4_K_M puede alterar el comportamiento del modelo y reducir su precisión respecto al original en BF16; el autor lo advierte explícitamente.
- Los ficheros son modificados y no están probados, aprobados ni respaldados por el equipo de Qwen; Ward Software Defined Systems LLC no está afiliada al equipo de Qwen.
- El proyector en F16 difiere del BF16 original en 157.673 de 456.010.480 valores (0,03 %), con una desviación máxima de 3e-8; es una diferencia pequeña pero real.
- llama.cpp 1.0.0 no utiliza el bloque de predicción de varios tokens (`qwen35.nextn_predict_layers = 1`) y lo reporta como tensor sin usar; no se aprovecha esa capacidad.
- El proyector solo procesa imágenes, no vídeo, según la model card.
- El servidor exige al menos 1.024 tokens por imagen; imágenes con más detalle pueden requerir ajustes y consumir más contexto.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan evaluaciones específicas de fiabilidad en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no disponibles en los metadatos; conviene validar el comportamiento en castellano antes de usarlo en producción.
- Licencia Apache-2.0: permite uso comercial, pero al ser ficheros modificados conviene conservar el aviso de cambios y la atribución al modelo original; en embraOS, estos ficheros se rigen además por la sección 5 y el anexo A de la licencia de embraOS.
- El repositorio tiene 515 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/William-WSDS/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS
- Licencia de embraOS: https://github.com/Ward-Software-Defined-Systems/embraOS/blob/main/LICENSE
- Revisión del modelo base usada en la conversión: c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Revisión del repositorio con el proyector BF16 original: 2d2c56225c331a43c09f12c7479557c9c6d0969b
