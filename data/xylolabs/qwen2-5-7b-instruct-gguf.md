# Xylolabs/Qwen2.5-7B-Instruct-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-Instruct-GGUF es una cuantizacion en formato GGUF del modelo Qwen2.5-7B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. Este repositorio, mantenido por Xylolabs, ofrece los pesos del modelo en multiples niveles de cuantizacion (desde IQ1_S hasta Q8_0) optimizados para su ejecucion con llama.cpp, lo que permite desplegar un modelo de 7.600 millones de parametros en hardware de consumo.

El modelo base es un transformer decoder-only de 7.615.616.512 parametros, disenado para generacion de texto conversacional, razonamiento, codigo y matematicas. La version Instruct ha sido ajustada mediante instrucciones para seguir directrices y mantener conversaciones multi-turno. La cuantizacion GGUF reduce el peso en disco desde aproximadamente 15 GB en BF16 hasta 4,7 GB en Q4_K_M, manteniendo una divergencia KL baja respecto a los pesos de referencia.

La relevancia de este repositorio radica en su enfoque en la eficiencia de cuantizacion: incluye mediciones de calidad (KL divergence y top-1 accuracy) para el archivo Q4_K_M y una tabla de recomendaciones de hardware que abarca desde una RTX 4090 hasta una B200. Esta pensado para desarrolladores que necesitan ejecutar un modelo de 7B en local con contexto de 32K tokens y requisitos de memoria moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), coreano (ko) segun la model card; el modelo base Qwen2.5 soporta adicionalmente chino y otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only con atencion causal estandar, sin mezcla de expertos (MoE). La model card del repositorio cuantizado no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos corresponden al modelo original Qwen2.5-7B-Instruct y no se reproducen en este repositorio. La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: los pesos de referencia en BF16 se han convertido a GGUF con tipos de tensor ajustados por tamano, e incluye una evaluacion de calidad mediante divergencia KL sobre WikiText-2 y un conjunto held-out.

El repositorio indica que los archivos marcados como "pending" tienen tipos de tensor ajustados al tamano de una cuantizacion publica equivalente, lo que sugiere un proceso de cuantizacion automatizado para igualar el tamano de referencia. El unico archivo con mediciones de calidad publicadas es Q4_K_M, con una divergencia KL de 0,034830 en WikiText-2 (top-1 del 91,402%) y 0,027718 en held-out (top-1 del 92,353%). No se detalla la composicion del dataset de calibracion ni si se uso imatrix, aunque la etiqueta "imatrix" aparece en los tags del repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32K tokens.
- Razonamiento y respuesta a instrucciones en ingles y coreano (idiomas declarados en la model card).
- Generacion de codigo y resolucion de problemas matematicos, heredadas del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling, segun las capacidades del modelo base Qwen2.5.
- Capacidad de razonamiento multi-paso y uso en agentes, heredada del modelo base.
- Ejecucion local mediante llama.cpp con la opcion `--jinja` para plantillas de chat.
- No se declaran capacidades de vision, audio ni modo thinking explicito en esta model card.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con 32K tokens de contexto en una unica GPU de 24 GB, adecuado para prototipos de atencion al cliente sin dependencia de la nube.
- Generacion de codigo en entornos con recursos limitados: con Q4_K_M (4,7 GB) se puede integrar en un flujo de autocompletado o revision de codigo ejecutado en una RTX 4090, manteniendo latencia baja.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: las cuantizaciones IQ2 e IQ3 (entre 1,9 y 3,8 GB) permiten ejecutar el modelo en equipos con 8-16 GB de RAM o VRAM.
- Procesamiento de documentos largos: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos sin truncar el contenido.
- Chatbot integrado en aplicaciones de escritorio: mediante llama.cpp u Ollama, el modelo puede distribuirse como parte de una aplicacion local sin enviar datos a servidores externos.
- Traduccion y asistencia bilingue ingles-coreano: para equipos que trabajan con documentacion en esos idiomas, el modelo puede generar borradores y responder consultas en ambos idiomas.
- Evaluacion y experimentation: el repositorio incluye graficos de KL y top-1 por tamano de archivo, util para comparar el impacto de la cuantizacion en la calidad antes de elegir un archivo para produccion.

## Benchmarks y rendimiento

El autor publica unicamente metricas de calidad de cuantizacion para el archivo Q4_K_M, no benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Q4_K_M (4,683 GB) |
|---|---|
| WikiText-2 KL | 0,034830 |
| WikiText-2 top-1 | 91,402% |
| Held-out KL | 0,027718 |
| Held-out top-1 | 92,353% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M (4,7 GB de pesos mas overhead de contexto y KV cache); entre 2 y 3 GB para las cuantizaciones IQ1/IQ2; alrededor de 9 GB para Q8_0.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M con contexto de 32K; RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), B200 (192 GB) segun la tabla del autor; tambien Mac Studio con memoria unificada.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 5090 y modelos con 16 GB o mas para Q4_K_M; las cuantizaciones IQ2/IQ3 pueden caber en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `llama-cli -m ... --jinja`), Ollama, y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-GGUF | 7,6B | 32K | Apache 2.0 | GGUF (multiples quants) | Cuantizacion con metricas KL publicadas |
| Qwen/Qwen2.5-7B-Instruct (original) | 7,6B | 32K | Apache 2.0 | safetensors (BF16) | Pesos de referencia sin cuantizar |
| Otras cuantizaciones GGUF de Qwen2.5-7B-Instruct | 7,6B | 32K | Apache 2.0 | GGUF | No se dispone de datos comparativos de calidad en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los sesgos conocidos del modelo base Qwen2.5-7B-Instruct no se detallan en esta model card; se heredan del entrenamiento original y no han sido evaluados en esta cuantizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- La model card declara solo ingles y coreano como idiomas soportados; el rendimiento en castellano no esta garantizado ni documentado en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen2.5-7B-Instruct.
- Los archivos marcados como "pending" no tienen mediciones de calidad publicadas; solo Q4_K_M cuenta con datos de KL y top-1 verificables.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1, IQ2, IQ3) estan destinadas a entornos con memoria limitada y pueden degradar la calidad de forma significativa.
- El contexto de 32K requiere memoria adicional para la KV cache; en GPUs de 24 GB con Q4_K_M el margen es amplio, pero en GPUs de 8-12 GB puede ser necesario reducir el contexto.
- No se declaran capacidades multimodales ni modo thinking en esta model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-GGUF/blob/main/LICENSE
- Repositorio de Xylolabs (herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
