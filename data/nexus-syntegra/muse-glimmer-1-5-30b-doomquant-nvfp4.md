# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4

## Resumen

Muse Glimmer 1.5 30B DoomQuant NVFP4 es una version cuantizada a 4 bits en formato NVFP4 del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por meta-models y cuantizado por nexus-syntegra. El modelo base es un modelo de 29.776.626.688 parametros con una ventana de contexto de 1.048.576 tokens, orientado a conversacion, lectura de imagenes, llamada a herramientas (tool calling) y razonamiento previo a la respuesta (modo de pensamiento con etiquetas think).

La cuantizacion DoomQuant NVFP4 reduce el tamano de descarga de 59,55 GB a 21,44 GB (un 64% menos) manteniendo, segun el autor, la misma siguiente palabra en el 93,1% de los casos frente al modelo original. Esta disenada especificamente para vLLM sobre GPUs NVIDIA Blackwell (RTX 50 series y B200), con un promedio de 5,05 bits por parametro y un enfoque de cuantizacion centrado en calidad, velocidad y tamano en ese orden.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de casi 30.000 millones de parametros con contexto de un millon de tokens en hardware de consumo Blackwell, con un rendimiento informado de 9.510 tokens por segundo en lectura y 4.696 tokens por segundo en generacion agregada con 128 conversaciones concurrentes sobre una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tags: multimodal, vision, image-text-to-text, reasoning) |
| Parametros totales | 29.776.626.688 (segun informacion del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, ~5,05 bits por parametro en promedio), compressed-tensors; variantes hermanas INT4 W4A16 e INT4 W4A16-L |
| Idiomas soportados | ingles (probado en ingles); el autor del modelo base no lista idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca vllm) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna del modelo base (tipo de transformer, atencion, mezcla de expertos o datos de entrenamiento). La model card del modelo cuantizado no describe la arquitectura del original ni el numero de tokens de preentrenamiento, la composicion del dataset ni el metodo de alineacion (RLHF/DPO).

Lo que si se detalla es el proceso de cuantizacion DoomQuant: se parte del modelo original de 59,55 GB, se calibra cada formato para el modelo concreto y el runtime que lo ejecuta (vLLM), y se mide la fidelidad frente al original mediante la metrica "drift" (0 = copia perfecta, menor es mejor). Segun el autor, NVFP4 presenta un drift de 51,0 frente a 0 del original, y supone una mejora del 37% en drift respecto a una cuantizacion NVFP4 estandar (W4A4) del mismo tamano. La validacion se realizo sobre 266.799 tokens de texto no visto durante la cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Lectura de imagenes (pipeline image-text-to-text) y respuestas multimodales.
- Razonamiento previo a la respuesta mediante modo de pensamiento (etiquetas think).
- Soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso derivadas del soporte de herramientas.
- Contexto largo: hasta 1.048.576 tokens, adecuado para documentos extensos.
- Despliegue directo en vLLM como modelo estandar comprimido (compressed-tensors).

## Casos de uso

- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes legales o informes anuales en una sola peticion, y el formato NVFP4 prioriza velocidad de lectura (9.510 tokens por segundo), de modo que la respuesta comienza antes.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial largo y soporta tool calling para consultar sistemas internos, con una latencia inferior a la de un modelo de 30B sin cuantizar en la misma GPU.
- Automatizacion de agentes: las capacidades de function calling y razonamiento con etiquetas think permiten orquestar flujos multi-paso (busqueda, calculo, actualizacion de bases de datos) en servidores con GPUs Blackwell.
- Procesamiento de imagenes con texto asociado: lectura de capturas, facturas o documentacion tecnica acompanada de preguntas en lenguaje natural, gracias al pipeline image-text-to-text.
- Asistentes de desarrollo en local: ejecucion de un modelo de casi 30.000 millones de parametros en una RTX 5090 o B200 con licencia Apache 2.0, sin depender de APIs externas.
- Servicios con concurrencia alta: el rendimiento de 4.696 tokens por segundo agregados con 128 conversaciones concurrentes permite desplegar cargas multiusuario en una sola GPU.
- Investigacion en compresion de modelos: util como referencia reproducible para comparar cuantizacion NVFP4 frente a INT4 (W4A16/W4A16-L) y el modelo original, midiendo drift y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento publicados son metricas internas del autor de la cuantizacion:

