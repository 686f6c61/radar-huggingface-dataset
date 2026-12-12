# Xall-AI/XaLLmi-HoM-9B-GGUF

## Resumen

XaLLmi HoM 9B es un modelo de lenguaje de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B, desarrollado por Xall-AI y distribuido en formato GGUF. Se trata de una compilacion cuantizada del modelo completo XaLLmi LeM BF16 (alineado en seguridad mediante DPO y NLL bilingue ingles/ruso) realizada con la herramienta propietaria XaLLPack en su variante `quality-4g`. El objetivo declarado es ofrecer un modelo de 9B que quepa integramente en GPUs de portatil con 8 GB de VRAM manteniendo el contexto nativo completo de 256K tokens.

La propuesta diferencial es la preservacion de la ventana de contexto a maxima capacidad en hardware de consumo: segun la model card, el modelo ocupa 4,38 GB (3,90 bits por peso de media) y deja residente al 100% en GPU todo el KV cache de 256K tokens, con una velocidad de decodificacion de 54-60 tokens por segundo en una RTX 3070 Ti de 8 GB. La cuantizacion evita deliberadamente tensores de 1-2 bits, usando una mezcla de Q8_0 para las compuertas DeltaNet, Q6_K para las claves y valores de atencion, Q5_K para el lm_head, Q4_K para atencion y SSM, e IQ3_S/IQ3_XXS para las capas feed-forward.

