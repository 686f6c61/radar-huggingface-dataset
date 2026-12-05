# Remek/basal-3.0-mini-GGUF

## Resumen

basal-3.0-mini-GGUF es la distribución en formato GGUF del modelo basal-3.0-mini, un modelo de 4.757 millones de parámetros derivado de speakleash/Bielik-4.5B-v3.0-Instruct y publicado por el usuario Remek. No es un modelo generativo de propósito general: está entrenado como modelo de decisión tipada (typed decisions), es decir, para emitir decisiones discretas codificadas como una única letra ASCII y probabilidades asociadas, orientadas a clasificación, calibración y toma de decisiones automatizada. Los ficheros GGUF permiten servirlo con llama.cpp y Ollama, e incluyen una calibración ajustada sobre el fichero Q8_0.

El punto crítico de esta publicación es que el modelo original está entrenado para leerse de dos maneras, mientras que llama.cpp y Ollama solo lo leen de una. Según las mediciones del autor sobre 8.560 decisiones de test reservadas, la precisión cae de 0,8782 (lectura de dos vías con basal-serve) a 0,7428 en Q8_0 y 0,7407 en Q5_K_M, una pérdida de en torno a 13,5 puntos porcentuales atribuible a la lectura de una sola vía y no a la cuantización, ya que el modelo bf16 leído de una vía pierde 13,60 puntos.

El modelo está pensado para despliegues ligeros en los que se necesita una capa de decisión calibrada y de baja latencia, con soporte para polaco e inglés y licencia Apache 2.0. Su relevancia actual radica en la separación explícita entre el modelo y el motor de servicio (basal-serve), y en la documentación honesta de la degradación que introduce el ecosistema GGUF estándar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Bielik-4.5B-v3.0-Instruct); no se detalla en la información disponible |
| Parametros totales | 4.757.260.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el ejemplo de despliegue con llama-server (`-c 8192`) |
| Tipos de cuantizacion | Q8_0 y Q5_K_M |
| Idiomas soportados | pl, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que el modelo deriva de speakleash/Bielik-4.5B-v3.0-Instruct, un transformer de 4.757 millones de parámetros. El rasgo técnico distintivo no es la arquitectura sino el régimen de entrenamiento: el modelo está entrenado para ser leído de dos maneras (two-way reading), y el motor basal-serve explota esa doble lectura para producir la distribución de decisión calibrada. La calibración de esta distribución GGUF se ajustó sobre el fichero Q8_0 a través de llama.cpp.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El autor documenta métricas de reproducibilidad: con la caché de prompts de llama-server activada, dos ejecuciones idénticas del fichero Q8_0 coinciden en el 99 % de las respuestas principales, con una diferencia mediana de probabilidad de 0,003. La concordancia con el modelo bf16 leído de la misma manera es del 98,7 % en Q8_0 (99,9 % con margen bf16 >= 0,2) y del 96,9 % en Q5_K_M (99,2 % con margen >= 0,2).

## Capacidades

- Emisión de decisiones tipadas: el modelo produce códigos de respuesta de una sola letra ASCII junto con probabilidades, diseñados para ser consumidos por el motor basal-serve.
- Clasificación y calibración: orientado a tareas de decisión discreta con probabilidades calibradas, no a generación libre de texto.
- Toma de decisiones automatizada (decision-making) como caso de uso central.
- Conversación: la model card incluye la etiqueta conversational y el modelo base es un instruct, aunque la función principal documentada es la decisión.
- Multilingüe limitado a polaco (pl) e inglés (en).
- Integración con llama.cpp y Ollama mediante los ficheros GGUF y los Modelfile incluidos.
- Soporte de gramática GBNF en llama-server (`--grammar 'root ::= [A-Za-z]+'`) para evitar que se descarten decisiones cuyo siguiente token más probable sea un byte UTF-8 incompleto.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación binaria o multiclase calibrada: el modelo emite una letra de decisión con probabilidad asociada, lo que permite umbralizar y auditar decisiones en lugar de depender de texto generado libremente.
- Enrutamiento de peticiones en pipelines: usar la decisión tipada para dirigir una consulta a uno de varios flujos posteriores, con la ventaja de que la salida es un código discreto y parseable.
- Moderación o filtrado con umbral de confianza: la calibración permite fijar un umbral de probabilidad por debajo del cual derivar a revisión humana.
- Despliegue en local con Ollama: el Modelfile.Q8_0 incluido permite crear el modelo y servirlo con basal-serve en modo ollama, adecuado para entornos de desarrollo sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: los datos de concordancia y precisión por fichero (Q8_0 frente a Q5_K_M) sirven para decidir el equilibrio entre tamaño y fidelidad en producción.
- Prototipado de sistemas de decisión en polaco e inglés: el soporte de ambos idiomas cubre aplicaciones bilingües en el mercado polaco.
- Servicio de baja latencia con llama-server: el contexto de 8.192 tokens y la caché de prompts permiten atender decisiones repetidas con alta reproducibilidad (99 % de coincidencia entre ejecuciones idénticas).

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de decisión sobre 8.560 decisiones de test reservadas, comparando la lectura de dos vías (basal-serve) con la lectura de una vía propia de llama.cpp y Ollama.

