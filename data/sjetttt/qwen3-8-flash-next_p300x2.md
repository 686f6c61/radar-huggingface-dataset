# sjettTT/qwen3.8-flash-next_p300x2

## Resumen

sjettTT/qwen3.8-flash-next_p300x2 es un paquete de despliegue para hardware Tenstorrent p300x2 (QuietBox 2, dos p300c) derivado del modelo Qwen/Qwen3.8-Flash-Next del equipo Qwen. El modelo base es un Mixture-of-Experts de 125.000 millones de parámetros totales con unos 6.000 millones activos por token, y su tarea declarada es image-text-to-text: acepta texto e imagen como entrada y genera texto.

El paquete no entrena un modelo nuevo: convierte los expertos enrutados a block floating point de 4 bits en el primer arranque, ejecuta los pesos densos en block floating point de 8 bits, y expone el servidor HTTP propio del modelo en el puerto 20000 con API compatible con OpenAI. Incorpora decodificación especulativa mediante multi-token prediction con tres borradores, y ofrece perfiles de servicio que reparten la ventana de 131.008 tokens entre uno, dos o cuatro usuarios concurrentes.

Su interés actual es que demuestra la ejecución de un MoE de 125B en aceleradores no-GPU de Tenstorrent con throughput de 317 tok/s por usuario en el perfil de un usuario, y con latencias de primer token inferiores a 0,2 s en prompts cortos con pensamiento activado. Está pensado para despliegues on-premise de chat, razonamiento, tool calling y comprensión de imágenes para grupos pequeños de usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer, con multi-token prediction (3 borradores) para decodificación especulativa; pesos en bloque BFP4 (expertos enrutados) y BFP8 (pesos densos) |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) por token |
| Longitud de contexto | 131.008 tokens en el perfil `c128k` (65.472 tokens en `c64k-4users`) |
| Tipos de cuantizacion | Block floating point de 4 bits (expertos enrutados) y block floating point de 8 bits (pesos densos), conversión realizada en el primer arranque |
| Idiomas soportados | No disponible (los idiomas del repo no están declarados) |
| Licencia | qwen-community-1.0 (etiqueta `other`, licencia referida a Qwen/Qwen3.8-Flash-Next) |
| Formato de pesos | Pesos originales de Qwen/Qwen3.8-Flash-Next descargados en el arranque (commit f5d08274bafd880402bd16f5e3e6c514136ec06c) más expertos convertidos a BFP4 generados localmente; empaquetado con tt-model-manager 0.1.0 (manifest schema 5.1) como contenedor Docker |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 125B con unos 6B de parámetros activos por token. El autor del paquete no aporta detalles de entrenamiento, dataset ni técnicas de alineación (RLHF, DPO); remite a la model card de Qwen/Qwen3.8-Flash-Next para la información de entrenamiento y evaluación. Lo que sí especifica el paquete es el esquema de precisión: en el primer arranque, los expertos enrutados se convierten a block floating point de 4 bits y los pesos densos se ejecutan en block floating point de 8 bits.

La innovación técnica del despliegue es la decodificación con multi-token prediction y tres borradores, que se traduce en velocidades de decodificación de 317 tok/s por usuario con un solo usuario en el perfil `c128k`. El servidor propio del modelo reutiliza el prefijo retenido en memoria en turnos de conversación sucesivos, de modo que el primer token de un turno de seguimiento llega antes que en un prompt nuevo de longitud equivalente. El paquete se empaqueta y publica con tt-model-manager 0.1.0 (esquema de manifest 5.1) y se desplega mediante la CLI de Tenstorrent.

## Capacidades

