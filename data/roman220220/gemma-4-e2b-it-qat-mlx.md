# roman220220/gemma-4-E2B-it-qat-mlx

## Resumen

Gemma 4 E2B es un modelo multimodal de Google (texto, visión y audio) distribuido originalmente con entrenamiento consciente de cuantización (QAT) para la rejilla q4_0 de llama.cpp. Esta ficha describe la conversión a MLX realizada por el usuario roman220220, que reproduce esa misma rejilla de cuantización de 4 bits bloque a bloque, en lugar de recalcular mínimos y máximos por grupo como hacen las conversiones habituales. El resultado es una build de 4,04 GB que conserva la fidelidad del maestro QAT en bf16 mientras gana velocidad frente a otras builds QAT de la comunidad.

El modelo base declarado es google/gemma-4-E2B-it-qat-q4_0-unquantized, con 7.181.985.347 parámetros totales según los safetensors del repositorio. La arquitectura concreta (transformer denso o híbrido, número de capas, dimensión de atención) no se detalla en la información disponible; la model card solo menciona un decodificador de texto, una torre de visión y una torre de audio, y 149 capas lineales cuantizadas en el decodificador de texto.

La relevancia de esta conversión es práctica: demuestra que es posible alinear una build MLX con la rejilla exacta para la que Google entrenó el QAT, con una divergencia KL de 0,030 frente al maestro y un 91,8 % de acuerdo top-1, superando a la build QAT de mlx-community (KL 0,067, 87,6 %) y muy por encima de una cuantización 4-bit convencional (KL 0,853, 66,3 %). Está pensada para ejecución local en Apple Silicon mediante mlx-lm y la aplicación LLMTray.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con decodificador de texto, torre de visión y torre de audio (detalle de capas no disponible) |
| Parametros totales | 7.181.985.347 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín con grupo 32 alineado a la rejilla q4_0 (149 lineales), 8-bit en 126 lineales seleccionadas por sensibilidad, embeddings a 6-bit (equivalente al Q6_K del GGUF), torres de visión y audio a 8-bit, normas sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card describe un modelo multimodal con tres componentes: un decodificador de texto cuyos pesos fueron entrenados por Google con QAT para la rejilla q4_0, una torre de visión y una torre de audio que no recibieron QAT y se mantienen a 8-bit. La conversión de roman220220 replica la rejilla q4_0 exacta: MLX usa cuantización afín de 4 bits con grupo 32 que almacena `scale·q + bias`; con `scale = d` y `bias = -8d` se obtiene la propia rejilla de q4_0. Se escriben así 149 lineales, verificadas contra el GGUF oficial durante la conversión. La única diferencia es el redondeo de la escala de fp16 a bf16 (tipo de escala de MLX), inferior a 1/64 de paso por peso.

Sobre esa base, 126 lineales del decodificador de texto se elevan a 8-bit tras medir individualmente la divergencia KL que elimina cada una frente al maestro QAT en bf16, normalizada por MB añadido; el conjunto óptimo cabe en +100 MB y corresponde mayoritariamente a puertas y proyecciones de entrada por capa (63) y proyecciones de atención (54), con solo 9 lineales MLP. Los embeddings se mantienen a 6-bit siguiendo el Q6_K del GGUF de Google. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Comprensión de imágenes: la model card verifica que identifica el animal de una fotografía.
- Transcripción de audio mediante la torre de audio.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Cuantización QAT que preserva el comportamiento del maestro bf16 con un 91,8 % de acuerdo top-1.
- Ejecución local en Apple Silicon mediante mlx-lm y LLMTray.
- Tool calling, razonamiento multi-paso, modo thinking y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se carga con mlx-lm y responde en formato de chat sin salir del equipo, adecuado para escenarios de privacidad estricta donde no se permite enviar datos a la nube.
- Descripción y etiquetado de imágenes: la torre de visión permite clasificar o describir fotografías localmente, por ejemplo para organizar bibliotecas fotográficas personales en un Mac.
- Transcripción de audio: la torre de audio admite dictado o transcripción de notas de voz dentro de la misma aplicación, sin depender de servicios externos.
- Prototipado de aplicaciones multimodales: al exponer una API compatible con OpenAI a través de LLMTray, sirve como backend de pruebas para desarrolladores que integran texto, imagen y audio en una sola interfaz.
- Evaluación de técnicas de cuantización: la metodología documentada (alineación a la rejilla QAT, selección de lineales por KL) sirve de referencia para investigadores que comparan esquemas de cuantización en MLX.
- Inferencia en portátiles Apple Silicon: con 4,04 GB de pesos y 67,5 tokens/s en un MacBook Air M5, es viable para uso interactivo en hardware de consumo sin GPU dedicada.
- Despliegue de un asistente con contexto de imagen en entornos educativos o de investigación con recursos limitados, al no requerir GPUs de datacenter.

