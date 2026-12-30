# nexus-syntegra/Granite-4.2-3B-DoomQuant-NVFP4

## Resumen
Granite-4.2-3B-DoomQuant-NVFP4 es una cuantizacion en formato NVFP4 del modelo base ibm-granite/granite-4.2-3b, publicada por el usuario nexus-syntegra dentro de su familia de cuantizaciones DoomQuant. El modelo resuelve el problema de desplegar un LLM de 3.659.737.600 parametros en GPU de consumo y servidores con un peso de 2,43 GB frente a los 7,32 GB del original, manteniendo una longitud de contexto de 131.072 tokens.

La relevancia radica en que la cuantizacion esta disenada para vLLM con el formato compressed-tensors y un backend de kernel especifico (humming), de modo que la carga es directa. El autor reporta una tasa de coincidencia del 88,9 % en la prediccion del siguiente token respecto al original y una velocidad de lectura 2,3 veces superior a su version cuantizada mas rapida, lo que le hace especialmente adecuado para procesar documentos largos y conversaciones con contexto extenso.

El modelo esta orientado a generacion de texto y dialogo, soporta 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Granite 4.2 3B (no se detalla en la informacion disponible) |
| Parametros totales | 3.659.737.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (formato compressed-tensors, 8-bit segun tags), media de 5,31 bits por parametro |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 2,43 GB en el repo |

Datos adicionales reportados por el autor:

| Metrica | NVFP4 | Original |
|---|---|---|
| Descarga | 2,43 GB | 7,32 GB |
| Mismo siguiente token de 100 | 88,9 | 100 |
| Drift | 149,1 | 0 |
| Escritura, 1 chat, tokens/s | 269 | 191 |
| Escritura, 128 chats simultaneos, tokens/s | 22.648 | 13.907 |
| Lectura, tokens/s | 75.122 | 30.686 |
| Bits por parametro (media) | 5,31 | 16 |

## Arquitectura y entrenamiento
La cuantizacion se aplica sobre ibm-granite/granite-4.2-3b mediante la metodologia DoomQuant de nexus-syntegra, que prioriza la fidelidad al modelo original antes que el tamano del archivo. El resultado se empaqueta en el formato compressed-tensors consumido por vLLM, con un backend de kernel especifico (`linear_backend_per_quant: mixed_precision: humming`) que el autor indica como necesario en el comando de despliegue.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la documentacion proporcionada. El autor indica que la cuantizacion ha sido evaluada sobre 274.050 tokens de texto no visto durante la creacion del modelo, comparando directamente contra el original. Se reporta que el drift de esta version es un 32 % menor que el de la cuantizacion NVFP4 estandar (W4A4) del mismo tamano.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Capacidad de contexto largo: hasta 131.072 tokens, adecuada para documentos extensos.
- Procesamiento multilingue en 12 idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino).
- Pensado para su uso mediante la API de chat completions de vLLM.
- No se documentan capacidades de codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento en la informacion disponible.
- No se documentan etiquetas think.

## Casos de uso
- Analisis de documentos largos: con 131.072 tokens de contexto y una velocidad de lectura de 75.122 tokens/s, el modelo puede ingerir contratos, informes o expedientes extensos y responder preguntas sobre ellos con baja latencia de preprocesado del prompt.
- Atencion al cliente multilingue: el soporte de 12 idiomas permite gestionar conversaciones automatizadas en espanol, frances, aleman y japones entre otros, sobre la API de chat completions de vLLM.
- Despliegue en entornos con memoria limitada: los 2,43 GB de pesos permiten alojar el modelo en GPU de consumo de la serie RTX 50, reduciendo el coste frente a los 7,32 GB del original.
- Servicio de traducion y redaccion asistida: el contexto de 131.072 tokens permite traducir o resumir documentos completos sin truncar.
- Procesamiento por lotes de alto rendimiento: el autor reporta 22.648 tokens/s de escritura con 128 chats simultaneos en una RTX 5090, lo que le hace viable para pipelines de generacion masiva.
- Busqueda aumentada sobre corpus propio (RAG): la velocidad de lectura de 75.122 tokens/s reduce el coste de incluir documentos largos como contexto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento disponibles son las metricas comparativas de cuantizacion frente al original, recogidas en la tabla de especificaciones tecnicas (coincidencia del siguiente token del 88,9 %, drift 149,1 y velocidades de lectura y escritura medidas en una NVIDIA GeForce RTX 5090).

## Requisitos de hardware
- VRAM estimada: el repo ocupa 2,43 GB en disco; no se proporciona una estimacion explicita de VRAM, y el autor advierte que no debe inferirse del recuento de parametros.
- GPU compatibles: el autor indica que el modelo esta disenado para NVIDIA RTX 50 series y B200, por el formato NVFP4.
- No se indica compatibilidad con GPU de serie 40 o anteriores, ni con AMD, Intel o Mac en esta version concreta; el autor remite a otras versiones (GGUF, MLX, W4A16) para esas plataformas.
- Opciones de despliegue: vLLM (probado con la version 0.36.0rc1.dev475+g83481a0be), con el flag `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`.
- Latencia y throughput: 269 tokens/s de escritura con un chat y 22.648 tokens/s con 128 chats simultaneos, 75.122 tokens/s de lectura, medidos en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B-DoomQuant-NVFP4 | 3.659.737.600 | 131.072 | 2,43 GB | apache-2.0 | Foco en lectura rapida de documentos largos; RTX 50 y B200 |
| Granite-4.2-3B-DoomQuant-W4A16 | 3.659.737.600 | no disponible | 2,27 GB | apache-2.0 | Mas rapido con un solo usuario (423 tokens/s); menor volumen |
| Granite-4.2-3B-DoomQuant-W4A16-L | 3.659.737.600 | no disponible | 2,43 GB | apache-2.0 | Menor drift (78,1) al mismo tamano que NVFP4 |
| ibm-granite/granite-4.2-3b (original) | 3.659.737.600 | 131.072 | 7,32 GB | apache-2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias
- Riesgo de alucinacion: el modelo es una cuantizacion con una coincidencia del 88,9 % en la prediccion del siguiente token frente al original, por lo que las diferencias pueden acumularse en generaciones largas.
- Compatibilidad de hardware restringida: NVFP4 requiere GPU NVIDIA RTX 50 series o B200 segun el autor; no es utilizable en series anteriores ni en Apple Silicon sin recurrir a otras versiones.
- Dependencia de version de vLLM: el autor ha probado solo con vLLM 0.36.0rc1.dev475+g83481a0be y advierte que versiones anteriores pueden no reconocer el modelo.
- El recuento de parametros no ha sido verificado; no debe deducirse de el ni el tamano de los pesos ni el consumo de VRAM.
- No se documentan sesgos conocidos, ni capacidades de tool calling, agentes, codigo o vision en la informacion disponible.
- Licencia Apache 2.0 permisiva para uso comercial, sin restricciones adicionales indicadas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por la comunidad es practicamente inexistente.

## Enlaces
- Repositorio principal: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-NVFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Version W4A16: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16
- Version W4A16-L: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-W4A16-L
- Version GGUF: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-GGUF
- Version MLX: https://huggingface.co/nexus-syntegra/Granite-4.2-3B-DoomQuant-MLX-oQ4e
