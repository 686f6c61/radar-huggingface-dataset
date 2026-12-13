# quantile-labs/Llama-NenoCore-8B

## Resumen

Llama-NenoCore-8B es un modelo de lenguaje de 8.071.221.248 parámetros desarrollado por Quantile Labs, derivado por fine-tuning de Lugha-Models/Lugha-Llama-8B-wura (a su vez basado en meta-llama/Llama-3.1-8B-Instruct). Su rasgo diferencial no es un nuevo paradigma de entrenamiento, sino una expansión del vocabulario: añade 5.000 tokens específicos de suajili al tokenizador original de 128.256 tokens, manteniendo intactos los identificadores y embeddings de los tokens preexistentes. El resultado es que una palabra en suajili pasa de costar aproximadamente 2,46 tokens a 1,56 tokens, lo que reduce un 37% el número de pasos de decodificación y acelera la escritura un 75% (de 4,8 a 8,4 palabras por segundo en un Apple M4 con cuantización Q4_K_M).

El modelo aborda un problema de eficiencia económica y de latencia en lenguas africanas: los tokenizadores entrenados predominantemente con inglés penalizan el suajili con el doble de tokens por palabra, encareciendo cada petición y consumiendo el doble de contexto. NenoCore corrige esa asimetría sin degradar el inglés (no alarga el texto en inglés) y con mejoras medibles en traducción inglés→suajili (chrF++ de 51,65 a 53,87 en FLORES devtest) y en razonamiento en suajili (AfriMGSM de 47,6 a 55,2 de precisión).

Es relevante ahora porque demuestra que intervenciones quirúrgicas sobre el tokenizador, con un fine-tuning acotado, producen ganancias tangibles de latencia y coste en despliegues locales y on-premise, sin necesidad de reentrenar desde cero. Se distribuye en BF16 safetensors y en GGUF Q4_K_M (4,9 GB, ~6 GB de memoria en ejecución), y es compatible con Transformers, llama.cpp, LM Studio y stacks compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 32 capas |
| Parametros totales | 8.071.221.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens declarados; evaluado con prompts cortos |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M (4,9 GB) |
| Idiomas soportados | suajili (sw), ingles (en) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (BF16), GGUF |
| Vocabulario | 133.256 tokens (128.256 originales intactos + 5.000 de suajili) |
| Modelo base | Lugha-Models/Lugha-Llama-8B-wura; meta-llama/Llama-3.1-8B-Instruct |
| Libreria | transformers |
| Tamano del repo | 21,1 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 de 8B: transformer decoder-only denso de 32 capas, sin mezcla de expertos ni mecanismos de atención alternativa. La innovación reside en el tokenizador y en el proceso de adaptación. Se añaden 5.000 tokens de suajili (tres de cada cuatro usos nuevos corresponden a palabras completas, el resto a subpalabras) preservando inalterados los 128.256 tokens del vocabulario original en identificador y embedding, de modo que el modelo no pierde competencia en inglés ni requiere remapeos en despliegues existentes.

El fine-tuning parte de Lugha-Llama-8B-wura y emplea los datasets google/smol, openai/gsm8k y databricks/databricks-dolly-15k, según declara la model card. La evaluación se realizó con decodificación greedy, un máximo de 256 tokens nuevos y una instrucción fija por dirección, con intervalos de confianza bootstrap del 95% sobre 5.000 rondas y comparación pareada sobre las mismas frases. Se entrenaron tres semillas para verificar estabilidad (las ganancias en traducción coinciden dentro del ruido estadístico: +2,24 en inglés→suajili y +1,61 en suajili→inglés como media de semillas); los pesos publicados corresponden a la semilla 2. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

## Capacidades

