# RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon

## Resumen

HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon es una cuantización GGUF del modelo Swift-Qwen4-35B-A3B-LiberShift (de akumaburn, a su vez derivado del Swift-Qwen4-35B-A3B de UkisAI), publicada por RagingGirlAI el 27 de diciembre de 2026. El objetivo declarado es ejecutar un modelo MoE de 35.037.607.040 parámetros totales (35B-A3B: 35B totales, 3B activos) en equipos ARM64 con 32 GB de memoria, en particular dispositivos con Qualcomm Snapdragon X, usando llama.cpp (compilación b13489 o posterior).

La relevancia técnica está en la combinación de tres elementos poco habituales: una receta de cuantización generada mediante un proceso de mejora recursiva descrita por el autor como "recursive self-improvement" (RSI, sin detallar metodología), una tabla de n-gramas de 11,5 GB que se mantiene en SSD mediante `--lazy-mode on` para no consumir RAM, y un modelo borrador MTP de 1,1 GB para decodificación especulativa. El modelo base es "abliterated" (sin salvaguardas) y su autor original lo declara únicamente para investigación.

El repositorio ocupa 33,7 GB repartidos en cuatro ficheros GGUF: modelo principal Q4_K (20,5 GB), tabla de n-gramas IQ4_NL (11,5 GB), proyector de visión Q8_0 (0,6 GB) y borrador MTP Q4_K (1,1 GB). El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiquetas `qwen4`, `qwen4_moe`, `moe`), con decodificación especulativa MTP incluida |
| Parametros totales | 35.037.607.040 (35B) |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card; el contexto máximo del modelo base no está documentado) |
| Tipos de cuantizacion | Modelo principal Q4_K; tabla de n-gramas IQ4_NL; proyector de visión Q8_0; borrador MTP Q4_K. El repositorio no incluye otras cuantizaciones |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp), con fichero mmproj separado para visión |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, en la variante 35B-A3B, lo que implica 35B parámetros totales con aproximadamente 3B activos por token. La model card del repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base recibió RLHF o DPO; esa información no está disponible en la documentación proporcionada. La variante "LiberShift" es una versión "abliterated" (sin salvaguardas) del Swift-Qwen4-35B-A3B de UkisAI, publicada por akumaburn.

La cuantización se realizó mediante una receta denominada `RSI-80`, obtenida en un proceso de mejora recursiva documentado en el modelo hermano HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon: según el autor, un agente de IA construye una versión, la mide, aprende y construye la siguiente. El autor indica que este modelo recibió la receta de `RSI-80` pero no ejecutó su propio ciclo RSI, y que solo se comprobó brevemente (las mediciones completas se hicieron sobre Chiseled). El repositorio usa `imatrix`, y la model card no publica la metodología de medición, el conjunto de calibración ni el impacto cuantitativo de la cuantización.

Dos componentes adicionales alteran el funcionamiento en inferencia: una tabla de n-gramas (`--ple` en llama.cpp) de 11,5 GB que se mantiene en SSD con `--lazy-mode on`, y un borrador MTP (`--spec-type draft-mtp`) que predice los siguientes tokens para acelerar la generación. La integración con imágenes requiere el fichero `mmproj` separado.

## Capacidades

