# NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ8-fp16-mtp es una cuantización de 8 bits en formato oQ8 realizada por Novaeon.Studio sobre el modelo base Qwen/Qwen4-35B-A3B, orientada a Apple Silicon y ejecutable con la librería MLX. No es una publicación oficial de Qwen: se trata de una build comunitaria que preserva el cabezal MTP (multi-token prediction) y el codificador de visión del modelo original, de modo que mantiene la entrada de imágenes y el soporte de tool calling.

El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas y una arquitectura híbrida que combina Gated DeltaNet con atención dispersa. Conserva además una tabla de embeddings n-gram de 20.000 millones de parámetros y un cabezal MTP de 2.000 millones. La ventana de contexto nativa es de 1.048.576 tokens, aunque el autor sirve el modelo con 262.144 y no ha probado longitudes cercanas a ese límite.

Su relevancia radica en que permite ejecutar un MoE multimodal de 35B en hardware Apple con cuantización de 8 bits y cabezal MTP intacto, con ajustes de servicio medidos y documentados (thinking en nivel low, MTP adaptativo, tabla n-gram en SSD) que el autor valida con pruebas de tool calling de 255 episodios y 120 ejecuciones de llamadas paralelas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet + atención dispersa, 40 capas; incluye tabla de embeddings n-gram de 20B y cabezal MTP de 2B |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | 1.048.576 nativa (modelo base); servido a 262.144, longitudes cercanas no probadas |
| Tipos de cuantizacion | oQ8 afín de 8 bits (grupo 64 por defecto, grupos 32/128 por capa), float16, con MTP preservado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, 62,95 GB en disco), librería MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 35B parámetros totales y 3B activos distribuidos en 40 capas, con una combinación híbrida de Gated DeltaNet (atención lineal recurrente) y atención dispersa. A esta estructura se añaden una tabla de embeddings n-gram de 20B parámetros y un cabezal MTP de 2B, ambos conservados en esta cuantización. El pipeline declarado es image-text-to-text: acepta texto e imágenes y produce texto.

Esta build de Novaeon.Studio no entrena el modelo: aplica una cuantización afín oQ8 de 8 bits con group size 64 por defecto y ajustes por capa de 32/128, manteniendo pesos en float16 donde corresponde. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), ya que la información proporcionada no los incluye. La preservación del cabezal MTP es la innovación técnica destacada de esta build: según el autor, con MTP activo la generación de código es aproximadamente un 23 % más rápida (124 frente a 101 tok/s en una ejecución limpia con MTP desactivado).

## Capacidades

- Generación de texto y razonamiento, con modo thinking configurable mediante `chat_template_kwargs.reasoning_effort` (niveles low, high, none/off según el mapeo de oMLX 0.8.5).
- Entrada de imágenes (pipeline image-text-to-text): el codificador de visión se mantiene y el autor reporta dos pruebas de imagen superadas.
- Tool calling y function calling: 26 herramientas de agente (ficheros, shell, web, memoria, mensajes, calendario, CRM) con validación por código del esquema de argumentos.
- Llamadas a herramientas en paralelo y anidadas, con detección de bucles y episodios sin necesidad de herramienta.
- Generación de código acelerada mediante el cabezal MTP (multi-token prediction) preservado.
- Capacidades multilingües: no disponible, la model card no documenta idiomas.
- Modo thinking para tareas de agente, recomendado en nivel low para trabajo con herramientas.

## Casos de uso

- Agentes locales en Apple Silicon: el modelo se ejecuta con MLX en Mac (probado en Apple M5 Max de 128 GB) y soporta tool calling con 26 herramientas distintas, lo que permite construir agentes de escritorio que gestionan ficheros, shell, memoria y calendario sin salir del equipo.
- Orquestación de llamadas en paralelo: con thinking en nivel low, el autors reporta 120 de 120 ejecuciones con todas las llamadas paralelas requeridas, adecuado para flujos que consultan varias fuentes a la vez (web, CRM, calendario) en una sola vuelta.
- Automatización de tareas de clasificación y ordenación: el autor declara usar el modelo en sus propios agentes para comprobaciones rutinarias, clasificación y decisiones pequeñas, un patrón replicable con el endpoint de chat y el esquema de herramientas.
- Asistencia de código con generación acelerada: el cabezal MTP eleva el throughput de generación de código a 124 tok/s frente a 101 tok/s sin MTP en una petición única, útil en autocompletado local y revisión asistida dentro de editores.
- Procesamiento multimodal de documentos: la entrada de imágenes permite extraer información de capturas o diagramas y combinarla con texto en un mismo turno, aunque las pruebas del autor con imagen son limitadas (dos).
- Servicio multiusuario con oMLX: la configuración medida (max_concurrent_requests 8, chunked_prefill activado, prioridad balanceada) sirve cargas mixtas; con MTP desactivado el modelo alcanza 251 tok/s totales para 8 peticiones en paralelo, útil en backends internos compartidos.
- Aplicaciones con contexto muy largo: el modelo soporta hasta 1.048.576 tokens nativos y el autor sirve 262.144, lo que permite análisis de repositorios completos o conversaciones extensas, con la advertencia de que longitudes cercanas al límite no han sido probadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento proceden de las pruebas internas del autor, recogidas en la model card:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Release gate interno de agente | esta build | 40/43, tool calling 11/11 |
| Test de tool calls (51 casos x 5 ejecuciones = 255 episodios) | thinking low | 96,9 % (247/255), rango por ejecución 96,1–98,0 % |
| Test de tool calls (255 episodios) | thinking high | 96,9 % (247/255) |
| Test de tool calls (255 episodios) | thinking off | 95,3 % (243/255) |
| Llamadas paralelas (120 ejecuciones) | thinking low | 120/120 |
| Llamadas paralelas (120 ejecuciones) | thinking off | 98–102/120 |
| Llamadas paralelas con hint de paralelizar en system prompt | - | 82/120 |
| Velocidad de código, petición única | MTP on / MTP off | 124 / 101 tok/s |
| Throughput con 8 peticiones en paralelo | MTP on / MTP off | 215 / 251 tok/s |
| Memoria pico | oQ8 / oQ4 | 51,5 GB / 38,6 GB |
| Carga en oMLX con tabla n-gram mapeada desde SSD | oQ8 | 37,55 GB |

