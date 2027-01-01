# pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP

## Resumen

INTELLECT-4-284B-A13B-MLX-oQ4e-MTP es una cuantización comunitaria en formato MLX del modelo INTELLECT-4 de Prime Intellect, publicada por el usuario pastashrimps el 24 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) con 284.000 millones de parámetros totales y 13.000 millones activos por token, derivado de la arquitectura DeepSeek V4 y con una ventana de contexto nativa de 1.048.576 tokens.

El trabajo del autor consiste en convertir los pesos BF16 originales de Prime Intellect a una cuantización de 4 bits denominada oQ4e, y en incorporar una cabeza predictiva destilada (MTP, multi-token prediction) desarrollada por MrKingLollipop para decodificación especulativa, así como su plantilla de chat. El resultado ocupa 166,75 GB en disco y está pensado para ejecutarse en equipos Apple Silicon con 256 GB de memoria unificada mediante oMLX, la librería de inferencia MLX de Apple.

Su relevancia radica en que permite ejecutar localmente un modelo de razonamiento de gran escala y contexto de un millón de tokens en hardware de consumo de gama alta (un Mac con memoria unificada), sin necesidad de clústeres de GPU. Es un caso práctico de cuantización agresiva más decodificación especulativa aplicada a un MoE de frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de tipo DeepSeek V4 (deepseek_v4), con cabeza MTP para decodificación especulativa |
| Parametros totales | 284B |
| Parametros activos | 13B por token |
| Longitud de contexto | 1.048.576 tokens (1M, nativa) |
| Tipos de cuantizacion | oQ4e (4 bits, formato propietario de oMLX) |
| Idiomas soportados | en (ingles) |
| Licencia | other: MITNC-1.0 para las contribuciones de pastashrimps; los componentes upstream conservan sus términos (se indica "mit-and-mitnc-1.0") |
| Formato de pesos | safetensors (MLX, 29 shards), 166,7 GB en disco |
| Libreria | mlx (oMLX 0.8.9 con parche PR #6832) |
| Modelo base | PrimeIntellect/INTELLECT-4-BF16 |
| Tipo de modelo | text-generation / conversational |
| Descargas | 76 |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepSeek V4, una mezcla de expertos con 284B parámetros totales y 13B activos por token. La ventana de contexto nativa es de 1.048.576 tokens, declarada tanto en el modelo como en el tokenizador para que oMLX la detecte automáticamente. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el procedimiento de alineación (RLHF/DPO) en la información proporcionada.

La innovación técnica principal de esta versión es la inclusión de una cabeza predictiva MTP destilada que propone los siguientes tokens y el modelo principal los verifica, funcionando como decodificación especulativa ("Lightning MTP"). La profundidad adaptativa máxima es de 3 tokens y se desactiva automáticamente en peticiones por lotes (batch de dos). En la prueba de 32K tokens, el modelo propuso 87 tokens especulativos y aceptó los 87 (aproximadamente el 68% de una respuesta de 128 tokens), completando la generación en 24 ciclos. Esta versión cuantizada no ha sido evaluada en calidad frente a los pesos BF16 originales.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens nativos, aunque solo probado hasta 65.536 tokens por el autor).
- Razonamiento y matemáticas básicas (el autor verifica con 17 × 23 = 391).
- Formato de chat y llamada a herramientas específico de INTELLECT-4 (plantilla `chat_template.jinja` incluida; el modelo usa marcadores distintos a DeepSeek V4 para respuestas y tool calls).
- Soporte de tool calling / function calling según la model card (la plantilla maneja el formato de llamadas a herramientas).
- Decodificación especulativa opcional mediante la cabeza MTP incluida (Lightning MTP), con profundidad adaptativa máxima de 3 tokens.
- Modo de razonamiento implícito (la model card menciona que el razonamiento puede consumir los tokens disponibles).
- Capacidades multilingües: solo inglés declarado.
- Sin capacidades de visión ni audio (texto únicamente).

