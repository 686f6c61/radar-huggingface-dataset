# zenteiq-ai/Dhir-2B-think-GGUF

## Resumen

Dhir 2B Think es un modelo de lenguaje de 2.030.167.040 parámetros (aproximadamente 2,03B) desarrollado por ZenteiQ dentro de la familia BrahmAI, orientado a razonamiento y conversación en inglés y once lenguas indias. El modelo emplea un modo de razonamiento explícito: antes de responder, genera un borrador interno delimitado por etiquetas think, y después produce la respuesta final. Esta ficha cubre la versión GGUF, una cuantización del modelo original `zenteiq-ai/Dhir-2B-think` preparada para llama.cpp.

La relevancia del modelo reside en su enfoque "soberano" y de borde: con solo 2,03B de parámetros y una ventana de contexto de 16.384 tokens, está pensado para ejecutarse en portátiles, móviles y chips embebidos con memoria limitada, manteniendo capacidades de razonamiento multi-paso. La versión Q4_K_M ocupa 1,3 GB, lo que lo sitúa en el rango de modelos que caben holgadamente en GPU de consumo e incluso en dispositivos sin GPU dedicada.

El repositorio GGUF incluye tres builds (BF16, Q8_0 y Q4_K_M) generados con el script de conversión y la herramienta de cuantización de una rama específica de llama.cpp (`dhir-support`), ya que el soporte para la arquitectura aún no está fusionado en el repositorio upstream. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos de la arquitectura no disponibles; requiere rama `dhir-support` de llama.cpp) |
| Parametros totales | 2.030.167.040 (2,03B) |
| Parametros activos | No aplica (modelo denso; existe una variante MoE separada, Dhir-5B-A1.7B-think, con 1,7B activos) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (Q4_K_M con importance matrix calculada sobre texto de chat multilingüe) |
| Idiomas soportados | Inglés (en), hindi (hi), bengalí (bn), tamil (ta), telugu (te), kannada (kn), malayalam (ml), maratí (mr), guyaratí (gu), panyabí (pa), oriya (or) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensiones de atención, tipo de atención) ni sobre el proceso de entrenamiento en la información proporcionada. El modelo es de tipo transformer denso con 2,03B de parámetros y una ventana de contexto de 16.384 tokens. La model card indica que se trata de un modelo de razonamiento que "piensa" dentro de un bloque delimitado por etiquetas think antes de responder, lo que sugiere un entrenamiento orientado a cadenas de razonamiento, aunque no se especifican los datos concretos (número de tokens, composición del corpus, uso de RLHF o DPO).

