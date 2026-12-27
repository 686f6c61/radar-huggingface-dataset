# willyb23/GLM-5.4-MXFP4-FP8-Dense

## Resumen

GLM-5.4 MXFP4-FP8-Dense es una cuantizacion de la familia GLM-5.4 de Z.ai (Zhipu AI), publicada por el usuario willyb23. Se trata de un checkpoint de tipo compressed-tensors que reducen el modelo original de 754 000 millones de parametros y unos 780 GB a 414 GB manteniendo los 754B intactos (sin poda), con los expertos MoE cuantizados a 4 bits (MXFP4) y las capas densas en 8 bits (FP8).

Su relevancia reside en el metodo de calibracion: los 19 200 expertos se ajustaron mediante una variante de GPTQ usando 368 000 tokens reales de codigo, tool calls, matematicas y prosa, y la ultima matriz de cada experto se ajusto frente a la salida del experto original de Z.ai. El resultado es una divergencia KL de 0,047 nats frente al original, notablemente inferior a la del build NVFP4 de RadixArk (0,078 nats).

El modelo esta pensado para ejecutarse en cuatro DGX Spark con red RoCE dedicada, donde la ficha del autor reporta 31 tokens/s en un agente de codigo. La model card incluye un directorio `serve/` con parches y script de arranque para la imagen de vLLM de GLM-5.4 en arm64, que todavia no lo soporta sin ellos. Solo soporta los idiomas ingles y chino segun los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `glm_loop`), con capas densas en FP8 y expertos en MXFP4 |
| Parametros totales | 386 766 156 802 (≈754B segun el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 393 216 tokens por peticion; 400 000 tokens en la cache de atencion agregada (valores probados por el autor en 4 DGX Spark) |
| Tipos de cuantizacion | MXFP4 en expertos y FP8 en capas densas; formato compressed-tensors de vLLM |
| Idiomas soportados | en, zh |
| Licencia | other (licencia `glm-5.4`, con archivo LICENSE propio) |
| Formato de pesos | safetensors (checkpoint compressed-tensors para vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base `zai-org/GLM-5.4`, un transformer de tipo Mixture of Experts de 754B de parametros. No hay informacion sobre el entrenamiento original de GLM-5.4 en la documentacion proporcionada, mas alla de los datos que el autor de la cuantizacion introduce para calibrar.

En cuanto al proceso de cuantizacion, los expertos (19 200 en total) se ajustaron con una tecnica inspirada en GPTQ: se pasaron 368 000 tokens de codigo (varios lenguajes), tool calls, documentacion, matematicas y prosa por GLM-5.4 y se registraron las activaciones exactas que llegan a cada capa de experto; a continuacion los pesos se redondearon secuencialmente compensando el error en los pesos aun abiertos, y la ultima matriz lineal de cada experto se ajusto contra la salida del experto original de Z.ai. Las capas densas conservan los valores FP8 publicados por Z.ai, con un 99,99 % de valores sin cambios.

Segun el autor, la distancia RMS media de la salida de los expertos cuantizados frente al original es del 11,9 % (medida sobre las capas 5, 20, 35, 50, 65 y 76), frente al 16,4 % de la build MXFP4 de RadixArk, el 16,9 % de su NVFP4, el 16,0 % de Inferact y el 12,1 % de canada-quant INT4. La divergencia KL del siguiente token en todo el modelo es de 0,047 nats, con un 94,3 % de coincidencia en la primera eleccion; cuando el original tiene mas del 50 % de seguridad, la coincidencia asciende al 98,1 %.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y modo de esfuerzo configurable (`reasoning_effort` alto probado por el autor).
- Generacion de codigo en varios lenguajes: el autor reporta 161 de 164 tareas de HumanEval resueltas al primer intento en 4 DGX Spark.
- Matematicas: 198 de las primeras 200 preguntas de GSM8K correctas segun la model card.
- Tool calling y function calling, con ejecucion de pruebas y correccion de errores en bucle agente (el autor describe rondas agente con proyecto de 38 000 tokens, lectura de codigo, dos correcciones y ejecucion de tests).
- Flujos agente multi-paso y razonamiento encadenado.
- Compatible con decodificacion especulativa (etiqueta `dflash`, drafter externo `Inferact/GLM-5.4-DFlash2` de 3,8 GB).
- Capacidad de servirse via API OpenAI-compatible de vLLM.

## Casos de uso

- Agente de codigo autonomo: el autor prueba un agente que lee un proyecto de 38 000 tokens, corrige dos bugs mediante tool calls, ejecuta los tests y cierra la tarea; con 393 216 tokens de contexto puede mantener el estado del repositorio y del historial de herramientas sin compactar.
- Servidores de agentes paralelos: la model card reporta dos agentes concurrentes a 17 tokens/s cada uno (frente a 31 tokens/s con uno solo), lo que lo hace adecuado para equipos pequeños que comparten un cluster de cuatro DGX Spark.
- Analisis de repositorios completos: el contexto de 393 216 tokens y el rendimiento de lectura de prompts largos (5900 tokens en 8 s, 23 700 en 27 s, 104 000 en 129 s) permiten indexar y razonar sobre codebases extensas en una sola pasada.
- Asistentes de ingenieria con documentacion tecnica: el entrenamiento del cuantizado incluye documentacion y tool calls, y el modelo produce soluciones codificadas en varios lenguajes con buena precision en tareas tipo HumanEval.
- Resolucion de problemas matematicos con estructuracion: con 198/200 en GSM8K, es util como bloque de razonamiento en pipelines de calculo y analisis de datos en entornos controlados.
- Despliegue en entornos edge de alta capacidad (DGX Spark): su tamano de 414 GB permite servidor inferencia de un modelo de 754B en cuatro nodos locales con red RoCE, sin depender de la nube.
- Integracion como backend OpenAI-compatible: vLLM expone la API `/v1/chat/completions`, lo que permite conectar frameworks de agentes que ya hablan ese protocolo, como demuestra la llamada `curl` incluida en la model card.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Divergencia KL frente al original (8 bits) | 0,047 nats | Medido sobre 45 000 tokens, comparado con 0,078 nats de RadixArk NVFP4 |
| Coincidencia en la primera eleccion | 94,3 % | Con el original >50 % seguro: 98,1 % frente a 97,4 % de RadixArk |
| Error RMS de salida de expertos | 11,9 % | Frente a 16,4 % (RadixArk MXFP4), 16,9 % (RadixArk NVFP4), 16,0 % (Inferact), 12,1 % (canada-quant INT4) |
| GSM8K (primeras 200) | 198 correctas | Informado en la model card |
| HumanEval (164) | 161 resueltas a la primera | Informado en la model card |
| Razon del agente en 4 DGX Spark | 31 tokens/s; primer token en 1,4 s; 40 s por ronda | Ajustes: 393 216 tokens, `reasoning_effort` alto |
| Dos agentes concurrentes | 17 tokens/s cada uno; primer token en 1,9 s; 70 s por ronda | Mismo hardware |
| Lectura de prompts largos | 5900 / 23 700 / 104 000 tokens en 8 / 27 / 129 s | Medido por el autor |

No se han publicado resultados propios de GLM-5.4 original (benchmarks oficiales de Z.ai) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 414 GB en disco (413,7 GB de repo), lo que exige reparto en varios dispositivos; no cabe en una sola GPU de consumo.
- GPU recomendadas: segun el autor, cuatro NVIDIA DGX Spark con interconexion RoCE de 200 Gbit/s por nodo a traves de un switch. Para maquinas con RTX PRO 6000 remite a su build NVFP4 (`willyb23/GLM-5.4-NVFP4-FP8-Dense`). Para otras GPUs funciona como checkpoint compressed-tensors estandar de la imagen de vLLM de GLM-5.4.
- En consumer GPU: no; no hay indicacion de que quepa en RTX 4090 ni similares, dado que el modelo completo pesa 414 GB.
- Despliegue: vLLM con la imagen oficial `vllm/vllm-openai` etiquetada para GLM-5.4 (arm64) mas los parches del directorio `serve/` (Dockerfile, `cluster.env` y `start-ranks.sh`). El autor indica que la imagen oficial no arranca el modelo en los Sparks sin dichos parches.
- Arranque: alrededor de 6 minutos en caliente; 8 minutos en el primer arranque por compilacion y ajuste de kernels.
- Latencia y throughput: 31 tokens/s con un agente, primer token en 1,4 s y 40 s por ronda; 17 tokens/s con dos agentes simultaneos y 70 s por ronda. Se recomienda usar el drafter especulativo `Inferact/GLM-5.4-DFlash2` (3,8 GB).
- Cache de atencion: 400 000 tokens en total, con 393 216 tokens maximos por peticion.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Contexto | Fidelidad al original | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.4-MXFP4-FP8-Dense (este) | 754B (386,8B en metadatos Hub) | MXFP4 expertos + FP8 densas | 393 216 tokens (probado) | KL 0,047 nats; expertos 11,9 % | glm-5.4 (other) | Hugging Face, vLLM con parches |
| GLM-5.4-NVFP4 (RadixArk) | mismo modelo base | NVFP4 | no disponible | KL 0,078 nats; expertos 16,9 % | no disponible | Hugging Face |
| GLM-5.4-NVFP4-FP8-Dense (willyb23) | mismo modelo base | NVFP4 + FP8 densas | no disponible | no disponible | glm-5.4 (other) | Hugging Face; recomendado para RTX PRO 6000 |
| GLM-5.4-DFlash2 (Inferact) | 3,8 GB (drafter) | no aplica | no disponible | no disponible | no disponible | Hugging Face; se usa como drafter especulativo |
| GLM-5.4 original (zai-org) | 754B, ~780 GB | 8 bits | 393 216 tokens (segun la propia model card) | referencia | glm-5.4 (other) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles y chino de forma declarada; no hay informacion sobre calidad en castellano.
- El acceso al modelo requiere una licencia `other` asociada a `glm-5.4`; hay que revisar el archivo LICENSE antes de cualquier uso industrial, porque la model card no detalla las condiciones.
- La model card reporta que la imagen oficial de vLLM de GLM-5.4 no arranca el modelo en los DGX Spark sin los parches del directorio `serve/`; usar la imagen oficial sin parches puede fallar.
- El despliegue en cuatro DGX Spark exige una red RoCE dedicada; el autor advierte explicitamente sobre su seguridad y el aislamiento de la red.
- Riesgo de alucinacion: no hay evaluacion de tasas de alucinacion publicada en la informacion disponible.
- Los resultados de GSM8K y HumanEval son mediciones del autor sobre subconjuntos concretos (200 y 164 tareas); no sustituyen una evaluacion completa del modelo base.
- Con dos agentes concurrentes el throughput por agente cae de 31 a 17 tokens/s y la latencia por ronda casi se duplica (40 s a 70 s); conviene planificar la capacidad por encima de un unico proceso.
- El modelo ocupa 414 GB por copia; el autor sugiere compartir los pesos via un montaje NFS de solo lectura para evitar duplicarlos.
- El modelo es una cuantizacion de terceros, no un release oficial de Z.ai; la fidelidad reportada (KL 0,047 nats) es una aproximacion, no equivalencia exacta.

## Enlaces

- Hugging Face: https://huggingface.co/willyb23/GLM-5.4-MXFP4-FP8-Dense
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Build NVFP4 de RadixArk (referencia comparativa): https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Build NVFP4-FP8-Dense del mismo autor (RTX PRO 6000): https://huggingface.co/willyb23/GLM-5.4-NVFP4-FP8-Dense
- Drafter especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Imagen de referencia de vLLM usada por los parches: `vllm/vllm-openai@sha256:81ec2fad27c37c86ad0cc6bec1ba667d84a249eb837cbdc22ea6066a323138a4`
- Guia de despliegue en 4 DGX Spark: el directorio `serve/` dentro del repositorio (Dockerfile, `cluster.env`, `start-ranks.sh`)
