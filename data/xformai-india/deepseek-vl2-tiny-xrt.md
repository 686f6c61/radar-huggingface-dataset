# XformAI-india/DeepSeek-VL2-tiny-xrt

## Resumen

DeepSeek-VL2-tiny-xrt es un paquete de cuantización del modelo multimodal deepseek-ai/deepseek-vl2-tiny, preparado por XformAI-india para su propio runtime de inferencia denominado XRT (formato `.xrt`). El modelo base es un vision-language model de tipo mixture-of-experts (MoE) desarrollado por DeepSeek, capaz de procesar texto e imágenes para tareas de image-text-to-text, como responder preguntas sobre fotografías o mantener conversaciones multimodales.

La relevancia de este paquete radica en que ofrece seis variantes cuantizadas (q16, q8, q6, q5, q4 y q3) generadas a partir del checkpoint completo en precisión de 16 bits, lo que permite desplegar el modelo en hardware muy limitado. Según la model card, la variante de 4 bits se ejecutó en un teléfono móvil (MediaTek Dimensity 1200 con 8 GB de RAM), abriendo en 2,9 segundos y generando entre 23 y 39 tokens por segundo, e incluso aprovechando la GPU integrada (Mali-G77) para acelerar el prefill.

El modelo base tiene 12 capas de 1280 dimensiones, con once de ellas enrutando cada token a 6 de 64 expertos. El encoder de imagen procesa la imagen en teselas de 384 x 384 píxeles, generando 421 vectores por tesela. Este paquete no incluye pesos en safetensors ni GGUF, sino exclusivamente en el formato propietario `.xrt` del runtime de XformAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con 12 capas de 1280 dimensiones; 11 capas MoE con 6 de 64 expertos por token |
| Parametros totales | no disponible (el repo ocupa 19,9 GB; el pack q16 pesa 6.716.278.376 bytes) |
| Parametros activos | no disponible en cifras absolutas; se activan 6 de 64 expertos por capa en 11 de 12 capas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q16 (16 bits), q8, q6, q5, q4, q3; el encoder de imagen a 16 bits en q16 y a 8 bits en el resto; q3 usa 3 bits en capas y expertos y 4 bits en las tablas de palabras |
| Idiomas soportados | no disponible |
| Licencia | DeepSeek Model License (license: other, license_name: deepseek) |
| Formato de pesos | `.xrt` (runtime propietario XRT de XformAI); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base deepseek-vl2-tiny es un transformer multimodal con arquitectura mixture-of-experts: 12 capas de 1280 dimensiones, de las cuales once enrutan cada token a 6 de 64 expertos. El encoder visual procesa la imagen como teselas de 384 x 384 píxeles, con 27 capas sobre 729 parches por tesela, produciendo 421 vectores por imagen de una sola tesela. Las imágenes de mayor tamaño se leen como la imagen completa más sus teselas, con coste adicional por cada tesela.

Este paquete concreto no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO). La model card únicamente documenta el proceso de cuantización: los seis packs se generan desde el checkpoint publicado en precisión completa (2026-12-07), el pack de 16 bits conserva los valores como floats de 16 bits y cada pack más estrecho se redondea desde esos mismos valores. El pack de 3 bits se redondea usando las entradas registradas de veinte prompts. No se mencionan innovaciones de decodificación especulativa ni atención lineal más allá del propio runtime XRT.

## Capacidades

- Generación de texto conversacional multi-turno mediante el formato de chat `<|User|>: pregunta`, línea en blanco, `<|Assistant|>:`.
- Respuesta a preguntas sobre imágenes (image-text-to-text): descripción de fotografías, identificación de objetos y escenas.
- Razonamiento básico y matemáticas sencillas: la model card reporta respuestas correctas a sumas como 12 + 30 = 42.
- Generación de código: se verificó con una petición de función factorial en Python, resuelta correctamente en todas las variantes.
- Conocimiento factual: se comprobó con la pregunta sobre la capital de Francia, respondida correctamente en todos los packs.
- Ejecución en CPU y en GPU integrada (el prefill de prompts de 48 tokens o más puede usar la GPU mientras los expertos enrutados corren en CPU en paralelo).
- No se reportan capacidades de tool calling, function calling, agentes, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistencia visual en dispositivos móviles: el pack q4 se ejecutó en un Dimensity 1200 con 8 GB de RAM describiendo correctamente una fotografía (una gaviota sobre rocas junto a agua azul con barcos) en 6,3 segundos de lectura de imagen y 81 tokens en 2,0 segundos, lo que lo hace apto para aplicaciones de accesibilidad o descripción de imágenes sin conexión.
- Preguntas y respuestas sobre documentos o capturas: el modelo responde a preguntas sobre una imagen concreta; con prompts de 447 tokens el prefill fue de 2,85 a 2,96 segundos usando la GPU integrada, adecuado para consultas puntuales sobre capturas de pantalla.
- Despliegue en entornos con hardware muy restringido: los packs q3 (1,94 GB) y q4 (2,27 GB) permiten ejecutar un modelo multimodal en equipos sin GPU dedicada, con latencias de decodificación de 34 a 43 tokens por segundo en CPU de portátil.
- Prototipado rápido de aplicaciones vision-language: el pack q16 (6,72 GB) sirve como referencia de fidelidad (coincidencia del 100 % con el modelo original en las pruebas realizadas) para validar respuestas antes de pasar a cuantizaciones más agresivas.
- Clasificación y descripción de imágenes en pipelines ligeros: la lectura de una tesela de 384 x 384 produce 421 vectores, lo que permite integrar descripciones automáticas en flujos de catalogación de imágenes con coste computacional acotado.
- Evaluación comparativa de cuantizaciones: los seis packs, con métricas de acuerdo frente a 16 bits (98,5 % en q8, 95,4 % en q5, 90,4 % en q4, 86,3 % en q3), permiten a un equipo medir el compromiso entre tamaño y calidad antes de fijar una variante en producción.
- Pruebas de chat multimodal en local: el formato de conversación verificado contra el código del autor facilita integrar el modelo en aplicaciones de chat de escritorio sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta métricas internas de fidelidad de cuantización y velocidad:

