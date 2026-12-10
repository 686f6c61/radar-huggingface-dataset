# olaverse/YellowMIST-Decoder-15M-AR

## Resumen

YellowMIST-Decoder-15M-AR es un modelo de lenguaje base de tipo causal (left-to-right) desarrollado por Olaverse, disenado especificamente para tareas de generacion de texto en dispositivo (on-device). Con solo 15,1 millones de parametros, forma parte de la familia YellowMIST Decoder, donde cada variante cubre un grupo de escritura o region; esta version concreta cubre 23 lenguas de escritura arabe. El modelo no es un asistente conversacional ni un modelo instruido: es una base para fine-tuning en tareas como traduccion, completado de texto, sugerencia de siguiente palabra o reescritura de textos cortos.

La arquitectura es un hibrido entre capas de atencion lineal y atencion completa, implementado sobre el framework Dew con el preset `dew-1-hybrid`. Emplea 4 capas causales Gated DeltaNet (basadas en el trabajo de Yang, Kautz y Hatamizadeh sobre Gated Delta Networks) y 2 capas de atencion convencional, con un bloque feed-forward SwiGLU denso en cada capa. El contexto de entrenamiento es de 512 tokens, y el tokenizador BPE de 16.384 tokens incluye una etiqueta de idioma que debe preceder al texto.