- Generación de texto conversacional en inglés y chino (pipeline declarado: `image-text-to-text`).
- Razonamiento y generación de código como modelo de la familia Qwen4 MoE, aunque la model card no detalla evaluaciones concretas en estas tareas.
- Comprensión de imágenes mediante el proyector `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,6 GB).
- Decodificación especulativa MTP: el fichero borrador de 1,1 GB permite acelerar la generación en llama.cpp.
- Uso de tabla de n-gramas externa en SSD para reducir el consumo de RAM.
- Ejecución en ARM64/Linux con Qualcomm Snapdragon X, y en cualquier otro dispositivo compatible con llama.cpp b13489 o posterior.
- Modo "uncensored"/"abliterated": el modelo no tiene salvaguardas, lo que permite respuestas sobre temas que los modelos alineados rechazan.
- Soporte de tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- **Inferencia local en portátiles Snapdragon X con 32 GB de RAM**: el diseño del repositorio está orientado a ejecutar un MoE de 35B en ARM64/Linux manteniendo la tabla de n-gramas en SSD (`--lazy-mode on`) para que no compita con el modelo principal en memoria.
- **Asistente de análisis de imágenes en el dispositivo**: el proyector `mmproj` de 0,6 GB permite describir, resumir o extraer texto de imágenes sin enviar datos a servicios en la nube, útil en entornos con requisitos de privacidad.
- **Generación de texto acelerada en hardware limitado**: la combinación de cuantización Q4_K, borrador MTP y tabla de n-gramas reduce el coste de decodificación frente a la inferencia clásica token a token.
- **Investigación sobre cuantización por agentes (RSI)**: el autor publica la receta `RSI-80` y el comando de medición, lo que permite reproducir y comparar el efecto de la cuantización sobre la calidad del modelo; sirve como caso de estudio para investigar la cuantización generada automáticamente.
- **Despliegue bilingüe inglés/chino en entornos restringidos**: el modelo cubre esos dos idiomas en un único fichero GGUF sin dependencia de APIs externas, adecuado para departamentos o instalaciones aisladas.
- **Evaluación de riesgos de modelos sin salvaguardas**: al ser "uncensored", es útil en investigación de alineamiento y red-teaming para estudiar el comportamiento de modelos sin filtros, siempre en entornos controlados por sus propios autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las mediciones completas se hicieron sobre el modelo hermano Chiseled y que este fue "comprobado brevemente", pero no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- **Memoria**: el repositorio completo ocupa 33,7 GB. Con `--lazy-mode on`, la tabla de n-gramas (11,5 GB) permanece en SSD, de modo que el modelo principal (20,5 GB) y el borrador (1,1 GB) son la carga principal en RAM. La configuración está pensada para equipos con 32 GB de memoria.
- **GPU recomendadas**: la model card no las especifica. El público objetivo son dispositivos Qualcomm Snapdragon X (ARM64, Linux) con 32 GB; por el tamaño del fichero Q4_K (20,5 GB), no cabe en GPU de consumo con menos de 24 GB de VRAM en configuración estándar (el autor no proporciona cifras de VRAM).
- **Despliegue**: llama.cpp (b13489 o posterior) con `llama-server`, y descarga vía `hf download`. No se menciona soporte de vLLM, Ollama ni TGI.
- **Comando de ejemplo del autor**: `llama-server -m HexaDragon-Swift-Qwen4-35B-A3B-LiberShift-RSI-80-Q4_K.gguf --ple ngram-HexaDragon-Qwen4-35B-A3B-IQ4_NL.gguf --mmproj mmproj-Qwen4-35B-A3B-Q8_0.gguf -md mtp-HexaDragon-Swift-Qwen4-35B-A3B-LiberShift-Q4_K.gguf --spec-type draft-mtp -c 32768 --load-mode none --lazy-mode on`.
- **Latencia y throughput**: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon | 35B totales / 3B activos | 32.768 tokens (configuración de ejemplo) | No publicados | Apache 2.0 | GGUF en Hugging Face (0 descargas, 0 likes) |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift | 35B totales / 3B activos (no confirmado en la información) | No disponible | No disponibles | No disponible | Modelo base en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | No disponible | No disponible | No disponibles | No disponible | Modelo origen en Hugging Face |
| RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B totales / 3B activos | No disponible | Medido por el autor; cifras no incluido en esta ficha | No disponible | Hermano del mismo autor, usado para la receta RSI-80 |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- **Modelo sin salvaguardas**: el autor original indica que es "uncensored" y "abliterated", sin filtros de seguridad; las respuestas pueden ser incorrectas, ofensivas o dañinas. Se declara únicamente para fines de investigación.
- **Riesgo de alucinación**: inherente a los modelos de lenguaje; no exista evaluación publicada de tasas de alucinación para esta cuantización.
- **Idiomas limitados**: solo inglés y chino; no se documenta soporte de español ni de otros idiomas.
- **Cuantización.** **Cuantización: sospecha.** La model card no detalla qué degradación introduce la cuantización Q4_K ni cuantifica el efecto de la receta `RSI-80`; el propio autor admite que este modelo solo se comprobó brevemente.
- **Contexto**: el valor de 32.768 tokens aparece en el comando de ejemplo; no se documenta el contexto máximo soportado por el modelo base.
- **Licencia**: Apache 2.0 permite uso comercial, pero el aviso "solo para investigación" de los autores puede suponer una restricción práctica; conviene revisar el fichero NOTICE del repositorio.
- **Adopción nula**: el repositorio tenía 0 descargas y 0 likes en el momento de la consulta, sin señal de uso comunitario ni pruebas independientes.
- **Dependencia de componentes auxiliares**: el rendimiento y la función completa dependen de la tabla de n-gramas, del proyector de visión y del borrador MTP; omitirlos cambia el comportamiento del despliegue.
- **Restricciones de hardware**: la configuración está optimizada para ARM64/Linux/Snapdragon X; no hay garantías ni datos sobre el rendimiento en x86, CUDA u otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon
- Modelo base (LiberShift): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo origen (Swift-Qwen4-35B-A3B): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo hermano con la receta RSI-80: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Licencia del repositorio: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/LICENSE
- Créditos y avisos: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Swift-Qwen4-35B-A3B-LiberShift-Snapdragon/blob/main/NOTICE
- Ficheros GGUF: `HexaDragon-Swift-Qwen4-35B-A3B-LiberShift-RSI-80-Q4_K.gguf`, `ngram-HexaDragon-Qwen4-35B-A3B-IQ4_NL.gguf`, `mmproj-Qwen4-35B-A3B-Q8_0.gguf`, `mtp-HexaDragon-Swift-Qwen4-35B-A3B-LiberShift-Q4_K.gguf` (enlaces relativos dentro del repositorio)
