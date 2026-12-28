# XformAI-india/gemma-3n-E2B-it-xrt

## Resumen

gemma-3n-E2B-it-xrt es un empaquetado del checkpoint instructivo google/gemma-3n-E2B-it para el runtime propietario XformAI (`.xrt`), que acepta texto, imágenes y audio y devuelve texto. Lo publica el usuario XformAI-india en Hugging Face el 25 de diciembre de 2026, con licencia Gemma, y distribuye el modelo base en seis niveles de cuantización entre 3 y 16 bits, además de los codificadores de imagen y audio almacenados como bytes. El repositorio ocupa 32,9 GB.

Su relevancia es práctica: demuestra que un modelo multimodal de la familia Gemma 3n, normalmente inviable en un teléfono, cabe en 3794 MB a 4 bits y funciona en un móvil Dimensity 1200 a 13,3 tokens por segundo, además de procesar una imagen de 512 x 512 en 4,7 s y un audio de 11 s en 1,9 s. Se trata de un finetune declarado sobre el modelo base, pero la model card no documenta cómo se reentrenó ni qué pesos cambian, así que no hay medida de mejora frente al original. No hay descargas ni likes publicados y la ficha cubre un artefacto de despliegue experimental, no un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-3n-E2B-it, sin detalle en la model card; codificadores de imagen y audio incluidos) |
| Parametros totales | no disponible (el nombre del modelo base indica E2B; el desglose no se publica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits (formato `.xrt`) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | `.xrt` (empaquetado propietario de XformAI, con codificadores en bytes) |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura más allá de lo que indican los tags del repositorio: es una adaptación del checkpoint google/gemma-3n-E2B-it con entrada de texto, imagen y audio y salida de texto, donde los codificadores visual y acústico se almacenan como bytes dentro del paquete `.xrt`. La model card no describe capas, mecanismo de atención, ni si se aplica decodificación especulativa o atención lineal.

Sobre el entrenamiento, la ficha tampoco da datos: ni volumen de tokens, ni composición del dataset, ni si hubo RLHF o DPO en el original, y no explica qué parte del modelo diferencia este finetune del checkpoint base. Lo único verificable es que los pesos son los del modelo base y que se han cuantizado y empaquetado, no reentrenado (según la propia model card, "the weights are the base model's"). El autor tampoco hizo la comparación de puntuaciones contra la implementación de referencia con estos pesos, porque el checkpoint completo no cabía en la memoria de su máquina de pruebas.

## Capacidades

- Generación de texto a partir de prompts en lenguaje natural; en pruebas responde correctamente a preguntas factuales como el capital de Francia.
- Transcripción y comprensión de audio: dada una grabación de habla, la transcribe palabra por palabra; un audio de 11 s se procesa en 1,9 s en móvil a 4 bits.
- Comprensión de imagen: describe fotografías de forma detallada (el ejemplo de la model card es una manzana roja sobre una superficie de madera).
- Entrada multimodal combinada de texto, imagen y audio, con salida siempre textual.
- Ejecución en móvil y portátil mediante el runtime XformAI, con opción de usar la GPU gráfica del teléfono, aunque esta no aporta aceleración.
- No se documentan tool calling, function calling, modo agente ni razonamiento multi-paso.
- No se documenta soporte multimodal de video; queda explícitamente fuera del trabajo hecho.

## Casos de uso

- Transcripción de voz en aplicaciones móviles: el modelo convierte audio en texto en menos de dos segundos para grabaciones cortas en un Dimensity 1200 a 4 bits, lo que permite dictado y notas de voz sin conexión ni servidor.
- Descripción automática de imágenes en dispositivos de gama media: con 3794 MB de paquete, es posible generar pies de foto o resúmenes visuales al vuelo, procesando una imagen de 512 x 512 en 4,7 s.
- Asistentes conversacionales offline: al caber en memoria de un teléfono y funcionar con velocidad de texto, permite Dialogo en escenarios sin cobertura o con restricciones de privacidad, siempre que el runtime XformAI esté disponible.
- Accesibilidad: transcripción de contenido hablado para subtítulos o lectura asistida por voz en el propio dispositivo, evitando enviar audio a servicios en la nube.
- Prototipado de pipelines multimodales en portátil: los paquetes de 16, 8, 6 y 5 bits, de 10,8 GB a 4,3 GB, permiten comparar calidad y coste de memoria en una sola máquina con el mismo modelo.
- Validación de modelos Gemma 3n en entornos XformAI: equipos que ya usan el runtime pueden integrar la variante 4 bits como baseline de razonamiento sobre texto e imagen en pruebas de disponibilidad.
- Búsqueda de imágenes en bases locales: etiquetado visual de fotos en colecciones locales y alto rendimiento eléctrico, al no requerir tarjeta gráfica dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta medidas de despliegue en el teléfono Dimensity 1200 a 4 hilos y 4 bits: 13,3 tokens/s de generación, 4,7 s para codificar una imagen de 512 x 512 y 1,9 s para procesar un audio de 11 s. No hay datos de MMLU, HumanEval, GSM8K ni de calidad comparada con el checkpoint original.

## Requisitos de hardware

- VRAM/memoria según cuantización: contenedores del modelo de 10,8 GB (16 bits), 5,46 GB (8 bits), 4,9 GB (6 bits), 4,3 GB (5 bits), 3,8 GB (4 bits) y 3,57 GB (3 bits); el tamaño real de memoria en ejecución no se documenta.
- GPU recomendadas: no hay recomendaciones publicadas.
- GPU de consumo: no hay datos, pero la referencia del autor es un portátil con una variante de 16 bits y un procesador de telefono Dimensity 1200, por lo que el despliegue objetivo es sin GPU dedicada.
- En móvil: solo con 4 bits, que cabe en la memoria del terminal; en Dimensity 1200 a 4 hilos da 13,3 tokens/s. Los tamaños de 3, 5, 6, 8 y 16 bits no se ejecutaron en el móvil por exceder su memoria.
- Opciones de despliegue: únicamente el runtime XformAI (archivos `.xrt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Aceleración por GPU en el móvil: pedida la GPU gráfica, las respuestas son las mismas y no más rápidas.
- Limitaciones del análisis: no se probaron anchuras de cuantización distintas de 4 bits en el móvil ni se compararon resultados con la implementación de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del artefacto | Contexto | Licencia | Estado en la información disponible |
|---|---|---|---|---|---|
| gemma-3n-E2B-it-xrt | Paquete `.xrt` de Gemma 3n E2B-it, multimodal (texto, imagen, audio) | 3,57 GB a 10,8 GB según bits | no disponible | Gemma Terms of Use | Disponible en HF, sin descargas ni likes |
| google/gemma-3n-E2B-it | Checkpoint original referenciado como base | no disponible | no disponible | Gemma Terms of Use | Existe y es citado; sin datos de comparativa |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay información en la búsqueda web |

## Limitaciones y advertencias

- No existe comparación de puntuación entre estos pesos y la implementación de referencia; el autor no pudo hacerla porque el checkpoint no cabía en su máquina de pruebas.
- La ejecución solo está validada en el teléfono a 4 bits; los paquetes de 3, 5, 6, 8 y 16 bits no se probaron en móvil.
- No se documenta soporte de video, ni resultados de benchmarks de calidad, ni idiomas, ni contexto máximo.
- La licencia es Gemma Terms of Use: hay que revisar las condiciones para uso comercial y distribución antes de integrarlo en producto.
- El formato `.xrt` es propio de XformAI: no hay rutas estándar como GGUF o safetensors descritos, lo que limita la portabilidad fuera de ese runtime.
- Riesgo de alucinación no evaluado; la model card solo aporta ejemplo de una respuesta correcta y una descripción de imagen.
- El motivo real de llamarlo "finetune" no se explica: los pesos declarados son los del modelo base, cuantizados; no hay evidencia de mejora de calidad.
- La GPU del móvil no aporta aceleración, así que no debe contarse con ella para reducir latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XformAI-india/gemma-3n-E2B-it-xrt
- Modelo base: https://huggingface.co/google/gemma-3n-E2B-it
- Runtime XformAI: no disponible (la model card no incluye enlace)
- Paper, blog o demo adicionales: no disponibles en la búsqueda web