- Generación de texto y razonamiento paso a paso mediante modo pensamiento (activado por defecto; se desactiva con `"chat_template_kwargs": {"enable_thinking": false}`).
- Comprensión de imágenes: entradas `image_url` con URLs `data:` (no se realiza ninguna descarga externa) y salida de texto.
- Tool calling y function calling con el esquema `tools` / `tool_choice` de OpenAI.
- Streaming de razonamiento mediante el campo `reasoning_content`.
- Decodificación especulativa por multi-token prediction con tres borradores, inherente al servidor.
- Soporte multiusuario: un usuario con muestreo o greedy en `c128k`; dos usuarios simultáneos en `c128k-2users` y cuatro en `c64k-4users`, ambos solo greedy.
- API compatible con OpenAI: `/v1/chat/completions` (con y sin streaming), `/v1/models` y `/health`, con `"model": "Qwen/Qwen3.8-Flash-Next"`.
- Rechazo explícito con HTTP 400 en parámetros no soportados: `response_format` distinto de `text`, `logit_bias`, `parallel_tool_calls: false` y prompt más `max_tokens` superior al contexto.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat on-premise para un equipo pequeño: el servidor expone `/v1/chat/completions` compatible con OpenAI y gestiona hasta cuatro usuarios concurrentes con decodificación greedy en el perfil `c64k-4users`, lo que permite integrarlo como backend de una interfaz interna sin depender de la nube.
- Razonamiento asistido sobre documentos extensos: con 131.008 tokens de contexto y 255 tok/s de decodificación con un prompt de 32.778 tokens, el modelo puede analizar contratos, informes o expedientes largos en una sola pasada con el perfil `c128k`.
- Agente con tool calling: el soporte de `tools` y `tool_choice` permite construir flujos de varias etapas (consulta de bases de datos, envío de correos, acceso a APIs internas) donde el modelo decide las llamadas y consume los resultados.
- Comprensión de imágenes para triaje: la entrada image-text-to-text con URLs `data:` sirve para clasificar y describir capturas de pantalla, etiquetas de producto o documentos escaneados en un flujo local sin salida de datos a servicios externos.
- Generación de código con soporte de razonamiento: el modo pensamiento activo por defecto permite resolver tareas de programación con cadena de razonamiento, y `reasoning_content` separa el proceso del resultado final para auditoría.
- Conversaciones multi-turno con baja latencia: el servidor reutiliza el prefijo retenido entre turnos, por lo que un chatbot de seguimiento en un entorno de atención interna obtiene el primer token mucho antes que con un prompt reconstruido desde cero.
- Evaluación y benchmarking de hardware Tenstorrent: el paquete incluye perfiles y métricas reproducibles (SPEED-Bench, prompts de 1.005 a 32.750 tokens) útiles como referencia para comparar throughput de p300x2 frente a otras topologías.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son medidas de inferencia realizadas el 2026-12-27 en una QuietBox 2 (2x p300c), con respuestas greedy en streaming de hasta 500 tokens y pensamiento desactivado, medianas sobre 2 a 4 peticiones por fila:

| Perfil | Usuarios | Tokens de prompt | Tiempo al primer token (s) | Decodificación (tok/s por usuario) |
|---|---|---|---|---|
| `c128k` (por defecto) | 1 | 28 | 0,09 | 317 |
| `c128k` (por defecto) | 1 | 32.778 | 2,25 | 255 |
| `c128k` (por defecto) | 1 | 117.864 | 9,67 | 239 |
| `c128k-2users` | 2 | 28 | 0,10 | 233 |
| `c128k-2users` | 2 | 32.778 | 3,38 | 139 |
| `c128k-2users` | 2 | 117.864 | 14,58 | 104 |
| `c64k-4users` | 4 | 28 | 0,15 | 162 |
| `c64k-4users` | 4 | 32.778 | 5,62 | 76 |

Medidas adicionales con prompts de SPEED-Bench, pensamiento activado y 512 tokens por respuesta (medianas sobre 8 respuestas por fila), en el perfil `c128k` con un usuario y decodificación greedy:

