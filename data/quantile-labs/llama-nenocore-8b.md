# quantile-labs/Llama-NenoCore-8B

## Resumen

Llama-NenoCore-8B es un modelo ajustado de 8.000 millones de parametros desarrollado por Quantile Labs, orientado a generacion de texto y traduccion entre suajili (kiswahili) e ingles. Parte del modelo Lugha-Models/Lugha-Llama-8B-wura y de meta-llama/Llama-3.1-8B-Instruct, a los que anade 5.000 tokens suajili al vocabulario, pasando de 128.256 a 133.256 tokens sin modificar los identificadores ni los embeddings originales.

El problema que aborda es el coste de tokenizacion del suajili: en el modelo base una palabra suajili consume unos 2,46 tokens frente a 1,56 de NenoCore, lo que multiplica los pasos de decodificacion, el coste de servicio y el espacio de contexto ocupado. Segun la model card, la escritura en suajili es un 75 % mas rapida en Apple M4 con cuantizacion Q4_K_M.

Su relevancia actual radica en que ofrece el mismo tamanio de 8B con soporte de contexto declarado de 131.072 tokens y compatibilidad directa con Transformers, llama.cpp, LM Studio y pilas compatibles con la API de OpenAI, permitiendo despliegues locales en swahili e ingles sin tratamiento especial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama, 32 capas, 8B parametros |
| Parametros totales | 8B (segun model card; el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens declarados; evaluado en prompts cortos |
| Tipos de cuantizacion | BF16 safetensors y GGUF Q4_K_M (arquivo de 4,9 GB) |
| Idiomas soportados | Suajili (sw) e ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License y Acceptable Use Policy) |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

Arquitectura transformer de tipo Llama con 8.000 millones de parametros y 32 capas, heredada de Lugha-Models/Lugha-Llama-8B-wura y meta-llama/Llama-3.1-8B-Instruct. La modificacion principal es la ampliacion del vocabulario con 5.000 tokens especificos de suajili, manteniendo intactos los tokens preexistentes (identificadores y embeddings). Segun la model card, tres de cada cuatro usos de los nuevos tokens corresponden a palabras completas, y el texto en ingles no se alarga.

El ajuste se realizo sobre datos de google/smol, openai/gsm8k y databricks/databricks-dolly-15k. Se evaluan metricas chRF++, COMET y exactitud. Los experimentos se comparan con el modelo adaptado de origen en las mismas frases, con intervalos de confianza bootstrap del 95 % (5.000 rondas), decodificacion greedy y hasta 256 tokens nuevos. Los pesos publicados corresponden a la semilla 2 de tres semillas de entrenamiento, que difieren dentro del ruido. No se especifica el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en suajili e ingles.
- Traduccion bidireccional ingles–suajili con mejoras medidas en chRF++ (FLORES y NTREX-128).
- Razonamiento matematico basico: evaluado en AfriMGSM, con mejora de +7,6 puntos en suajili.
- Inferencia de lenguaje natural: evaluado en AfriXNLI (suajili) y AfriMMLU (suajili).
- Tokenizacion eficiente del suajili (1,56 tokens por palabra en FLORES devtest).
- Compatibilidad con plantillas de chat y generacion con `apply_chat_template`.
- Despliegue via Transformers, llama.cpp, LM Studio y pilas OpenAI-compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion local ingles–suajili: el modelo reduce de 2,46 a 1,56 tokens por palabra, lo que abarata las llamadas de traduccion en entornos con presupuesto de latencia ajustado.
- Atencion al cliente en suajili: el contexto declarado de 131.072 tokens permite mantener conversaciones largas, aunque la model card indica evaluacion solo en prompts cortos.
- Despliegue offline en portatiles o equipos de escritorio: el archivo Q4_K_M de 4,9 GB funciona con unos 6 GB de memoria, adecuado para Apple M4 u otras maquinas sin GPU dedicada.
- Generacion de contenido editorial en suajili: la reduccion de respuestas truncadas (2,8 % frente a 6,4 % en 393 prompts retenidos) mejora la fiabilidad de listas y respuestas largas.
- Razonamiento matematico asistido en contextos educativos suajili: mejora de +7,6 puntos en AfriMGSM suajili frente al modelo adaptado.
- Servicios de API compatibles con OpenAI: al exponerse mediante `llama-server` o Transformers con formato de chat, se integra en pipelines existentes sin cambios de cliente.
- Investigacion sobre tokenizacion de lenguas africanas: el vocabulario ampliado y los scripts de evaluacion (chrf) sirven de base para reproducir experimentos de eficiencia linguistica.

## Benchmarks y rendimiento

Comparativa frente al modelo adaptado de origen (Lugha-Llama-8B-wura), en BF16, segun la model card:

| Metrica | Adaptado de origen | Llama-NenoCore-8B | Cambio |
|---|---|---|---|
| Tokens suajili por palabra (FLORES devtest) | 2,46 | 1,56 | –0,90 |
| Velocidad de escritura en suajili (M4, Q4_K_M) | 4,8 palabras/s | 8,4 palabras/s | +75 % |
| chrF++ ingles → suajili (FLORES devtest) | 51,65 | 53,87 | +2,22 |
| chrF++ suajili → ingles (FLORES devtest) | 59,16 | 61,02 | +1,86 |
| chrF++ ingles → suajili (NTREX-128) | — | — | +1,36 |
| chrF++ suajili → ingles (NTREX-128) | — | — | +1,63 |
| Exactitud AfriMGSM suajili | 47,6 | 55,2 | +7,6 |
| Exactitud AfriXNLI suajili | 34 (efecto de formato de respuesta) | — | +9,2 |
| Exactitud AfriMMLU suajili | — | — | –1,6 |
| Exactitud AfriMGSM ingles | — | — | +2,0 |
| Respuestas truncadas en chat (393 prompts) | 6,4 % | 2,8 % | –3,6 pp |

Los intervalos de confianza del 95 % por bootstrap se reportan en la model card para cada diferencia (por ejemplo, +2,22 [ +1,72, +2,73 ] en ingles → suajili FLORES). Los resultados de AfriXNLI deben leerse con cautela por el efecto de formato de respuesta senalado por el autor.

## Requisitos de hardware

- Inferencia local con Q4_K_M: unos 6 GB de memoria total segun la model card.
- El archivo GGUF Q4_K_M mide 4,9 GB, compatible con Apple M4 y otros equipos con 6-8 GB de memoria unificada.
- Pesos BF16 completos: 21,1 GB de repositorio, lo que requiere GPU con al menos ~16-24 GB de VRAM para cargar el modelo en bf16 (valor estimado a partir del tamanio del repositorio, no publicado por el autor).
- GPU recomendadas: la model card no indica GPU concretas; por tamanio, cabria en A100, H100 o RTX 4090 con cuantizacion, y con Q4 en consumer GPUs de 8 GB o mas.
- Opciones de despliegue documentadas: Transformers, llama.cpp (`llama-server`), LM Studio y pilas OpenAI-compatibles.
- Atencion: en llama.cpp debe fijarse `-c` explicitamente; de lo contrario `llama-server` reserva memoria para toda la ventana declarada de 131.072 tokens.
- Latencia y throughput publicados: 8,4 palabras/s en suajili en Apple M4 con Q4_K_M frente a 4,8 palabras/s del modelo adaptado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-NenoCore-8B | 8B | 131.072 declarados | sw, en | llama3.1 | Hugging Face (BF16 y GGUF Q4_K_M) |
| Lugha-Llama-8B-wura | 8B | no disponible | sw, en | no disponible en la informacion | Hugging Face (modelo base) |
| Llama-3.1-8B-Instruct | 8B | 131.072 | multilingue | llama3.1 | Hugging Face (modelo base) |

NenoCore mejora al modelo adaptado de origen en traduccion (chRF++ +2,22 en ingles → suajili), tokenizacion (1,56 frente a 2,46 tokens por palabra) y velocidad de escritura (+75 %), con un ligeramiento en AfriMMLU suajili (–1,6). Frente a Llama-3.1-8B-Instruct, comparte el mismo arquitectura y contexto pero anade vocabulario y ajuste para suajili; no hay benchmark directo entre ambos en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion se realizo en prompts cortos, aunque el contexto declarado sea de 131.072 tokens; no se ha validado el rendimiento en ventanas largas.
- En AfriMMLU suajili la variacion es negativa (–1,6 puntos); en AfriXNLI la mejora (+9,2) puede estar afectada por un efecto de formato de respuesta, segun el propio autor.
- No se documentan sesgos especificos; al ser entrenado sobre datos fundamentalmente en ingles y suajili, el rendimiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 8B; la model card recomienda revision humana para usos de alto riesgo (medico, legal, financiero o seguridad critica).
- La licencia llama3.1 impone la politica de uso aceptable de Llama 3.1; debe verificarse el cumplimiento antes de uso comercial.
- En llama.cpp es necesario fijar el contexto (`-c`) para evitar reservas de memoria excesivas.
- El recuento de parametros del repositorio no esta verificado; los valores de VRAM para BF16 son estimaciones derivadas del tamanio del repositorio.
- Los pesos publicados corresponden a la semilla 2 de tres; las diferencias entre semillas son pequenas pero relevantes para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Sitio del desarrollador: https://quantilelabs.com/
- Modelo base Lugha: https://huggingface.co/Lugha-Models/Lugha-Llama-8B-wura
- Modelo base Llama 3.1: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Politica de uso aceptable de Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Articulo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2504.06536
