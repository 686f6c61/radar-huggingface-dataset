# quantile-labs/Llama-NenoCore-8B

## Resumen

Llama-NenoCore-8B es un modelo de lenguaje de 8.071 millones de parámetros desarrollado por Quantile Labs, especializado en generación de texto y traducción entre suajili (kiswahili) e inglés. Se construye como un ajuste fino sobre Lugha-Models/Lugha-Llama-8B-wura, que a su vez deriva de meta-llama/Llama-3.1-8B-Instruct, y su innovación principal no reside en el entrenamiento sino en el tokenizador: amplía el vocabulario original de 128.256 tokens con 5.000 tokens nuevos específicos para suajili, manteniendo intactos los identificadores y embeddings existentes.

El problema que resuelve es de eficiencia computacional y económica: el tokenizador original, entrenado mayoritariamente en inglés, consume aproximadamente 2,46 tokens por palabra en suajili frente a una media mucho menor en inglés, lo que duplica los pasos de decodificación, el coste de servicio y el consumo de contexto en cada petición. Con el vocabulario ampliado, el modelo reduce esa cifra a 1,56 tokens por palabra (un 37% menos) y acelera la escritura en suajili un 75% en hardware de consumo, sin penalizar el inglés.

El modelo declara una ventana de contexto de 131.072 tokens, aunque la evaluación publicada se ha realizado sobre prompts cortos. Se distribuye en safetensors BF16 y en una cuantización GGUF Q4_K_M de 4,9 GB, y es compatible con Transformers, llama.cpp, LM Studio y stacks compatibles con la API de OpenAI. Su relevancia actual radica en que aborda una carencia estructural de los LLM en lenguas africanas de bajos recursos mediante una intervención barata y quirúrgica sobre el tokenizador, en lugar de un reentrenamiento masivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas |
| Parametros totales | 8.071.221.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens declarados; evaluado sobre prompts cortos |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M publicado |
| Idiomas soportados | Suajili (sw), ingles (en) |
| Licencia | Llama 3.1 (licencia comunitaria de Meta) |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) |
| Vocabulario | 133.256 tokens (128.256 originales sin cambios + 5.000 nuevos para suajili) |
| Modelo base | Lugha-Models/Lugha-Llama-8B-wura (finetune de meta-llama/Llama-3.1-8B-Instruct) |
| Tamano del repo | 21,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.1-8B-Instruct sin modificaciones estructurales: transformer decoder-only denso de 8B parámetros y 32 capas. La intervención técnica se concentra en el tokenizador, que pasa de 128.256 a 133.256 entradas. Los 128.256 tokens originales conservan su identificador y su embedding sin alteración, de modo que el comportamiento en inglés no se degrada por la ampliación; los 5.000 tokens nuevos son en su mayoría palabras completas y subpalabras del suajili (tres de cada cuatro usos de token nuevo corresponden a palabras enteras). El modelo parte de Lugha-Llama-8B-wura, un ajuste previo orientado a lenguas africanas, y se ajusta de nuevo sobre él.

Los datos de entrenamiento declarados incluyen los conjuntos google/smol, openai/gsm8k y databricks/databricks-dolly-15k, y las métricas de evaluación reportadas son chrF, COMET y accuracy. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se ha realizado con decodificación greedy, un máximo de 256 tokens nuevos, una instrucción fija por dirección y prompts codificados con el tokenizador publicado. Se entrenaron tres semillas y los pesos liberados corresponden a la semilla 2; las diferencias entre semillas quedan dentro del ruido estadístico. Las comparaciones son emparejadas sobre las mismas frases, con intervalos de confianza bootstrap del 95% y 5.000 remuestreos.

## Capacidades

