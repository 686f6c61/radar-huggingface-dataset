# tomas123123/Qwen3.8-27B-Humanlike-Chat-Q4KM-ninfer-v3

## Resumen

Qwen3.8-27B-Humanlike-Chat-Q4KM-ninfer-v3 es un contenedor de pesos en formato NInfer v3 generado por el usuario tomas123123 a partir del GGUF Q4_K_M publicado por LessThanThreeAI. No se trata de un modelo nuevo ni de un reentrenamiento: el autor reempaqueta los bloques GGUF originales en un contenedor propietario del motor NInfer, añade un cabezal MTP (multi-token prediction) externo y un cabezal de propuesta para decodificación especulativa. El modelo subyacente es un fine-tune conversacional y de rol de Qwen3.8-27B, una arquitectura híbrida de 64 capas con 16 capas de atención completa y 48 capas de atención lineal GDN.

El interés de esta ficha es doble. Por un lado, documenta la cadena de pesos completa desde el Qwen3.8-27B original hasta este contenedor, incluyendo el paso por la variante abliterated de huihui-ai y el fine-tune Humanlike-Chat. Por otro, muestra un caso práctico de empaquetado para un motor de inferencia concreto (NInfer v3, build sm_86), con cuantización mixta heredada del GGUF de origen y un peso total de 16,37 GiB que deja margen para una caché KV amplia en GPUs de 24 GB.

El modelo está pensado para conversación diaria, roleplay y escritura ligera, con soporte principal de inglés y chino. La licencia declarada es Apache-2.0, aunque la model card advierte de que el contenido puede ser no apto para todo público por la naturaleza del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B, transformer híbrido de 64 capas (16 de atención completa + 48 de atención lineal GDN), hidden 5120 |
| Parametros totales | 27,99 B (766 tensores, incluye cabezal MTP y cabezal de propuesta) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (límite arquitectónico); el autor no ha verificado ventana completa en este contenedor |
| Tipos de cuantizacion | Contenedor con bloques `gguf_q4_k`, `gguf_q6_k`, `q8_g32_fp16` y `bf16`; anchura efectiva medida de 5,02 bits por parámetro |
| Idiomas soportados | Inglés (principal) y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor NInfer v3 (`.ninfer`), bloques GGUF embebidos; no se distribuye en safetensors ni GGUF plano |
| Tamano del repositorio | 17,6 GB (archivo principal de 17.580.451.328 bytes, 16,37 GiB) |
| Libreria | ninfer |
| Modelo base | LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-GGUF |
| Vocabulario | 248.320 tokens |

## Arquitectura y entrenamiento

La arquitectura de partida es Qwen3.8-27B, un transformer híbrido que combina 16 capas de atención completa con 48 capas de atención lineal del tipo GDN (gated delta network). El modelo tiene 64 capas, dimensión oculta de 5120 y un vocabulario de 248.320 tokens. Esta combinación busca reducir el coste computacional y de memoria de la atención en contextos largos manteniendo la calidad de las capas de atención completa en los puntos clave de la red.

Este contenedor concreto no introduce ningún entrenamiento nuevo. El autor toma el GGUF Q4_K_M de LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-GGUF y copia sus bloques tal cual, preservando la mezcla de precisiones original (Q4_K para gate-up, atención output y embeddings; Q6_K para el cabezal de salida, atención value y parte de MLP down; bf16 para las normas). A esa base le añade un cabezal MTP FastMTP de 32K extraído de un GGUF de HauhauCS y un cabezal de propuesta LmHead generado a partir de un corpus de ranking propio. El resultado es un contenedor con decodificación especulativa integrada que, según el autor, debería producir valores numéricos idénticos al mismo GGUF ejecutado con llama.cpp, con la diferencia de layout y de los cabezales añadidos.

## Capacidades

- Generación de texto conversacional multi-turno, con especial énfasis en estilo humanlike y roleplay.
- Escritura creativa ligera y continuación de narrativa.
- Decodificación especulativa mediante cabezal MTP externo (32K) y cabezal de propuesta LmHead, activables con `--spec mtp` y `--lm-head-draft`.
- Soporte de plantilla de chat compatible con el tokenizer y el `chat_template.jinja` de Qwen3.8-27B.
- Capacidad multilingüe limitada a inglés y chino.
- No dispone de visión: el contenedor no incluye torre visual ni componente mmproj.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo thinking ni capacidades de agente multi-paso en la información disponible.

## Casos de uso