La innovación técnica destacable en esta ficha es el proceso de cuantización: los archivos GGUF se convirtieron desde el modelo original con `convert_hf_to_gguf.py` de la rama `dhir-support` y se cuantizaron con `llama-quantize`, empleando una importance matrix para Q4_K_M calculada sobre texto de chat multilingüe. Cada archivo fue verificado con llama.cpp: carga correctamente, respeta la plantilla de chat, razona y responde en inglés y hindi, tanto con el modo de razonamiento activado como desactivado. Los parámetros de muestreo recomendados (temperatura 0,6, top-p 0,95, top-k 40, penalización por repetición 1,05) están almacenados en los propios archivos GGUF.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y once lenguas indias.
- Razonamiento explícito mediante etiquetas think: el modelo genera un borrador interno antes de la respuesta final. El servidor devuelve el razonamiento en `reasoning_content` y la respuesta en `content`.
- Modo de respuesta directa sin razonamiento, activable con `enable_thinking: false` en la petición o al arrancar el servidor.
- Razonamiento matemático y resolución de problemas aritméticos (la model card incluye un ejemplo de cálculo de distancia).
- Capacidades multilingües centradas en el subcontinente indio: hindi, bengalí, tamil, telugu, kannada, malayalam, maratí, guyaratí, panyabí y oriya, además de inglés.
- Compatibilidad con endpoints OpenAI a través de `llama-server` (`/v1/chat/completions`), lo que permite integrarlo con LangChain y otras herramientas.
- Soporte de plantilla de chat Jinja (requiere `--jinja` en llama.cpp).
- No se menciona soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Asistencia conversacional en lenguas indias: el modelo puede gestionar diálogos multi-turno en hindi, bengalí, tamil y otras lenguas del subcontinente, con 16.384 tokens de contexto para mantener el hilo de conversaciones largas. Adecuado para atención al cliente regionalizada.
- Despliegue en dispositivos de borde: con la cuantización Q4_K_M (1,3 GB) cabe en móviles, portátiles y chips embebidos con poca memoria, lo que permite asistentes locales sin conexión a la nube.
- Tutoría educativa con razonamiento paso a paso: el modo think permite mostrar el proceso de resolución de problemas matemáticos o lógicos, útil en aplicaciones de aprendizaje que necesitan explicar el razonamiento, no solo la respuesta.
- Traducción y procesamiento de texto multilingüe entre inglés y lenguas indias: el soporte de once idiomas lo hace útil para pipelines de localización de contenido o moderación de textos regionales.
- Prototipado rápido con llama.cpp y LangChain: al exponer una API compatible con OpenAI en el puerto 8080, se puede integrar en aplicaciones existentes sin cambiar el código cliente, usando `base_url` y una clave vacía.
- Procesamiento de documentos largos en hindi o inglés: la ventana de 16.384 tokens permite resumir o extraer información de documentos de varias páginas en una sola pasada, con la opción de caché de contexto en 8 bits (`-ctk q8_0 -ctv q8_0`) para reducir memoria.
- Investigación sobre razonamiento en modelos pequeños: sirve como banco de pruebas para estudiar cómo un modelo de 2B gestiona cadenas de razonamiento y cómo afecta la cuantización a la calidad del mismo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para BF16, 2,2 GB para Q8_0 y 1,3 GB para Q4_K_M, más 0,11 MB por cada token de contexto.
- GPU recomendadas: no se especifican modelos concretos. El build admite CUDA (`-DGGML_CUDA=ON` en la compilación). Por tamaño, cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q8_0; una RTX 4090, A100 o H100 ejecutaría el modelo con holgura, pero no hay datos de throughput publicados.
- Cabe en GPU de consumo: sí, la Q4_K_M (1,3 GB) y la Q8_0 (2,2 GB) caben en GPU de consumo con 4 GB o más de VRAM. La BF16 (4,1 GB) requiere al menos 6 GB aproximadamente.
- Opciones de despliegue: llama.cpp (obligatorio compilar desde la rama `dhir-support` de `zenteiq-research/llama.cpp` hasta que el soporte se fusione en upstream). Se puede usar `llama-server` (API compatible con OpenAI) o `llama-cli` (chat interactivo). Integración con LangChain mediante `langchain-openai`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota sobre memoria: para conversaciones largas en dispositivos con poca memoria, se recomienda usar caché de contexto en 8 bits (`-fa on -ctk q8_0 -ctv q8_0`), que reduce a la mitad el consumo de la parte de contexto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio autor menciona una variante mayor de la misma familia:

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Dhir 2B Think (esta ficha) | 2,03B | No aplica (denso) | 16.384 | Apache 2.0 | GGUF |
| Dhir 5B-A1.7B-think | 5,1B (MoE) | 1,7B | No disponible | Apache 2.0 | GGUF |

No se dispone de información sobre otros modelos comparables de la misma categoría (2B con razonamiento multilingüe índico) en la documentación consultada.

## Limitaciones y advertencias

- La cuantización de 4 bits (Q4_K_M) sacrifica algo de precisión a cambio de tamaño; se recomienda el build de 8 bits cuando la memoria lo permita.
- El texto dentro de las etiquetas think es un borrador de trabajo: puede contener errores y no es una explicación fiel del cómputo del modelo. No debe mostrarse a los usuarios finales; solo la respuesta final (`content`).
- Como cualquier modelo de lenguaje, puede afirmar hechos incorrectos con fluidez; es necesario verificar la información crítica y añadir salvaguardas en producción.
- El soporte para la arquitectura aún no está fusionado en llama.cpp upstream: es obligatorio compilar desde la rama `dhir-support`, lo que añade fricción operativa y riesgo de desincronización con futuras versiones.
- Se desaconseja la decodificación greedy, que puede atrapar al modelo de razonamiento en bucles; hay que usar los parámetros de muestreo recomendados y reservar un presupuesto generoso de tokens para el razonamiento.
- El razonamiento consume muchos tokens, lo que aumenta la latencia y el uso de memoria de contexto en conversaciones largas.
- No se documentan sesgos conocidos ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- No hay información sobre soporte de tool calling, agentes o multi-step reasoning más allá del razonamiento interno.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-2B-think-GGUF
- Modelo original: https://huggingface.co/zenteiq-ai/Dhir-2B-think
- Variante MoE: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think-GGUF
- Sitio web de ZenteiQ: https://www.zenteiq.ai
- Rama de llama.cpp con soporte Dhir: https://github.com/zenteiq-research/llama.cpp (rama `dhir-support`)
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
