# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una version cuantizada de Mistral-7B-v0.3 de Mistral AI, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole). El modelo no introduce cambios en la arquitectura ni en los pesos de entrenamiento: se trata de un checkpoint derivado en el que las capas de atencion y MLP se almacenan como tiles nativos de Tensix en formato block-floating-point (`bfloat4_b` y `bfloat8_b`), mientras el resto de tensores permanece en BF16.

La relevancia de esta ficha radica en que permite ejecutar un transformer de 7B parametros en hardware de Tenstorrent con cuantizacion de 4 y 8 bits aplicada directamente en el formato de bloque que consumen los nucleos Tensix, evitando la conversion en tiempo de ejecucion. El repositorio incluye dos carpetas independientes (`bfp4-packed/` y `bfp8-packed/`) con metricas de divergencia KL frente a BF16 y resultados medidos de throughput y consumo energetico en Blackhole p300c.

El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc., y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-v0.3), pesos cuantizados a tiles Tensix |
| Parametros totales | 7,24 mil millones (heredados de Mistral-7B-v0.3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 32.768 tokens) |
| Tipos de cuantizacion | `bfloat4_b` (atencion y MLP, resto BF16) y `bfloat8_b` (atencion y MLP, resto BF16); block-floating-point en tiles Tensix |
| Idiomas soportados | No disponibles en la model card; la evaluacion KL cubre 8.184 posiciones de texto plano en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repositorio | 11,9 GB |
| Tamano empaquetado por carpeta | 4,466 GB (`bfp4-packed/`), 7,956 GB (`bfp8-packed/`) |
| Divergencia KL media a BF16 | 0,01882 (`bfp4-packed/`), 0,00040 (`bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso de 7,24 mil millones de parametros con atencion con ventana deslizante y RoPE, entrenado por Mistral AI. Este repositorio no reentrena el modelo ni modifica su estructura; el trabajo de Xylolabs consiste en una cuantizacion post-entrenamiento orientada a hardware, aplicada exclusivamente a las matrices de atencion y MLP mediante el esquema block-floating-point de Tensix en dos precisiones (`bfloat4_b` y `bfloat8_b`). El resto de tensores (embeddings, normalizaciones, cabezas) se conserva en BF16.

La innovacion tecnica principal es el empaquetado de pesos en tiles nativos de Tensix, de modo que el runtime (`tensix-runner` o `ttnn`) los carga sin reordenaciones ni dequantizacion previa. La model card reporta que las capas 0, 16 y 31 alcanzan un PCC >= 0,999990 frente a la referencia y que la decodificacion greedy coincide con Transformers en 32 de 32 filas evaluadas. La divergencia KL se midio sobre 8.184 posiciones de texto plano en ingles y coreano, con valores de 0,01882 para 4 bits y 0,00040 para 8 bits, lo que cuantifica la perdida de fidelidad de cada formato.

## Capacidades

- Generacion de texto autoregresiva en ingles y, segun la evaluacion reportada, tambien en coreano.
- Razonamiento basico, generacion de codigo, matematicas y tareas de conocimiento general, heredadas de Mistral-7B-v0.3 (sin evaluacion especifica publicada en esta ficha).
- Ejecucion en aceleradores Tenstorrent Blackhole (probado en p300c, TT-QuietBox 2) y, por arquitectura Tensix, potencialmente Wormhole (no verificado en la model card).
- Soporte de decodificacion greedy determinista verificada frente a Transformers (32/32 coincidencias).
- Decodificacion trazada (traced decode) en el runtime de Tenstorrent; MTP (multi-token prediction) desactivado en las mediciones.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.

## Casos de uso

- Inferencia de bajo consumo en edge con Tenstorrent Blackhole: el formato `bfp4-packed/` en un solo chip p300c consume 86,4 W y entrega 89,21 tok/s sostenidos, lo que lo hace adecuado para despliegues con restricciones termicas o de energia donde una GPU no es viable.
- Servicio de chat o generacion de texto en local con un TT-QuietBox 2: con 2 chips en TP2 el modelo alcanza 133,35 tok/s sostenidos con 151,3 W, suficiente para atender peticiones interactivas de un usuario o un pequeno grupo.
- Escalado horizontal en configuracion de 4 chips TP4: 134,58 tok/s sostenidos con 227,7 W permite servir cargas concurrentes manteniendo el modelo en un nodo Tensix sin depender de GPUs.
- Evaluacion de precision y fidelidad de cuantizacion: las metricas KL y PCC publicadas permiten usar este repositorio como referencia para comparar esquemas block-floating-point frente a cuantizacion tradicional (GPTQ, AWQ) en tareas de texto en ingles y coreano.
- Prototipado de pipelines de inferencia sobre `tt-metal` y `ttnn`: el modelo sirve como banco de pruebas para desarrolladores que integran `tensix-runner` o `tt-forge` en sus flujos, con la ventaja de disponer de dos niveles de precision intercambiables.
- Despliegue en entornos con requisitos de memoria estrictos: la carpeta `bfp4-packed/` ocupa 4,466 GB empaquetados, lo que permite cargar el modelo completo en dispositivos con menos de 8 GB de memoria dedicada, algo inviable con el checkpoint BF16 original (aproximadamente 14,5 GB).
- Investigacion sobre decodificacion especulativa y MTP en hardware Tensix: la model card indica que las mediciones se hicieron con MTP desactivado, por lo que el repositorio es un punto de partida para medir el impacto de activarlo.
- Generacion de texto en coreano e ingles: la evaluacion KL cubre explicitamente ambos idiomas, lo que respalda su uso en aplicaciones bilingues en esos dos idiomas, aunque no se documentan otros.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.008,45 | 80,51 | 70,43 | 89,21 | 86,4 | 0,969 |
| `bfp4-packed/` | 2 | 5.715,76 | 125,72 | 107,63 | 133,35 | 151,3 | 1,135 |
| `bfp4-packed/` | 4 | 8.946,90 | 125,83 | 111,72 | 134,58 | 227,7 | 1,692 |
| `bfp8-packed/` | 1 | 3.721,26 | 53,23 | 49,45 | 57,57 | 78,7 | 1,367 |

Metricas de fidelidad frente a BF16:

| Carpeta | Formato atencion/MLP | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` | 4,466 | 0,01882 |
| `bfp8-packed/` | `bfloat8_b` | 7,956 | 0,00040 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas de calidad son la divergencia KL y la coincidencia greedy 32/32 con Transformers.

## Requisitos de hardware

- VRAM/memoria dedicada estimada: 4,466 GB para `bfp4-packed/` y 7,956 GB para `bfp8-packed/`, segun los tamanos empaquetados publicados. El modelo no esta pensado para GPU convencional, sino para aceleradores Tenstorrent.
- GPU recomendadas: no aplica; el formato de pesos es especifico de tiles Tensix y no se puede cargar directamente en CUDA. Para unpack a BF16 se puede usar `python -m tensix_bfp.packed unpack` y entonces el modelo pesa aproximadamente 14,5 GB en BF16, ejecutable en GPUs con 16 GB o mas (por ejemplo RTX 4090, A100 40 GB, H100).
- Cabe en consumer GPU: no en su formato nativo Tensix. Tras desempaquetar a BF16, si cabe en una RTX 4090 (24 GB) o RTX 4080 (16 GB) con margen justo en esta ultima.
- Opciones de despliegue: `tensix-runner` (commit `ce67aea` o posterior) sobre Tenstorrent Blackhole; `ttnn` 0.83.0; `tt-forge`; y `tensix-bfp-gptq` para desempaquetar tiles a BF16. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en Blackhole p300c con 1 chip, 89,21 tok/s sostenidos en `bfp4-packed/` y 57,57 tok/s en `bfp8-packed/`; con 2 chips en TP2, 133,35 tok/s; con 4 chips en TP4, 134,58 tok/s. El prefill pp512 alcanza 4.008,45 tok/s (1 chip, bfp4) y 8.946,90 tok/s (4 chips, bfp4).
- Consumo: 86,4 W (1 chip, bfp4), 151,3 W (2 chips), 227,7 W (4 chips), 78,7 W (1 chip, bfp8). Eficiencia energetica de 0,969 J/tok en el mejor caso (1 chip, bfp4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix (este) | 7,24B | No disponible en la ficha (base: 32.768) | Tiles Tensix `bfloat4_b`/`bfloat8_b`, Blackhole | Apache 2.0 | Hugging Face, 96 descargas |
| mistralai/Mistral-7B-v0.3 | 7,24B | 32.768 tokens | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, modelo base |
| Mistral-7B-Instruct-v0.3 | 7,24B | 32.768 tokens | safetensors BF16, GPU/CPU | Apache 2.0 | Hugging Face, version instruida |
| Mistral-7B-v0.3 cuantizado a GPTQ/AWQ (comunidad) | 7,24B | 32.768 tokens | safetensors 4/8 bits, GPU CUDA | Apache 2.0 | Multiples repositorios comunitarios |

La diferencia principal frente a las alternativas es el backend de ejecucion: este checkpoint solo es directamente utilizable en hardware Tenstorrent, mientras que el modelo base y sus cuantizaciones comunitarias se ejecutan en GPU. En calidad, la KL de 0,01882 en 4 bits es competitiva con esquemas de cuantizacion post-entrenamiento habituales, aunque no se ofrecen comparaciones directas con GPTQ o AWQ en la model card.

## Limitaciones y advertencias

- El checkpoint esta empaquetado en tiles Tensix y no es cargable directamente en CUDA, ROCm ni CPU; requiere `tensix-runner` o desempaquetado previo a BF16.
- La cuantizacion a `bfloat4_b` introduce una divergencia KL media de 0,01882 frente a BF16, lo que puede degradar tareas sensibles a precision (matematicas, codigo, recuperacion factual) en comparacion con el modelo original.
- No se han publicado evaluaciones en benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada; la unica validacion de calidad es la KL y la coincidencia greedy 32/32.
- La evaluacion linguistica se limita a ingles y coreano (8.184 posiciones); no hay datos sobre otros idiomas, incluido el espanol.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking; estas capacidades dependen de si el modelo base las ofrece y de como se integren en el runtime, pero no estan verificadas aqui.
- Riesgo de alucinacion heredado de Mistral-7B-v0.3, no mitigado por la cuantizacion.
- Licencia Apache 2.0 con obligaciones de atribucion; el archivo `NOTICE` documenta los cambios respecto al modelo base. Es obligatorio citar `mistralai/Mistral-7B-v0.3`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Las mediciones de rendimiento se realizaron con MTP desactivado y batch 1; el throughput con lotes mayores o MTP activado no esta documentado.
- El modelo tiene 96 descargas y 0 likes en el momento de la ficha, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se especifica la longitud de contexto efectiva tras la cuantizacion; se asume la del modelo base (32.768 tokens) pero no esta confirmada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion y desempaquetado `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): `BENCHMARKS.md` dentro del repositorio
- Logotipo y recursos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
