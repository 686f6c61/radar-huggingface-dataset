# t8star/Qwen4-35B-Uncensor-Comfy

## Resumen

Qwen4-35B-Uncensor-Comfy es un repositorio de cuantizaciones GGUF preparadas para su uso dentro de ComfyUI, distribuidas por el usuario t8star. No se trata de un modelo entrenado por el autor: el repositorio empaqueta dos variantes "uncensored" del modelo base Qwen/Qwen4-35B-A3B (un transformer multimodal de arquitectura Mixture of Experts con 35B parámetros totales y 3B activos por token), junto con sus correspondientes proyectores visuales en BF16. Las dos variantes son OpenUncensored y AtomicChat AD, ambas publicadas originalmente por terceros y redistribuidas aquí sin modificar los pesos ni requerir re-cuantización por parte de t8star.

El objetivo del repositorio es facilitar la inferencia local multimodal (texto e imagen) dentro de ComfyUI, orientada a la mejora y reescritura de prompts para flujos de generación de imágenes. El modelo entiende texto e imágenes, pero no genera imágenes: es un modelo de lenguaje y visión que actúa como asistente de prompting, no como difusor. Se distribuye en formato GGUF Q4_K_M (36,01 GB y 38,58 GB según variante) más un proyector visual BF16 de 0,90 GB, y se integra mediante el plugin T8 Prompt Enhancer en su versión 1.45.0 o superior, que requiere una build de llama-cpp-python con soporte para la arquitectura qwen4exp.

