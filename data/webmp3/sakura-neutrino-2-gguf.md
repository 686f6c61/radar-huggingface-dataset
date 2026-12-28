# webmp3/Sakura-Neutrino-2-GGUF

## Resumen

Sakura-Neutrino-2-GGUF es una conversión comunitaria a formato GGUF de Neutrino-2, un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros desarrollado por Fermion Research y derivado de Inkling-2-Mini de Thinking Machines Lab. La conversión la mantiene el usuario webmp3 y empaqueta los pesos comprimidos originales de Fermion en un único archivo de 5,23 GB, sin recuantizar los expertos, lo que permite ejecutar un modelo de 26,4B en hardware de consumo.

Su relevancia radica en dos factores: por un lado, el modelo es multimodal (entrada de imagen y texto) y dispone de modo de razonamiento con etiquetas think; por otro, la conversión almacena los expertos a 1,34 bits por peso mediante el códec propietario de Fermion, lo que exige una versión parcheada de llama.cpp. El repositorio incluye un binario listo para Windows con backend Vulkan, un archivo draft para decodificación especulativa y un proyector multimodal para entrada de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 26,4B (1.671.217.392 parametros en los metadatos del Hub para el archivo GGUF) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Exclusivamente el formato empaquetado de Fermion a 1,34 bits por peso para los expertos; sin recuantizacion adicional |
| Idiomas soportados | Ingles (en), aleman (de), chino (zh) |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | GGUF (archivo principal de 5,23 GB), mas archivo draft de 245 MB y proyector mmproj Q8_0 de 346 MB |
| Tamano del repositorio | 5,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | FermionResearch/Neutrino-2 |

## Arquitectura y entrenamiento

Neutrino-2 es un modelo de mezcla de expertos de 26,4B parámetros construido por Fermion Research a partir de Inkling-2-Mini de Thinking Machines Lab. La conversión Sakura no modifica la arquitectura: únicamente reescribe los pesos comprimidos de Fermion en el contenedor GGUF, manteniendo el códec propietario de los expertos a 1,34 bits por peso. El convertidor realizó una comprobación contra el código de Fermion para cada parte probada, con una desviación máxima del 0,4 %.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo incorpora un modo de razonamiento con etiquetas think, controlable mediante `reasoning_effort` en los kwargs de la plantilla de chat. La decodificación especulativa está soportada mediante un archivo draft dedicado: en las pruebas del autor se aceptaron 88 de 90 tokens draft generando el mismo texto que sin draft. El soporte de Vulkan y las modificaciones a llama.cpp provienen del proyecto danslo/neutrino2-vulkan (MIT), con una mejora de velocidad en CPU de paul-cch/which-gguf (MIT).

## Capacidades

- Generación de texto conversacional en inglés, alemán y chino.
- Razonamiento con modo thinking activable o desactivable (`reasoning_effort: "none"`).
- Entrada de imágenes mediante el proyector mmproj-Inkling-2-Mini-Q8_0.gguf (verificación de colores en imágenes de prueba: 3 de 3).
- Tool calling / function calling: con thinking activado, las dos peticiones de prueba llamaron a la herramienta correcta con los valores correctos; con thinking desactivado el modelo solo anunciaba la llamada, por lo que se recomienda mantener el razonamiento activo para herramientas.
- Generación de código (incluida en las pruebas de preguntas cortas: 12 de 12 en inglés, alemán, chino y código).
- Decodificación especulativa con archivo draft opcional.
- API compatible con OpenAI en el servidor incluido (`http://127.0.0.1:8080/v1`).
- Capacidad de rechazo ante prompts sensibles: 39 de 40 con thinking desactivado.

## Casos de uso

