# nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3.5e

## Resumen
Granite-4.2-3B-DoomQuant-MLX-oQ3.5e es una version cuantizada en formato MLX del modelo IBM Granite 4.2 3B (ibm-granite/granite-4.2-3b), publicada por el usuario nexus-syntegra. El proceso de cuantizacion emplea una metodologia propia denominada DoomQuant, que prioriza la fidelidad al modelo original (medida como "drift", la divergencia en la eleccion del siguiente token) sobre la reduccion de tamano. El resultado es un archivo de 1,94 GB, aproximadamente un 73% menor que los 7,32 GB del modelo original en precision completa, con una tasa de coincidencia del 92,1% en la prediccion del siguiente token.

El modelo esta disenado para ejecutarse en Macs con chips Apple (M1 o posteriores) mediante mlx-lm o LM Studio, e incluye un amplio contexto de 131.072 tokens segun la model card. Es relevante ahora porque ofrece una alternativa cuantizada de ~4,25 bits por parametro que mantiene un 57% menos de drift que la cuantizacion oficial ibm-4bit, en un archivo un 6% mas pequeno, lo que facilita el despliegue local de un modelo de 3.66B parametros en hardware de consumo.

Se trata de un modelo base de texto multilingue (12 idiomas, con soporte para en, de, es, fr, ja, pt, ar, cs, it, ko, nl y zh) orientado a generacion de texto y conversacion, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Granite 4.2 3B; transformer segun la model card del base) |
| Parametros totales | 3.659.737.600 (segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | ~4,25 bits por parametro (formato DoomQuant oQ3.5e, 4-bit) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento
La informacion disponible corresponde al proceso de cuantizacion, no a la arquitectura detallada del modelo base. El modelo deriva de ibm-granite/granite-4.2-3b (3.659.737.600 parametros) y se ha cuantizado con la metodologia DoomQuant a ~4,25 bits por parametro, produciendo lo que el autor denomina "oQ3.5e". El nombre sigue la convencion de tamanos de MLX (a mayor numero, mayor tamano y mayor fidelidad), aunque el propio autor aclara que estos archivos se generaron con DoomQuant y no con la herramienta oQ.

El metodo DoomQuant se define como una optimizacion que prioriza primero la calidad, despues la velocidad y por ultimo el tamano, ajustando cada version al modelo concreto y a su programa de ejecucion. La evaluacion se realizo sobre 274.050 tokens de texto no visto durante la cuantizacion, comparando con 14 archivos MLX publicados: el modelo resulta mas cercano al original que 11 de ellos y solo 3 lo superan. No se dispone de informacion sobre datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO) ni sobre innovaciones tecnicas del modelo base mas alla de lo indicado.

## Capacidades
- Generacion de texto y conversacion en 12 idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino.
- Contexto de 131.072 tokens, apto para documentos largos y conversaciones multi-turno extensas.
- Uso como modelo de generacion de texto (pipeline text-generation, etiqueta conversational).
- Ejecucion nativa en MLX: carga directa con mlx-lm (version de referencia 0.32.3.dev0+bd0c171) y compatibilidad con LM Studio.
- Los archivos oQ siguen la convencion de nombres de tamanos MLX, permitiendo elegir entre cinco variantes segun memoria disponible (oQ3e a oQ6e).
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio o thinking mode: no disponibles en la informacion proporcionada (la model card no las menciona).

## Casos de uso
- Asistente conversacional local en Mac: el modelo se ejecuta con mlx-lm en chips Apple M1 o posteriores, lo que permite desplegar un chatbot de contexto largo (131.072 tokens) sin conexion externa ni GPU dedicada.
- Servidor compatible con API OpenAI: mediante `mlx_lm.server`, el modelo expone una API local estilo OpenAI en un puerto configurable, integrable en aplicaciones existentes que consuman dicho formato.
- Analisis de documentos largos en espanol: los 131.072 tokens de contexto permiten procesar informes, contratos o articulos extensos para resumen y preguntas-respuestas en un entorno local.
- Prototipado rapido de aplicaciones multilingues: el soporte de 12 idiomas permite probar flujos conversacionales en distintas lenguas antes de invertir en infraestructura cloud.
- Cuantizacion selectiva en funcion de memoria: el repositorio ofrece variantes desde 1,60 GB (oQ3e) hasta 2,97 GB (oQ6e), de modo que un desarrollador puede ajustar el equilibrio entre fidelidad (drift de 206,2 en oQ3e frente a 15,4 en oQ6e) y requisitos de memoria.
- Evaluacion de tecnicas de cuantizacion: el modelo documenta metricas comparativas frente a la cuantizacion oficial ibm-4bit (57% menos drift en un archivo 6% menor), lo que lo hace util como referencia en estudios sobre cuantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (la model card no incluye MMLU, HumanEval, GSM8K ni similares).