Su relevancia radica en la combinacion de un tamano extremadamente reducido (61 MB en fp32), una licencia permisiva Apache-2.0 y una cobertura linguistica amplia para lenguas de escritura arabe habitualmente desatendidas por los modelos grandes. Esto lo hace adecuado para despliegues en dispositivos con recursos muy limitados, aunque su utilidad practica depende de un fine-tuning especifico para cada tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 4 capas causales Gated DeltaNet + 2 capas de atencion, con SwiGLU feed-forward denso (preset `dew-1-hybrid`, patron `GGAGGA`) |
| Parametros totales | 15.147.112 (15,1M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; 61 MB en fp32) |
| Idiomas soportados | 23 lenguas de escritura arabe: acm, aeb, apc, arb, ars, ary, arz, azb, bjn, brh, ckb, glk, hac, mzn, pbt, pes, pnb, sdh, skr, snd, uig, urd, uzs |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB; incluye el paquete `dew` y `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida que combina memoria de estado fijo y atencion. Las 4 capas Gated DeltaNet actuan como un mecanismo recurrente de memoria que lee el texto de izquierda a derecha con coste lineal, mientras que las 2 capas de atencion convencional aportan capacidad de recuperacion exacta sobre el contexto. Cada capa incorpora un bloque feed-forward SwiGLU denso. El tamano oculto es de 320 y el contexto de entrenamiento de 512 tokens. El entrenamiento utiliza los kernels de flash-linear-attention en GPU. El primer token de cualquier secuencia debe ser la etiqueta de idioma con formato `<|lang:xxx_Xxxx|>`.

El entrenamiento se realizo con objetivo de siguiente token sobre texto web y de chat del corpus YellowMIST, con filtrado de licencias. Se procesaron 4.400 millones de tokens en 66.685 pasos de 128 secuencias por 512 tokens. Las lenguas con menos datos se repiten como maximo 4 veces. No se menciona RLHF, DPO ni ninguna fase de alineacion, coherente con su naturaleza de modelo base.

## Capacidades

- Generacion de texto autoregresiva basica: predice el siguiente token a partir del texto previo.
- Modelo base para fine-tuning: no esta instruido ni alineado; requiere entrenamiento especifico para cada tarea.
- Soporte multilingue para 23 lenguas de escritura arabe mediante etiqueta de idioma explicita.
- Capacidad de completado de texto y sugerencia de siguiente palabra (keystrokes saved como metrica de ejemplo).
- Base para tareas de traduccion y reescritura de textos cortos tras fine-tuning.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.
- No soporta conversaciones multi-turno de forma nativa.

## Casos de uso

- Sugerencia de siguiente palabra en teclados moviles: el modelo predice el siguiente token con un contexto de 512 tokens y un coste computacional minimo, adecuado para ejecutarse en el propio dispositivo sin conexion.
- Completado de texto en aplicaciones de escritura: tras fine-tuning, puede autocompletar frases cortas en cualquiera de las 23 lenguas cubiertas, con la etiqueta de idioma como primer token.
- Traduccion entre lenguas de escritura arabe: entrenando con pares de frases separadas por un delimitador y calculando la perdida solo sobre la salida, puede adaptarse a traduccion de textos cortos.
- Reescritura de textos breves: fine-tuning sobre ejemplos de entrada-salida permite reformular mensajes cortos en entornos con recursos limitados.
- Filtrado y clasificacion ligera de texto: la cabeza de lenguaje puede adaptarse a tareas de puntuacion o etiquetado sobre textos cortos en dispositivos embebidos.
- Prototipado e investigacion en lenguas de bajos recursos: sirve como base reproducible para experimentar con tecnicas de adaptacion en lenguas como skr, bjn o mzn, con muy pocos datos disponibles.
- Educacion e investigacion sobre arquitecturas hibridas: su tamano reducido y su combinacion de Gated DeltaNet y atencion lo hacen util para estudiar el comportamiento de estas arquitecturas en entornos academicos.

## Benchmarks y rendimiento

El autor publica bits por caracter (bits per char) sobre documentos reservados de servidores web no vistos en entrenamiento, una metrica independiente del tokenizador. La mediana es de 1,793 bits por caracter sobre 20 lenguas.

| Lengua | Bits por caracter | Keystrokes saved % | Tokens de entrenamiento |
|---|---|---|---|
| pes_Arab | 1,712 | 1,2 | 393M |
| arb_Arab | 1,556 | 1,3 | 371M |
| urd_Arab | 1,489 | 1,7 | 382M |
| arz_Arab | 1,056 | 24,9 | 380M |
| ary_Arab | 1,432 | 3,3 | 363M |
| ckb_Arab | 1,703 | 1,4 | 383M |
| pbt_Arab | 1,665 | 2,9 | 395M |
| snd_Arab | 1,555 | 2,8 | 388M |
| uig_Arab | 1,351 | 1,9 | 420M |
| ars_Arab | 2,276 | 2,3 | 391M |
| azb_Arab | 1,875 | 0,8 | 243M |
| sdh_Arab | 2,293 | 1,9 | 87M |
| pnb_Arab | 2,257 | 0,5 | 62M |
| aeb_Arab | 2,354 | 0,6 | 23M |
| apc_Arab | 2,436 | 0,4 | 21M |
| uzs_Arab | 1,574 | 3,7 | 16M |
| hac_Arab | 2,668 | 0,9 | 22M |
| brh_Arab | no disponible | no disponible | 9M |
| glk_Arab | 1,998 | 5,1 | 10M |
| acm_Arab | 2,211 | 0,8 | 6M |
| mzn_Arab | no disponible | 1,4 | 0M |
| bjn_Arab | 2,660 | 0,4 | 5M |
| skr_Arab | no disponible | no disponible | 1M |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (61 MB de pesos); en fp16 o cuantizacion de 8 bits, decenas de MB.
- GPU recomendadas: cualquier GPU consumer moderna o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650) y en dispositivos moviles o embebidos.
- Opciones de despliegue: transformers con el paquete `dew` (incluido en el repo) o `pip install dew-lm`; los kernels de flash-linear-attention se usan en entrenamiento en GPU. No se menciona soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en milisegundos en CPU y sub-milisegundo en GPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa. A continuacion se ofrece una comparacion estructural con alternativas de tamano similar del ecosistema abierto.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| YellowMIST-Decoder-15M-AR | 15,1M | 512 | Apache-2.0 | Base multilingue de escritura arabe, arquitectura hibrida |
| Modelos tipo GPT-2 small | 124M | 1.024 | MIT | Base en ingles, transformer denso |
| Modelos tipo TinyLlama | 1,1B | 2.048 | Apache-2.0 | Base/chat, transformer denso |
| Modelos tipo Qwen2.5-0.5B | 0,5B | 32.768 | Apache-2.0 | Base/instruido multilingue |

La comparacion de rendimiento con estas alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no una herramienta final: requiere fine-tuning para cualquier tarea practica.
- Con 15M de parametros compartidos entre 23 lenguas, el conocimiento de las lenguas con menos datos (skr, bjn, mzn, acm) es muy limitado; el autor recomienda fine-tuning especifico para lenguas pequenas.
- Riesgo de alucinacion y de generar texto incoherente fuera de las tareas para las que se entrene.
- Contexto maximo de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- No dispone de alineacion, filtros de seguridad ni instrucciones; puede reproducir sesgos presentes en el corpus web y de chat.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantias de calidad ni de seguridad para produccion.
- No se han publicado datos sobre cuantizacion ni sobre soporte en frameworks de inferencia estandar distintos de transformers con el paquete `dew`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-AR
- Repositorio del framework Dew: https://github.com/Olaverse-Labs/dew
- Paper de Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paquete Python dew-lm: disponible via `pip install dew-lm` (no se proporciona URL directa en la informacion disponible)