- Asistente conversacional local en Windows: el paquete incluye un llama.cpp parcheado con Vulkan y un script `start.cmd` que arranca un servidor con API compatible con OpenAI, adecuado para prototipos de chat en equipos con GPU AMD o CPU con AVX2.
- Análisis de imágenes en local: con el proyector mmproj Q8_0 se pueden enviar imágenes junto a texto para tareas de descripción o verificación visual, sin depender de servicios en la nube.
- Agentes con tool calling: manteniendo el modo thinking activo, el modelo selecciona herramientas y parámetros correctamente en las pruebas realizadas, lo que permite integrarlo en flujos de automatización con llamadas a funciones.
- Razonamiento multi-paso con decodificación especulativa: el archivo draft acelera la generación manteniendo la misma salida (88 de 90 tokens aceptados), útil en tareas de razonamiento largo donde la latencia importa.
- Despliegue multilingüe en inglés, alemán y chino: cubre atención al cliente o generación de contenido en esos tres idiomas sin modelos adicionales.
- Evaluación e investigación de MoE de baja precisión: el formato a 1,34 bits por peso permite estudiar el comportamiento de modelos de 26,4B en hardware modesto, con perplexidad medida de 5,24 ± 0,43 en un texto corto de validación.
- Generación de código asistida en local: las pruebas de preguntas cortas incluyeron código con 12 de 12 aciertos, adecuado para autocompletado o explicación de fragmentos en entornos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona únicamente pruebas propias en máquinas de GitHub sin GPU:

| Prueba | Resultado |
|---|---|
| Rechazos en 40 prompts sensibles (thinking off) | 39 de 40 |
| Preguntas cortas (ingles, aleman, chino, codigo) | 12 de 12 |
| Colores en imagenes de prueba | 3 de 3 |
| Perplejidad en texto corto de validacion (menor es mejor) | 5,24 ± 0,43 |
| Tokens draft aceptados (mismo texto que sin draft) | 88 de 90 |

El autor de soporte Vulkan reporta 77 tokens/s en una Radeon 8060S bajo Linux, y entre 95 y 98 tokens/s con el archivo draft. El autor de la conversión no ha probado el paquete en GPU.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 5,23 GB; con el draft (245 MB) y el proyector (346 MB) el total ronda los 5,8 GB. La VRAM necesaria para inferencia depende del backend y del contexto, no disponible.
- GPU recomendadas: no hay pruebas del autor en GPU; el soporte Vulkan apunta a GPUs AMD (reporte de 77 tokens/s en Radeon 8060S). Existe un fork CUDA (hirokidesuyo/neutrino2-cuda) no probado con estos archivos.
- GPU de consumo: el tamaño de 5,23 GB cabe en GPUs con 8 GB o más de VRAM, aunque no se ha verificado en modelos concretos como RTX 4090.
- CPU: funciona en CPU con AVX2; el paquete Windows se arrancó desde el zip y respondió correctamente en el procesador.
- Opciones de despliegue: llama.cpp parcheado (incluido para Windows Vulkan), servidor con API OpenAI-compatible, forks Vulkan (danslo/neutrino2-vulkan) y CUDA (hirokidesuyo/neutrino2-cuda). Stock llama.cpp, LM Studio y Ollama no pueden abrir estos archivos.
- Latencia y throughput: 77 tokens/s en Radeon 8060S bajo Linux; 95-98 tokens/s con draft. Sin datos para otras GPUs.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de modelos comparables de la misma categoría (MoE multimodal de ~26B) en la información disponible.

## Limitaciones y advertencias

- Requiere una versión parcheada de llama.cpp; las herramientas estándar (llama.cpp oficial, LM Studio, Ollama) no abren estos archivos.
- El formato de expertos a 1,34 bits por peso es propietario de Fermion; la compatibilidad futura depende de mantener los parches.
- Licencia Fermion Community License 1.1: gratuita para individuos, investigadores y organizaciones con ingresos y financiación inferiores a 1 millón de dólares; las mayores necesitan licencia de Fermion. Los archivos deben redistribuirse bajo la misma licencia y las salidas no pueden usarse para entrenar otros modelos de lenguaje.
- Con thinking desactivado, el tool calling solo anuncia la llamada sin ejecutarla; mantener el razonamiento activo para herramientas.
- Con thinking desactivado y servidor arrancado sin `start.cmd`, es necesario configurar `--chat-template-kwargs` para evitar un `<|end_message|>` espurio al final de cada respuesta.
- Idiomas limitados a inglés, alemán y chino; no se declara soporte de español.
- Riesgo de alucinación no evaluado con benchmarks; la perplejidad medida (5,24 ± 0,43) proviene de un texto corto y no es concluyente.
- No se ha probado en GPU por el autor de la conversión; el rendimiento en tarjetas gráficas concretas es desconocido.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Neutrino-2-GGUF
- Modelo base: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Proyector multimodal: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Soporte Vulkan y convertidor: https://github.com/danslo/neutrino2-vulkan
- Soporte CUDA: https://github.com/hirokidesuyo/neutrino2-cuda
- Mejora de velocidad en CPU: https://github.com/paul-cch/which-gguf