## Casos de uso

- **Análisis de código en local**: con contexto nativo de 1M tokens, el modelo puede cargar un repositorio grande o un documento extenso. El autor recomienda empezar con secciones pequeñas y vigilar la presión de memoria, ya que no ha medido el rendimiento a 1M de tokens. Adecuado para desarrolladores en Mac con 256 GB que no quieren enviar código a la nube.
- **Asistente de programación conversacional**: con 46–52 tokens/s de generación en un M5 Ultra, es viable para editar funciones o completar código en un flujo interactivo. El MTP acelera cuando hay texto repetido (hasta 72 tokens/s en la prueba de 32K).
- **Generación aumentada por recuperación (RAG) sobre documentación extensa**: la ventana de 65.536 tokens probada permite insertar numerosos fragmentos recuperados sin truncar. El autor observó 46,3 tokens/s de generación y 50,34 s hasta el primer token con 65.536 tokens de prompt.
- **Procesamiento de documentos largos en local**: prellenado de 1.301,8 tokens/s a 65K tokens y 1.505,7 tokens/s a 32K permiten digerir contratos, informes o transcripciones en un solo pasara sin salir del equipo, con el caveat de los tiempos de primer token (hasta 50 s en 65K).
- **Prototipado de agentes con tool calling**: la plantilla incluida formatea prompts y la respuesta en el formato de INTELLECT-4, lo que permite integrar llamadas a funciones en pipelines locales de oMLX. Requiere el parche PR #6832 para que oMLX lea correctamente las respuestas.
- **Evaluación e investigación de MoE cuantizados**: el repositorio documenta mediciones de prefill, generación y aceptación de tokens especulativos, útil para estudiar el trade-off de cuantización oQ4e frente a BF16 y el efecto de MTP en hardware Apple Silicon.
- **Chat conversacional privado en macOS**: el modelo se ejecuta localmente vía oMLX sin dependencias de API, útil en entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

El autor publica mediciones propias de oMLX Bench en un M5 Ultra con 256 GB, con 128 tokens generados y 0 tokens de prompt en caché:

| Prompt tokens | Prefill (tokens/s) | Generación (tokens/s) | Primer token (s) |
|---:|---:|---:|---:|
| 1.024 | 1.254,3 | 46,2 | 0,82 |
| 4.096 | 1.609,7 | 49,6 | 2,54 |
| 8.192 | 1.653,2 | 51,2 | 4,96 |
| 16.384 | 1.607,5 | 52,3 | 10,19 |
| 32.768 | 1.505,7 | 72,0 | 21,76 |
| 65.536 | 1.301,8 | 46,3 | 50,34 |

El pico de 72 tokens/s a 32K se debió a la aceptación de 87 de 87 tokens especulativos propuestos por Lightning MTP (68% de la respuesta), completada en 24 ciclos. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones frente a BF16.

## Requisitos de hardware