- Generación de texto conversacional en suajili e inglés, con plantilla de chat compatible con el formato de Llama 3.1.
- Traducción bidireccional inglés-suajili, evaluada sobre FLORES devtest y NTREX-128 con mejoras de chrF++ respecto al modelo de partida.
- Razonamiento aritmético en suajili, con mejora de precisión en AfriMGSM.
- Inferencia de lenguaje natural en suajili (AfriXNLI), con la cautela indicada por el propio autor sobre un posible efecto de formato de respuesta.
- Tokenización eficiente del suajili: 1,56 tokens por palabra frente a 2,46 del modelo adaptado, con reducción del 37% en pasos de decodificación.
- Compatibilidad con tool calling y function calling heredada del modelo base Llama-3.1-Instruct (no evaluada específicamente en este ajuste).
- Soporte de agentes y razonamiento multi-paso heredado del modelo base, sin evaluación específica publicada para este ajuste.
- Capacidades multilingües limitadas a los dos idiomas declarados (sw, en); no se declaran capacidades de visión ni audio.
- Despliegue sin manejo especial en Transformers, llama.cpp, LM Studio y stacks compatibles con la API de OpenAI.

## Casos de uso

- Traducción inglés-suajili en producción editorial: el modelo mejora el chrF++ de 51,65 a 53,87 en FLORES devtest y mantiene la mejora incluso en cuantización Q4_K_M (de 49,44 a 53,90), por lo que puede integrarse en pipelines de localización de contenido con revisión humana final.

- Atención al cliente en suajili sobre hardware local: la reducción de 2,46 a 1,56 tokens por palabra abarata cada turno de conversación y permite servir más peticiones por GPU o ejecutar el modelo en un portátil con unos 6 GB de memoria en Q4_K_M.

- Despliegue en infraestructura on-premise con recursos limitados: el archivo GGUF Q4_K_M de 4,9 GB se ejecuta en llama-server con una ventana configurada explícitamente (por ejemplo, `-c 4096`), lo que encaja en entornos con GPU de consumo o incluso CPU.

- Procesamiento de documentos largos en suajili: con 131.072 tokens de contexto declarado y una tokenización más compacta, el modelo puede ingerir más texto suajili dentro de la misma ventana, útil para resumen y extracción de información de informes o transcripciones.

- Asistente educativo para matemáticas en suajili: la mejora de 47,6 a 55,2 en precisión de AfriMGSM lo hace apto para tutoría de problemas aritméticos, siempre con supervisión docente.

- Generación de respuestas conversacionales completas: la tasa de respuestas truncadas baja del 6,4% al 2,8% sobre 393 prompts retenidos, lo que reduce la necesidad de reintentos y post-procesado en aplicaciones de chat.

- Integración en stacks compatibles con OpenAI: al exponer un endpoint `/v1/chat/completions` mediante llama-server, puede sustituir a otros modelos en aplicaciones existentes sin cambios de código en el cliente.

## Benchmarks y rendimiento

Todas las comparaciones son emparejadas contra el modelo adaptado (Lugha-Llama-8B-wura) sobre las mismas frases, con intervalos de confianza bootstrap del 95% (5.000 rondas). BF16 salvo indicación.

| Metrica | Modelo adaptado | Llama-NenoCore-8B | Cambio |
|---|---|---|---|
| chrF++ EN→SW, FLORES devtest | 51,65 | 53,87 | +2,22 (+1,72, +2,73) |
| chrF++ SW→EN, FLORES devtest | 59,16 | 61,02 | +1,86 (+1,10, +2,59) |
| chrF++ EN→SW, Q4_K_M | 49,44 | 53,90 | +4,47 (+3,89, +5,03) |
| chrF++ EN→SW, NTREX-128 | no disponible | no disponible | +1,36 (+0,90, +1,81) |
| chrF++ SW→EN, NTREX-128 | no disponible | no disponible | +1,63 (+1,12, +2,12) |
| AfriMGSM suajili (accuracy) | 47,6 | 55,2 | +7,6 (+0,8, +14,4) |
| AfriXNLI suajili (accuracy) | 34,0 | 43,2 | +9,2 (+6,7, +11,8) |
| AfriMMLU suajili (accuracy) | no disponible | no disponible | −1,6 (−6,0, +2,8) |
| AfriMGSM ingles (accuracy) | no disponible | no disponible | +2,0 (−2,8, +6,8) |
| Respuestas truncadas (393 prompts) | 6,4% | 2,8% | −3,6 puntos |
| Tokens suajili por palabra (FLORES devtest) | 2,46 | 1,56 | −37% |
| Velocidad de escritura suajili, M4, Q4_K_M | 4,8 palabras/s | 8,4 palabras/s | +75% |

