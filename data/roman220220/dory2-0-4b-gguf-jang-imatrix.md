# roman220220/Dory2.0-4B-GGUF-jang-imatrix

## Resumen

Dory2.0-4B-GGUF-jang-imatrix es un paquete de cuantizaciones GGUF de tipo imatrix del modelo Dory 2.0 4B de NVIDIA Labs, una version cuantizada del original en BF16 (nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16). La peculiaridad del modelo base es que se trata de una arquitectura "looped": un bloque compartido de 24 capas se ejecuta entre una y cuatro veces por token, de modo que aumentando los bucles se obtiene mejor calidad y razonamiento mas corto con los mismos pesos. NVIDIA solo distribuye el GGUF en BF16 (8,2 GB), y este repositorio de roman220220 aporta builds mas pequenos con matriz de importancia (imatrix) para consumidores con menos memoria.

El peso completo declarado en los metadatos del Hub es de 4.116.202.816 parametros y el tamano del repositorio es de 15,7 GB. El repositorio incluye cinco archivos: Q8_0 (4,57 GB), Q6_K-jang (4,15 GB), Q4_K-jang (3,81 GB), Q4_K-small (3,18 GB) y la matriz de importancia (8 MB). No es un modelo nuevo entrenado, sino una re-cuantizacion del base de NVIDIA con licencia OpenMDW 1.1.

