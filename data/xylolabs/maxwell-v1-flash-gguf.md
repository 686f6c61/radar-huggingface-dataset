# Xylolabs/Maxwell-V1-Flash-GGUF

## Resumen

Maxwell-V1-Flash es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por maxwell-model, distribuido bajo licencia Apache 2.0. Esta ficha concreta corresponde a la version cuantizada en GGUF publicada por Xylolabs, pensada para su uso con llama.cpp. El modelo base cuenta con 36.810.559.422 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos de ~37B con activacion dispersa.

La relevancia de esta publicacion radica en que Xylolabs ha generado cuantizaciones de alta calidad (Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) acompanadas de un imatrix propio y de una tabla de divergencia KL frente a BF16, lo que permite evaluar la perdida de fidelidad de cada nivel de cuantizacion antes de desplegar. Ademas, la arquitectura Maxwell requiere una build especifica de llama.cpp (PR #32643), lo que indica que se trata de una arquitectura relativamente nueva dentro del ecosistema ggml.

El modelo esta orientado a generacion de texto conversacional, con soporte declarado para plantillas Jinja (`--jinja`) y contexto de hasta 32K tokens en las configuraciones recomendadas por el autor de la cuantizacion. No se dispone de informacion sobre el numero de parametros activos ni sobre la composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), arquitectura "Maxwell" (soporte via llama.cpp PR #32643) |
| Parametros totales | 36.810.559.422 (~36,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuracion recomendada por el autor de la cuantizacion) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (con imatrix propio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Maxwell-V1-Flash emplea una arquitectura de tipo Mixture of Experts, segun las etiquetas del repositorio (`moe`). La cuantizacion GGUF ha requerido anadir soporte explicito para la arquitectura Maxwell en llama.cpp mediante el PR #32643, lo que sugiere que la topologia de expertos y el enrutamiento no son identicos a los de arquitecturas MoE ya soportadas (Mixtral, Qwen-MoE, DeepSeek-MoE). No se dispone de informacion sobre el numero de expertos, el numero de expertos activos por token ni la dimension de las capas.

En cuanto al entrenamiento, la informacion proporcionada no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similar. La model card del modelo base enlazada desde el repositorio cuantizado no incluye, en el fragmento disponible, estos datos. La unica innovacion tecnica documentada de forma explicita es el uso de un fichero imatrix propio (409,70 MB) para guiar la cuantizacion de los niveles IQ4_XS y Q3_K_M, practica habitual para preservar la calidad en cuantizaciones agresivas de modelos MoE.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat via `--jinja` en llama-server.
- Razonamiento y respuesta a instrucciones en formato chat (la model card incluye evaluacion especifica de "Chat KL" frente a BF16).
- Capacidad de operar con contexto de hasta 32K tokens en las configuraciones de hardware recomendadas.
- Soporte de cuantizacion agresiva hasta Q3_K_M (17,80 GB) manteniendo un top-1 del 70,12% en WikiText-2 respecto a BF16.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con una sola GPU de 24 GB: usando Q4_K_M (22,35 GB) con `--n-cpu-moe 40` se pueden mantener los pesos de expertos en RAM del sistema y el resto en VRAM, lo que permite ejecutar un MoE de ~37B en una RTX 4090 o RTX 3090 con 32K de contexto.
- Servicio de chat conversacional autoalojado: la combinacion de `llama-server` con `--jinja` y una cuantizacion Q6_K o Q8_0 permite montar una API compatible con el formato de chat de llama.cpp para atencion al cliente o asistentes internos, con contexto suficiente para conversaciones largas.
- Evaluacion de calidad de cuantizacion en pipelines de I+D: el repositorio incluye tablas de KL y top-1 frente a BF16 para cada nivel, lo que permite elegir el compromiso tamano/calidad con datos medidos en lugar de estimaciones.
- Inferencia en hardware Apple Silicon: con Mac Studio M5 Max o M5 Ultra (memoria unificada de 128 GB o superior) se puede cargar Q8_0 completo (39,26 GB) y mantener 32K de contexto, util para prototipado sin GPU dedicada.
- Procesamiento por lotes en un solo H100 o H200: cargando Q8_0 en una GPU de 80 GB o 141 GB se obtiene la maxima fidelidad respecto al modelo original, adecuado para tareas de generacion offline donde la calidad prima sobre el coste por token.
- Fine-tuning o destilacion sobre las salidas del modelo: al estar bajo Apache 2.0 y en formato GGUF, se puede usar como generador de datos sinteticos o como referencia para evaluar otros modelos, sin restricciones de licencia para uso comercial.
- Integracion en pipelines de CI/CD para pruebas de regresion de prompts: la cuantizacion Q3_K_M (17,80 GB) permite levantar una instancia ligera en runners con GPU modesta para validar plantillas y flujos conversacionales antes de pasar a produccion con Q6_K o Q8_0.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las metricas de fidelidad de cuantizacion (KL y top-1 frente a BF16) proporcionadas por Xylolabs:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 39,26 GB | 0,063726 | 91,14% | 0,028775 | 94,28% | 0,055147 | 89,94% |
| Q6_K | 30,37 GB | 0,109851 | 88,08% | 0,053008 | 91,80% | 0,093705 | 86,72% |
| Q4_K_M | 22,35 GB | 0,419570 | 77,00% | 0,229617 | 83,10% | 0,400551 | 74,33% |
| IQ4_XS | 19,88 GB | 0,518119 | 74,70% | 0,268583 | 81,61% | 0,464970 | 71,35% |
| Q3_K_M | 17,80 GB | 0,770046 | 70,12% | 0,465470 | 77,63% | 0,815610 | 64,75% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se ofrecen datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 17,80 GB (Q3_K_M) y 39,26 GB (Q8_0) solo para pesos, mas la cache KV en f16 para el contexto configurado.
- GPU recomendadas segun el autor de la cuantizacion:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M con `--n-cpu-moe 40`, 32K de contexto.
  - RTX 5090 (32 GB): Q4_K_M completo, 32K de contexto.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q6_K, 32K de contexto.
  - H100 (80 GB): Q8_0, 32K de contexto.
  - H200 (141 GB), B200 (192 GB), B300 (288 GB): Q8_0, 32K de contexto.
  - RTX PRO 6000 Blackwell (96 GB): Q8_0, 32K de contexto.
- Cabe en GPU de consumo: si, en RTX 3090/4090 mediante offload parcial de expertos a RAM (`--n-cpu-moe 40`), y en RTX 5090 con Q4_K_M completo.
- Apple Silicon: Mac Studio M5 Max (128 GB unificada), M5 Ultra (256 GB o 512 GB) y DGX Spark (128 GB) pueden cargar Q8_0 con 32K de contexto.
- Opciones de despliegue: llama.cpp (build 12603, commit `d890413af`, PR #32643) con `llama-server`; Ollama y vLLM no estan confirmados en la informacion disponible para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Maxwell-V1-Flash (esta ficha, GGUF) | ~36,8B (MoE) | 32K | Apache 2.0 | GGUF | Requiere build especifica de llama.cpp (PR #32643) |
| Modelo base Maxwell-V1-Flash | ~36,8B (MoE) | no disponible | Apache 2.0 | safetensors | Referencia BF16 para las metricas de cuantizacion |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria sin inventar datos. La comparativa mas solida disponible es la del propio modelo frente a su version BF16, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M y niveles inferiores muestran una perdida notable de fidelidad: el top-1 en WikiText-2 cae al 77,00% (Q4_K_M) y al 70,12% (Q3_K_M) respecto a BF16, y el KL se multiplica por 6 y por 12 respectivamente frente a Q8_0. Para tareas sensibles a la precision conviene usar Q6_K o Q8_0.
- Requiere una build no publicada en release estable de llama.cpp (PR #32643, commit `d890413af`); desplegar en produccion implica compilar desde una rama de pull request, con el riesgo de cambios de API o bugs no resueltos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base en la documentacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, debe asumirse y mitigarse con verificacion externa.
- El contexto maximo documentado en las configuraciones recomendadas es de 32K tokens; no se confirma si el modelo base soporta ventanas mayores.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el `NOTICE` del repositorio atribuye la autoria del modelo original a maxwell-model; conviene revisar dicho fichero antes de redistribuir.
- El repositorio tiene un numero muy bajo de likes (1) y fue creado en noviembre de 2026, por lo que la validacion de la comunidad es limitada.
- No hay datos publicados de tool calling, function calling ni capacidades de agente; no deben asumirse en produccion sin pruebas propias.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF
- Modelo base: https://huggingface.co/maxwell-model/Maxwell-V1-Flash
- Pull request de llama.cpp que anade la arquitectura Maxwell: https://github.com/ggml-org/llama.cpp/pull/32643
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina oficial del modelo: https://maxwell-llm.ai/
- Playground oficial: https://maxwell-llm.ai/playground
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks de cuantizacion: https://huggingface.co/Xylolabs/Maxwell-V1-Flash-GGUF/blob/main/BENCHMARKS.md
