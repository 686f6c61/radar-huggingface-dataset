# postpostmodern/aquarium-9M

## Resumen

Aquarium v6 (publicado como `postpostmodern/aquarium-9M`) es un modelo de lenguaje minúsculo de 9.070.080 parámetros entrenado desde cero por el desarrollador postpostmodern para interpretar a una criatura marina en un chat de rol. El modelo adopta una de 19 personalidades (guppy, pulpo, delfín, narval, mantis shrimp, etc.), cada una con nombre, especie, hábitat y rasgos definidos en `personas.json`, y responde con frases cortas en minúsculas, con un tono deliberadamente divagante e inventivo.

Técnicamente es un transformer decoder-only de 6 capas, 6 cabezas de atención, dimensión de modelo 384 y FFN ReLU de 768, con LayerNorm previo, posiciones aprendidas y embeddings de entrada/salida atados. La versión 6 duplica la longitud de contexto respecto a la v5.2, pasando de 512 a 1.024 tokens, y se reentrenó con conversaciones largas para que el modelo pueda recordar un nombre o un detalle dado al principio de una charla extensa.

Su relevancia es fundamentalmente educativa y de experimentación: demuestra que un modelo de menos de 10 millones de parámetros puede sostener un personaje coherente y ejecutarse íntegramente en un navegador mediante un Web Worker con JavaScript plano, o distribuirse como GGUF F32 en Ollama. Deriva del proyecto GuppyLM de arman-bd y reutiliza su mismo transformer pequeño con contexto ampliado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 6 capas, 6 cabezas, d_model 384, FFN ReLU 768, pre-LayerNorm, posiciones aprendidas, embedding de entrada/salida atado |
| Parametros totales | 9.070.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | F32 (GGUF empaquetado para Ollama); safetensors en precisión original; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF (F32, empaquetado como `gpt2` estándar) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only compacto con atención multi-cabeza estándar, LayerNorm previo a cada subcapa, funciones de activación ReLU en la FFN (en lugar de GELU) y embeddings de posición aprendidos en vez de rotatorios. El tokenizador es un BPE a nivel de byte con 4.096 tokens, sin cambios respecto a la v5, y define tres tokens especiales: `0` para padding, `1` para `<|im_start|>` y `2` para `<|im_end|>`. El formato de prompt es de estilo ChatML, con la particularidad de que todo el texto (system prompt y turnos) debe convertirse a minúsculas antes de codificar, porque todos los datos de entrenamiento conversacional estaban en minúsculas.

El entrenamiento se realizó en tres etapas, todas con longitud de secuencia 1.024. La primera fue un preentrenamiento sobre TinyStoriesV2-GPT4 durante 15.000 pasos con batch 16, con el mismo presupuesto de tokens que el preentrenamiento a 512 tokens de la v5. La segunda fue un calentamiento conversacional de 2.000 pasos sobre TinyDialogues y conversaciones oceánicas sintéticas. La tercera, el ajuste de chat de criaturas marinas, se extendió hasta 15.000 pasos con batch 32 y tasa de aprendizaje 2e-4 sobre 133.847 filas de diálogo en minúsculas, con ventanas de TinyStories como 15% de los ejemplos; la release publicada es el checkpoint del paso 14.000, el de menor pérdida de desarrollo (1,8265).

Los datos conversacionales reconstruyen la receta de la v5.2 con cambios relevantes: 588 chats largos de 8 a 12 intercambios escritos por Claude Haiku en los que el visitante da un nombre y un detalle al principio y los pide cerca del final; 160 conversaciones con un profesor visitante para añadir el delfín como decimonovena criatura; conversaciones familiares escritas únicamente por Qwen3-1.7B; y eliminación de nombres de visitante conflictivos en los ejemplos de memoria. El lado del visitante en las conversaciones largas y del delfín lo generó The Reader In Cultural Theory, un fine-tune local de Qwen2.5-7B con licencia Apache-2.0; el resto de datos generados provienen de Claude (mayoritariamente Haiku), modelos Qwen3 vía Ollama y talkie-1930. El conjunto completo está publicado en la configuración `v6` del dataset `postpostmodern/aquarium-chat`.

## Capacidades