## Benchmarks y rendimiento

Perplejidad de texto crudo en wikitext-2 (test), 128 ventanas de 512 tokens, BOS al inicio de cada ventana. KL y acuerdo top-1 medidos frente a los pesos maestros QAT en bf16.

| Modelo | Tamano | PPL | KL frente al maestro QAT | Acuerdo top-1 |
|---|---|---|---|---|
| Maestro QAT bf16 (google/gemma-4-E2B-it-qat-q4_0-unquantized) | — | 66,1 | — | — |
| Este modelo | 4,04 GB | 64,5 | 0,030 | 91,8 % |
| mlx-community/gemma-4-E2B-it-qat-4bit | 4,33 GB | 66,2 | 0,067 | 87,6 % |
| mlx-community/gemma-4-e2b-it-4bit (sin QAT) | 3,6 GB | 239,7 | 0,853 | 66,3 % |

Velocidad de decodificación en MacBook Air M5 con mlx-lm:

| Build | tokens/s |
|---|---|
| Este modelo | 67,5 |
| mlx-community/gemma-4-E2B-it-qat-4bit | 54,7 |
| mlx-community/gemma-4-e2b-it-4bit (sin QAT) | 83,7 |

## Requisitos de hardware

- VRAM/unificada estimada: 4,04 GB de pesos; en Apple Silicon la memoria unificada debe acomodar además el contexto y las torres de visión y audio.
- Hardware objetivo: Apple Silicon (la model card cita un MacBook Air M5 con 67,5 tokens/s en decodificación); no se documenta soporte para GPUs NVIDIA.
- GPU de consumo: no aplica directamente, al ser un formato MLX; en Mac basta con un equipo de memoria unificada suficiente para 4 GB de pesos más overhead.
- Despliegue: mlx-lm (fork ipsupport-llc/mlx-lm) y la aplicación LLMTray, que expone una API compatible con OpenAI.
- Latencia y throughput: 67,5 tokens/s en decodificación sobre MacBook Air M5; no se publican datos de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (wikitext-2) | KL vs maestro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (MLX, QAT alineado) | 7,18 B | no disponible | 64,5 | 0,030 | Apache 2.0 | Hugging Face, MLX |
| mlx-community/gemma-4-E2B-it-qat-4bit | no disponible | no disponible | 66,2 | 0,067 | no disponible | Hugging Face, MLX |
| mlx-community/gemma-4-e2b-it-4bit (sin QAT) | no disponible | no disponible | 239,7 | 0,853 | no disponible | Hugging Face, MLX |
| google/gemma-4-E2B-it-qat-q4_0-gguf | no disponible | no disponible | no disponible | referencia QAT | no disponible | Hugging Face, GGUF |

## Limitaciones y advertencias

- Solo se ha verificado la ejecución en el fork mlx-lm de ipsupport-llc y en LLMTray; otras herramientas MLX pueden no cargar el modelo correctamente.
- El formato es MLX safetensors, no GGUF ni transformers estándar; no es desplegable directamente en vLLM, TGI o llama.cpp sin conversión.
- La torre de visión y la de audio no fueron entrenadas con QAT y se mantienen a 8-bit, por lo que su fidelidad respecto al maestro no está medida con la misma metodología.
- La perplejidad ligeramente inferior a la del maestro (64,5 frente a 66,1) se atribuye al ruido del test de texto crudo; no debe interpretarse como una mejora real del modelo.
- No se dispone de información sobre sesgos, tasas de alucinación, cobertura idiomática ni longitud de contexto, lo que limita la evaluación para producción.
- El repositorio tiene 20 descargas y 0 likes, con creación en octubre de 2026; es una build reciente y poco validada por la comunidad.
- La licencia Apache 2.0 se declara en el repositorio, pero conviene verificar las condiciones del modelo base de Google antes de un uso comercial.
- El rendimiento medido corresponde a un MacBook Air M5; en hardware inferior el throughput será considerablemente menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/gemma-4-E2B-it-qat-mlx
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- GGUF oficial QAT q4_0: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Build QAT de mlx-community: https://huggingface.co/mlx-community/gemma-4-E2B-it-qat-4bit
- Build 4-bit sin QAT de mlx-community: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Codigo y notas del metodo: https://github.com/rromenskyi/quant-ternary/tree/main/gemma4-quant
- Fork de mlx-lm usado: https://github.com/ipsupport-llc/mlx-lm
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
