# sjettTT/qwen3.8-flash-next_p150x4

## Resumen

sjettTT/qwen3.8-flash-next_p150x4 es un paquete de despliegue derivado de Qwen/Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros totales con unos 6.000 millones activos por token. Lo publica el usuario sjettTT el 17 de septiembre de 2026 y su propósito no es aportar un entrenamiento nuevo, sino empaquetar los pesos originales de Qwen para ejecutarlos en hardware Tenstorrent, en concreto una TT-QuietBox con cuatro aceleradores p150 (perfil p150x4).

El modelo resuelve la inferencia local de un MoE grande sobre aceleradores Tenstorrent sin GPUs: los expertos enrutados se convierten a block floating point de 4 bits en el primer arranque y los pesos densos se ejecutan en block floating point de 8 bits. El paquete expone el servidor HTTP propio del modelo en el puerto 20000 con API compatible con OpenAI, y sirve un usuario con 131.008 tokens de contexto, o hasta cuatro usuarios simultáneos con 65.472 tokens cada uno en decodificación greedy.

Es relevante ahora porque demuestra decodificación por predicción multi-token (MTP) con tres borradores sobre hardware Tenstorrent, con tasas medidas de 244 a 312 tokens por segundo por usuario en el perfil de un usuario, y porque empaqueta todo el flujo con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) mediante un único comando `tt serve`. El repo ocupa 14,4 GB, pero el despliegue necesita unos 450 GB de disco porque los pesos originales (360 GB) se descargan aparte de Hugging Face.

## Especificaciones tecnicas

| Parametros | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer con prediccion multi-token (MTP) y tres borradores |
| Parametros totales | 125.000 millones |
| Parametros activos | Aproximadamente 6.000 millones por token |
| Longitud de contexto | 131.008 tokens (perfil `c128k` y `c128k-2users`); 65.472 tokens (perfil `c64k-4users`) |
| Tipos de cuantizacion | Expertos enrutados en block floating point de 4 bits; pesos densos en block floating point de 8 bits (formato nativo de Tenstorrent, no GGUF) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en el repo) |
| Formato de pesos | Pesos originales de Qwen descargados en safetensors desde el repo base; expertos convertidos a 4 bits en el primer arranque; empaquetado como contenedor Docker con manifiesto tt-model-manager 0.1.0 |
| Modelo base | Qwen/Qwen3.8-Flash-Next (commit f5d08274bafd880402bd16f5e3e6c514136ec06c) |
| Entrada / salida | Texto e imagen como entrada, texto como salida (`image-text-to-text`) |
| Hardware objetivo | Tenstorrent TT-QuietBox (4x p150, malla P150x4, 110 cores trabajadores por chip) |
| Tarea | Generacion de texto, razonamiento, tool calling y comprension de imagenes |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con enrutamiento disperso: 125.000 millones de parámetros totales de los que se activan unos 6.000 millones por token. Sobre ese modelo base, el paquete añade decodificación por predicción multi-token con tres borradores, que es la técnica propia del model card del autor original y que explotan los perfiles de servicio para acelerar la generación. El texto y las imágenes se aceptan como entrada y la salida es siempre texto.

El entrenamiento y la evaluación corresponden íntegramente al modelo original Qwen/Qwen3.8-Flash-Next; este repo no documenta datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO, y remite a la model card original para esos detalles. La innovación concreta del paquete es de despliegue: los expertos enrutados se convierten a block floating point de 4 bits en el primer arranque (proceso que tarda 22 minutos en el equipo de pruebas) y los pesos densos corren en 8 bits, lo que permite encajar el modelo en cuatro p150 con una tabla de embeddings de n-gramas de 104 GB que debe residir en la caché de páginas de la memoria del host. Se utilizan 110 cores trabajadores en cada chip.

## Capacidades

