# wcardia/WM1

## Resumen

WM1 es un modelo de lenguaje denso de 251 millones de parámetros desarrollado por wcardia, entrenado desde cero en portugués (con foco en portugués de Brasil) e inglés. Se trata de la versión instruct del modelo base WM1-Base, ajustada mediante SFT para seguir instrucciones, mantener conversaciones y ejecutar llamadas a herramientas en formato estructurado. Su relevancia radica en que demuestra que es posible entrenar un modelo de lenguaje competitivo desde cero con recursos de consumo (una única RTX 5060 Ti), con 17.000 millones de tokens de preentrenamiento y un tokenizador optimizado específicamente para portugués de Brasil.

El modelo emplea la arquitectura Qwen3.5 densa en una variante híbrida con atención lineal (14 capas DeltaNet de atención lineal y 4 capas de atención completa con intervalo 4), lo que reduce el coste computacional frente a un transformer completamente atencional. Con un contexto de entrenamiento de 2.048 tokens y un vocabulario de 32.768 tokens (tokenizador Leire, byte-level BPE), WM1 está orientado a despliegues ligeros en entornos con recursos limitados, con soporte para tool calling y function calling mediante una plantilla de chat propia (v7.1).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 densa híbrida (14 capas linear_attention DeltaNet + 4 capas full_attention, intervalo 4) |
| Parámetros totales | 251.222.848 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantización | No disponible en la información proporcionada (existen GGUF en WM1-GGUF) |
| Idiomas soportados | Inglés (etiqueta oficial); entrenado en portugués (~63%) e inglés (~25%) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado WM1-GGUF |

## Arquitectura y entrenamiento

WM1 utiliza la arquitectura `qwen3_5_text` (clase `Qwen3_5ForCausalLM`), una variante híbrida que combina 14 capas de atención lineal DeltaNet con 4 capas de atención completa distribuidas con intervalo 4. La configuración incluye hidden size de 1024, 16 cabezas de query y 8 de key/value con GQA, head_dim de 64, capa intermedia de 2560 con activación SiLU, vocabulario de 32.768 tokens y embeddings atados (tie_word_embeddings). El tokenizador Leire es byte-level BPE, con 0% de tokens desconocidos y una compresión media de ~3,8 bytes por token; en un benchmark interno de 4 dominios obtuvo 262,9 tokens por 1.000 caracteres en portugués y 254,5 en inglés.

El preentrenamiento consumió 17.000 millones de tokens con una distribución aproximada de 63% portugués, 25% inglés, 5,5% matemáticas y 6% código. Las fuentes incluyen Gigaverbo PT, Wikipedia PT, libros y Pindorama en portugués; FineWeb-Edu, UltraFineWeb, Wikipedia EN y cosmopedia en inglés; Megamath/Web_Pro y FineMath en matemáticas; y stack_edu_python y MegaMath translated_code en código. El ajuste de instrucciones (SFT) se realizó sobre ~189 millones de tokens (~2 épocas) con AdamW, decaimiento coseno, BF16 puro y `torch.compile`, empleando una única GPU RTX 5060 Ti durante ~2 h 51 min. La plantilla de chat v7.1 (Leire) usa roles como tokens especiales reservados y un contrato de tool calling WMSkill con etiquetas `<tool_call>` que contiene un JSON con `name` y `arguments`.

## Capacidades

- Generación de texto en portugués (especialmente PT-BR) e inglés.
- Seguimiento de instrucciones y conversación multi-turno mediante la plantilla de chat v7.1.
- Tool calling y function calling en formato estructurado (contrato WMSkill con etiquetas `<tool_call>`).
- Soporte de agentes y razonamiento multi-paso mediante llamadas a herramientas encadenadas.
- Capacidades básicas de matemáticas y código (entrenado con ~5,5% de matemáticas y ~6% de código).
- Compatibilidad con `apply_chat_template(messages, tools=[...])` en transformers, llama.cpp `--jinja` y vLLM/sglang (con matices en SGLang).
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo puede gestionar conversaciones multi-turno con contexto de 2.048 tokens y llamar a funciones para consultar pedidos, estados o datos de usuario mediante el contrato WMSkill, lo que lo hace adecuado para asistentes ligeros desplegados en servidores modestos.
- Asistentes de código en entornos con recursos limitados: su entrenamiento con ~6% de código y soporte de tool calling permite integrarlo en editores o pipelines de CI/CD ligeros para autocompletado, generación de tests o consultas a herramientas externas.
- Chatbots embebidos en aplicaciones móviles o de escritorio: con 251M de parámetros y cuantización GGUF, puede ejecutarse en CPU o GPU de consumo, sirviendo como asistente local en portugués sin depender de la nube.
- Automatización de tareas con agentes: el soporte de function calling estructurado permite encadenar llamadas (por ejemplo, consultar una API, parsear el resultado y generar una respuesta) en flujos multi-paso de baja latencia.
- Generación de contenido en portugués de Brasil: gracias al tokenizador Leire optimizado para PT-BR y al 63% de datos en portugués, es adecuado para redacción de textos, resúmenes y respuestas en ese idioma.
- Prototipado e investigación en modelos pequeños: su licencia Apache 2.0 y su tamaño permiten usarlo como base para experimentos de fine-tuning, evaluación de técnicas de atención lineal o comparación de tokenizadores en entornos académicos.
- Clasificación y extracción estructurada vía tool calling: el modelo puede devolver JSON estructurado a través de las etiquetas `<tool_call>`, útil para extracción de entidades o clasificación en pipelines de datos.