Es relevante porque permite ejecutar un modelo de 4B de NVIDIA en hardware modesto antes de que el soporte de Dory 2.0 este integrado en las versiones estables de llama.cpp, aunque por ahora depende de una rama concreta de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer: bloque compartido de 24 capas ejecutado de 1 a 4 veces por token; embeddings, salida, condicionamiento del bucle, state update y gates de la regla delta (delta rule) |
| Parametros totales | 4.116.202.816 (4,12B) |
| Parametros activos | no disponible (no es MoE; el coste activo depende del numero de bucles) |
| Longitud de contexto | 32768 tokens (valor sugerido en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K (MLP; atencion en Q8_0), Q4_K (MLP; down en Q5_K, atencion en Q8_0), Q4_K-small (atencion en Q5_K); embeddings y salida en Q8_0; BF16 en capas de control |
| Idiomas soportados | en (solo ingles) |
| Licencia | openmdw-1.1 (OpenMDW License Agreement v1.1) |
| Formato de pesos | GGUF (llama.cpp); MLX disponible en otro repositorio (Dory2.0-4B-gptq-mlx-jang) |

## Arquitectura y entrenamiento

Arquitectura "looped": un bloque compartido de 24 capas se travesa entre una y cuatro veces por token, configurable via `dory2.num_loops` (1 a 4; el valor por defecto en los archivos es 4). Segun NVIDIA, mas bucles mejoran la calidad de la respuesta y reducen la longitud del razonamiento con los mismos pesos. Las capas de condicionamiento del bucle, la actualizacion de estado y las puertas de la regla delta (delta rule) permanecen en BF16 por ser pequenas y atravesadas en cada bucle.

No se dispone en la informacion proporcionada de detalles sobre el conjunto de datos de entrenamiento (numero de tokens, composicion, RLHF/DPO) del modelo base. Lo que si se documenta es el proceso de cuantizacion: se aplico `llama-quantize` sobre el BF16 GGUF de NVIDIA usando una matriz de importancia calculada con `llama-imatrix` sobre 262 x 512 tokens de texto general y codigo Python en fragmentos alternos de 4 KB, a cuatro bucles. Las estadisticas del bloque compartido se suman a lo largo de todos sus bucles. Se indica que `llama-imatrix` en esa rama falla con este modelo y que se aplico un parche de tres lineas (`imatrix-null-src.patch`) solo necesario para generar la matriz.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento de tipo "chain of thought" extenso: el modelo razona entre 1.000 y 3.000 tokens antes de responder, incluso en preguntas sencillas.
- Tool calling / function calling: se comprobo que los cuatro archivos cuantizados realizan correctamente una llamada a herramienta tanto con 2 como con 4 bucles.
- Ajuste del numero de bucles (`dory2.num_loops`, 1-4) para intercambiar calidad y longitud de razonamiento: NVIDIA recomienda 2 por defecto y 4 para trabajo agentico.
- Capacidad multilingue: solo ingles.
- No se documentan capacidades de vision, audio ni otras modalidades distintas del texto.

## Casos de uso

- Generacion de codigo asistida en local: el modelo se ha evaluado sobre codigo Python de la biblioteca estandar (perplejidad y divergencia KL), y su soporte de tool calling lo hace utilizable en flujos de asistencia de codigo que llaman a herramientas o functions.
- Agentes locales con razonamiento multi-paso: configurando `dory2.num_loops=4` (recomendado por NVIDIA para tareas agenticas) se obtiene mas calidad de razonamiento, a costa de velocidad (25 frente a 39 tokens/s en Q4_K-jang sobre DGX Spark).
- Despliegue en portatiles o estaciones modestas: con `Q4_K-small` (3,18 GB) cabe en GPU de consumo con 4-6 GB de VRAM y permite servir una API compatible con OpenAI mediante la pila LLMTray/IPSupport o llama.cpp con el servidor integrado.
- Inferencia privada en Mac: el repositorio enlaza un build MLX (`Dory2.0-4B-gptq-mlx-jang`) para Apple Silicon, util para entornos donde no se pueden enviar datos a la nube.
- Experimentacion en investigacion sobre modelos "looped": permite variar el numero de bucles (1-4) para estudiar el efecto del compute adaptativo en un mismo esqueleto de pesos.
- Chat con contexto largo: la ventana de 32.768 tokens configurada en el ejemplo de `llama-server` permite conversaciones multi-turno extensas, siempre que se reserve espacio para el razonamiento previo a la respuesta final.
- Evaluacion comparativa de cuantizaciones: la matriz de importancia (8 MB) y los archivos cuantizados sirven para reproducir medidas de perplejidad, KL y coincidencia de top token frente al BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los resultados de NVIDIA corresponden al BF16 y no se han ejecutado benchmarks sobre los archivos cuantizados. Si se documentan mediciones de calidad frente al BF16 GGUF mediante `llama-perplexity --kl-divergence` sobre 20 x 1.024 tokens de wikitext-2 test y de codigo de la biblioteca estandar de Python:

| Archivo | Bucles | Cambio de PPL texto / codigo | KL texto / codigo | Top token identico texto / codigo |
|---|---|---|---|---|
| Q8_0 | 4 | +0,4 % / +0,1 % | 0,0012 / 0,0007 | 98,3 % / 99,1 % |
| Q8_0 | 2 | +0,3 % / +0,1 % | 0,0011 / 0,0007 | 98,3 % / 99,0 % |
| Q6_K-jang | 4 | +0,3 % / +0,0 % | 0,0020 / 0,0013 | 97,7 % / 98,8 % |
| Q6_K-jang | 2 | +0,3 % / -0,0 % | 0,0021 / 0,0012 | 97,5 % / 98,9 % |
| Q4_K-jang | 4 | +0,6 % / +0,3 % | 0,0118 / 0,0061 | 94,9 % / 97,4 % |
| Q4_K-jang | 2 | +0,4 % / +0,2 % | 0,0111 / 0,0060 | 95,1 % / 97,3 % |
| Q4_K-small | 4 | +0,9 % / +0,6 % | 0,0207 / 0,0106 | 93,2 % / 96,8 % |
| Q4_K-small | 2 | +0,8 % / +0,6 % | 0,0209 / 0,0107 | 93,4 % / 96,7 % |

Velocidad medida en una NVIDIA DGX Spark (una peticion, tokens por segundo):

| Bucles | Q8_0 | Q6_K-jang | Q4_K-jang | Q4_K-small |
|---|---|---|---|---|
| 2 | 35 | 36 | 39 | 45 |
| 4 | 22 | 23 | 25 | 30 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,2 GB (`Q4_K-small`) y 4,6 GB (`Q8_0`) para los pesos; hay que anadir la KV cache y el overhead de llama.cpp. Con `-c 32768` y `-fa` activado, el consumo total sera notablemente superior a los pesos, aunque no se da cifra en la informacion disponible.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM permite ejecutar comodamente los archivos Q4 y Q6; NVIDIA DGX Spark es la unica plataforma con velocidad publicada (22-45 tokens/s segun archivo y bucles).
- GPU de consumo: `Q4_K-small` (3,18 GB) y `Q4_K-jang` (3,81 GB) caben con holgura en GPUs de 8 GB (RTX 3060, RTX 4060, RTX 4090) y son las opciones razonables para portatiles con 6-8 GB.
- Opciones de despliegue: llama.cpp (servidor `llama-server`), pero requiere la rama `nemotron-academia` de shan18/llama.cpp en la revision `c7a2009584dce855eb7dece379010e89f1ceb521`. Las versiones estables de llama.cpp, Ollama y LLMTray para Windows no pueden cargar estos archivos hasta que se fusione la PR #32766 de ggml-org/llama.cpp. En Mac existe la alternativa MLX indicada en el README.
- Latencia y throughput: segun la tabla anterior, entre 22 y 45 tokens/s en DGX Spark, con penalizacion de aproximadamente 1,5-1,6x al pasar de 2 a 4 bucles. No hay mediciones para GPU de consumo ni para CPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roman220220/Dory2.0-4B-GGUF-jang-imatrix | 4,12B (looped, 1-4 pasadas) | 32768 tokens | Medidas de PPL y KL frente a BF16; tool calling correcto en los 4 archivos | openmdw-1.1 | GGUF (requiere rama especifica de llama.cpp); MLX aparte |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 / -GGUF | 4,12B | no disponible | Resultados de NVIDIA en BF16 (numeros no disponibles en esta ficha) | openmdw-1.1 | BF16 en el Hub, 8,2 GB |
| roman220220/Dory2.0-4B-gptq-mlx-jang | 4,12B | no disponible | No disponible | openmdw-1.1 | MLX (Apple Silicon) |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible sobre sesgos del modelo; al estar entrenado solo en ingles y sin datos de composicion del corpus, el comportamiento fuera de ingles no esta caracterizado.
- Riesgo de alucinacion: no se documentan evaluaciones especificas; el modelo razona extensamente (1.000-3.000 tokens) antes de responder y puede emitir afirmaciones no contrastadas en ese razonamiento.
- Limitacion de contexto e idioma: solo ingles; ventana de 32768 tokens en la configuracion de ejemplo, y el razonamiento largo consume presupuesto de tokens que hay que reservar.
- Restriccion de decodificacion: se recomienda temperatura 1,0 y top-p 0,95. Con decodificacion greedy, `Q4_K-jang` repitio la respuesta final hasta alcanzar el limite de tokens en uno de cuatro prompts de prueba.
- Dependencia de software fragil: los archivos no cargan en llama.cpp estable, Ollama ni LLMTray para Windows hasta que se fusione la PR #32766; hay que compilar una rama y una revision concretas (`c7a2009584dce855eb7dece379010e89f1ceb521`).
- El bloque compartido debe mantenerse en BF16 en las capas de control; no se aconseja forzar cuantizacion adicional ahi.
- Licencia: OpenMDW 1.1, la misma que el modelo base; el README del repositorio no detalla las condiciones de uso comercial, que deben consultarse en LICENSE antes de usar en produccion.
- Descargo de responsabilidad del autor: el repositorio es una conversion de terceros, se ofrece "tal cual" y el mantenimiento corresponde a roman220220 / IPSupport LLC, no a NVIDIA.
- El repositorio ocupa 15,7 GB pese a que los archivos individuales suman menos, hay que prever el espacio de descarga completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Dory2.0-4B-GGUF-jang-imatrix
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Build MLX para Mac: https://huggingface.co/roman220220/Dory2.0-4B-gptq-mlx-jang
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp necesaria: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