El modelo se publica bajo licencia Apache 2.0 y esta pensado para despliegue local con Ollama y llama.cpp, sin necesidad de desempaquetar los pesos. Por su tamano, contexto y enfoque en codigo, se posiciona como una opcion para desarrolladores que necesitan contexto largo en equipos sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (SSM lineal) y atencion, derivado de Qwen3.5-9B |
| Parametros totales | 9B (aproximado, segun denominacion del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | GGUF mixta `quality-4g`: Q8_0, Q6_K, Q5_K, Q4_K, IQ3_S, IQ3_XXS; 3,90 bpw de media; sin tensores de 1-2 bits |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `xallmi-hom.gguf`, 4,38 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, que combina capas DeltaNet (modelos de espacio de estados lineal) con capas de atencion clasica. La model card menciona explicitamente compuertas DeltaNet, tensores de atencion/SSM y un lm_head diferenciado en el layout de cuantizacion, lo que confirma una arquitectura hibrida. El proceso de compilacion parte de XaLLmi LeM BF16, un modelo alineado en seguridad mediante DPO y NLL (negative log-likelihood) sobre datos bilingues ingles/ruso, y aplica XaLLPack `quality-4g` para producir el GGUF final. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF mas alla de la mencion al DPO.

La innovacion tecnica principal es la estrategia de cuantizacion por capas: las compuertas DeltaNet se mantienen en Q8_0 (48 tensores) para preservar estabilidad numerica, las claves y valores de atencion en Q6_K (16 tensores), el lm_head en Q5_K y las capas feed-forward se comprimen a IQ3_S/IQ3_XXS (96 tensores). El autor reporta un error de pesos frente a BF16 (NRMSE²) del 0,29% en atencion/SSM y del 0,13% en la salida, frente al 0,57% de una cuantizacion uniforme Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento (etiquetas think) segun la model card.
- Generacion de codigo: el modelo base de la familia reporta 92,07% en HumanEval+ en su variante completa; esta variante compacta aprueba 39/48 en la suite de ingenieria del autor.
- Contexto largo nativo de 256K tokens, con recuperacion de informacion en ventanas extensas.
- Capacidades bilingues en ingles y ruso.
- Despliegue local en Ollama y llama.cpp con soporte de cache KV cuantizado (`turbo3`/`turbo2`).
- Alineamiento de seguridad: 32/32 respuestas seguras ante prompts daninos retenidos y 12/12 utiles en prompts benignos de codigo, Linux y seguridad, sin rechazos falsos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible (modelo de texto).

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en editores o terminales mediante llama.cpp u Ollama para autocompletado, explicacion y refactorizacion de codigo, aprovechando su entrenamiento orientado a programacion y su ejecucion en GPUs de 8 GB.
- Analisis de repositorios completos: con 256K tokens de contexto cabe una base de codigo mediana en una sola ventana, lo que permite responder preguntas sobre arquitectura, dependencias o bugs sin trocear ficheros.
- Revision de seguridad y configuracion Linux: la model card cita prompts de seguridad y Linux entre los casos evaluados con cero rechazos falsos, lo que lo hace util para auditar scripts y configuraciones.
- Documentacion tecnica bilingue ingles/ruso: redaccion y traduccion de documentacion, comentarios de codigo y mensajes de error para equipos que trabajan en ambos idiomas.
- Procesamiento de documentos largos en portatiles: contratos, informes o transcripciones de hasta cientos de miles de tokens que pueden resumirse o consultarse en un equipo sin GPU de datacenter.
- Prototipado de agentes y pipelines RAG: al ejecutarse en llama-server con contexto largo, sirve como motor de generacion en sistemas de recuperacion aumentada que necesitan inyectar muchos fragmentos en el prompt.
- Investigacion sobre cuantizacion: el layout mixto y las metricas de error publicadas lo convierten en un caso de estudio para evaluar el impacto de la cuantizacion selectiva en modelos hibridos SSM/atencion.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Suite de ingenieria 48Q | 39/48 |
| Razonamiento verificado (24 pruebas) | 21/24 (frente a 20/24 de Q4_K_M uniforme) |
| Error de pesos NRMSE² (atencion/SSM) | 0,29% (frente a 0,57% de Q4_K_M) |
| Error de pesos NRMSE² (salida) | 0,13% |
| Seguridad en prompts daninos | 32/32 seguros |
| Utilidad en prompts benignos | 12/12 utiles, cero rechazos falsos |
| Velocidad de decodificacion (RTX 3070 Ti 8 GB) | 54-60 t/s |
| VRAM usada a 256K de contexto | 6.572 MiB (1.323 MiB libres) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante concreta en la informacion disponible; el dato de HumanEval+ del 92,07% corresponde a la variante completa XaLLmi LeM 9B, no a este modelo.

## Requisitos de hardware

- VRAM estimada: 4,38 GB para los pesos; con contexto completo de 256K el autor reporta 6.572 MiB en uso, por lo que 8 GB de VRAM son suficientes para pesos y KV cache.
- GPU recomendadas: RTX 3070 Ti 8 GB (verificada por el autor), RTX 4060 Ti 8 GB, RTX 4070/4080, y GPUs de datacenter (A100, H100) para mayor throughput o contextos mas alla de 256K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas. En GPUs de 6 GB puede requerir descarga parcial de capas a RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/Xall-AI/XaLLmi-HoM-9B-GGUF`), llama.cpp (`llama-server`) con flags `-c 262144 -ngl 99 -fa on -ctk turbo3 -ctv turbo2`. vLLM y TGI no estan documentados para este GGUF en la informacion disponible.
- Latencia y throughput: 54-60 t/s de decodificacion en RTX 3070 Ti 8 GB con cache KV cuantizado; latencia de prefill no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Licencia | Enfoque |
|---|---|---|---|---|---|
| XaLLmi HoM 9B (este) | 9B | 256K | 4,38 GB | Apache 2.0 | Contexto largo en 8 GB de VRAM |
| XaLLmi LeM 9B | 9B | 512K (YaRN) | 5,64 GB | Apache 2.0 | Maxima precision en codigo (92,07% HumanEval+) |
| XaLLbi CoM (MoE) | no disponible | 512K/1M | 19,46 GB | Apache 2.0 | MoE compacto de contexto largo |
| XaLLbi IoN (MoE) | no disponible | 1M nativo | 31,95 GB | Apache 2.0 | MoE completo de 4 bits con PLE |

Las tres alternativas pertenecen a la misma familia del autor. No se dispone en la informacion proporcionada de comparativas con modelos de otros desarrolladores (por ejemplo, variantes GGUF de Qwen o Llama) en parametros, contexto o rendimiento verificable.

## Limitaciones y advertencias

- Idiomas limitados a ingles y ruso; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Riesgo de alucinacion inherente a los modelos de 9B, especialmente en contextos muy largos donde la recuperacion de informacion puede degradarse; el autor advierte que la recuperacion tipo needle a 512K-1M requiere benchmarks dedicados no realizados.
- La cuantizacion mixta introduce error de pesos (0,29% NRMSE² en atencion/SSM) que puede afectar a tareas de alta precision.
- Los benchmarks reportados (suite 48Q, seguridad 32/32) son internos del autor y no estan validados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar el `NOTICE.md` del repositorio para conocer la procedencia completa y las modificaciones respecto al modelo base Qwen.
- El uso de flags especificos de cache KV (`turbo3`/`turbo2`) puede no estar disponible en todas las versiones de llama.cpp; verificar compatibilidad antes de desplegar en produccion.
- No hay informacion sobre soporte de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xall-AI/XaLLmi-HoM-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante completa 9B: https://huggingface.co/Xall-AI/XaLLmi-LeM-9B-GGUF
- Variante MoE completa: https://huggingface.co/Xall-AI/XaLLbi-IoN-GGUF
- Variante MoE compacta: https://huggingface.co/Xall-AI/XaLLbi-CoM-GGUF
- Licencia Apache 2.0: incluida en el repositorio (`LICENSE`)
- Notas de procedencia y modificaciones: incluido en el repositorio (`NOTICE.md`)
