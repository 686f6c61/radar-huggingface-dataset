# svdhub/ReadyArt_Dark-Scarlett-27B-v3.0_LoRA

## Resumen

ReadyArt_Dark-Scarlett-27B-v3.0_LoRA es un adaptador LoRA extraído del modelo completo ReadyArt/Dark-Scarlett-27B-v3.0, que a su vez es un fine-tune de Qwen/Qwen3.8-27B. Lo publica el usuario svdhub en Hugging Face y su propósito es especializar el modelo base en conversación de rol (roleplay) y narrativa interactiva, incluyendo contenido adulto explícito. La extracción se realizó mediante descomposición en valores singulares (SVD) a rango 128, una técnica que aproxima la matriz de pesos ajustada como una suma de bajo rango para reducir el tamaño del artefacto.

El interés técnico de esta ficha es doble: por un lado, documenta un adaptador PEFT ligero (1,3 GB) que se aplica sobre un modelo de 27B parámetros; por otro, ilustra el flujo de trabajo de extracción de LoRA a partir de un checkpoint ya fusionado, útil para quienes quieren reutilizar fine-tunes publicados sin descargar el modelo completo. El autor no proporciona información sobre la arquitectura interna del modelo base, el dataset de entrenamiento ni los hiperparámetros usados.

La licencia declarada es Apache 2.0, aunque el contenido del adaptador está etiquetado como NSFW y "not-for-all-audiences". No hay datos de descargas ni de likes, y la model card es mínima: solo indica el origen del LoRA y el método de extracción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: Qwen/Qwen3.8-27B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 128 extraído por SVD del checkpoint ReadyArt/Dark-Scarlett-27B-v3.0. La extracción por SVD aproxima la diferencia entre los pesos del fine-tune y los del modelo base como producto de dos matrices de bajo rango, de modo que el adaptador resultante puede cargarse con la librería PEFT sobre Qwen/Qwen3.8-27B. El repositorio ocupa 1,3 GB, coherente con un rango 128 aplicado a las proyecciones de atención y MLP de un modelo de 27B.

No se dispone de información sobre el dataset de entrenamiento del fine-tune original, el número de tokens vistos, la composición de los datos ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). La única información metodológica publicada es el uso de SVD a rango 128 para la extracción.

## Capacidades

- Generación de texto conversacional orientada a roleplay y narrativa multi-turno.
- Diálogo instructivo con persona fija (el adaptador está especializado en un personaje concreto, "Dark Scarlett").
- Contenido adulto explícito y escenarios ERP (erotic roleplay), según las etiquetas del autor.
- Comportamiento "unaligned": el autor no declara filtros de seguridad adicionales sobre el adaptador.
- Herencia de las capacidades del modelo base Qwen3.8-27B (razonamiento, código, matemáticas, multilingüismo), aunque el fine-tune puede degradarlas parcialmente al especializarse en rol.
- Soporte de tool calling y function calling: no disponible de forma específica para el adaptador; depende del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.

## Casos de uso

- Roleplay conversacional de personaje: el adaptador mantiene una persona consistente en sesiones largas, adecuado para aplicaciones de entretenimiento narrativo donde se requiere coherencia de voz y estilo.
- Narrativa interactiva y ficción colaborativa: útil para generar tramas ramificadas y diálogos con un tono definido, gracias a la especialización del fine-tune en escritura creativa.
- Prototipado de chatbots de personaje: al ser un LoRA de 1,3 GB, permite experimentar con distintas variantes de personaje sin duplicar el modelo base de 27B en disco.
- Investigación sobre extracción de LoRA por SVD: sirve como caso práctico para estudiar la fidelidad de la aproximación de bajo rango frente al checkpoint fusionado original.
- Evaluación de seguridad y moderación: útil para estudiar cómo se comporta un adaptador "unaligned" y diseñar capas de filtrado externas antes de exponerlo a usuarios.
- Despliegue con vLLM o TGI con adaptadores múltiples: al ser PEFT, puede servirse junto al base y conmutarse por petición, lo que facilita ofrecer varios personajes desde una sola instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: ~1,3 GB adicionales sobre el modelo base.
- VRAM para el modelo base en bf16: aproximadamente 54 GB de pesos, más caché KV; se recomienda A100 80 GB o H100 para inferencia cómoda con contexto largo.
- Cuantización del base a 8 bits: ~27 GB, cabe en una RTX 4090 (24 GB) solo con cuantización a 4 bits (~14 GB) y contexto reducido.
- Consumer GPU: viable en RTX 4090 o RTX 3090 únicamente con el base cuantizado a 4 bits (GGUF/AWQ/GPTQ); el adaptador LoRA debe fusionarse o aplicarse sobre la versión compatible.
- Despliegue: PEFT + Transformers, vLLM (soporte de adaptadores LoRA), TGI con adaptadores, llama.cpp si se fusiona y convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ReadyArt_Dark-Scarlett-27B-v3.0_LoRA (este) | LoRA r128 sobre 27B | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador de rol NSFW extraído por SVD |
| ReadyArt/Dark-Scarlett-27B-v3.0 | 27B | no disponible | Apache 2.0 | safetensors | Checkpoint completo del que se extrae el LoRA |
| Qwen/Qwen3.8-27B | 27B | no disponible | Apache 2.0 | safetensors | Modelo base generalista |
| Adaptadores LoRA de rol comparables | variable | variable | variable | PEFT | No disponible una comparación cuantitativa fiable |

## Limitaciones y advertencias

- Contenido NSFW y adulto explícito: no apto para menores ni para entornos sin moderación.
- Etiqueta "unaligned": el autor no garantiza alineación con políticas de seguridad; puede producir contenido dañino o no filtrado.
- Riesgo de alucinación heredado del modelo base, agravado por la especialización en ficción.
- Idiomas soportados no documentados; se desconoce el rendimiento fuera del inglés.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas o normativa sobre contenido adulto.
- Al ser un LoRA extraído por SVD a rango 128, puede existir una pérdida de fidelidad respecto al checkpoint original; no se documenta la métrica de reconstrucción.
- Sin datos de descargas, likes ni evaluación independiente: madurez y calidad no verificadas.
- Requiere cargar el modelo base Qwen3.8-27B, con el coste de hardware asociado.

## Enlaces

- Hugging Face: https://huggingface.co/svdhub/ReadyArt_Dark-Scarlett-27B-v3.0_LoRA
- Modelo de origen: https://hf.co/ReadyArt/Dark-Scarlett-27B-v3.0
- Modelo base: https://hf.co/Qwen/Qwen3.8-27B
