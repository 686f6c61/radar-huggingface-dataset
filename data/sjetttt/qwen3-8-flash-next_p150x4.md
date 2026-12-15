# sjettTT/qwen3.8-flash-next_p150x4

## Resumen

sjettTT/qwen3.8-flash-next_p150x4 es un paquete de despliegue derivado de Qwen/Qwen3.8-Flash-Next, un modelo de mezcla de expertos (MoE) de 125.000 millones de parámetros con unos 6.000 millones activos por token, desarrollado por el equipo Qwen. El repositorio no contiene los pesos originales en formato estándar de Hugging Face: es una conversión y empaquetado para hardware Tenstorrent p150x4, publicado con tt-model-manager 0.1.0 (esquema de manifiesto 5.1), que convierte los expertos enrutados a punto flotante en bloques de 4 bits y mantiene los pesos densos en 8 bits.

El modelo combina 48 capas que alternan gated delta-net y atención dispersa, 512 expertos enrutados con top-10 más un experto compartido, una torre de visión y una tabla de embeddings n-gram de 51.000 millones de parámetros. El servidor incluido expone una API compatible con OpenAI y usa decodificación especulativa por predicción multi-token (MTP). Es relevante porque permite ejecutar un MoE de 125B con contexto de hasta 262.080 tokens sobre aceleradores Tenstorrent, un caso poco habitual frente a las pilas CUDA.

El repositorio ocupa 12,5 GB, pero el despliegue completo requiere unos 450 GB de disco libre (360 GB de pesos, 70 GB de expertos convertidos, 4 GB de imagen, 8 GB de caché de kernels y unos 8 GB por perfil de contexto). El modelo base es Qwen/Qwen3.8-Flash-Next en el commit f5d08274bafd880402bd16f5e3e6c514136ec06c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 48 capas que alternan gated delta-net y atención dispersa; torre de visión; embeddings n-gram de 51B |
| Parametros totales | 125.000 millones (125B) |
| Parametros activos | Aproximadamente 6.000 millones (6B) por token |
| Longitud de contexto | 131.008 tokens por defecto (perfil c128k); 262.080 con c256k; 65.472 con c64k; 32.704 con c32k |
| Tipos de cuantizacion | Expertos enrutados en punto flotante en bloques de 4 bits; pesos densos en punto flotante en bloques de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en los metadatos) |
| Formato de pesos | Pesos base de Qwen/Qwen3.8-Flash-Next en caché de Hugging Face; caché de expertos convertida de 70 GB en 4 bits; imagen Docker de 4 GB; caché de kernels de 8 GB |
| Expertos | 512 expertos enrutados, top-10 más un experto compartido |
| Hardware objetivo | Tenstorrent p150x4 (4x p150 en un host); TT-QuietBox (4x p150b en anillo Ethernet) con el perfil c32k-quietbox |
| Pipeline | image-text-to-text (entrada de texto e imagen, salida de texto) |
| Servidor | Servidor HTTP propio compatible con OpenAI en el puerto 20000 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 125B parámetros con aproximadamente 6B activos por token. Consta de 48 capas que mezclan dos mecanismos de atención: gated delta-net (una forma de atención lineal con estado recurrente) y atención dispersa. El bloque MoE tiene 512 expertos enrutados, selecciona los 10 mejores más un experto compartido por token y añade una tabla de embeddings n-gram de 51.000 millones de parámetros. Dispone además de una torre de visión que habilita la entrada de imágenes y el pipeline image-text-to-text.