| Metrica | q16 | q8 | q6 | q5 | q4 | q3 |
|---|---|---|---|---|---|---|
| Tamano (bytes) | 6.716.278.376 | 3.375.281.384 | 2.998.455.656 | 2.631.730.536 | 2.265.005.416 | 1.939.649.896 |
| Acuerdo con 16 bits (197 posiciones, 8 preguntas) | referencia | 98,5 % | 97,5 % | 95,4 % | 90,4 % | 86,3 % |
| Tokens escritos por segundo (portatil, 4 hilos) | 16 | 28 | 28-31 | 25-28 | 35-39 | 34-43 |
| Tiempo de apertura | 0,1 s | 0,1 s | 2,8 s | ~3 s | 0,1 s | 3,5 s |

Pruebas adicionales reportadas: en el portátil, el pack q16 coincidió con el modelo original en la primera elección en 41 de 41 posiciones de tres textos, y los vectores del encoder de imagen para una tesela fueron idénticos (coseno 1,000000). En el teléfono Dimensity 1200 con el pack q4, la lectura de imagen tardó 5,6 s (CPU) y 6,3 s en la app; con GPU activada, un prompt de 447 tokens se procesó en 2,85-2,96 s frente a 4,15 s en CPU, y un texto de 111 tokens en 0,81 s frente a 1,15 s.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 1,94 GB (q3) y 2,27 GB (q4) hasta 6,72 GB (q16). En el teléfono con pack q4, la app ocupó 2,6 GB en CPU y 2,9 GB con GPU.
- GPU recomendadas: no se especifican GPU de escritorio en la información disponible. El runtime documenta uso de GPU integrada Mali-G77 en un Dimensity 1200; con todos los expertos en GPU se necesitarían unos 2,6 GB de memoria gráfica.
- Cabe en GPU de consumo: no hay datos específicos para RTX 4090, A100 o H100; por tamaño, los packs q3-q8 caben en cualquier GPU de consumo con 4-8 GB de VRAM, aunque no se ha verificado en la documentación.
- Opciones de despliegue: exclusivamente el runtime XRT de XformAI (formato `.xrt`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en portátil con 4 hilos, de 16 tokens/s (q16) a 43 tokens/s (q3); en teléfono, unos 40 tokens/s con q4. La lectura de imagen cuesta entre 5,6 y 17 segundos según dispositivo, y cada tesela adicional cuesta lo mismo.
- Los packs q6 y q5 cargan cada experto en memoria la primera vez que un token lo visita, por lo que la primera respuesta es más lenta que las posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-VL2-tiny-xrt | no disponible (12 capas, 1280 dim; MoE 6/64) | no disponible | `.xrt` | DeepSeek Model License | Hugging Face (XformAI-india) |
| deepseek-ai/deepseek-vl2-tiny | mismo modelo base | no disponible | safetensors (checkpoint original) | DeepSeek Model License | Hugging Face (DeepSeek) |
| Otras cuantizaciones del mismo modelo (GGUF, AWQ) | mismo modelo base | no disponible | GGUF/AWQ | según autor | no disponible en la información |

La comparación más directa es con el checkpoint original deepseek-vl2-tiny, del que este paquete deriva. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato `.xrt` es propietario del runtime XRT de XformAI: no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en infraestructuras estándar.
- La licencia es la DeepSeek Model License (license: other), con posibles restricciones para uso comercial; debe revisarse el enlace de licencia antes de desplegar en producción.
- La cuantización introduce degradación: el acuerdo con 16 bits cae al 90,4 % en q4 y al 86,3 % en q3, por lo que las variantes más pequeñas pueden producir respuestas distintas al modelo original.
- La lectura de imágenes es lenta (15-17 segundos en portátil, 5,6-6,3 segundos en teléfono) y cada tesela adicional cuesta lo mismo, lo que penaliza imágenes de alta resolución.
- El runtime limita la imagen a una tesela salvo que se le permita más píxeles; no se han probado vídeo ni varias imágenes en una misma pregunta.
- Solo el pack q4 se ha ejecutado en teléfono y con GPU integrada; el resto de anchos no se han validado en esos entornos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; estos aspectos deben evaluarse empíricamente antes de un uso en producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XformAI-india/DeepSeek-VL2-tiny-xrt
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-vl2-tiny
- Licencia DeepSeek Model License: https://github.com/deepseek-ai/DeepSeek-LLM/blob/HEAD/LICENSE-MODEL