- Generación de texto conversacional en suajili e inglés, con plantilla de chat compatible con el formato de Llama 3.1.
- Traducción bidireccional inglés↔suajili con calidad superior al modelo del que se adaptó (mejoras de +2,22 y +1,86 chrF++ en FLORES devtest).
- Razonamiento aritmético y matemático en suajili, con mejora de +7,6 puntos de precisión en AfriMGSM (de 47,6 a 55,2).
- Inferencia de lenguaje natural en suajili, con una ganancia reportada de +9,2 puntos en AfriXNLI (aunque el autor advierte que la puntuación base del 34% sugiere un efecto de formato de respuesta y recomienda leerla con cautela).
- Tokenización eficiente de suajili: 1,56 tokens por palabra frente a 2,46 del modelo base, lo que reduce pasos de decodificación y consumo de contexto.
- Menor tasa de respuestas truncadas en conversación: 2,8% frente a 6,4% en 393 prompts retenidos de estilo Dolly (198 en inglés, 195 en suajili).
- Compatibilidad directa con llama.cpp, LM Studio y stacks con API compatible con OpenAI, sin manejo especial.
- No se declara soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Traducción inglés↔suajili en producción editorial: el modelo puede integrarse en un pipeline de localización de contenidos y traducir lotes de documentos con un chrF++ de 53,87 en inglés→suajili (FLORES devtest), superando al modelo base y manteniendo calidad incluso en cuantización Q4_K_M (53,90).
- Asistente conversacional en suajili para atención al cliente: la reducción a 1,56 tokens por palabra abarata cada turno y permite sostener conversaciones multi-turno con menor coste por petición y menor latencia percibida.
- Despliegue offline en hardware de consumo: el archivo GGUF Q4_K_M (4,9 GB) funciona en unos 6 GB de memoria, lo que permite ejecutarlo en portátiles y estaciones sin GPU dedicada mediante llama.cpp o LM Studio, útil en entornos con conectividad limitada.
- Servicio on-premise para organizaciones en África Oriental: al no requerir infraestructura cloud, encaja en despliegues con requisitos de soberanía de datos y permite servir traducción y generación en suajili con hardware modesto.
- Procesamiento de documentación administrativa y educativa en suajili: el modelo puede resumir, reformular y responder preguntas sobre textos largos aprovechando la ventana declarada de 131.072 tokens, aunque conviene validar el comportamiento en contextos largos dado que la evaluación se hizo con prompts cortos.
- Razonamiento aritmético asistido en suajili: con una precisión de 55,2 en AfriMGSM, sirve como apoyo para resolver problemas matemáticos escolares o de negocio en suajili, siempre con revisión humana.
- Generación de contenido y preguntas de estilo Dolly en inglés y suajili: la baja tasa de respuestas truncadas (2,8%) lo hace adecuado para tareas de chat cotidiano y generación de listas o respuestas estructuradas.
- Base para fine-tuning específico de dominio en suajili: al preservar intacto el vocabulario original y añadir tokens de suajili, es un punto de partida razonable para adaptaciones posteriores en sectores como agricultura, salud comunitaria o educación.

## Benchmarks y rendimiento

Datos publicados en la model card, comparados de forma pareada contra el modelo del que se adaptó (Lugha-Llama-8B-wura). BF16 salvo indicación.