| Metrica | NVFP4 | W4A16 | W4A16-L | Original |
|---|---|---|---|---|
| Descarga | 21,44 GB | 20,20 GB | 21,44 GB | 59,55 GB |
| Misma siguiente palabra, de 100 | 93,1 | 93,9 | 95,2 | 100 |
| Drift (menor es mejor) | 51,0 | 39,7 | 24,7 | 0 |
| Generacion 1 chat (tokens/s, RTX 5090) | 64 | 94 | 88 | no medido |
| Generacion 128 chats (tokens/s total, RTX 5090) | 4.696 | no disponible | no disponible | no medido |
| Lectura (tokens/s) | 9.510 | 4.481 | 4.471 | no medido |
| Bits por parametro (media) | 5,05 | no disponible | no disponible | 16 |

## Requisitos de hardware

- VRAM estimada: no disponible como dato explicito. El tamano de descarga del repo es de 21,5 GB; el autor indica que cabe en NVIDIA RTX 50 series y B200, sin cifras de VRAM consumida.
- GPU recomendadas: NVIDIA RTX 50 series (Blackwell) y NVIDIA B200; el formato NVFP4 requiere hardware Blackwell.
- GPU de consumo: si, segun el autor, en GPUs Blackwell de la serie RTX 50 (se妓ala pruebas sobre RTX 5090).
- Opciones de despliegue: vLLM con una build posterior a la release 0.36.0 (kernel Humming para mixed precision y nvfp4_w4a16). No se mencionan llama.cpp, Ollama ni TGI; el modelo esta empaquetado para vLLM.
- Latencia y throughput: 64 tokens por segundo generando un chat y 9.510 tokens por segundo en lectura sobre RTX 5090; 4.696 tokens por segundo agregados con 128 conversaciones simultaneas.

## Comparativa con modelos similares

| Modelo | Descarga | Contexto | Fidelidad al original | Licencia | Estado |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B DoomQuant NVFP4 (este repo) | 21,44 GB | 1.048.576 | 93,1% misma siguiente palabra; drift 51,0 | apache-2.0 | Disponible para vLLM |
| Muse Glimmer 1.5 30B DoomQuant INT4 W4A16 | 20,20 GB | no disponible en la info (modelo hermano) | 93,9% misma siguiente palabra; drift 39,7 | apache-2.0 | Disponible |
| Muse Glimmer 1.5 30B DoomQuant INT4 W4A16-L | 21,44 GB | no disponible en la info (modelo hermano) | 95,2% misma siguiente palabra; drift 24,7 | apache-2.0 | Disponible |
| Muse Glimmer 1.5 30B original | 59,55 GB | 1.048.576 | 100% (referencia) | apache-2.0 | Disponible |

No se dispone de comparaciones con otros modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: el modelo coincide con el original en la siguiente palabra el 93,1% de las veces, lo que implica riesgo de errores adicionales frente al modelo sin cuantizar.
- El drift de 51,0 es el mayor de las tres variantes; W4A16-L ofrece un 52% menos de drift con el mismo tamano de descarga, a costa de menor velocidad de lectura (4.471 frente a 9.510 tokens/s).
- El modelo solo esta probado en ingles; el autor del modelo base no lista idiomas soportados, por lo que el uso en castellano no esta validado.
- Restriccion de hardware: NVFP4 solo funciona en GPUs NVIDIA Blackwell; en arquitecturas anteriores requiere emplear las variantes W4A16 o el modelo original.
- La release 0.36.0 de vLLM no soporta el modelo; es necesario instalar una build concreta (wheels.vllm.ai/83481a0be75d53661dd3400079590c0e904c41dc) y configurar los kernels Humming.
- Al ser un modelo multimodal de casi 30.000 millones de parametros cuantizado izado por un tercero, conviene validar con datos propios la fidelidad de razonamiento y de llamada a herramientas antes de llevarlo a produccion.
- El recuento de parametros aparece marcado como no verificado en la metadata de Hugging Face; las cifras de tamano se basan en la model card.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso correspondiente.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4
- Variante INT4 W4A16: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16
- Variante INT4 W4A16-L: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16-L
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referencia indicada en la model card; no se proporciona URL directa)
- Build de vLLM requerida: https://wheels.vllm.ai/83481a0be75d53661dd3400079590c0e904c41dc
