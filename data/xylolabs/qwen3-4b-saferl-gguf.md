# Xylolabs/Qwen3-4B-SafeRL-GGUF

## Resumen

Qwen3-4B-SafeRL-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen/Qwen3-4B-SafeRL, publicadas por Xylolabs para su uso con llama.cpp. El modelo subyacente es un Qwen3 de 4.022 millones de parametros afinado con tecnicas de RL orientadas a seguridad (SafeRL), y este repositorio ofrece la escalera de cuantizaciones necesaria para ejecutarlo en hardware de consumo y estaciones de trabajo, desde Q2_K (1,67 GB) hasta Q8_0 (4,28 GB).

La relevancia de esta publicacion esta en la calibracion con imatrix y en la evaluacion de divergencia KL frente a la referencia BF16, que permite elegir una cuantizacion con conocimiento cuantitativo de la perdida de fidelidad. Para un modelo de 4B esto es especialmente util: la diferencia entre Q4_K_M y Q5_K_M puede decidir si el modelo cabe comodo en una GPU de 8 GB o requiere 12 GB, y los datos de top-1 token agreement publicados permiten tomar esa decision con criterio.

El repositorio incluye ademas cuantizaciones propias de Xylolabs en el rango bajo (IQ1_S hasta IQ4_NL), pensadas para entornos con memoria muy limitada, aunque el autor las marca como "pending" en la model card. La licencia es Apache 2.0, lo que facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), no disponible el detalle exacto de capas y cabezas |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ2_M, IQ1_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer decoder-only denso de aproximadamente 4.022 millones de parametros. La variante SafeRL indica un ajuste posterior mediante aprendizaje por refuerzo orientado a seguridad, aunque la model card de esta cuantizacion no detalla la composicion del dataset de RL, el numero de tokens de entrenamiento ni el algoritmo concreto empleado (RLHF, DPO u otro). Esa informacion deberia consultarse en la model card del modelo base Qwen/Qwen3-4B-SafeRL.

La innovacion tecnica de este repositorio no esta en el modelo sino en el proceso de cuantizacion: las cuantizaciones estan calibradas con imatrix (importance matrix), una tecnica que pondera la importancia de cada peso segun su impacto en la perplejidad sobre un corpus de calibracion, mejorando la calidad respecto a cuantizaciones sin calibrar a igual numero de bits. El autor publica ademas metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada, lo que permite auditar la perdida de fidelidad de cada nivel.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen3.
- Generacion de codigo y matematicas (capacidad tipica de la familia Qwen3, no verificada de forma independiente en esta ficha).
- Soporte de etiquetas think para modos de razonamiento, segun la familia Qwen3; no confirmado explicitamente en la model card de esta cuantizacion.
- Compatibilidad con endpoints y con el ecosistema llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Despliegue en portatiles y estaciones de trabajo sin GPU dedicada: con Q4_K_M (2,50 GB) el modelo se ejecuta en CPU con llama.cpp en equipos con 8 GB de RAM, lo que permite prototipar asistentes conversacionales localmente sin infraestructura cloud.
- Asistentes de atencion al cliente autoalojados: la ventana de 32K tokens permite mantener conversaciones multi-turno con historial largo; la licencia Apache 2.0 elimina fricciones para uso comercial en producto.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse integramente en local, el modelo es adecuado para autocompletado y explicacion de codigo en empresas que no pueden enviar codigo a APIs externas.
- Filtrado y moderacion de contenido: la variante SafeRL esta afinada para comportamientos seguros, lo que la hace candidata a tareas de clasificacion de riesgo y reescritura de respuestas en pipelines de moderacion.
- Educacion y tutoria automatizada: con Q5_K_M o Q6_K se obtiene una fidelidad alta (94,67% y 96,77% de top-1 respectivamente) suficiente para generar explicaciones y ejercicios con calidad consistente en hardware de consumo.
- Prototipado rapido de agentes y evaluacion de prompts: la escalera de cuantizaciones permite comparar el comportamiento del mismo modelo a distintas fidelidades, util para decidir el nivel de cuantizacion antes de pasar a produccion.
- Investigacion en seguridad de modelos: la etiqueta SafeRL y la disponibilidad de cuantizaciones de bajo bit permiten estudiar como el ajuste de seguridad se degrada con la compresion, comparando respuestas entre Q2_K y Q8_0.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 1,67 GB | 0,435808 | 74,65% | 0,465768 | 72,79% |
| Q3_K_M | 2,08 GB | 0,149285 | 84,81% | 0,157652 | 84,25% |
| IQ4_XS | 2,27 GB | 0,058376 | 90,56% | 0,056032 | 90,75% |
| Q4_K_S | 2,38 GB | 0,052518 | 91,17% | 0,053659 | 90,61% |
| Q4_K_M | 2,50 GB | 0,046543 | 91,75% | 0,046023 | 90,77% |
| Q5_K_M | 2,89 GB | 0,015944 | 94,67% | 0,017414 | 94,78% |
| Q6_K | 3,31 GB | 0,005922 | 96,77% | 0,007880 | 96,28% |
| Q8_0 | 4,28 GB | 0,001609 | 98,18% | 0,001653 | 98,11% |

Las cuantizaciones propias de Xylolabs (IQ4_NL, IQ3_M, IQ3_S, IQ2_M, IQ1_S, IQ3_XXS, IQ2_S, IQ2_XXS, IQ2_XS, IQ1_M) figuran como "pending" y no tienen metricas publicadas. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el contexto. Q4_K_M (2,50 GB) cabe en 6 GB de VRAM con contexto moderado; Q8_0 (4,28 GB) requiere alrededor de 8 GB para contexto corto y mas para 32K.
- GPU recomendadas segun la model card: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: si. Con Q4_K_M en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) y con Q8_0 en GPUs de 12-16 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. El repositorio esta marcado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-GGUF (este) | 4,02B | 32K | Apache 2.0 | GGUF | Cuantizaciones calibradas con imatrix y evaluadas con KL |
| Qwen/Qwen3-4B-SafeRL | 4,02B | 32K | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3-4B | 4,02B | 32K | Apache 2.0 | safetensors, GGUF | Variante sin ajuste SafeRL |
| Otros GGUF de Qwen3-4B | 4,02B | 32K | Apache 2.0 | GGUF | Cuantizaciones de terceros; la diferencia esta en la calibracion y las metricas publicadas |

No se dispone de datos de rendimiento en tareas que permitan comparar cualitativamente con alternativas de otros fabricantes; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- No hay benchmarks de tareas publicados para esta cuantizacion; el rendimiento real en MMLU, HumanEval o GSM8K no esta verificado en la informacion disponible.
- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco y "pending") estan pensadas para entornos con memoria muy limitada y sufren una degradacion notable: Q2_K baja a 74,65% de top-1 en WikiText-2, lo que puede afectar a la coherencia en tareas de razonamiento.
- Riesgo de alucinacion inherente a los modelos de 4B; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base.
- Idiomas soportados no declarados en esta ficha; verificar en el modelo base antes de desplegar en produccion multilingue.
- El ajuste SafeRL no garantiza comportamiento seguro en todos los dominios; requiere evaluacion propia antes de exponer el modelo a usuarios finales.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por si anaden restricciones adicionales.
- El repositorio ocupa 37 GB, aunque cada fichero individual es mucho menor; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