- **VRAM/memoria estimada**: 163,05 GiB de estimación previa a la carga y 155,60 GiB reportados con el modelo cargado en un M5 Ultra de 256 GB, según oMLX. Se recomienda dejar margen para macOS, caché de prompt y buffers de trabajo.
- **Hardware recomendado**: Apple Silicon con al menos 256 GB de memoria unificada (el autor lo construyó para un Mac de 256 GB y lo midió en un M5 Ultra). No se proporcionan datos de GPUs NVIDIA/A100/H100.
- **¿Cabe en GPU de consumo?**: no en la práctica; 166,7 GB de pesos en disco y ~155 GiB en memoria tras la carga exceden cualquier GPU de consumo convencional.
- **Opciones de despliegue**: oMLX 0.8.9 con el parche PR #6832 (imprescindible para el formato de chat de INTELLECT-4), librería MLX. Debe descargarse el repositorio completo con los 29 shards, `chat_template.jinja`, ambos archivos de tokenizador, los configs y el índice. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: según la tabla anterior; primer token entre 0,82 s (prompt de 1K) y 50,34 s (prompt de 65K); generación entre 46 y 52 tokens/s típicamente, con 72 tokens/s en el caso repetitivo de 32K.
- **Ajustes recomendados**: Lightning MTP activado, profundidad adaptativa máxima de 3 tokens (profundidad fija desactivada), contexto 1.048.576 tokens, temperatura 1,0 / top-p 0,95, "Trust Remote Code" desactivado. MTP se desactiva en batch de dos.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activo) | Contexto | Licencia | Formato / despliegue | Disponibilidad |
|---|---|---|---|---|---|
| INTELLECT-4-284B-A13B-MLX-oQ4e-MTP | 284B / 13B | 1.048.576 tokens | other (MITNC-1.0 + términos upstream) | MLX oQ4e 4 bits, safetensors, oMLX 0.8.9 + PR #6832 | Hugging Face, 76 descargas |
| PrimeIntellect/INTELLECT-4-BF16 | 284B / 13B | 1.048.576 tokens (según base) | no disponible en la información | BF16, safetensors | Hugging Face (modelo base) |
| MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP | 284B / 13B | no disponible | no disponible | MLX oQ2.5e, cuantización menor + MTP | Hugging Face |

No se dispone de información sobre otros modelos comparables ni de datos de calidad que permitan comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- **Solo inglés**: el modelo declara únicamente el idioma `en`; no hay garantías para español ni otros idiomas.
- **Volumen de uso reducido**: 76 descargas y 0 likes; la cuantización es experimental y no ha sido evaluada frente a BF16 en calidad de respuesta.
- **Requiere versión específica de software**: oMLX 0.8.9 sin el parche PR #6832 carga los pesos pero puede formatear mal el chat; la plantilla incluida formatea el prompt y el parche permite leer la respuesta. Si aparecen etiquetas crudas (`<｜user｜>`, `<｜content｜>`), hay que verificar que el parser detecte `intellect4` y dejar `deepseek_v4` intacto en `config.json`.
- **Riesgo de alucinación**: no evaluado; como con cualquier modelo de este tamaño, no hay datos publicados de fidelidad factual.
- **Contexto real probado**: solo se ha medido hasta 65.536 tokens; no se ha medido uso de memoria, velocidad ni calidad de respuesta a 1M de tokens, por lo que la ventana completa es teórica.
- **MTP no funciona en batch**: oMLX desactiva Lightning MTP con lotes de dos; los beneficios de decodificación especulativa dependen de texto repetido.
- **Consumo de memoria severo**: ~155–163 GiB; requiere hardware con 256 GB de memoria unificada y liberar memoria antes de cargar el modelo.
- **Licencia compleja**: MITNC-1.0 para las contribuciones de pastashrimps y términos originales para componentes upstream; hay que consultar `LICENSING.md` para uso comercial antes de adoptarlo.
- **Distribución en shards**: la descarga debe incluir todos los archivos del repositorio (29 shards, configs, tokenizador, plantilla e índice) para que oMLX apunte a la carpeta correcta.
- **Razonamiento que consume tokens**: la model card advierte que el razonamiento puede consumir el presupuesto de tokens y dejar la respuesta en blanco si el límite es insuficiente.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- Modelo de la cabeza MTP y plantilla: https://huggingface.co/MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP
- Guía de instalación (OMLX_SETUP.md): https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP/blob/main/OMLX_SETUP.md
- Licencia MITNC-1.0: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP/blob/main/LICENSE-MITNC-1.0.txt
- LICENSING.md: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP/blob/main/LICENSING.md
- Checksums: https://huggingface.co/pastashrimps/INTELLECT-4-284B-A13B-MLX-oQ4e-MTP/blob/main/SHA256SUMS
- Parche de oMLX PR #6832: https://github.com/jundot/omlx/pull/6832