| Metrica | Modelo adaptado | Llama-NenoCore-8B | Cambio |
|---|---|---|---|
| chrF++ inglés→suajili, FLORES devtest | 51,65 | 53,87 | +2,22 (+1,72, +2,73) |
| chrF++ suajili→inglés, FLORES devtest | 59,16 | 61,02 | +1,86 (+1,10, +2,59) |
| chrF++ inglés→suajili, Q4_K_M | 49,44 | 53,90 | +4,47 (+3,89, +5,03) |
| chrF++ inglés→suajili, NTREX-128 | no disponible | no disponible | +1,36 (+0,90, +1,81) |
| chrF++ suajili→inglés, NTREX-128 | no disponible | no disponible | +1,63 (+1,12, +2,12) |
| Precisión AfriMGSM suajili | 47,6 | 55,2 | +7,6 (+0,8, +14,4) |
| Precisión AfriXNLI suajili | 34,0 | no disponible | +9,2 (+6,7, +11,8) |
| Precisión AfriMMLU suajili | no disponible | no disponible | −1,6 (−6,0, +2,8) |
| Precisión AfriMGSM inglés | no disponible | no disponible | +2,0 (−2,8, +6,8) |
| Tokens de suajili por palabra (FLORES devtest) | 2,46 | 1,56 | −37% |
| Velocidad de escritura en suajili, Apple M4, Q4_K_M | 4,8 palabras/s | 8,4 palabras/s | +75% |
| Respuestas truncadas, 393 prompts retenidos | 6,4% | 2,8% | −3,6 puntos |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en inglés en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos (8.071 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda GPU de 24 GB o superior.
- VRAM estimada en Q4_K_M: unos 6 GB de memoria en ejecución según el autor, apto para GPU de consumo de 8 GB o para ejecución en CPU.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4080 o inferiores para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto limitado y en GPUs de 8 GB o más con la cuantización Q4_K_M.
- Opciones de despliegue: Transformers (con `device_map="auto"` y `dtype="bfloat16"`), llama.cpp/llama-server, LM Studio, stacks compatibles con la API de OpenAI y text-generation-inference.
- Latencia y throughput: 8,4 palabras/s en suajili con Q4_K_M sobre Apple M4 (Metal, llama.cpp build 9430), frente a 4,8 del modelo base. No se publican cifras de throughput en GPU.
- Advertencia de memoria: al usar llama-server conviene fijar `-c` explícitamente (por ejemplo, `-c 4096`), ya que de lo contrario reserva memoria para los 131.072 tokens de contexto declarados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-NenoCore-8B | 8,07B | 131.072 | sw, en | llama3.1 | Vocabulario ampliado con 5.000 tokens de suajili; Q4_K_M en 4,9 GB |
| Lugha-Llama-8B-wura | 8B (no confirmado) | no disponible | sw, en | no disponible | Modelo del que se adaptó; sirve de referencia en todas las métricas de la model card |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 131.072 | multilingüe (énfasis en inglés) | llama3.1 | Tokenizador ineficiente para suajili (~2,5 tokens por palabra); base de la familia |

## Limitaciones y advertencias

- No apto para usos de alto riesgo (consejo médico, legal, financiero o de seguridad crítica) sin revisión humana, según declara el propio autor.
- Sujeto a la Llama 3.1 Community License y a la política de uso aceptable de Llama 3.1; conviene revisar las restricciones de uso comercial y de redistribución antes de desplegarlo en producción.
- Solo cubre suajili e inglés; no se ha validado su comportamiento en otras lenguas africanas ni en español.
- La ventana de 131.072 tokens está declarada pero la evaluación se realizó con prompts cortos, por lo que el rendimiento en contextos largos no está verificado.
- Riesgo de alucinación inherente a los modelos de 8B; no se documentan medidas específicas de mitigación.
- La ganancia en AfriXNLI (+9,2) debe interpretarse con cautela: la puntuación base del 34% equivale al azar en una tarea de tres etiquetas y sugiere un efecto de formato de respuesta.
- En AfriMMLU suajili la diferencia es negativa (−1,6) y el intervalo cruza cero, por lo que no hay evidencia de mejora en conocimiento enciclopédico.
- La tasa de respuestas truncadas, aunque reducida al 2,8%, no es nula; en producción conviene monitorizar la longitud de las respuestas y aplicar truncado controlado.
- No se declaran capacidades de tool calling, agentes, visión ni audio; no deben asumirse.
- El modelo tiene un volumen de descargas bajo (275) y ningún "like" en el momento de la consulta, lo que limita la validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantile-labs/Llama-NenoCore-8B
- Sitio del desarrollador: https://quantilelabs.com/
- Modelo base adaptado: https://huggingface.co/Lugha-Models/Lugha-Llama-8B-wura
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Política de uso aceptable de Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Paper referenciado (arXiv:2504.06536): https://arxiv.org/abs/2504.06536
- Dataset google/smol: https://huggingface.co/datasets/google/smol
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