- Generación de texto en modo conversacional con soporte de modo de razonamiento paso a paso (etiquetas think), activado por defecto y desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.
- Comprensión de imágenes: acepta partes `image_url` con URLs de datos `data:` (el servidor no descarga imágenes remotas).
- Tool calling y function calling mediante los campos `tools` y `tool_choice` de la API de OpenAI; el razonamiento se transmite en el campo `reasoning_content`.
- Servidor HTTP propio compatible con la API de chat de OpenAI: `/v1/chat/completions` (con streaming o sin él), `/v1/models` y `/health`, en el puerto 20000.
- Multi-usuario: perfiles de servicio para uno, dos y cuatro usuarios simultáneos (`c128k`, `c128k-2users`, `c64k-4users`); las peticiones adicionales hasta cuatro quedan en cola y las siguientes reciben HTTP 503 con `server_busy`.
- Reutilización de prefijo: un turno de seguimiento reaprovecha el prefijo que el servidor aún mantiene, de modo que el primer token llega mucho antes que con un prompt nuevo de igual longitud.
- Modo de muestreo con los ajustes del modelo original: con razonamiento, temperatura 1.0, top_p 0.95 y top_k 20; sin razonamiento, temperatura 0.7, top_p 0.8, top_k 20 y presencia 1.5. El muestreo solo funciona en el perfil `c128k`; los perfiles de dos y cuatro usuarios exigen decodificación greedy.
- Rechazo explícito con HTTP 400 de opciones no soportadas: `response_format` distinto de `text`, `logit_bias`, `parallel_tool_calls: false` y prompt más `max_tokens` que exceda el contexto.
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto muy largo: con 131.008 tokens en el perfil `c128k`, el modelo puede procesar documentos extensos, libros completos o historiales de conversación prolongados en una sola petición; un prompt de 117.864 tokens produce el primer token en 9,12 s con 244 tok/s de decodificación.
- Razonamiento guiado paso a paso: el modo de razonamiento por defecto (etiquetas think) permite resolver problemas matemáticos y de lógica con cadenas de pensamiento visibles en `reasoning_content`, útil para depurar la causalidad de las respuestas.
- Agentes con llamadas a herramientas: el soporte de `tools` y `tool_choice` habilita flujos de agente que consultan APIs externas o ejecutan funciones, con el bucle de razonamiento y herramienta resuelto en el propio servidor.
- Atención al cliente automatizada: el perfil `c64k-4users` sirve a cuatro usuarios concurrentes con 65.472 tokens de contexto cada uno en modo greedy, con primer token de 0,15 s para prompts cortos y 155 tok/s por usuario, adecuado para turnos rápidos y predecibles.
- Análisis de documentos con imágenes: la combinación `image-text-to-text` permite extraer información de capturas de pantalla, gráficos o diagramas enviados como URL de datos y responder sobre ellos en texto.
- Despliegue en entornos sin GPU: al ejecutarse sobre Tenstorrent TT-QuietBox (4x p150), el paquete ofrece una alternativa a la inferencia en GPU para organizaciones que ya disponen de hardware Tenstorrent y necesitan un MoE de 125.000 millones de parámetros servido localmente.
- Evaluación y benchmarking de hardware de código abierto: los perfiles y las métricas publicadas (latencia de primer token y tok/s por usuario en SPEED-Bench) sirven como referencia reproducible para medir rendimiento de Tenstorrent frente a GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la información disponible. Sí se han publicado mediciones de rendimiento del servicio, tomadas el 27 de diciembre de 2026 en una TT-QuietBox (4x p150, 110 cores trabajadores por chip).

Respuestas greedy de hasta 500 tokens, razonamiento desactivado, todos los usuarios enviando a la vez (medianas de 2 a 4 peticiones seguidas):

| Perfil | Usuarios | Tokens de prompt | Primer token (s) | Decodificacion (tok/s por usuario) |
|---|---|---|---|---|
| `c128k` | 1 | 28 | 0,09 | 312 |
| `c128k` | 1 | 32.778 | 2,12 | 250 |
| `c128k` | 1 | 117.864 | 9,12 | 244 |
| `c128k-2users` | 2 | 28 | 0,10 | 221 |
| `c128k-2users` | 2 | 32.778 | 3,19 | 141 |
| `c128k-2users` | 2 | 117.864 | 13,71 | 115 |
| `c64k-4users` | 4 | 28 | 0,15 | 155 |
| `c64k-4users` | 4 | 32.778 | 5,28 | 74 |

Prompts de SPEED-Bench con razonamiento activado y 512 tokens por respuesta (medianas de 8 respuestas seguidas; la información proporcionada aparece truncada a partir de 8.170 tokens de prompt):