| Tokens de prompt | Tiempo al primer token (s) | Decodificación (tok/s por usuario) |
|---|---|---|
| 1.005 | 0,19 | 319 |
| 2.029 | 0,21 | 322 |
| 8.173 | 0,53 | 315 |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 (dos p300c), topología p300x2. Existe una variante para TT-QuietBox (4x p150) en `sjettTT/qwen3.8-flash-next_p150x4`.
- Almacenamiento: unos 450 GB de disco libre; 360 GB de pesos, 65 GB de expertos convertidos, 5 GB de imagen Docker y unos 10 GB por cada tamaño de contexto utilizado.
- Memoria del host: RAM libre suficiente para mantener en caché de páginas la tabla de embeddings n-gram de 104 GB.
- VRAM: no aplica; el despliegue no usa GPU sino aceleradores Tenstorrent. No hay requisitos de VRAM publicados.
- Despliegue: Docker más la CLI de Tenstorrent (`uv tool install tenstorrent`, comando `tt serve sjettTT/qwen3.8-flash-next_p300x2`) o, sin la CLI, `tt-model serve sjettTT/qwen3.8-flash-next_p300x2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque: compilación de kernels para el dispositivo de varios minutos en el primer arranque; conversión de expertos y construcción de cachés de unos 12 minutos en el equipo de pruebas; arranques posteriores más cortos.
- Latencia y throughput: ver la tabla de benchmarks y rendimiento; 317 tok/s por usuario con un usuario y prompts cortos, 76 tok/s por usuario con cuatro usuarios y prompts de 32.778 tokens.
- Concurrencia: un perfil atiende su número de usuarios simultáneas; cuatro peticiones adicionales quedan en espera y las siguientes reciben HTTP 503 (`server_busy`).

## Comparativa con modelos similares

No hay información suficiente para comparar el rendimiento de calidad con alternativas del mismo tamaño o tarea. Alternativas del mismo ecosistema y familia:

| Modelo | Hardware | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sjettTT/qwen3.8-flash-next_p300x2 | Tenstorrent p300x2 (2x p300c) | 131.008 tokens | qwen-community-1.0 | Publicado en Hugging Face; 2,0 GB de repo, 0 descargas |
| sjettTT/qwen3.8-flash-next_p150x4 | Tenstorrent TT-QuietBox (4x p150) | No disponible | qwen-community-1.0 | Publicado en Hugging Face, referenciado desde la model card |
| Qwen/Qwen3.8-Flash-Next | No especificado (modelo base) | No disponible en la información | qwen-community-1.0 | Modelo original en Hugging Face; pesos descargados por el paquete en el commit f5d08274bafd880402bd16f5e3e6c514136ec06c |

No se dispone de datos de parámetros, contexto o rendimiento de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo base es de terceros: el paquete solo cubre la conversión de precisión y el despliegue en Tenstorrent; la quality, sesgos y seguridad del modelo no se evalúan en esta model card.
- 125B es un tamaño exigente: el despliegue requiere 450 GB de disco y más de 104 GB de RAM de host para la tabla de embeddings n-gram en caché de páginas.
- El muestreo solo funciona en el perfil `c128k` de un usuario; los perfiles de dos y cuatro usuarios rechazan cualquier muestreo y fuerzan deepcodificación greedy, lo que limita la diversidad de las respuestas.
- Con penalización de repetición, presencia o frecuencia, `logprobs`, `top_k` igual a 0 o `top_k` superior a 32 se decodifica más despacio.
- Rechazos con HTTP 400: `response_format` distinto de `text`, `logit_bias`, `parallel_tool_calls: false` y prompts que excedan el contexto con `max_tokens`.
- Las imágenes deben enviarse como `data:` URLs; el servidor no descarga recursos externos.
- Cuando el perfil está saturado, cuatro peticiones esperan y las siguientes reciben HTTP 503 (`server_busy`), por lo que el servidor no es adecuado para picos de tráfico sin encolado previo.
- La licencia `qwen-community-1.0` no es una licencia abierta estándar (MIT, Apache 2.0); hay que revisar sus términos antes de un uso comercial en producción.
- No hay datos declarados sobre idiomas soportados ni sobre la calidad en castellano.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de adopción ni de soporte a la comunidad.
- Riesgo de alucinación: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjettTT/qwen3.8-flash-next_p300x2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Variante para TT-QuietBox: https://huggingface.co/sjettTT/qwen3.8-flash-next_p150x4
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