Esta publicación no aporta detalles de entrenamiento: no se indica el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card remite a la model card original de Qwen/Qwen3.8-Flash-Next para los detalles de entrenamiento y evaluación. La innovación técnica de esta revisión concreta es la conversión de expertos a punto flotante en bloques de 4 bits (caché de 70 GB) y la ejecución de los expertos enrutados sobre los kernels expert-rows de tt-metal (PR tenstorrent/tt-metal#59945, no fusionado en el momento de la publicación). Según el autor, el prefill de prompts largos mejora entre un 11 % y un 20 % y el decode un 7 % en comparación directa a c32k, con salidas idénticas token a token respecto a la revisión del 2026-11-02. El servidor usa decodificación especulativa por predicción multi-token (MTP) con --mtp 4 en el perfil c32k.

## Capacidades

- Generación de texto y razonamiento paso a paso en modo thinking, activado por defecto con reasoning_effort medium (límite de 16.384 tokens de pensamiento); reasoning_effort high o xhigh amplía el límite.
- Modo no-thinking mediante chat_template_kwargs con enable_thinking a false.
- Comprensión de imágenes: partes image_url con URLs data: únicamente (no se recuperan imágenes remotas), con detail low, auto o high.
- Tool calling y function calling con el formato OpenAI tools / tool_choice; el razonamiento se emite en el campo reasoning_content.
- API compatible con OpenAI: /v1/chat/completions (con streaming o sin él), /v1/models y /health; el campo model debe ser Qwen/Qwen3.8-Flash-Next.
- Contexto largo: 131.008 tokens por defecto y hasta 262.080 con el perfil c256k; el autor ha medido respuestas de razonamiento de GPQA Diamond de unos 105.000 tokens a c128k.
- Concurrencia limitada: el perfil c32k-lanes4 admite hasta cuatro peticiones greedy simultáneas mediante la cadena de carriles MTP; las peticiones con campos de muestreo se rechazan en ese perfil.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de chat interactivo para un único usuario: el perfil c128k por defecto ofrece 131.008 tokens de prompt y salida, suficiente para conversaciones multi-turno con documentos largos adjuntos y razonamiento intermedio.
- Razonamiento complejo con modo thinking: tareas de matemáticas, lógica y análisis que requieren cadenas de pensamiento largas; con reasoning_effort xhigh se levanta el límite de 16.384 tokens de pensamiento y se han medido respuestas de hasta unos 105.000 tokens en GPQA Diamond.
- Comprensión de documentos con imágenes: el pipeline image-text-to-text permite enviar capturas, diagramas o páginas escaneadas como data: URLs y obtener descripciones o extracción de información en texto.
- Agentes con tool calling: la compatibilidad con tools y tool_choice de OpenAI permite integrar el modelo en flujos agénticos que invocan funciones externas, con el razonamiento separado en reasoning_content para auditar las decisiones.
- Evaluación de hardware Tenstorrent: el paquete sirve como referencia para medir rendimiento de un MoE de 125B sobre p150x4, con perfiles de contexto seleccionables y comparativas de prefill y decode documentadas por el autor.
- Procesamiento por lotes de baja concurrencia: el perfil c32k-lanes4 admite hasta cuatro peticiones greedy simultáneas a 32.704 tokens, adecuado para cargas de evaluación o generación por lotes donde no se necesita muestreo.
- Despliegue en TT-QuietBox: el perfil c32k-quietbox permite ejecutar el modelo en un anillo Ethernet de 4x p150b a 32.704 tokens de contexto, útil para entornos de laboratorio con ese hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que se han ejecutado las 1.319 respuestas de GSM8K para verificar que las salidas son idénticas token a token entre revisiones, pero no reporta la tasa de acierto. Tampoco se incluyen cifras de MMLU, HumanEval ni de otros conjuntos. Las únicas métricas de rendimiento publicadas son relativas: prefill de prompts largos entre un 11 % y un 20 % más rápido y decode un 7 % más rápido a c32k frente a la revisión del 2026-11-02.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150x4 (4x p150 en un host conectadas por Ethernet) o TT-QuietBox (4x p150b en anillo Ethernet) para el perfil c32k-quietbox. No se documenta soporte para GPU NVIDIA, AMD ni CPU.
- Disco: unos 450 GB libres, repartidos en 360 GB de pesos, 70 GB de expertos convertidos a 4 bits, 4 GB de imagen Docker, 8 GB de caché de kernels y unos 8 GB por cada perfil de contexto utilizado.
- RAM de host: suficiente para mantener en la caché de páginas la tabla de embeddings n-gram de 104 GB.
- Software: CLI de Tenstorrent (tt, instalable con uv tool install tenstorrent), Docker y tt-model-manager 0.1.0; alternativa sin tt-cli mediante tt-model serve.
- Arranque: la primera ejecución compila kernels para el dispositivo (varios minutos) y convierte los expertos enrutados a una caché de 70 GB; los arranques posteriores están listos en unos 4 minutos. La primera ejecución de cada perfil adicional construye sus cachés (unos 8 GB, 4-5 minutos).
- Despliegue: servidor HTTP propio del modelo compatible con OpenAI en el puerto 20000 (o el siguiente libre). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no se publican cifras absolutas; solo las mejoras relativas indicadas en la sección de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sjettTT/qwen3.8-flash-next_p150x4 | 125B totales, ~6B activos | 131.008 por defecto; hasta 262.080 | qwen-community-1.0 | Solo hardware Tenstorrent p150x4 / TT-QuietBox |
| Qwen/Qwen3.8-Flash-Next (modelo base) | 125B totales, ~6B activos | No disponible en la información proporcionada | qwen-community-1.0 | Pesos en Hugging Face; requisitos de hardware no disponibles en esta ficha |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye otros modelos comparables de 125B MoE con contexto de 128k o superior, por lo que la comparativa se limita al modelo base del que deriva este paquete. Las diferencias conocidas entre ambos son el formato de pesos (cuantización en bloques de 4 y 8 bits para Tenstorrent), el servidor HTTP incluido y los perfiles de contexto y concurrencia definidos para p150x4.

## Limitaciones y advertencias

- Dependencia total de hardware Tenstorrent p150x4 o TT-QuietBox: el paquete no es utilizable en GPU convencionales ni en CPU según la documentación disponible.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones específicas; no se detallan en la información proporcionada las restricciones para uso comercial, por lo que deben consultarse en el enlace de licencia antes de desplegar en producción.
- Concurrencia muy limitada: los perfiles c32k, c64k, c128k y c256k están pensados para un único usuario interactivo; solo c32k-lanes4 admite cuatro peticiones concurrentes y exclusivamente en modo greedy, rechazando cualquier petición con campos de muestreo.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de benchmarks de precisión en la información disponible; el modo thinking por defecto puede consumir hasta 16.384 tokens antes de responder, lo que afecta a la latencia percibida.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Imágenes: solo se aceptan URLs data:, sin recuperación de imágenes remotas, lo que limita la integración directa con fuentes externas.
- El kernel expert-rows de tt-metal (PR #59945) no estaba fusionado en el momento de la publicación, según la propia model card; la reproducibilidad depende del commit indicado en la sección de procedencia.
- Coste de almacenamiento elevado: unos 450 GB de disco y 104 GB de RAM de host para la caché de la tabla n-gram.
- Los datos de entrenamiento, sesgos y composición del dataset no están documentados en esta publicación; se remite a la model card del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sjettTT/qwen3.8-flash-next_p150x4
- Modelo base Qwen/Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia qwen-community-1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Requisitos previos de la CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- Pull request de kernels expert-rows en tt-metal: https://github.com/tenstorrent/tt-metal/pull/59945