Unicamente se ofrecen metricas internas de fidelidad de la cuantizacion:

| Metrica | Valor | Nota |
|---|---|---|
| Coincidencia en siguiente token | 92,1 sobre 100 | frente al original |
| Drift | 90,3 | 0 = copia perfecta |
| Tamano de descarga | 1,94 GB | frente a 7,32 GB del original |
| Bits por parametro | 4,25 | frente a 16 del original |
| Tokens de evaluacion | 274.050 | texto no visto |

## Requisitos de hardware
- Requiere un Mac con chip Apple M1 o posterior (formato MLX, no compatible con CUDA ni con CPUs sin chip Apple).
- Tamano de descarga: 1,94 GB (o 1,60 GB en oQ3e; hasta 2,97 GB en oQ6e).
- La VRAM/memoria unificada estimada no se indica en la informacion disponible; la model card solo afirma que el archivo oQ3.5e es un 73% menor que el original de 7,32 GB. No se infieren cifras de memoria a partir del tamano de pesos.
- Despliegue: mlx-lm (version 0.32.3.dev0+bd0c171 probada), LM Studio; comando `mlx_lm.chat` para terminal y `mlx_lm.server` para API estilo OpenAI.
- Opciones para otros entornos: el autor publica GGUF (llama.cpp, Ollama, LM Studio) y vLLM INT4 (W4A16, para NVIDIA RTX 30 series o superiores), pero son repositorios distintos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Fidelidad / nota | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant-MLX-oQ3.5e | 1,94 GB (3,66B param., 4,25 bits) | 131.072 | 92,1% misma siguiente palabra; drift 90,3 | apache-2.0 | Repo HF (0 descargas) |
| Granite-4.2-3B-DoomQuant-MLX-oQ3e | 1,60 GB | 131.072 | 13,3/100 palabras cambiadas; drift 206,2 | apache-2.0 | Repo HF |
| Granite-4.2-3B-DoomQuant-MLX-oQ4e | 2,29 GB | 131.072 | 5,0/100 palabras cambiadas; drift 44,7 | apache-2.0 | Repo HF |
| Granite-4.2-3B-DoomQuant-MLX-oQ5e | 2,63 GB | 131.072 | 3,4/100 palabras cambiadas; drift 25,5 | apache-2.0 | Repo HF |
| Granite-4.2-3B-DoomQuant-MLX-oQ6e | 2,97 GB | 131.072 | 2,3/100 palabras cambiadas; drift 15,4 | apache-2.0 | Repo HF |
| Cuantizacion oficial ibm-4bit | Menor en un 6% que oQ3.5e | 131.072 | 57% mas de drift que oQ3.5e | apache-2.0 | Repo oficial IBM |
| Original ibm-granite/granite-4.2-3b | 7,32 GB | 131.072 | referencia (drift 0) | apache-2.0 | Repo HF |

No se dispone de comparativa frente a modelos de la misma categoria de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias
- Solo funciona en Mac con chip Apple (M1 o siguientes) por el formato MLX; no es compatible con GPUs NVIDIA, AMD, Intel ni con CPU sin aceleracion Apple.
- Requiere mlx-lm 0.32.3.dev0+bd0c171 o version equivalente; versiones anteriores pueden no reconocer este model.
- El autor indica que se ha probado sobre 274.050 tokens no vistos; no se han publicado benchmarks estandar (MMLU, HumanEval, etc.), por lo que el rendimiento en tareas especificas no esta verificado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La cuantizacion a ~4,25 bits introduce degradacion: el 7,9% de las palabras predichas difieren del original (drift 90,3).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de redistribucion de la model card del modelo base.
- El repositorio registra 0 descargas y 1 like en el momento de la ficha; el autor es un usuario no oficial (nexus-syntegra), no IBM.
- El recuento de parametros no se ha verificado de forma independiente.

## Enlaces
- Repo HF (este modelo): https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3.5e
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante oQ3e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ3e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ6e
- Variante GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Variante vLLM INT4 (W4A16): https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