- Roleplay y personajes conversacionales: el fine-tune Humanlike-Chat está orientado a mantener estilo y coherencia de personaje en conversaciones largas; con 262.144 tokens de contexto arquitectónico se pueden sostener sesiones extensas con historial completo, aunque el autor no ha verificado la ventana completa en este contenedor.
- Chat de acompañamiento o entretenimiento: la combinación de estilo humanlike y la variante abliterated de la cadena de pesos lo hace adecuado para asistentes conversacionales sin filtros editoriales agresivos, siempre que el despliegue asuma la responsabilidad sobre el contenido generado.
- Escritura asistida de ficción: útil para borradores de narrativa, diálogos y expansión de escenas, aprovechando la ventana de contexto para mantener consistencia con capítulos anteriores.
- Prototipado de motores de inferencia: el contenedor sirve como banco de pruebas para validar el pipeline NInfer v3, la decodificación especulativa con MTP y la gestión de caché KV (`--kv-dtype k8v4`) en GPUs de 24 GB.
- Evaluación de empaquetado y cuantización: útil para comparar la fidelidad numérica entre el GGUF original en llama.cpp y el contenedor NInfer, verificando que la copia de bloques no altera los pesos.
- Despliegue local en estación de trabajo con GPU de 24 GB: los 16,37 GiB de pesos dejan más de 5 GiB para runtime y caché KV, lo que permite servir el modelo en una única GPU consumer de gama alta con contexto moderado.
- Generación de diálogo en inglés o chino para aplicaciones de chat internas: el soporte bilingüe cubre los dos idiomas principales, aunque no se recomienda para otros idiomas sin evaluación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no dispone de registros de velocidad ni de ventana medida para este contenedor y prefiere no inventar cifras. La única referencia estructural es el tamaño de pesos (16,36 GiB) y la anchura efectiva de 5,02 bits por parámetro.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,37 GiB solo de pesos; con runtime, caché KV y buffers hay que reservar al menos 20-22 GiB para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto moderado; A100 40 GB o H100 para ventanas largas y mayor concurrencia.
- Cabe en GPU consumer de 24 GB, siempre que se ajuste `--max-context` y `--kv-capacity` a la VRAM libre real.
- El autor solo ha validado la carga en la línea de build sm_86 del motor NInfer; arquitecturas Ada (sm_89) y Blackwell (sm_100) no están verificadas.
- Opciones de despliegue: exclusivamente el motor NInfer (build `Ambolio/ninfer-4090-windows`, Apache-2.0). No se distribuye en formato GGUF plano ni safetensors, por lo que llama.cpp, vLLM, TGI u Ollama no pueden cargarlo directamente.
- Latencia y throughput: no disponibles. El autor no aporta cifras y recomienda medirlas en el entorno propio.
- Parámetros de arranque sugeridos por el autor: `--device 1 --max-context 131072 --kv-capacity 131072 --kv-dtype k8v4 --spec mtp --draft-tokens 4 --lm-head-draft`, con la advertencia de reducir la ventana hasta que el servidor arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tomas123123/Qwen3.8-27B-Humanlike-Chat-Q4KM-ninfer-v3 | 27,99 B | 262.144 (arquitectónico, no verificado) | Contenedor NInfer v3 | Apache-2.0 | Solo ejecutable con motor NInfer; incluye MTP y cabezal de propuesta |
| LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-GGUF | 27,78 B aprox. | 262.144 | GGUF (Q4_K_M de 19,4 GB) | Apache-2.0 | Ejecutable con llama.cpp y derivados; sin MTP |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,78 B (incluye torre visual) | 262.144 | safetensors / GGUF | no disponible en la información | Base abliterated con visión; sirve de sustrato al fine-tune |
| Qwen/Qwen3.8-27B | 27 B aprox. | 262.144 | safetensors | no disponible en la información | Modelo original sin fine-tune conversacional ni abliteration |

La comparativa se limita a la cadena de pesos documentada. No se dispone de datos de benchmarks que permitan comparar calidad frente a modelos de otros autores.

## Limitaciones y advertencias

- El contenedor solo se ha validado en la línea de build sm_86 del motor NInfer; en Ada y Blackwell el comportamiento no está verificado.
- No incluye componente visual: cualquier caso de uso con imágenes requiere otro artefacto.
- El cabezal MTP es un préstamo de un GGUF ajeno entrenado con contexto de 32K; en ventanas muy largas la tasa de aceptación de la decodificación especulativa caerá.
- La ventana de 262.144 tokens es el límite arquitectónico, no una cifra verificada en este contenedor; el autor recomienda ajustar `--max-context` y `--kv-capacity` hasta que arranque.
- El fine-tune es de estilo humanlike y la cadena pasa por una variante abliterated; el contenido generado puede ser NSFW o inapropiado en contextos profesionales y la responsabilidad recae en el usuario.
- La licencia Apache-2.0 se hereda del modelo base, pero la model card no aclara si cubre todos los eslabones de la cadena (abliterated, fine-tune, cabezal MTP prestado); conviene revisar cada repositorio antes de un uso comercial.
- El modelo solo cubre inglés y chino; no se ha evaluado su comportamiento en castellano.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso, por lo que no es adecuado para pipelines de agentes sin trabajo adicional.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- El repositorio tiene muy pocas descargas (7) y ningún like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomas123123/Qwen3.8-27B-Humanlike-Chat-Q4KM-ninfer-v3
- GGUF de origen: https://huggingface.co/LessThanThreeAI/Qwen3.8-27B-Humanlike-Chat-GGUF
- Base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Cabezal MTP prestado: https://huggingface.co/HauhauCS/Qwen3.8-27B-Uncensored-HauhauCS-Aggressive-FastMTP-32K.gguf
- Motor NInfer (build sm_86): https://github.com/Ambolio/ninfer-4090-windows