| Perfil | Usuarios | Decodificacion | Tokens de prompt | Primer token (s) | Decodificacion (tok/s por usuario) |
|---|---|---|---|---|---|
| `c128k` | 1 | greedy | 1.005 | 0,18 | 301 |
| `c128k` | 1 | greedy | 2.029 | 0,21 | 309 |
| `c128k` | 1 | greedy | 8.17x | truncado | truncado |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent TT-QuietBox con cuatro p150 (malla P150x4). Para una QuietBox 2 (2x p300c) el autor remite a `sjettTT/qwen3.8-flash-next_p300x2`.
- Disco: aproximadamente 450 GB libres (360 GB de pesos originales, 65 GB de expertos convertidos, 5 GB de imagen Docker y unos 10 GB por cada tamaño de contexto que se utilice).
- Memoria del host: suficiente para mantener en la caché de páginas la tabla de embeddings de n-gramas de 104 GB.
- VRAM: no aplica; no se ejecuta sobre GPU. La cuantización efectiva es de 4 bits en expertos y 8 bits en pesos densos en el formato block floating point de Tenstorrent.
- Software: Tenstorrent CLI (`tt`, instalable con `uv tool install tenstorrent`) o `tt-model`, además de Docker. Arranque con `tt serve sjettTT/qwen3.8-flash-next_p150x4` o `tt-model serve sjettTT/qwen3.8-flash-next_p150x4`.
- Tiempos de arranque: el primer arranque compila kernels y convierte expertos y cachés; la conversión de expertos más la construcción de cachés tarda 22 minutos en el equipo de pruebas. Los arranques posteriores son más cortos.
- Rendimiento: de 244 a 312 tok/s por usuario en un usuario (contextos de 28 a 117.864 tokens), 141 a 221 tok/s con dos usuarios, y 74 a 155 tok/s con cuatro usuarios; latencia de primer token de 0,09 s a 13,71 s según longitud de prompt y perfil.
- Opciones de despliegue: solo el contenedor Tenstorrent con el servidor HTTP propio del modelo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta información.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sjettTT/qwen3.8-flash-next_p150x4 | 125.000 M | ~6.000 M | 131.008 tokens | Tenstorrent p150x4 | qwen-community-1.0 | Repo público, 0 descargas, 0 likes |
| Qwen/Qwen3.8-Flash-Next | 125.000 M | ~6.000 M | No disponible | GPU (no especificado) | qwen-community-1.0 | Repo original del modelo base |
| sjettTT/qwen3.8-flash-next_p300x2 | No disponible (derivado del mismo modelo) | ~6.000 M | No disponible | Tenstorrent QuietBox 2 (2x p300c) | qwen-community-1.0 | Repo público |

No hay datos de rendimiento del modelo base ni del paquete p300x2 en la información proporcionada, por lo que la comparación cuantitativa se limita a las métricas de este paquete.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones; conviene revisar el enlace de licencia antes de cualquier uso comercial.
- Repo sin tracción: 0 descargas y 0 likes en la información proporcionada; es un paquete recién actualizado (27 de diciembre de 2026) y no cuenta con validación de la comunidad.
- Dependencia fuerte del hardware: exclusivo de TT-QuietBox (4x p150); no es portable a GPU sin recurrir al modelo base. El paquete para otras plataformas no está documentado aquí.
- Consumo de recursos muy alto: 450 GB de disco y más de 104 GB de RAM de host para la tabla de embeddings, además de 22 minutos de preparación en el primer arranque.
- Restricciones del servidor: el muestreo solo está disponible en el perfil `c128k`; los perfiles multi-usuario usan solo decodificación greedy. Se rechazan con HTTP 400 `response_format` distinto de `text`, `logit_bias`, `parallel_tool_calls: false` y peticiones que excedan el contexto.
- Penalizaciones y `logprobs` ralentizan la decodificación; `top_k` 0 o por encima de 32 también.
- Las peticiones tienen límite de concurrencia: el número de usuarios del perfil más cuatro en cola; por encima se devuelve HTTP 503 (`server_busy`).
- Imágenes: solo se admiten URLs `data:`; el servidor no recupera imágenes remotas.
- Idiomas soportados no documentados; no es posible confirmar el comportamiento multilingüe.
- Riesgo de alucinación inherente a un modelo de lenguaje de 125.000 millones de parámetros en modo de razonamiento; no hay datos de evaluación proporcionados que permitan cuantificarlo.
- Sesgos: no disponibles en la información proporcionada.
- La información de benchmarks de calidad del modelo no está publicada en este repo; cualquier afirmación sobre rendimiento en tareas cognitivas debe contrastarse con la model card del modelo base.
- Formato de pesos no estándar (block floating point de Tenstorrent), no convertible a GGUF ni a safetensors estándar sin herramientas propias.

## Enlaces

- Repo del paquete: https://huggingface.co/sjettTT/qwen3.8-flash-next_p150x4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Paquete para QuietBox 2: https://huggingface.co/sjettTT/qwen3.8-flash-next_p300x2
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos de Tenstorrent CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Commit de los pesos base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/f5d08274bafd880402bd16f5e3e6c514136ec06c
