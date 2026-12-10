# olaverse/YellowMIST-Decoder-15M-WA

## Resumen

YellowMIST-Decoder-15M-WA es un modelo de lenguaje base de tipo decoder-only, extremadamente compacto (15,1 millones de parámetros), desarrollado por Olaverse. Forma parte de la familia YellowMIST Decoder, un conjunto de modelos minúsculos pensados para ser afinados y desplegados en dispositivos (on-device) en tareas de generación de texto corto: traducción, autocompletado, sugerencia de siguiente palabra y reescritura de textos breves. Esta variante cubre el grupo de África Occidental en escritura latina, con 25 idiomas.

El modelo emplea una arquitectura híbrida denominada Dew (preset `dew-1-hybrid`), que combina capas causales de Gated DeltaNet —un mecanismo de memoria de tamaño fijo que lee el texto de izquierda a derecha— con capas de atención tradicionales, más un bloque feed-forward denso SwiGLU en cada capa. El contexto de entrenamiento es de solo 512 tokens y el tokenizador BPE tiene un vocabulario de 16.384 tokens, con un token de etiqueta de idioma que precede a cada texto.

Su relevancia radica en el nicho: modelos de muy bajo coste computacional para lenguas africanas con pocos recursos digitales, donde los grandes modelos multilingües suelen rendir mal. Es un modelo base, no instruido ni conversacional, y está publicado bajo licencia Apache-2.0, lo que permite uso comercial y modificación sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew `dew-1-hybrid`: híbrida de 6 capas (4 capas causales Gated DeltaNet + 2 capas de atención), FFN SwiGLU denso por capa, hidden size 320 |
| Parametros totales | 15.147.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; 61 MB en fp32) |
| Idiomas soportados | 25: bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor (todos en escritura latina) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, requiere el paquete `dew`) |

## Arquitectura y entrenamiento

La arquitectura Dew en su preset `dew-1-hybrid` dispone de 6 capas: 4 capas causales de Gated DeltaNet y 2 capas de atención, cada una seguida de un bloque feed-forward SwiGLU denso. La capa Gated DeltaNet procede del trabajo de Yang, Kautz y Hatamizadeh, "Gated Delta Networks: Improving Mamba2 with Delta Rule" (2024), y actúa como una memoria de tamaño fijo que procesa el texto secuencialmente de izquierda a derecha. El entrenamiento utiliza los kernels de flash-linear-attention sobre GPU. El hidden size es de 320 y el contexto de entrenamiento de 512 tokens. El tokenizador es un BPE de 16.384 tokens entrenado sobre el texto del grupo, con un token de etiqueta por idioma (`<|lang:xxx_Xxxx|>`) que se coloca al inicio de cada texto.

El objetivo de entrenamiento es next-token prediction puro, sin RLHF ni DPO. Se entrenó sobre 2.400 millones de tokens de texto web y de chat del corpus YellowMIST, con cribado de licencias. Las lenguas pequeñas se repiten como máximo 4 veces en el dataset y el inglés está limitado a un cuarto del texto de entrenamiento, lo que equilibra la distribución hacia las lenguas de bajos recursos. El entrenamiento constó de 37.331 pasos con lotes de 128 × 512 tokens.

## Capacidades

- Generación de texto autoregresiva mediante predicción del siguiente token; es un modelo base, no instruido.
- Autocompletado y sugerencia de siguiente palabra (tarea de "keystrokes saved" medida por el autor).
- Traducción y reescritura de textos cortos tras el afinamiento correspondiente.
- Soporte multilingüe para 25 lenguas de África Occidental en escritura latina, con etiqueta de idioma explícita.
- Capacidad de ser afinado con el mismo objetivo next-token manteniendo la etiqueta de idioma al inicio.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo thinking.
- No es un modelo conversacional ni de instrucciones; no soporta agentes de forma nativa.

## Casos de uso