## Requisitos de hardware

- VRAM/unificada estimada: el autor mide un pico de 51,5 GB en ejecuciones de velocidad con la build oQ8; oMLX reporta 37,55 GB cargados si la tabla n-gram se mapea desde SSD, y 22,5 GB adicionales en RAM si se mantiene en memoria (a cambio de un prefill entre un 9 % y un 12 % más rápido).
- Hardware probado: Apple M5 Max de 128 GB con oMLX 0.8.5 (y 0.8.10.dev1 en las pruebas de velocidad del 28 de diciembre de 2026). No se reportan pruebas en GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no son el objetivo de esta build; está cuantizada y empaquetada para MLX sobre Apple Silicon. Para GPU de consumo habría que buscar formatos GGUF o builds de la comunidad para llama.cpp, no disponibles en esta información.
- Opciones de despliegue: oMLX (probado), MLX. El autor indica que `trust_remote_code` debe estar en true. No hay datos sobre vLLM, TGI, llama.cpp ni Ollama para estas weights.
- Latencia y throughput: 124 tok/s de decodificación en petición única de código con MTP activo y profundidad adaptativa; 215 tok/s agregados con 8 peticiones paralelas con MTP on y 251 tok/s agregados con MTP off (menor rendimiento por petición individual: 101 tok/s frente a 124).
- Ajustes de servicio recomendados: temperatura 1.0, top_p 0.95, top_k 20, sin penalizaciones; thinking en low para tool calling; MTP con profundidad adaptativa (profundidad fija 1 iguala, profundidad 2 empeora con 8 peticiones paralelas); tabla n-gram en SSD; max_concurrent_requests 8 y chunked_prefill activado.
- Alternativa para memoria ajustada: la build oQ4 del mismo autor, con pico de 38,6 GB en lugar de 51,5 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8-fp16-mtp (esta build) | 35B totales / 3B activos (+20B tabla n-gram, 2B MTP) | 1.048.576 nativo | 96,9 % en test de tool calls del autor; 124 tok/s de código con MTP | Apache 2.0 | Hugging Face (MLX, safetensors) |
| NovaeonStudio/Qwen4-35B-A3B-oQ4-fp16-mtp | 35B totales / 3B activos | 1.048.576 nativo (base) | Pico de 38,6 GB frente a 51,5 GB; imagen sin probar | Apache 2.0 | Hugging Face |
| mlx-community oQ8e (citada por el autor) | 35B totales / 3B activos | 1.048.576 nativo (base) | Más rápida en velocidad; 112/120 frente a 98–102/120 en llamadas paralelas con thinking off; resto de mediciones dentro de la variación | no disponible en esta información | Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | 1.048.576 | Referencia sin cuantizar; benchmarks no publicados en esta información | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es una release oficial de Qwen: es una cuantización comunitaria de Novaeon.Studio que Qwen no ha revisado.
- Sesgos conocidos: no disponible; la model card no documenta sesgos específicos del modelo base ni de la cuantización.
- Riesgo de alucinación: inherente a un modelo de lenguaje; no se aportan mediciones de alucinación en la información disponible.
- Longitud de contexto: aunque el nativo es de 1.048.576 tokens, el autor sirve 262.144 y no ha probado longitudes cercanas a ese límite, por lo que el rendimiento más allá de lo probado es desconocido.
- Idiomas: no disponibles; no se puede asumir cobertura multilingüe a partir de la información proporcionada.
- Licencia: Apache 2.0, permite uso comercial; el enlace a la licencia apunta al repositorio oficial del modelo base.
- Requiere `trust_remote_code` activado en oMLX, lo que implica ejecutar código remoto del repositorio.
- La cuantización de 8 bits introduce pérdida de calidad frente al modelo en precisión completa, no cuantificada en esta model card.
- Pruebas limitadas: solo con oMLX 0.8.5 en Apple M5 Max de 128 GB; entrada de imagen solo con dos pruebas; la build oQ4 no ha sido probada con imágenes.
- Configuraciones contraindicadas por el autor: profundidad fija 2 de MTP con 8 peticiones paralelas empeora el rendimiento; añadir un hint de "llamar herramientas en paralelo" en el system prompt reduce el éxito a 82/120; fijar un presupuesto de thinking duplica el tiempo sin ganancia en tool calling; 16 peticiones concurrentes no aportan mejora bajo carga mixta.
- En velocidad pura, esta build no es la más rápida medida: la build oQ8e de mlx-community rindió más en el test de velocidad del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build oQ4 del mismo autor: https://huggingface.co/NovaeonStudio/Qwen4-35B-A3B-oQ4-fp16-mtp
- Repositorio de oMLX: https://github.com/jundot/omlx
- Blog del autor sobre el proceso de sustitución y pruebas: https://novaeon.studio/blog/qwen4-release-gate/