## Benchmarks y rendimiento

| Métrica | LFM2.5-230M | gemma-3-270m-it | WM1 |
|---|---|---|---|
| **Portugués** | | | |
| knowledge PT | 49,1 | 52,5 | 63,5 |
| Grammar PT | 61,7 | 75,8 | 86,7 |
| Winograd PT | 50,5 | 54,4 | 53,3 |
| InferBR | 34,1 | 33,3 | 34,1 |
| ASSIN2 | 39,7 | 50,0 | 47,5 |
| MMLU-PT | 33,8 | 25,2 | 24,6 |
| **Inglés** | | | |
| GPQA | 23,7 | 23,2 | 31,3 |
| HellaSwag | 40,9 | 39,3 | 32,5 |
| ARC Easy | 56,1 | 50,8 | no disponible |

Mediciones internas adicionales: WikiText-2 (inglés) 1,074 bpb; WikiText-PT (portugués) 0,993 bpb.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en BF16 (251M parámetros × 2 bytes); ~0,25 GB en cuantización de 8 bits; ~0,13-0,15 GB en cuantizaciones de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna con ≥2 GB de VRAM es suficiente; el modelo fue entrenado en una RTX 5060 Ti. Para producción con vLLM se recomienda al menos una GPU con soporte CUDA y ≥4 GB.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU mediante llama.cpp con GGUF.
- Opciones de despliegue: transformers ≥5.x (soporte nativo `qwen3_5_text`, probado en 5.17.0), llama.cpp con `--jinja` y GGUF (autoparser de la plantilla embebida, probado), vLLM (`--enable-auto-tool-choice --tool-call-parser hermes` como punto de partida, con posible parser personalizado para el contrato WMSkill), SGLang con limitaciones (no es entry class aún y el tool parser está forzado al dialecto Qwen3-Coder).
- Latencia y throughput: no disponibles en la información proporcionada. Requiere `flash-linear-attention` (fla) y `causal-conv1d` para la ruta rápida de las 14 capas GatedDeltaNet; sin ellos funciona con un fallback de torch más lento. fla requiere CUDA, por lo que se recomienda generar en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque principal |
|---|---|---|---|---|
| WM1 | 251M | 2.048 tokens | Apache 2.0 | Portugués (PT-BR) e inglés, tool calling |
| LFM2.5-230M | ~230M | no disponible | no disponible | Modelo pequeño multilingüe |
| gemma-3-270m-it | ~270M | no disponible | no disponible | Modelo pequeño instruct de Google |

En la comparativa publicada, WM1 destaca en conocimiento y gramática en portugués (63,5 y 86,7 frente a 49,1/52,5 y 61,7/75,8 de los competidores) y en GPQA en inglés (31,3 frente a 23,7 y 23,2), pero queda por detrás en HellaSwag (32,5 frente a 40,9 y 39,3) y en MMLU-PT (24,6 frente a 33,8 y 25,2). En Winograd PT, InferBR y ASSIN2 los tres modelos están en rangos similares.

## Limitaciones y advertencias

- Contexto limitado a 2.048 tokens de entrenamiento, insuficiente para tareas que requieran ventanas largas (documentos extensos, conversaciones muy largas).
- El modelo está entrenado mayoritariamente en portugués e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea pobre.
- La etiqueta oficial de idioma en Hugging Face es solo "en", aunque el entrenamiento incluye ~63% de portugués; los usuarios deben verificar el comportamiento real en PT-BR.
- Riesgo de alucinación inherente a un modelo de 251M de parámetros con 17B tokens de preentrenamiento; no se han publicado evaluaciones de seguridad o sesgos.
- El soporte en SGLang presenta dos carencias: el path text-only de Qwen3.5 no es entry class y el tool parser está forzado al dialecto Qwen3-Coder, por lo que la plantilla WMSkill v7.1 no es pluggable.
- Para tool calling estructurado se recomienda llama.cpp (GGUF) o vLLM; en vLLM el parser `hermes` es solo un punto de partida y puede requerir un parser personalizado para el contrato `<tool_call>`.
- Sin `flash-linear-attention` ni `causal-conv1d` el modelo funciona pero con un fallback de torch más lento; fla requiere CUDA.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni evaluaciones de robustez en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación comunitaria.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM medidos en producción.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/wcardia/WM1
- Hugging Face (modelo base): https://huggingface.co/wcardia/WM1-Base
- Hugging Face (GGUF): https://huggingface.co/wcardia/WM1-GGUF
- Informe técnico en portugués: https://wcardia.com.br/2026/12/treinei-um-modelo-de-linguagem-em-portugues-do-zero-conheca-o-wm1-250m/
- Dataset del tokenizador Leire: https://huggingface.co/datasets/raulmodena/leire-corpus
- Issue de SGLang sobre Qwen3.5 text-only: sgl-project/sglang#27872
