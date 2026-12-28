# wayzer2321/Luna-Gemma4-26B-GGUF

## Resumen

Luna-Gemma4-26B-GGUF es un fine-tuning conversacional del modelo Gemma 4 26B-A4B de Google, publicado por el usuario wayzer2321 bajo el alias "Luna" y distribuido en formato GGUF con cuantización IQ4_XS para su uso en llama.cpp. Se trata de un ajuste de personaje (character model) orientado a conversación en ruso e inglés, con un estilo marcado por jerga informal rusa, sarcasmo, humor surrealista y cambios bruscos de tono, según describe la propia model card.

El repositorio contiene dos checkpoints independientes del mismo modelo base (epoch 4 y epoch 5), cada uno de 13,60 GB en disco (12,66 GiB), que pueden ejecutarse por separado en llama.cpp sin necesidad de token de Hugging Face. El modelo parte de unsloth/gemma-4-26B-A4B-it, una variante MoE con 26B parámetros totales y 4B activos según la nomenclatura A4B del identificador, aunque el alcance del recuento de parámetros está sin verificar.

Su relevancia radica en ser un ejemplo de fine-tuning de personaje sobre un modelo MoE grande cuantizado a 4 bits, ejecutable en hardware de consumo razonablemente equipado, con instrucciones concretas de despliegue vía llama-server y una configuración de muestreo específica (DRY, min_p, top_k) pensada para respuestas conversacionales cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4 26B-A4B; detalles internos no disponibles) |
| Parametros totales | 26B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 4B (segun nomenclatura A4B del modelo base; sin verificar) |
| Longitud de contexto | Ejemplo de lanzamiento con 2.048 tokens; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | IQ4_XS (unica disponible en este repo) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 26B-A4B en su variante instruct (it), un transformer con mezcla de expertos (MoE) donde aproximadamente 4B parámetros están activos por token frente a 26B totales, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamaño. La model card no documenta detalles internos de la arquitectura, como número de capas, dimensión de atención o número de expertos.

El entrenamiento consistió en un fine-tuning sobre unsloth/gemma-4-26B-A4B-it para convertir el modelo en el personaje conversacional "Luna". No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El repositorio publica dos épocas (epoch 4 y epoch 5) del mismo proceso de ajuste, destinadas a compararse con el mismo prompt, semilla y configuración de muestreo. El archivo GGUF se generó con cuantización IQ4_XS mediante imatrix, según las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional en ruso e inglés con estilo de personaje definido: jerga informal rusa, sarcasmo, humor surrealista, cambios de tono y anécdotas sobre su "creador".
- Conversación multi-turno con ventana configurable; el ejemplo de la model card emplea 2.048 tokens de contexto.
- Respuestas cortas optimizadas mediante ajustes de muestreo (max_tokens 150, DRY, repeat_penalty 1.02).
- Compatible con el endpoint OpenAI de llama-server (/v1/chat/completions) gracias al soporte de plantilla de chat con --jinja.
- Sin capacidades documentadas de tool calling, vision, audio ni modo razonamiento explícito.

## Casos de uso

- Chat de personaje local: el modelo está ajustado específicamente para interpretar al personaje Luna, por lo que es adecuado para sesiones de conversación en primera persona con estilo y tono consistentes, ejecutables íntegramente en local con llama-server y sin dependencia de API externa.
- Simulación de personajes para proyectos creativos: escritores o diseñadores de juegos pueden usar el modelo para generar diálogos de un personaje ruso con humor negro y cambios de registro bruscos, aprovechando el fine-tuning de personaje sobre un MoE de 26B.
- Asistente de práctica de ruso coloquial: al dominar jerga informal rusa y compatibilizar con inglés, puede usarse como interlocutor para practicar registro coloquial, siempre con supervisión por el contenido soez.
- Pruebas de comparación de checkpoints: disponer de dos épocas (4 y 5) del mismo modelo permite evaluar el impacto del entrenamiento adicional en estilo y coherencia manteniendo constantes prompt, semilla y ajustes de muestreo.
- Investigación sobre fine-tuning de personaje en MoE cuantizados: sirve como referencia reproducible de cómo aplicar un fine-tuning conversacional sobre Gemma 4 26B-A4B y empaquetarlo en GGUF IQ4_XS con imatrix.
- Despliegue en entornos sin GPU dedicada o con VRAM limitada: la cuantización 4 bits reduce los pesos a unos 12,66 GiB, permitiendo ejecutar un MoE de 26B totales en tarjetas de consumo con 16 GB de VRAM o incluso con offload parcial a CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 12,66 GiB de pesos + KV cache y buffers del backend; con contexto de 2.048 tokens y una sola sesión (np 1), el uso total es ligeramente superior a 13 GiB.
- GPU recomendadas: tarjetas con 16 GB o más de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, A100, H100); con 24 GB (RTX 3090/4090) caben contextos más largos y varias sesiones concurrentes.
- Cabe en GPU de consumo: sí, en modelos de 16 GB en adelante con contexto reducido; en GPUs de 8-12 GB sería necesario offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server con --jinja para plantilla de chat) es el soporte explícitamente documentado; otros runners compatibles con GGUF (Ollama, LM Studio) no están verificados en la model card.
- Latencia y throughput: no disponibles; la model card solo sugiere max_tokens 150 y np 1 para respuestas conversacionales cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Luna-Gemma4-26B-GGUF (este) | 26B totales / ~4B activos | 2.048 en ejemplo | GGUF IQ4_XS | No disponible | Fine-tuning de personaje ru/en |
| unsloth/gemma-4-26B-A4B-it (base) | 26B totales / ~4B activos | No disponible | No disponible (safetensors previsible) | No disponible | Modelo instruct generalista del que deriva |
| Otros fine-tunes de personaje sobre Gemma 4 | No disponible | No disponible | GGUF | No disponible | No se dispone de alternativas verificadas en la informacion proporcionada |

## Limitaciones y advertencias

- Contenido sensible: la model card advierte explícitamente de que el modelo contiene insultos (profanity/мат) y humor provocador; no es apto para entornos laborales, atención al cliente ni público general sin filtrado.
- Idioma: solo ruso e inglés; el comportamiento en castellano u otros idiomas no está documentado y previsiblemente será degradado.
- Licencia no especificada en el repositorio: no se puede confirmar si se permite uso comercial; conviene verificar la licencia del modelo base (Gemma) antes de cualquier explotación en producción.
- Riesgo de alucinación: al tratarse de un modelo orientado a personaje, prioriza el estilo y la ficción sobre la precisión factual; no debe usarse como fuente de información.
- Contexto limitado en la configuración recomendada (2.048 tokens) y aumento de memoria KV cache al ampliarlo.
- Recuento de parámetros sin verificar por parte de la plataforma; el tamaño efectivo y el comportamiento MoE no están confirmados con datos propios.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: modelo sin validación comunitaria.
- No dispone de tool calling, visión, audio ni modo de razonamiento documentados.

## Enlaces

- Hugging Face: https://huggingface.co/wayzer2321/Luna-Gemma4-26B-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-26B-A4B-it
- Catalogo de releases: https://huggingface.co/wayzer2321/Luna-Release-Catalog
- Epoch 4 (GGUF): https://huggingface.co/wayzer2321/Luna-Gemma4-26B-GGUF/resolve/main/luna-gemma4-26b-epoch4-IQ4_XS.gguf
- Epoch 5 (GGUF): https://huggingface.co/wayzer2321/Luna-Gemma4-26B-GGUF/resolve/main/luna-gemma4-26b-epoch5-IQ4_XS.gguf
