# postpostmodern/aquarium-9M

## Resumen

Aquarium v7 (también publicado como `postpostmodern/aquarium-9M`) es un modelo de lenguaje de 9,07 millones de parámetros entrenado desde cero por el desarrollador postpostmodern para interpretar criaturas marinas en conversaciones de rol. No pretende ser un asistente generalista: su objetivo es mantener el personaje de una de 20 especies (guppy, pulpo, delfín, arenque, cangrejo, etc.) con respuestas cortas en minúsculas, un tono divagante y una tolerancia explícita a la fabulación, algo declarado como parte del diseño.

Técnicamente es un transformer decoder-only muy pequeño (6 capas, 6 cabezas, `d_model` 384, FFN con ReLU de 768, LayerNorm previo, posiciones aprendidas y embeddings de entrada y salida compartidos) con una ventana de contexto de 1.024 tokens y un tokenizador BPE a nivel de byte de 4.096 entradas. Deriva del proyecto GuppyLM de arman-bd y amplía su contexto de 512 a 1.024 tokens. La v7 es la v6 más 2.000 pasos adicionales de ajuste conversacional que añaden una vigésima criatura (un arenque llamado Gerald) y datos de conversaciones sobre noticias tristes y alegres.

Su relevancia es educativa y experimental más que de producción: demuestra el ciclo completo de entrenamiento desde cero (pretraining, warm-up conversacional, ajuste de chat y ajuste posterior), cabe en un repositorio de 0,1 GB, se ejecuta en el navegador mediante un Web Worker en JavaScript plano y está disponible también como GGUF en Ollama, lo que lo convierte en un banco de pruebas barato para estudiar personajes, memoria conversacional a largo plazo en ventanas cortas y formatos de prompt tipo ChatML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 6 capas, 6 cabezas, d_model 384, FFN ReLU 768, pre-LayerNorm, posiciones aprendidas, embedding de entrada y salida compartido |
| Parametros totales | 9.070.080 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (se conservan 944 de prompt más 80 de respuesta; al superar el límite se mantiene el prompt de sistema y se descartan los turnos más antiguos) |
| Tipos de cuantizacion | No disponible en la información proporcionada (en Ollama se publica como GGUF F32; el repositorio incluye safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (repositorio de 0,1 GB); GGUF F32 empaquetado como `gpt2` estándar en Ollama |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6,98 millones de parámetros no-embedding y 9.070.080 en total, con embeddings atados y un FFN de ReLU en lugar de GELU; para poder exportarlo a `llama.cpp`, cuyo GPT-2 usa GELU, el autor escala `ffn_up` hacia arriba y `ffn_down` hacia abajo en un factor de 1.000. Usa formato de prompt tipo ChatML con los tokens especiales `0` (pad), `1` (etiqueta `im_start` con barras verticales) y `2` (etiqueta `im_end` con barras verticales), y exige pasar a minúsculas tanto el prompt de sistema como todos los turnos, porque todo el corpus de chat está en minúsculas.

El entrenamiento consta de cuatro fases, todas con longitud de secuencia de 1.024 tokens. Las fases 1 a 3 produjeron la v6: pretraining sobre TinyStoriesV2-GPT4 durante 15.000 pasos con lote 16 (mismo presupuesto de tokens que el pretraining de 512 tokens de la v5), warm-up conversacional de 2.000 pasos sobre TinyDialogues y conversaciones oceánicas sintéticas, y ajuste de chat de hasta 15.000 pasos con lote 32 y tasa de aprendizaje 2e-4 sobre 133.847 filas de diálogo en minúsculas, con ventanas de TinyStories en un 15 % de los ejemplos; la v6 corresponde al checkpoint del paso 14.000 (pérdida de desarrollo mínima de 1,8265). La fase 4, nueva en la v7, añade 2.000 pasos desde la v6 con lote 32 y tasa 1e-4 sobre 140.774 filas en minúsculas, con un 12 % de filas de la criatura nueva y un 18 % de filas de amabilidad. Los datos nuevos incluyen 379 conversaciones de un arenque (la vigésima criatura) y 1.006 conversaciones de amabilidad repartidas por las 18 criaturas ya entrenadas, cubriendo noticias tristes, noticias alegres y pares casi idénticos que requieren respuestas opuestas. La receta de datos de chat incorpora además 588 conversaciones largas de 8 a 12 intercambios escritas por Claude Haiku con pruebas de recuperación de nombre y detalle más allá de los 432 tokens, una criatura nueva (delfín, 19 criaturas) con 160 conversaciones, y conversaciones familiares generadas únicamente por Qwen3-1.7B. No se menciona RLHF ni DPO en la información disponible; el ajuste es supervisado. Los personajes `narwhal` y `mantis_shrimp` se reservaron fuera del entrenamiento de chat como personajes no vistos.

## Capacidades

- Generación de texto conversacional en inglés con estilo de personaje consistente: respuestas breves en minúsculas, vocabulario sencillo y deriva narrativa.
- Juego de rol sobre 20 criaturas marinas definidas en `personas.json` (especie, hábitat y rasgos), incluidas dos personalidades no vistas durante el entrenamiento de chat (`narwhal` y `mantis_shrimp`).
- Memoria conversacional de corto alcance: los datos de entrenamiento incluyen pruebas de recuperación de nombres y detalles introducidos por el visitante más de 432 tokens antes.
- Respuestas condicionadas al tono emocional del usuario, especialmente ante malas noticias, aunque con un Sesgo conocido de sobrecompensación que también provoca disculpas ante buenas noticias.
- Formato de chat tipo ChatML con prompt de sistema editable, lo que permite cambiar nombre y personalidad sin reentrenar.
- Inferencia en navegador mediante Web Worker en JavaScript plano, y en local vía Ollama, `llama.cpp` o el script `chat.py`.
- Capacidades no disponibles: no hay tool calling, ni function calling, ni razonamiento multietapa o modo de pensamiento, ni visión, ni audio, ni capacidades matemáticas o de generación de código fiables dado el tamaño y los datos de entrenamiento.

## Casos de uso

- Demo interactiva en navegador: el modelo se ejecuta íntegramente en un Web Worker con JavaScript plano y 0,1 GB de pesos, de modo que la página del acuario puede ofrecer conversación en vivo sin backend ni coste de inferencia, mostrando el comportamiento de un LLM de 9 M de parámetros en tiempo real.
- Banco de pruebas didáctico de entrenamiento desde cero: con 150 líneas en `chat.py` cubriendo modelo, formato de prompt y sampler, sirve para que estudiantes e investigadores reproduzcan el ciclo completo (pretraining en TinyStories, warm-up, ajuste de chat) y estudien el efecto de cada fase en la pérdida de desarrollo.
- Experimentos sobre consistencia de personaje y memoria a corto plazo: la ventana de 1.024 tokens con descarte de los turnos más antiguos permite medir cuánta información retiene un modelo diminuto y cómo afecta el formato del prompt de sistema a la adherencia al personaje.
- Evaluación de personajes no vistos: `narwhal` y `mantis_shrimp` se reservaron fuera del ajuste de chat, por lo que permiten analizar generalización a personalidades nuevas simplemente cambiando el prompt de sistema.
- Juguete de rol para prototipos de interfaz: los 20 personajes predefinidos con nombres y rasgos permiten desarrollar un frontend conversacional (cajas de texto, cortes, scraping de etiquetas `im_end`) sin depender de una API de pago.
- Referencia mínima para empaquetado y despliegue: sirve para documentar el proceso completo de exportar un transformer propio a GGUF compatible con `gpt2` en `llama.cpp` y Ollama, incluyendo el truco de reescalado de pesos para cambiar ReLU por GELU.
- Estudio de sesgo y errores inducidos por datos sintéticos: la comparación entre v6 y v7 (v7 disculpándose en exceso con buenas noticias) es un caso concreto para analizar cómo 2.000 pasos de ajuste con datos generados por LLM desplazan el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay cifras de MMLU, HumanEval, GSM8K ni de evaluaciones automáticas de calidad de chat; el único dato de evaluación mencionado es la pérdida de desarrollo de 1,8265 en el paso 14.000 que dio lugar a la v6.

## Requisitos de hardware

- VRAM estimada: alrededor de 36 MB en F32 para los 9,07 M de parámetros (0,1 GB de repositorio completo), sin necesidad de cuantización; el modelo cabe de sobra en CPU y en navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU y en JavaScript en el navegador. Cualquier GPU consumer (integrada o dedicada) es más que suficiente.
- Cabe en consumer GPU y en hardware muy limitado, incluidos móviles modernos y navegadores de escritorio mediante Web Worker.
- Opciones de despliegue: `chat.py` con PyTorch, `tokenizers` y `safetensors`; Ollama con las etiquetas `postpostmodern/aquarium` y `postpostmodern/aquarium:<criatura>`; `llama.cpp` con GGUF F32 empaquetado como `gpt2`; demo web en `eaglstun/guppylm` con JavaScript plano.
- Latencia y throughput: no disponible en la información proporcionada. El muestreo recomendado es temperatura 0,7 con top-k 40 y parada en la etiqueta `im_end` o tras 80 tokens, lo que acota el coste por turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idioma | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Aquarium v7 (`postpostmodern/aquarium-9M`) | 9,07 M | 1.024 tokens | MIT | Inglés | Hugging Face, Ollama, navegador | Decoder-only de 6 capas, 20 personajes marinos, ajuste ético en v7 |
| GuppyLM (arman-bd) | No disponible (aproximadamente 9 M según el linaje citado) | 512 tokens | No disponible en la información proporcionada | Inglés | GitHub | Proyecto original en el que se basa; aumentó el contexto de 512 a 1.024 en Aquarium |
| Aquarium v6 (etiqueta `v6.0`) | 9,07 M | 1.024 tokens | MIT | Inglés | Hugging Face | Mismo modelo sin la fase 4 de arenque y amabilidad; evita el exceso de disculpas |
| Qwen3-1.7B (citado como generador de datos) | 1,7 B | No disponible | No disponible | Multilingüe | Ollama | Usado para generar parte de las conversaciones familiares; no es comparable como modelo de rol pequeño |

## Limitaciones y advertencias

- Modelo de 9,07 M de parámetros: el razonamiento, la coherencia y el conocimiento factual son muy limitados; la fabulación está explícitamente admitida como parte del diseño del personaje.
- Solo inglés. No hay soporte multilingüe.
- Requiere obligatoriamente minúsculas en el prompt de sistema y en todos los turnos; en Ollama el cliente no puede convertir el texto a minúsculas, por lo que el usuario debe escribirlas así.
- Ventana de contexto de 1.024 tokens con descarte de los intercambios más antiguos: la memoria más allá de unos cientos de tokens es poco fiable pese a los datos de conversaciones largas.
- Sesgo de sobrecompensación introducido en la v7: el modelo responde con disculpas usurias ante buenas noticias; el propio autor recomienda usar la etiqueta `v6.0` si resulta molesto.
- Parte de los datos de entrenamiento es sintética y generada por LLM (Claude Haiku, Qwen3-1.7B), con los sesgos y artefactos estilísticos que ello conlleva.
- Licencia MIT: permite uso comercial y modificación sin restricciones, pero no ofrece garantías ni salvaguardas de seguridad.
- Las respuestas codiciosas en `llama.cpp` u Ollama solo coinciden con `chat.py` salvo en los casos de empate casi perfecto entre dos tokens, por el reescalado del FFN para la conversión ReLU/GELU.
- No apto para atención al cliente, generación de código, tareas matemáticas ni ninguna aplicación donde la precisión factual sea un requisito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postpostmodern/aquarium-9M
- Dataset de chat: https://huggingface.co/datasets/postpostmodern/aquarium-chat
- Versión en Ollama: https://ollama.com/postpostmodern/aquarium
- Demo en vivo (Aquarium): https://eaglstun.github.io/guppylm/
- Repositorio `eaglstun/guppylm` (código, herramientas de entrenamiento y notas de la v6): https://github.com/eaglstun/guppylm
- Proyecto original GuppyLM de arman-bd: https://github.com/arman-bd/guppylm