La relevancia actual del repositorio es práctica: ofrece una vía lista para usar de un modelo MoE multimodal de 35B en hardware de consumo mediante cuantización de 4 bits y offload a CPU/RAM, con licencia Apache 2.0 heredada del modelo base. El dato de parámetros totales en safetensors (56.376.690.560) corresponde al modelo base sin cuantizar, no a los ficheros GGUF distribuidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture of Experts (MoE); arquitectura qwen4exp en llama.cpp |
| Parámetros totales | 56.376.690.560 (modelo base en safetensors); 35B nominales según nombre del modelo |
| Parámetros activos | 3B por token (sufijo A3B) |
| Longitud de contexto | no disponible (la guía de ComfyUI recomienda empezar con 16K) |
| Tipos de cuantización | Q4_K_M (GGUF); proyector visual en BF16 |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores visuales GGUF BF16 |
| Tamaño del repositorio | 76,4 GB |
| Variantes incluidas | OpenUncensored (Q4_K_M 36,01 GB + mmproj 0,90 GB) y AtomicChat AD (Q4_K_M 38,58 GB + mmproj 0,90 GB) |
| Pipeline | image-text-to-text |
| Librería | llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal con arquitectura Mixture of Experts: 35B parámetros totales de los que solo 3B se activan por token, lo que reduce el coste computacional por paso de inferencia manteniendo la capacidad del modelo completo. Incorpora un codificador visual que se carga por separado mediante el proyector mmproj, lo que permite usar el modelo en modo solo texto sin cargar la torre de visión. La arquitectura requiere una build específica de llama-cpp-python con soporte qwen4exp; el autor cita como referencia una build 0.4.10 con interfaz visual nativa probada en Windows.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Las variantes "uncensored" (OpenUncensored y AtomicChat AD) son ajustes o derivados publicados por terceros sobre el modelo base; el autor del repositorio indica que los pesos no han sido modificados ni re-cuantizados por él y que los upstream marcan estas versiones como experimentales. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Comprensión de texto e imagen (image-text-to-text): puede analizar imágenes de referencia y responder preguntas sobre ellas.
- Generación de texto conversacional multi-turno con mensajes de sistema y usuario independientes.
- Mejora y reescritura de prompts para generación de imágenes y edición de imágenes (caso de uso principal del repositorio).
- Análisis de fotogramas muestreados de vídeo cuando se carga el proyector visual.
- Modo solo texto sin cargar el proyector visual, útil para tareas de prompting puramente textuales.
- Soporte de system prompt y user prompt configurables por separado, con entradas STRING encadenables desde otros nodos de ComfyUI.
- Capacidades multilingües limitadas a chino e inglés según la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta un modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Mejora de prompts en ComfyUI: el modelo recibe un prompt breve del usuario y lo reescribe en una descripción detallada y estructurada para el modelo de difusión, aprovechando su capacidad de seguir instrucciones de sistema como "responde en tres puntos".
- Análisis de imágenes de referencia: cargando el proyector visual, el modelo compara dos o más imágenes de referencia y describe diferencias de estilo, composición o iluminación para guiar una edición posterior.
- Extracción de descripciones a partir de fotogramas de vídeo: con el mmproj activo, se pueden muestrear fotogramas y pedir al modelo que genere un prompt coherente con la escena, útil para flujos de image-to-video.
- Asistente local de prompting sin conexión: al ejecutarse con llama.cpp y offload a CPU/RAM, permite trabajar con un modelo de 35B MoE en entornos sin acceso a APIs externas.
- Reescritura condicionada por estilo: mediante system prompt se puede fijar el registro (por ejemplo, descripciones técnicas o estéticas) y usar el modelo como capa de normalización de prompts en un pipeline de generación por lotes.
- Prototipado de nodos multimodales en ComfyUI: el nodo Qwen4GGUFChatT8 devuelve texto plano que puede conectarse a nodos de visualización o a etapas posteriores, sirviendo como bloque de razonamiento sobre imágenes dentro de un grafo más amplio.
- Comparación de variantes para investigación: disponer de OpenUncensored y AtomicChat AD en el mismo repositorio facilita evaluar diferencias de comportamiento entre dos ajustes del mismo modelo base con idéntico pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los ficheros Q4_K_M ocupan 36,01 GB (OpenUncensored) y 38,58 GB (AtomicChat AD), más 0,90 GB del proyector visual. No caben íntegramente en GPUs de consumo de 16 GB; el autor advierte explícitamente de no asumir que un modelo A3B se pueda cargar entero en VRAM.
- GPUs recomendadas: no disponible de forma explícita. Por tamaño de pesos, se requiere una GPU de 48 GB o superior para carga completa en VRAM, o bien offload parcial a RAM del sistema.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 16 GB sin offload; es viable con offload CPU/RAM, con la penalización de latencia correspondiente.
- Opciones de despliegue: llama.cpp mediante llama-cpp-python con soporte qwen4exp; integración en ComfyUI con el plugin T8 Prompt Enhancer v1.45.0 o superior; nodo Qwen4GGUFChatT8. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Configuración inicial sugerida por el autor: contexto de 16K, 2K tokens de salida y modo de razonamiento desactivado, ajustando según memoria y VRAM reales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-Uncensor-Comfy (este repo) | 35B (56,4B en safetensors del base) | 3B | no disponible | GGUF Q4_K_M + mmproj BF16 | Apache 2.0 | Dos variantes uncensored empaquetadas para ComfyUI |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | safetensors | Apache 2.0 | Modelo original sin ajuste uncensored ni cuantización |
| OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF | 35B | 3B | no disponible | GGUF | Apache 2.0 | Fuente upstream de la variante OpenUncensored |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B | 3B | no disponible | GGUF | Apache 2.0 | Fuente upstream de la variante AD; marcada como experimental |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no entrena ni cuantiza: es una redistribución de pesos de terceros; los problemas de calidad deben atribuirse a los upstream OpenUncensored y AtomicChat.
- Las variantes están marcadas como experimentales por sus publicadores originales; no hay garantías de estabilidad en producción.
- Idiomas limitados a chino e inglés; no se documenta soporte de castellano, lo que puede degradar la calidad de prompts en español.
- Al ser variantes "uncensored", los filtros de seguridad del modelo base pueden estar reducidos o eliminados; es responsabilidad del operador aplicar moderación externa en despliegues públicos.
- Riesgo de alucinación inherente a modelos de lenguaje; en tareas de descripción de imágenes puede inventar detalles no presentes.
- No se documenta tool calling ni capacidades agénticas; no debe asumirse su disponibilidad.
- El modelo no genera imágenes: es un asistente de prompting, no un difusor; confundir ambos roles lleva a flujos mal diseñados.
- La integración requiere una build específica de llama-cpp-python con soporte qwen4exp; instalaciones genéricas pueden fallar.
- No mezclar el modelo principal de una variante con el proyector visual de la otra; el autor lo desaconseja explícitamente.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y verificar las condiciones de los repositorios upstream.
- El tamaño del repo (76,4 GB) implica requisitos de almacenamiento y descarga considerables; conviene verificar integridad con SHA256SUMS.txt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t8star/Qwen4-35B-Uncensor-Comfy
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF/tree/81a0b3d826fcfb27cdc3a04ee91df94218a451d7
- Upstream AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/tree/cad1f6be6a0dfaf5fa1fbdd47b2f7a18dd547681
- Plugin T8 Prompt Enhancer: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8
- Release v1.45.0: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/releases/tag/v1.45.0
- Instrucciones de instalación local de Qwen4: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/blob/v1.45.0/docs/LOCAL_QWEN4.md
- Workflow de ejemplo: https://github.com/T8mars/comfyui-minimax-h3-prompt-enhancer-T8/blob/v1.45.0/example_workflows/qwen4_gguf_chat_example.json
- Checksums: https://huggingface.co/t8star/Qwen4-35B-Uncensor-Comfy/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/t8star/Qwen4-35B-Uncensor-Comfy/blob/main/LICENSE
- NOTICE: https://huggingface.co/t8star/Qwen4-35B-Uncensor-Comfy/blob/main/NOTICE
- Perfil del autor en Hugging Face: https://huggingface.co/t8star
