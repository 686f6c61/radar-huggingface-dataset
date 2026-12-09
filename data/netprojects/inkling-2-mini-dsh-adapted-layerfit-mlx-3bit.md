# netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Inkling 2 Mini de Thinking Machines Lab, adaptado previamente por Harness Hub mediante la tecnica DeepSeek Harness. El paquete, publicado por el usuario netprojects, fusiona los 96 tensores de atencion adaptados y los recuantiza en el layout estandar de LayerFit, de modo que no requiere un adaptador separado en tiempo de inferencia. El modelo base es `harness-hub/Inkling-2-Mini-dsh-adapted` y la arquitectura subyacente es `inkling2_loop`, un transformer multimodal de tipo image-text-to-text.

Con 26.388.641.280 parametros totales (unos 26,4 mil millones) y un tamano de repositorio de 14,8 GB, esta variante esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX y el servidor `mlx_vlm.server`. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto y genera respuestas conversacionales. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion de dicha licencia.

La relevancia de esta ficha radica en que se trata de un build de cuantizacion agresiva (3 bits) de un modelo multimodal de ~26B, orientado a despliegue local en Mac. El autor indica que el paquete paso una prueba de humo local de imagen con MLX-VLM y un test de continuacion de herramientas a dos turnos via API, aunque advierte que el cliente DeepSeek Harness y la decodificacion especulativa no fueron probados. No hay descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (transformer multimodal, segun tag del modelo) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (LayerFit MLX); variantes del lineup: 4-bit, 2.5-bit con vision 4-bit, 2-bit solo texto, GGUF Q3_K_M/Q4_K_M/Q5_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada mediante el tag `inkling2_loop` corresponde al modelo Inkling 2 Mini de Thinking Machines Lab, un transformer multimodal de tipo image-text-to-text. El modelo original fue adaptado por Harness Hub con la tecnica DeepSeek Harness, que introduce 96 tensores de atencion adaptados; en esta variante dichos tensores se fusionan con los pesos base y se recuantizan al layout estandar de LayerFit. El resultado es un paquete autonomo que no necesita cargar un adaptador por separado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se detalla la innovacion tecnica de la arquitectura `inkling2_loop` mas alla del nombre. El autor menciona que la decodificacion especulativa no fue probada en este build, lo que sugiere que el modelo base podria soportarla, pero no se confirma. La cuantizacion a 3 bits con LayerFit es la innovacion practica de este paquete concreto, orientada a reducir el peso en disco y en memoria para inferencia local en Apple Silicon.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con soporte de vision verificado en prueba de humo local por el autor.
- Continuacion de herramientas mediante API: el autor reporta un test a dos turnos de tool continuation superado.
- Uso como servidor compatible con `mlx_vlm.server` en local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.
- Razonamiento multi-paso y agentes: no confirmado explicitamente mas alla del test de continuacion de herramientas.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 14,8 GB permiten cargar el modelo en equipos con memoria unificada suficiente, usando `mlx_vlm.server` como servidor local para prototipos y demos.
- Asistente multimodal de escritorio: al aceptar imagen y texto, puede emplearse para describir capturas, responder preguntas sobre diagramas o extraer informacion de imagenes en una aplicacion local sin enviar datos a la nube.
- Pruebas de integracion de tool calling: el test a dos turnos de continuacion de herramientas sugiere que puede integrarse en flujos de function calling para validar pipelines de agentes antes de pasar a modelos mayores.
- Evaluacion de cuantizacion agresiva: util para investigadores que quieran medir la degradacion de calidad de un modelo de ~26B a 3 bits frente a las variantes 4-bit y 2.5-bit del mismo lineup.
- Chatbot conversacional con contexto de imagen: adecuado para aplicaciones de soporte donde el usuario adjunta una captura y espera una respuesta textual, gracias al pipeline image-text-to-text.
- Desarrollo y depuracion de adaptadores Harness: como el paquete ya fusiona los tensores adaptados, sirve para comparar el comportamiento del modelo adaptado frente al base sin gestionar adaptadores separados.
- Prototipado offline en portatiles: el tamano de 14,8 GB y la licencia Apache 2.0 permiten distribuirlo en entornos de desarrollo sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta pruebas de humo cualitativas (una prueba de imagen con MLX-VLM y un test de continuacion de herramientas a dos turnos), sin metricas numericas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 14,8 GB en safetensors de 3 bits; se necesita memoria unificada algo superior para overhead de ejecucion (orientativamente 16-20 GB, no confirmado por el autor).
- Hardware objetivo: Apple Silicon con MLX (serie M). No se indica soporte para GPU NVIDIA ni CUDA en este build.
- GPU consumer: no aplica directamente, ya que el formato es MLX; en Mac, equipos con 24 GB o mas de memoria unificada son el objetivo razonable.
- Despliegue: `mlx_vlm.server --model netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit --host 127.0.0.1 --port 8000`, segun la model card.
- Alternativas de despliegue: el lineup incluye variantes GGUF (Q3_K_M, Q4_K_M, Q5_K_M con proyector BF16) para llama.cpp, y variantes MLX de 4, 2.5 y 2 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit (este) | ~26,4B | no disponible | MLX safetensors 3-bit | Apache 2.0 | Fusiona adaptador DeepSeek Harness; orientado a Apple Silicon |
| Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit | no disponible | no disponible | MLX 4-bit | Apache 2.0 | Misma base, mayor precision, mayor tamano |
| Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit | no disponible | no disponible | MLX 2.5-bit + vision 4-bit | Apache 2.0 | Mayor compresion, vision a 4 bits |
| Inkling-2-Mini-dsh-adapted-GGUF | no disponible | no disponible | GGUF Q3/Q4/Q5 | Apache 2.0 | Para llama.cpp, proyector BF16 |

No se dispone de datos de rendimiento comparado con modelos de otras familias, por lo que la comparativa se limita a las variantes del mismo lineup publicadas por el autor.

## Limitaciones y advertencias

- La cuantizacion a 3 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento y generacion larga; no se han publicado metricas que cuantifiquen esa perdida.
- El autor advierte que el cliente DeepSeek Harness y la decodificacion especulativa no fueron probados; las pruebas de humo locales no equivalen a una certificacion del cliente.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este modelo.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otros entornos hay que recurrir a las variantes GGUF del lineup.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y la model card del modelo base `harness-hub/Inkling-2-Mini-dsh-adapted` y del original de Thinking Machines Lab por si imponen condiciones adicionales.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-dsh-adapted
- Variante 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-4bit
- Variante 2.5-bit con vision 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2.5bit
- Variante 2-bit solo texto: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-LayerFit-MLX-2bit
- Variante GGUF: https://huggingface.co/netprojects/Inkling-2-Mini-dsh-adapted-GGUF
- Guia de ejecucion de Inkling: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md