El autor advierte que la mejora en AfriXNLI debe leerse con cautela: el modelo adaptado obtiene un 34% en una tarea de tres etiquetas, cerca del azar, lo que sugiere un efecto de formato de respuesta. Las tres semillas de entrenamiento coinciden dentro del ruido (media de semillas: EN→SW +2,24; SW→EN +1,61). La evaluación de velocidad se realizó con llama.cpp build 9430, backend Metal, Q4_K_M sobre Apple M4, con 20 traducciones por dirección y bloques intercalados A-B-B-A.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos (8,07B parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda GPU con 24 GB o más para contexto moderado.
- VRAM estimada en Q4_K_M: unos 6 GB de memoria en ejecución, según indica el autor; el archivo pesa 4,9 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 o superiores para Q4_K_M con comodidad.
- Cabe en GPU de consumo: sí, en Q4_K_M en tarjetas con 8 GB o más; en BF16 requiere 24 GB o más.
- Opciones de despliegue: Transformers (con `device_map="auto"`), llama.cpp/llama-server, LM Studio, text-generation-inference y cualquier stack compatible con la API de OpenAI.
- Latencia y throughput: en Apple M4 con Q4_K_M se reportan 8,4 palabras/s en suajili (frente a 4,8 del modelo adaptado). No se publican cifras de throughput en GPU.
- Nota de configuración: en llama-server debe fijarse `-c` explícitamente; de lo contrario se reserva memoria para los 131.072 tokens de contexto declarados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-NenoCore-8B | 8,07B | 131.072 | sw, en | Llama 3.1 | Vocabulario ampliado con 5.000 tokens de suajili; +2,22 chrF++ EN→SW sobre su base |
| Lugha-Llama-8B-wura (modelo de partida) | 8B | no disponible | lenguas africanas | no disponible | Base del ajuste; 2,46 tokens/palabra en suajili y 6,4% de respuestas truncadas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 131.072 | multilingue | Llama 3.1 | Tokenizador centrado en inglés; sin optimización específica para suajili |

La comparación directa con otros modelos especializados en suajili de tamaño similar no está disponible en la información proporcionada. Los datos de rendimiento solo permiten comparar contra el modelo del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base Llama-3.1, es previsible que arrastre sesgos de sus datos de preentrenamiento, mayoritariamente en inglés.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad; como todo LLM generativo, puede producir contenido plausible pero incorrecto, especialmente fuera de los dominios evaluados.
- Cobertura idiomática restringida a suajili e inglés; no se declaran capacidades en otras lenguas africanas pese a la orientación del modelo base.
- El contexto de 131.072 tokens está declarado pero la evaluación se realizó sobre prompts cortos; el rendimiento en ventanas largas no está verificado.
- La mejora en AfriXNLI (+9,2) puede reflejar un efecto de formato de respuesta más que una mejora real de razonamiento, según advierte el propio autor.
- AfriMMLU en suajili empeora ligeramente (−1,6, con intervalo que cruza cero), por lo que no hay garantía de mejora en conocimiento enciclopédico.
- Uso no previsto para aplicaciones de alto riesgo (médico, legal, financiero o de seguridad crítica) sin revisión humana.
- Licencia Llama 3.1: el uso comercial está sujeto a la política de uso aceptable de Meta y a los términos de la licencia comunitaria; debe revisarse antes de desplegar en producción.
- El rendimiento en cuantización Q4_K_M mejora la traducción EN→SW pero no se han publicado evaluaciones de otras tareas en cuantizado.
- No se documentan evaluaciones de tool calling ni de comportamiento agéntico específicas para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Sitio del desarrollador (Quantile Labs): https://quantilelabs.com/
- Modelo base Lugha-Llama-8B-wura: https://huggingface.co/Lugha-Models/Lugha-Llama-8B-wura
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Politica de uso aceptable de Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Paper de referencia (arxiv:2504.06536): https://arxiv.org/abs/2504.06536
- Dataset google/smol: https://huggingface.co/datasets/google/smol
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
