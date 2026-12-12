# netprojects/Clef-2-LayerFit-MLX-8bit

## Resumen

Clef-2-LayerFit-MLX-8bit es una cuantización en 8 bits del modelo de decisión Cloudflare/clef-2, empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo original, desarrollado por Cloudflare, no es un generador de texto: recibe un estado (cualquier JSON o texto) y un conjunto de preguntas tipadas (sí/no, elección entre opciones, puntuación) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta. Esta build la firma NetProjects, que añade además un runtime propio (`clef2_mlx`) con un servidor compatible con el endpoint `/v1/systemone`.

El backbone es un transformer de mezcla de expertos (MoE) derivado de Qwen4-35B-A3B, con 55.964.637.075 parámetros totales, sobre el que Cloudflare superpone una cabeza de esquema conjunta (joint schema head). La cuantización LayerFit mantiene en 8 bits los pesos que usa cada token (atención, expertos compartidos, hyper-connections y embeddings) y comprime únicamente los expertos enrutados, redondeados con una matriz de importancia medida sobre los pesos BF16 originales de Clef-2.

La relevancia de esta ficha es doble: por un lado, documenta una familia de cuantizaciones (3, 4, 6 y 8 bits) que permite ejecutar un modelo de 56.000 millones de parámetros en un MacBook Pro; por otro, introduce un paradigma distinto al de los LLM generativos, orientado a clasificación y decisión estructurada con probabilidades calibradas en lugar de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con joint schema head; cuantización LayerFit |
| Parámetros totales | 55.964.637.075 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (esta build); familia disponible en 3, 4, 6 y 8 bits; también GGUF |
| Idiomas soportados | no disponible (el set de prueba incluye texto en griego) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 combina un backbone Qwen4-35B-A3B (transformer MoE) con una cabeza de esquema conjunta que lee las filas de tokens de opción de la capa de salida y produce, en una sola pasada, una distribución de probabilidad sobre las opciones válidas de cada pregunta. No genera texto: la cabeza MTP (multi-token prediction) se elimina en esta build precisamente porque el modelo no produce tokens de salida. Los detalles de entrenamiento del modelo original (composición del dataset, número de tokens, si hubo RLHF o DPO) no están disponibles en la información proporcionada; la model card remite a la de Cloudflare para ese punto.

La innovación técnica de esta build es el recetario LayerFit: los pesos que intervienen en cada token se mantienen a 8 bits y solo se comprimen los expertos enrutados, con redondeo guiado por una matriz de importancia calculada sobre los pesos BF16 propios de Clef-2. La cabeza de esquema conjunta se envía sin cuantizar en BF16 (`joint_head.safetensors`), mientras que la capa de salida de la que lee las filas de opción permanece a 8 bits. El autor verificó la fidelidad comparando su port del codificador de prompt y de la cabeza con el código oficial de Cloudflare sobre los mismos estados ocultos: ids de token idénticos y puntuaciones de opción coincidentes.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas tipadas `noul` (sí/no), `choice` (elección entre opciones con criterios descritos) y `score` (puntuación sobre una escala de criterios), devolviendo probabilidad por opción.
- Entrada de estado arbitraria: acepta cualquier JSON o texto como estado de entrada.
- Salida probabilística en un solo forward pass, sin decodificación autoregresiva.
- Servidor HTTP propio con endpoint `/v1/systemone` y API Python (`clef2_mlx.engine_mlx.ClefMLX`).
- Compatibilidad con mlx-vlm 0.8.4 y con el runtime Qwen4 de oMLX si está instalado.
- Soporte de texto multilingüe (se cita griego en el set de prueba), aunque la lista oficial de idiomas no está disponible.
- No soporta visión, vídeo ni audio: solo texto.
- No soporta generación de texto, tool calling ni razonamiento multi-paso en el sentido de un LLM generativo.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el mensaje del cliente como estado y un conjunto de preguntas tipadas (intención, enfado, urgencia) y devuelve probabilidades por opción, lo que permite enrutar el ticket con umbrales de confianza configurables en lugar de parsear texto generado.
- Moderación de reseñas y spam: clasificación binaria y por categorías con puntuaciones de probabilidad que se pueden comparar directamente contra un umbral, sin necesidad de post-procesar cadenas.
- Extracción de intención en asistentes conversacionales: como clasificador previo que decide qué habilidad activar, con salida estructurada y determinista en un solo paso.
- Enrutamiento de correo y documentos: asignación de categoría y prioridad sobre JSON de metadatos, aprovechando que el estado de entrada puede ser cualquier estructura.
- Clasificación de código o incidencias técnicas: el set de prueba del autor incluye peticiones de código, lo que sugiere uso en etiquetado de issues o de fragmentos de código por tipo.
- Ejecución local en portátil Apple Silicon: al correr sobre MLX en un MacBook Pro M5 Max, permite prototipar y desplegar clasificadores en entornos sin GPU dedicada ni conexión a la nube.
- Evaluación de decisiones con incertidumbre: al devolver distribuciones de probabilidad, es adecuado para sistemas que necesitan abstenerse o escalar a revisión humana cuando la confianza es baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comprobación de fidelidad de la cuantización sobre un set de humo de 20 peticiones y 37 preguntas (tickets de soporte, reseñas, spam, código, triaje y texto en griego), comparando contra la referencia BF16:

| Build | Tamaño | Misma opción top que BF16 | Brecha media de probabilidad |
|---|---|---|---|
| 3 bits | 30,6 GB | 97,3 % | 0,034 |
| 4 bits | 34,9 GB | 97,3 % | 0,022 |
| 6 bits | 48,2 GB | 97,3 % | 0,012 |
| 8 bits (esta) | 61,4 GB | 100,0 % | 0,008 |

El propio autor advierte que esto es una comprobación de fidelidad de los pesos cuantizados, no un benchmark.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 61,4 GB, por lo que la build de 8 bits requiere del orden de 62-70 GB de memoria unificada para cargar pesos y trabajar; las builds de 3, 4 y 6 bits reducen el requisito a 30,6, 34,9 y 48,2 GB respectivamente.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor cita pruebas en un MacBook Pro M5 Max con MLX 0.32.5.
- Cabe en GPU de consumo: no en el sentido habitual (tarjetas con 24 GB o menos), pero sí en configuraciones Apple Silicon de gama alta con 64 GB o más. Las builds de 3 y 4 bits abren la puerta a equipos con 32-48 GB.
- Opciones de despliegue: runtime `clef2_mlx` sobre MLX (servidor `/v1/systemone`), mlx-vlm 0.8.4, oMLX (runtime Qwen4) y llama.cpp mediante el repo GGUF `netprojects/Clef-2-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas equivalentes de decisión estructurada en la información proporcionada, por lo que la comparación de rendimiento no está disponible. A continuación se comparan las builds de la propia familia, que son las alternativas directas:

| Modelo | Parámetros | Cuantización | Tamaño | Fidelidad vs BF16 | Licencia |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-8bit | 55,96 B | 8 bits | 61,4 GB | 100,0 % top / 0,008 | Apache 2.0 |
| Clef-2-LayerFit-MLX-6bit | 55,96 B | 6 bits | 48,2 GB | 97,3 % top / 0,012 | Apache 2.0 |
| Clef-2-LayerFit-MLX-4bit | 55,96 B | 4 bits | 34,9 GB | 97,3 % top / 0,022 | Apache 2.0 |
| Clef-2-LayerFit-MLX-3bit | 55,96 B | 3 bits | 30,6 GB | 97,3 % top / 0,034 | Apache 2.0 |
| Cloudflare/clef-2 (BF16) | 55,96 B | BF16 | no disponible | referencia | Apache 2.0 |

## Limitaciones y advertencias

- Solo texto: no admite imágenes ni vídeo, pese a que el runtime se apoye en mlx-vlm.
- No genera texto: no debe emplearse como LLM conversacional ni para tool calling generativo; su salida son probabilidades sobre opciones predefinidas.
- La lista de idiomas soportados no está publicada; el único indicio es una prueba con texto en griego.
- La comprobación de fidelidad se limita a 20 peticiones y 37 preguntas; no es un benchmark y no garantiza el comportamiento en dominios no cubiertos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente o de asignar alta probabilidad a opciones incorrectas en entradas fuera de distribución.
- Sesgos: no se documentan en la información disponible; al heredar el backbone Qwen4 y el ajuste de Cloudflare, arrastra los sesgos de sus datos de entrenamiento, que no se detallan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE`; el nombre LayerFit es marca registrada de NetProjects.
- El proyecto no está afiliado a Cloudflare, Alibaba Group ni al equipo de Qwen, lo que limita el soporte oficial.
- El repo tiene 2 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es prácticamente nula.
- La fecha de creación indicada (12 de diciembre de 2026) es posterior a la fecha actual de referencia habitual, lo que conviene verificar antes de citar el modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build de 3 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build de 4 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Build de referencia Qwen4-35B-A3B LayerFit MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