- Generación de texto conversacional en inglés con rol de personaje persistente entre 19 criaturas marinas distintas.
- Memoria de conversación a medio plazo: recuperación de nombres y detalles dados al inicio de un chat largo, gracias al contexto de 1.024 tokens.
- Estilo controlado: respuestas cortas, en minúsculas, con deriva temática e invención deliberada de detalles, coherente con el diseño del personaje.
- Soporte de formato de chat ChatML con turnos de sistema, usuario y asistente.
- Generalización a personas no vistas durante el entrenamiento de chat (`narwhal` y `mantis_shrimp` se reservaron como personas held-out).
- Ejecución en navegador mediante Web Worker con JavaScript plano, sin dependencias de backend.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Chat de rol con personajes marinos: el modelo encarna a una de las 19 criaturas con nombre, especie y hábitat definidos en `personas.json`, y mantiene el personaje a lo largo de la conversación; es adecuado porque su entrenamiento está íntegramente orientado a este formato y estilo.
- Demostración educativa de LLM en el navegador: la página live de Aquarium lo ejecuta en un Web Worker con JavaScript plano, lo que permite mostrar el funcionamiento interno de un transformer sin infraestructura de servidor.
- Pruebas de memoria conversacional: con 1.024 tokens de contexto y datos de entrenamiento específicos de recuerdo a largo plazo, sirve para experimentar con técnicas de retención de información en ventanas medianas.
- Prototipado rápido de personajes conversacionales: al estar publicado como GGUF F32 en Ollama con una etiqueta por criatura, se puede desplegar un bot de personaje en minutos con `ollama run postpostmodern/aquarium`.
- Investigación sobre currículos de entrenamiento en modelos minúsculos: las tres etapas documentadas (preentrenamiento, calentamiento conversacional, ajuste de chat) y el dataset publicado permiten reproducir y modificar la receta.
- Pruebas de generalización de persona: las personas held-out (`narwhal`, `mantis_shrimp`) permiten evaluar cómo un modelo de 9M de parámetros extrapola rasgos de personaje no vistos.
- Base para experimentos de destilación o ajuste fino: su tamaño reducido y licencia MIT facilitan usarlo como punto de partida para fine-tunes con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una sonda de elección forzada sobre personas held-out:

| Prueba | Resultado | Referencia |
|---|---|---|
| Recuerdo de nombres a ~850 tokens de distancia | 100% con margen plano | — |
| Recuerdo de otros detalles (un color) | ~30% | 12,5% por azar |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en F32 (9,07M de parámetros equivalen a unos 36 MB de pesos); el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer, incluida una GTX 1050 o una iGPU moderna; también funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU consumer y en dispositivos de gama baja; incluso puede ejecutarse en el navegador del cliente.
- Opciones de despliegue: `chat.py` incluido en el repo (unas 150 líneas con modelo, formato de prompt y sampler), Ollama (`ollama run postpostmodern/aquarium`), llama.cpp con el GGUF F32, y ejecución en navegador vía Web Worker.
- Latencia y throughput: no se publican cifras; por el tamaño del modelo se espera latencia de milisegundos por token en hardware consumer, aunque no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Aquarium v6 (9M) | 9,07M | 1.024 | MIT | Rol de criatura marina, ejecución en navegador |
| GuppyLM (arman-bd) | ~9M | 512 | no disponible en la información | Proyecto original del que deriva Aquarium |
| TinyStories-1M (Microsoft) | ~1M | 512 | MIT | Generación de cuentos infantiles |
| Qwen3-1.7B | 1,7B | 32.768 | Apache-2.0 | Modelo generalista pequeño |

La comparación con modelos generalistas no es directa: Aquarium está especializado en un dominio de rol muy concreto y no compite en razonamiento o conocimiento general. Frente a GuppyLM, la diferencia principal es el doble de contexto y el entrenamiento con conversaciones largas; frente a TinyStories, el propósito es distinto (cuentos frente a diálogo de personaje).

## Limitaciones y advertencias

- Modelo de 9M de parámetros: no tiene conocimiento factual fiable, matemáticas, código ni razonamiento complejo; inventa detalles de forma deliberada según su diseño.
- Riesgo alto de alucinación incluso dentro de su dominio: el autor indica explícitamente que el modelo "divaga y se inventa cosas", lo que es parte del comportamiento esperado.
- Solo inglés y solo minúsculas: el prompt debe convertirse a minúsculas antes de codificar; Ollama no puede hacerlo automáticamente, por lo que hay que escribir en minúsculas manualmente.
- Contexto limitado a 1.024 tokens: los chats que superan los 944 tokens de prompt descartan los intercambios más antiguos conservando el system prompt.
- El recuerdo de detalles distintos del nombre es limitado (~30% frente a 12,5% por azar), por lo que la memoria conversacional no es fiable más allá de nombres.
- Sin soporte de tool calling, agentes, visión ni audio.
- Licencia MIT: permite uso comercial y modificación, pero el modelo no está diseñado para producción seria; su uso previsto es educativo y experimental.
- Los datos de entrenamiento incluyen texto generado sintéticamente por Claude, Qwen3 y talkie-1930, con los sesgos y artefactos que ello pueda introducir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postpostmodern/aquarium-9M
- Dataset de entrenamiento: https://huggingface.co/datasets/postpostmodern/aquarium-chat
- Página live del Acuario: https://eaglstun.github.io/guppylm/
- Repositorio del proyecto (código, herramientas y notas de la v6): https://github.com/eaglstun/guppylm
- Proyecto original GuppyLM: https://github.com/arman-bd/guppylm
- Modelo en Ollama: https://ollama.com/postpostmodern/aquarium
