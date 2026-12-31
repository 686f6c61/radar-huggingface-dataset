# xpressionist/lesto-gemma-4-26b-a4b-text-4bit

## Resumen

Lesto 26B-A4B 4-bit es una cuantización de 4 bits del modelo `google/gemma-4-26B-A4B-it`, publicada por el usuario independiente xpressionist. El checkpoint está empaquetado en formato MLX y se distribuye en un repositorio de 28,4 GB, con un peso aproximado de 14,2 GB según la model card. Su objetivo específico es servir al motor de inferencia Lesto, una herramienta de un solo desarrollador para ejecutar Gemma 4 con rapidez en Macs con Apple silicon.

Lo relevante frente a otras cuantizaciones de 4 bits es el método de redondeo: las proyecciones de atención y las matrices de las capas densas se cuantizan con el enfoque oQe (recorte ponderado por importancia y refit por mínimos cuadrados) sobre un conjunto de calibración que cubre chat, código, razonamiento, llamadas a herramientas y varios idiomas. Además, incorpora una lista auxiliar de 162.489 de los 262.144 tokens de salida (aquellos escritos en alfabeto latino habitual, más especiales y de fallback) que Lesto aprovecha para reducir lecturas de memoria por token y decodificar más rápido.

El modelo base es un MoE de aproximadamente 26.000 millones de parámetros totales con unos 4.000 millones activos por token, según la nomenclatura `26B-A4B`. La licencia declarada es Apache 2.0. Los datos se han medido principalmente con Lesto sobre un M4 Pro, por lo que las ventajas de velocidad no se trasladan necesariamente a otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `google/gemma-4-26B-A4B-it`); cuantizacion MLX affine |
| Parametros totales | 26B segun nomenclatura del modelo base; recuento no verificado en el repo |
| Parametros activos | 4B segun nomenclatura `A4B`; no verificado |
| Longitud de contexto | No disponible en la model card; los benchmarks prueban prompts de 1k, 8k y 16k tokens |
| Tipos de cuantizacion | 4-bit affine, group size 64 (atencion y capas densas con oQe); routers y otros tensores a 8-bit segun config |
| Idiomas soportados | No declarados en los metadatos; pruebas de la model card con 28 idiomas de alfabeto latino (identicos) y vietnamita (deteriorado con la cabeza activa) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`); tamano de repo 28,4 GB, peso del checkpoint 14,2 GB |

## Arquitectura y entrenamiento

El checkpoint no se entrena desde cero: es una cuantizacion de un modelo ya entrenado. Hereda la arquitectura del modelo base, un Mixture of Experts de la familia Gemma 4 con 26.000 millones de parametros totales y unos 4.000 millones activos por token. Los 115 tensores de proyeccion de atencion y 90 matrices de capas densas se almacenan en 4 bits affine con group size 64, redondeados con oQe (clipping ponderado por importancia y refit por minimos cuadrados) sobre datos de calibracion de chat, codigo, razonamiento, tool calls y varios idiomas, procedentes del archivo `oqe_calibration_data.json` de oMLX 0.7.3rc1. El resto de tensores esta en 4 bits salvo routers y otros que la config lista a 8 bits.

Además, el autor añade una lista de 162.489 de los 262.144 tokens de salida con texto en letras latinas comunes, dejando fuera algunos caracteres latinos raros (vocales vietnamitas con dos marcas, schwa azerí, letras con punto para sánscrito, árabe y hebreo). Lesto usa esta lista por defecto en este checkpoint para puntuar solo esos tokens, lo que reduce la memoria leída por token en la decodificacion. La tabla completa sigue presente y se usa para leer la entrada. No se describen datos de entrenamiento propio del autor (por ejemplo tokens adicionales o RLHF/DPO), puesto que el proceso es solo de cuantizacion.

## Capacidades

- Generacion de texto conversacional, razonamiento y codigo (heredados del modelo base `gemma-4-26B-A4B-it`).
- Soporte de tool calling y function calling, verificado por el uso de datos de calibracion con llamadas a herramientas; no hay pruebas de calidad específicas en la model card.
- Compatible con agentes y razonamiento multi-paso según el modelo base; el checkpoint no documenta casos propios.
- Multilingue: la cabeza de salida filtra a alfabeto latino común y la model card documenta respuestas identicas en 28 idiomas de alfabeto latino (italiano, frances, espanol, portugues, catalan, rumano, aleman, neerlandes, sueco, danes, noruego, finés, polaco, checo, eslovaco, esloveno, croata, hungaro, estonio, leton, lituano, maltés, irlandes, gales, islandes, albanes, turco, entre otros), y dañadas en vietnamita con la cabeza activa.
- Cabeza de salida latina especial: util en Lesto, desactivable con `LESTO_LATIN_HEAD_OFF=1`.
- Decodificacion especulativa con el drafter estandar de Lesto: los 210 replies del benchmark con drafter son byte-identicos a los de decodificacion normal.
- No documenta capacidades de vision ni audio en este checkpoint, pese a existir una variante de texto; el nombre del repo indica "text".

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 14,2 GB de pesos y funciona en un M4 Pro de 64 GB con Lesto, aportando 93,4 tok/s a 1k tokens de contexto y 82,1 tok/s a 16k; util para chats privados sin salida a la nube.
- Generacion de codigo en flujo local: con prompts de hasta 16k tokens y tool calling heredado del modelo base, puede integrarse en un editor o script de Lesto para autocompletar y revisar codigo en una maquina Apple silicon.
- Escritura en idiomas latinos (espanol, italiano, frances, portugues, aleman, etc.): pruebas con 28 idiomas de alfabeto latino no muestran diferencias con la cabeza activada, y 40 replies largos en ingles e italiano fueron identicos, por lo que es adecuado para generacion local en estos idiomas.
- Razonamiento con contexto largo: el benchmark con prompts de 1k, 8k y 16k muestra que la latencia del primer token sube de 1,09 s a 18,01 s, pero la decodificacion se mantiene por encima de 80 tok/s; util en tareas de resumen o analisis de documentos largos en local.
- Calibracion o test de cuantizaciones: por su publicacion de KL a 0,140 frente al modelo original y comparacion directa con `mlx-community` 4-bit y 8-bit, sirve como referencia para evaluar otras cuantizaciones con el mismo pipeline de Lesto.
- Despliegue en entorno con memoria limitada: 14,2 GB de pesos 4-bit permiten cargar el MoE de 26B en Macs de 32-64 GB, lo que posibilita pruebas de inferencia de un modelo de este tamano sin GPUs de datacenter.

## Benchmarks y rendimiento

Tabla de fidelidad a la distribucion del modelo original, KL de la distribucion del siguiente token (top 10) sobre 200 prompts, menor es mejor, todos ejecutados con Lesto:

| Checkpoint | KL frente al modelo fuente |
|---|---:|
| `mlx-community` 4-bit | 0.308 |
| Este checkpoint | 0.140 |
| `mlx-community` 8-bit | 0.023 |

Este checkpoint mejora el 4-bit estandar en 157 de 200 prompts, con una reduccion media de 0,169 (intervalo del 95 %: 0,106-0,239). El autor advierte que el KL no indica como se leen las respuestas.

Tabla de velocidad con Lesto 0.33.0, 70 conversaciones en ingles e italiano de tres turnos, prompts de 1k, 8k y 16k tokens, greedy, un usuario, M4 Pro 20 cores de GPU y 64 GB, macOS 26.7.2, medida el 2026-12-27:

| Configuracion | Decode tok/s, 1k / 8k / 16k | Primer texto s, 1k / 8k / 16k |
|---|---:|---:|
| Este checkpoint, plano | 93.4 / 86.7 / 82.1 | 1.09 / 9.22 / 18.01 |
| Este checkpoint + drafter estandar | 122.9 / 111.6 / 99.5 | 1.09 / 9.25 / 18.04 |
| `mlx-community` 4-bit, plano | 87.7 / 81.9 / 77.9 | 1.10 / 9.25 / 17.99 |
| `mlx-community` 4-bit + drafter estandar | 115.3 / 103.2 / 91.1 | 1.10 / 9.31 / 18.01 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: 14,2 GB de pesos en 4-bit, mas overhead de contexto y KV cache; en practica el autor lo ejecuta en un M4 Pro con 64 GB.
- GPUs recomendadas: el checkpoint esta empaquetado en MLX, por lo que el destino es Apple silicon (series M). No se documentan GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs con Apple silicon con al menos 16-24 GB de memoria unificada segun el contexto; no hay datos de modelos concretos.
- Opciones de despliegue: Lesto 0.33.0 o superior (el autor indica que otros motores MLX compatibles con Gemma 4 pueden cargar los pesos); no se ha probado en vLLM, llama.cpp, Ollama ni TGI, y la model card indica que otras engines no usan la lista de tokens latinos.
- Latencia y throughput: 93,4 tok/s a 1k, 86,7 a 8k y 82,1 a 16k sin drafter en el M4 Pro indicado; primer token de 1,09 s (1k), 9,22 s (8k) y 18,01 s (16k). Las respuestas con drafter son byte-identicas a las planas.
- No se midio con varios usuarios concurrentes.

## Comparativa con modelos similares

| Checkpoint | Cuantizacion | KL al modelo fuente | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Este (Lesto 26B-A4B 4-bit) | 4-bit MLX affine + cabeza latina | 0.140 | Apache 2.0 | Hugging Face, optimizado para Lesto |
| `mlx-community` 4-bit | 4-bit MLX estandar | 0.308 | Apache 2.0 (segun metadatos) | Hugging Face, cualquier motor MLX |
| `mlx-community` 8-bit | 8-bit MLX | 0.023 | Apache 2.0 (segun metadatos) | Hugging Face, mas memoria |

La alternativa de 8 bits es mas fiel al modelo fuente pero requiere mas memoria que la version 4 bits. Otros formatos (GGUF, safetensors para GPU NVIDIA) no se comparan en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion con perdida: las respuestas no son identicas palabra por palabra a las del modelo fuente; la KL de 0,140 es mejor que el 4-bit estandar pero peor que el 8-bit (0,023).
- Cabeza de salida latina: limita la generacion a 162.489 tokens de los 262.144. En vietnamita se daña; en otros alfabetos (ruso, chino, arabe, griego) devuelve transliteraciones en latin; los emoji pueden convertirse en palabras o en otros emoji. Hay que desactivarla con `LESTO_LATIN_HEAD_OFF=1` para idiomas fuera del alfabeto latino.
- Letras latinas excluidas: vocales vietnamitas con dos marcas, la schwa azeri y letras con punto del sanscrito, arabe y hebreo pueden escribirse mal incluso en respuestas en ingles o italiano.
- Codigo, tool calling y razonamiento: no se publican metricas especificas de este checkpoint; solo las del modelo base no estaban disponibles en la informacion.
- Riesgo de alucinacion: no medido especificamente; cualquier cuantizacion 4-bit puede ampliarlo respecto al modelo fuente.
- Licencia Apache 2.0 declarada, sin restriccion comercial aparente; conviene revisar la licencia del modelo base Gemma 4, cuya marca es de Google LLC y cuyo proyecto Lesto no esta afiliado a Google.
- Velocidad: la mejora frente al 4-bit estandar procede de la cabeza latina, usable solo en Lesto; en otros motores no debe esperarse ganancia de velocidad. La fidelidad medida tambien es exclusiva de Lesto.
- Sin mediciones con varios usuarios concurrentes ni con prompts de mas de 16k tokens.
- El checkpoint no documenta idiomas soportados en metadatos; las pruebas de idiomas son sobre la cabeza de salida, no sobre la calidad de escritura del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/xpressionist/lesto-gemma-4-26b-a4b-text-4bit
- Repositorio de Lesto: https://github.com/fedeandri/lesto
- Pagina del proyecto Lesto: https://lestoengine.com/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Documentacion de benchmark de Lesto: `docs/benchmark.md` dentro del repositorio de Lesto