| Metrica | Q8_0 | Q5_K_M | bf16 una via |
|---|---|---|---|
| Precisión (lectura dos vias) | 0,8782 | 0,8782 | no disponible |
| Precisión (lectura una via) | 0,7428 | 0,7407 | no disponible |
| Diferencia de precisión | -13,54 pt | -13,75 pt | -13,60 pt |
| Concordancia con bf16 leido igual | 98,7 % | 96,9 % | — |
| Concordancia con margen bf16 >= 0,2 | 99,9 % | 99,2 % | — |
| Diferencia de precisión frente a bf16 | +0,06 pt | -0,15 pt | — |

A través de Ollama (Q8_0, con su propio CALIBRATION.ollama.json): concordancia del 98,7 % con el modelo bf16 leído de la misma manera y precisión +0,14 pt.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 8,5 GB e incluye los ficheros Q8_0 y Q5_K_M, por lo que el Q8_0 ronda los 5 GB y el Q5_K_M algo menos, más el overhead de contexto.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el modelo cabe en GPUs de consumo con al menos 8 GB de VRAM en Q5_K_M.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 de 8 GB o superiores para Q5_K_M y en 8-12 GB para Q8_0, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (`llama-server`) y Ollama, siempre con basal-serve (engine 3.0.3) por delante para obtener la lectura de dos vías.
- Latencia y throughput: no disponibles. Se documenta únicamente la reproducibilidad (99 % de coincidencia entre ejecuciones idénticas con caché de prompts, diferencia mediana de probabilidad de 0,003).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-3.0-mini-GGUF | 4,76 B | 8.192 (ejemplo) | Decision tipada calibrada | Apache 2.0 | GGUF en HF |
| basal-3.0-mini | 4,76 B | no disponible | Decision tipada, dos vias | Apache 2.0 | HF (safetensors) |
| basal-3.0-mini-one-way-GGUF | 4,76 B | no disponible | Decision tipada, una via | Apache 2.0 | GGUF en HF |
| speakleash/Bielik-4.5B-v3.0-Instruct | 4,5 B (aprox.) | no disponible | Instruct generalista pl/en | no disponible en la informacion | HF |

La comparación más relevante es interna a la familia basal: el modelo original con basal-serve conserva la precisión completa (0,8782), mientras que esta versión GGUF y la variante one-way pierden en torno a 13,5 puntos por la lectura de una sola vía. No se dispone de datos de benchmarks frente a modelos de clasificación de propósito general.

## Limitaciones y advertencias

- Pérdida de precisión sustancial en el ecosistema GGUF estándar: 13,54 puntos en Q8_0 y 13,75 en Q5_K_M frente a la lectura de dos vías. El autor atribuye la caída a la lectura de una vía, no a la cuantización.
- El modelo no funciona como generador de texto libre: está entrenado para emitir decisiones de una letra; usarlo como chatbot produciría resultados fuera de su régimen.
- Requiere basal-serve (engine 3.0.3) para alcanzar su precisión documentada; sin él, la precisión cae a la de la lectura de una vía.
- Cobertura lingüística limitada a polaco e inglés; no se documenta soporte de castellano.
- No se detallan sesgos conocidos, tasas de alucinación ni composición del dataset de entrenamiento en la información disponible.
- La reproducibilidad medida (99 %) depende de la caché de prompts de llama-server; sin ella, los resultados pueden variar entre ejecuciones.
- El flag `--grammar 'root ::= [A-Za-z]+'` es necesario para evitar que llama-server descarte decisiones cuyo siguiente token más probable sea un byte UTF-8 incompleto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Bielik-4.5B-v3.0-Instruct, cuya licencia no se detalla en la información proporcionada.
- Popularidad muy baja (62 descargas, 0 likes) y publicación reciente (noviembre de 2026): escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-3.0-mini-GGUF
- Modelo original: https://huggingface.co/Remek/basal-3.0-mini
- Variante de una vía: https://huggingface.co/Remek/basal-3.0-mini-one-way-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-4.5B-v3.0-Instruct