- Sugerencia de siguiente palabra en teclados móviles: el modelo predice el token siguiente con un coste computacional mínimo (15M parámetros, 61 MB en fp32), adecuado para ejecutarse en el propio dispositivo sin conexión. El autor reporta un ahorro de pulsaciones de hasta el 18,5 % en hausa y el 15,8 % en inglés.
- Autocompletado de frases en aplicaciones de mensajería para lenguas africanas de bajos recursos, donde los modelos grandes suelen tener coberturas pobres.
- Traducción de textos breves entre lenguas del grupo y el inglés tras un afinamiento supervisado con el formato entrada-separador-salida y pérdida calculada solo sobre la salida.
- Reescritura y normalización de textos cortos (por ejemplo, corrección de ortografía o reformulación de mensajes) mediante afinamiento específico.
- Prototipado e investigación en arquitecturas híbridas SSM-atención: al ser un modelo minúsculo con código abierto y arquitectura Dew, sirve para experimentar con Gated DeltaNet en entornos de recursos limitados.
- Aplicaciones de accesibilidad o edición de texto en dispositivos de gama baja (IoT, wearables, terminales sin GPU) donde no cabe ningún modelo de mayor tamaño.
- Filtrado o clasificación ligera de texto por lengua mediante el token de etiqueta de idioma y la perplejidad por carácter.

## Benchmarks y rendimiento

El autor publica bits por carácter (bits per char) sobre documentos reservados de hosts web no vistos en entrenamiento, una métrica independiente del tokenizador que permite comparar modelos con vocabularios distintos. La mediana es de 2,165 bits por carácter sobre 17 lenguas. También reporta el porcentaje de pulsaciones ahorradas en la tarea de sugerencia de siguiente palabra.

| Idioma | Bits por carácter | Pulsaciones ahorradas % | Tokens de entrenamiento |
|---|---|---|---|
| eng_Latn | 1,161 | 15,8 | 1.141M |
| hau_Latn | 1,025 | 18,5 | 335M |
| yor_Latn | 1,537 | 2,7 | 366M |
| ibo_Latn | 1,447 | 3,0 | 361M |
| ewe_Latn | 2,213 | 1,7 | 9M |
| kab_Latn | 1,004 | 2,6 | 98M |
| wol_Latn | 2,373 | 1,7 | 19M |
| ber_Latn | 0,863 | 10,1 | 51M |
| tiv_Latn | no disponible | 15,4 | 0M |
| kea_Latn | 2,462 | 0,5 | 12M |
| fon_Latn | no disponible | 1,6 | 1M |
| pcm_Latn | 1,592 | 4,0 | 6M |
| twi_Latn | 2,531 | 0,9 | 9M |
| bam_Latn | 1,740 | 0,9 | 11M |
| mos_Latn | 2,988 | 0,5 | 1M |
| fuf_Latn | 2,431 | 0,9 | 1M |
| dyu_Latn | 2,165 | 0,1 | 0M |
| shi_Latn | 2,792 | 1,3 | 4M |
| fuv_Latn | 2,397 | 0,4 | 16M |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (61 MB de pesos); en fp16 o int8 cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; para entrenamiento o afinamiento conviene al menos una RTX 3060 o superior, y para lotes grandes una A100 o H100.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM, e incluso en CPU y dispositivos móviles.
- Opciones de despliegue: transformers con el paquete `dew` (o `pip install dew-lm`); no se documentan soportes nativos para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput muy alto y latencia de milisegundos en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este modelo frente a alternativas de la misma categoría. A modo orientativo estructural:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Decoder-15M-WA | 15,1M | 512 | 25 (África Occidental) | Apache-2.0 | Hugging Face |
| Modelos base multilingües pequeños tipo GPT-2 small | ~124M | 1.024 | principalmente inglés | MIT | Hugging Face |
| Modelos de la familia Mamba/DeltaNet de referencia | variable | variable | variable | variable | Hugging Face / repos |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un producto final: requiere afinamiento para cualquier tarea concreta.
- Con 15M parámetros compartidos entre 25 lenguas, el conocimiento de las lenguas con poco texto en línea es muy inferior al de las lenguas con más datos (inglés, hausa); el autor recomienda afinar en una o dos lenguas para mejorar las pequeñas.
- Riesgo elevado de alucinación y de generación incoherente en contextos largos o lenguas de bajos recursos.
- Contexto muy limitado (512 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache-2.0 permite uso comercial, pero el modelo no incluye garantías de calidad para producción sin un afinamiento y evaluación previos.
- Algunas lenguas del grupo no tienen texto reservado de evaluación (marcadas con "–" en la model card), por lo que su rendimiento no está verificado.
- Requiere el paquete `dew` para cargar la arquitectura; no es compatible con transformers estándar sin él.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Decoder-15M-WA
- Repositorio Dew: https://github.com/Olaverse-Labs/dew
- Paper Gated Delta Networks: https://arxiv.org/abs/2412.06464
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Paquete `dew-lm`: disponible vía pip (sin URL directa en la información proporcionada)
