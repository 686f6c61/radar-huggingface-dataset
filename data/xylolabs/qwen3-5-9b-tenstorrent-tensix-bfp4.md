# Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-9B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo multimodal Qwen/Qwen3.5-9B de Alibaba Qwen, publicada por Xylolabs y optimizada para su ejecución sobre aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo resuelve el problema de desplegar un LLM multimodal de casi 9.700 millones de parámetros en hardware NPU con memoria limitada, mediante formatos de bloque en coma flotante (block floating point) bfloat4_b y bfloat8_b aplicados a las capas de atención, DeltaNet y MLP, mientras el resto de tensores permanece en bf16 o float32.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras cuantizaciones publicadas para el stack tt-metal/ttnn/tt-forge de Tenstorrent, y por otro proporciona métricas de divergencia (KL) frente a BF16 y frente a una referencia Q4_K_M de llama.cpp, lo que permite evaluar la pérdida de calidad de forma cuantitativa. El repo empaqueta dos variantes (bfp4 y bfp8) en un único espacio de 33,2 GB, con pesos en safetensors y scripts auxiliares de empaquetado y verificación.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base conserva capacidades de visión además de generación de texto, aunque la model card no detalla la torre visual ni el rango de contexto. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con componentes DeltaNet; cuantización block floating point para Tensix |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (bfp4), bfloat8_b (bfp8); resto en bf16/float32; referencia Q4_K_M en llama.cpp |
| Idiomas soportados | no disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado Tensix, ttnn; no GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer multimodal de la familia Qwen3.5, orientado a agentes nativos multimodales según la cita del equipo Qwen. La model card de esta cuantización menciona explícitamente capas de atención, capas DeltaNet y bloques MLP como los tres grupos sobre los que se aplica la cuantización block floating point, lo que sugiere una arquitectura híbrida que combina atención clásica con mecanismos DeltaNet (estado recurrente lineal). No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información disponible.

La innovación técnica de esta publicación no está en el entrenamiento sino en el proceso de cuantización: Xylolabs aplica GPTQ con formatos block floating point nativos de Tensix (bfloat4_b y bfloat8_b), que agrupan bloques de valores con un exponente compartido y mantienen la mantisa reducida. El repo incluye `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip contra torch, además de un fichero `quant4.json` que describe el formato asignado a cada capa. La evaluación de calidad se realiza mediante KL divergence sobre 16.312 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text: el pipeline declarado indica entrada de imagen junto con texto.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte multilingüe: la evaluación KL cubre inglés y coreano, aunque no se publica la lista completa de idiomas.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal, con demos en `models/demos/blackhole/qwen36`.
- Compatibilidad con transformers para inspección y ejecución en GPU/CPU con `dtype="bfloat16"`.
- Tool calling y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar un LLM multimodal de 9,7B en NPUs Wormhole o Blackhole con la variante bfp4 (7,96 GB empaquetados), liberando VRAM de GPU y reduciendo el consumo energético en entornos de inferencia dedicados.
- Investigación en cuantización block floating point: los scripts `pack_tensix.py` y `verify_grid.py` permiten reproducir el empaquetado y validar la fidelidad numérica, útil para estudiar el impacto de bfloat4_b frente a bfloat8_b en capas concretas.
- Servicio de chat multimodal en producción con presupuesto de memoria ajustado: la variante bfp8 (11,42 GB) ofrece una KL media de 0,00074 frente a BF16, adecuada para asistentes conversacionales donde la fidelidad es prioritaria.
- Procesamiento de documentos con imagen y texto: al declarar pipeline image-text-to-text, el modelo puede emplearse en pipelines de extracción y resumen de documentos escaneados, siempre que se valide la torre visual en el hardware destino.
- Evaluación comparativa de backends: la tabla de KL frente a Q4_K_M de llama.cpp permite decidir entre desplegar en Tensix o en CPU/GPU con llama.cpp según la tolerancia a la degradación.
- Prototipado en transformers antes de portar a NPU: la model card muestra cómo cargar los pesos en bf16 con `device_map="auto"`, lo que facilita validar prompts y plantillas en GPU antes del despliegue en Tensix.
- Inferencia en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia coreana respalda su uso en aplicaciones bilingües de esos dos idiomas, con la cautela de que no se documentan otros.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (bfloat4_b en atención, DeltaNet y MLP) | 7,962 | 0,03473 |
| bfp8 (bfloat8_b en atención, DeltaNet y MLP) | 11,422 | 0,00074 |
| BF16 (Qwen/Qwen3.5-9B) | 17,91 | 0 |
| Q4_K_M (llama.cpp) | 5,780 | 0,03669 |

La KL se calcula sobre 16.312 posiciones de inglés y coreano (WikiText-2 test y Wikipedia coreana), en texto plano y con plantilla de chat, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM o memoria NPU: bfp4 requiere 7,962 GB empaquetados; bfp8, 11,422 GB; BF16, 17,91 GB. Añadir overhead de activaciones y caché KV según contexto.
- GPU recomendadas para inspección en transformers: una RTX 4090 (24 GB) o A100/H100 pueden cargar la variante bfp4 o bfp8 en bf16 con `device_map="auto"`.
- Cabe en GPU de consumo: sí, la variante bfp4 en bf16 ocupa del orden de 18 GB, por lo que encaja en RTX 4090 de 24 GB; en GPUs de 16 GB sería necesario recurrir a cuantizaciones adicionales no incluidas en este repo.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con tt-metal v0.81.1 y ttnn; la demo de referencia es `models/demos/blackhole/qwen36/demo/text_demo.py`.
- Opciones de despliegue: ttnn/tt-metal (nativo), transformers (inspección y ejecución en GPU), llama.cpp solo como referencia Q4_K_M externa; vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4 | 9,65B | no disponible | bfp4 / bfp8 para Tensix | Apache 2.0 | Hugging Face, 192 descargas |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M de Qwen3.5-9B en llama.cpp | 9,65B | no disponible | Q4_K_M (5,78 GB) | Apache 2.0 | llama.cpp |

La comparativa se limita al ecosistema Qwen3.5-9B porque la información disponible no incluye otros modelos de la misma categoría con datos verificables. La diferencia clave entre las tres opciones es el backend: Tensix bfp4/bfp8 para NPU, BF16 para GPU y Q4_K_M para CPU/GPU con llama.cpp.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,03473 en bfp4 frente a 0 en BF16, aunque queda por debajo de la referencia Q4_K_M (0,03669).
- La evaluación de calidad se limita a inglés y coreano; el comportamiento en castellano u otros idiomas no está validado.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo base ni de la cuantización.
- El pipeline declarado es image-text-to-text, pero la model card no describe la torre visual ni confirma que funcione en Tensix; conviene validar antes de producción.
- El despliegue nativo requiere tt-metal v0.81.1 y el stack ttnn/tt-forge, con menor madurez y comunidad que CUDA o ROCm.
- Los pesos no están en GGUF; no son directamente utilizables en llama.cpp, Ollama o vLLM sin conversión adicional.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero NOTICE con los cambios indicados por Xylolabs.
- El repo tiene 0 likes y 192 descargas, lo que indica poca validación comunitaria; tratar como artefacto experimental.
- No se especifica la longitud de contexto soportada, dato crítico para planificar memoria de caché KV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
