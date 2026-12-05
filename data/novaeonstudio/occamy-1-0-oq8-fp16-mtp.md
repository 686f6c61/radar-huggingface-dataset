# NovaeonStudio/Occamy-1.0-oQ8-fp16-mtp

## Resumen

Occamy-1.0-oQ8-fp16-mtp es una cuantizacion de 8 bits del modelo Accio-Lab/occamy-1.0, un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con 35.951.822.704 parametros totales y aproximadamente 3.000 millones de parametros activos por token, desarrollado originalmente por Accio-Lab y reempaquetado por Novaeon.Studio para su ejecucion local en Apple Silicon mediante el motor oMLX (Apple MLX). El modelo base pertenece a la familia arquitectonica Qwen3.5/3.6 y esta orientado a tareas agenticas: uso de herramientas, function calling y razonamiento en varios pasos.

La relevancia de esta publicacion es practica: ofrece una version de alta fidelidad (8 bits casi uniforme, con el router en fp16) del modelo base, junto con un perfil de servicio documentado y medido sobre un Apple M5 Max de 128 GB. Ademas, incorpora la cabeza MTP (multi-token prediction) experimental del modelo oficial, aunque el autor advierte que dicha cabeza queda inerte bajo esta cuantizacion y recomienda desactivarla. El contexto nativo es de 262.144 tokens (131.072 en la fase de SFT) y conserva el codificador de vision del modelo original.

El modelo se distribuye con licencia Apache-2.0, solo declara soporte de ingles y su formato de pesos es safetensors en la libreria MLX. Con 134 descargas y 2 me gusta en el momento de la consulta, es un artefacto de nicho orientado a desarrolladores que quieran comparar opciones de 35B-A3B para agentes locales en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de la familia Qwen3.5/3.6 con codificador de vision; 256 expertos (8 enrutados + 1 compartido), 40 capas |
| Parametros totales | 35.951.822.704 (35B) |
| Parametros activos | Aproximadamente 3B por token (35B-A3B) |
| Longitud de contexto | 262.144 tokens nativos; 131.072 en SFT |
| Tipos de cuantizacion | oQ8 (8 bits casi uniforme, grupo de tamano 64, escalas y pesos no cuantizados en fp16); 6,8 a 8,6 bits efectivos por peso |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX); aproximadamente 38 GB en disco, 40,3 GB de repositorio |
| Cabeza MTP | Cabeza oficial occamy-1.0-MTP injertada (language_model.mtp.*), inerte bajo oQ8 segun el autor |
| Motor de inferencia | oMLX (Apple MLX), motor VLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos, de los cuales se enrutan 8 mas 1 compartido por token, lo que da un total de 35B parametros con unos 3B activos. Incorpora un codificador de vision que se conserva intacto en esta cuantizacion, por lo que el pipeline es image-text-to-text. La arquitectura se etiqueta como qwen3_5_moe, es decir, derivada de la familia Qwen3.5/3.6.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo original. Esta publicacion concreta no reentrena el modelo: aplica una cuantizacion de 8 bits con grupo de 64 y escalas en fp16, e injerta la cabeza MTP oficial. El autor documenta que la cabeza MTP no acelera la decodificacion bajo oQ8, por lo que recomienda mantenerla desactivada para evitar computo de borrador desaprovechado. El perfil de servicio optimo medido combina prefill en ANE (con doble ANE, GDN y asistencia de CPU), TurboQuant-KV a 8 bits y desactivacion de la ruta A8, que segun sus pruebas degradaba la decodificacion en contexto largo.

## Capacidades

- Generacion de texto conversacional y razonamiento en varios pasos.
- Uso de herramientas y function calling: seleccion de herramienta, llamadas en paralelo, cadenas secuenciales de herramientas y fidelidad de argumentos.
- Abstencion correcta cuando no se necesita herramienta y ausencia de herramientas inventadas (6/6 en la sonda interna del autor).
- Capacidades multimodales de entrada: texto e imagen hacia texto, con la torre de vision preservada del modelo base.
- Comportamiento agentico orientado a tareas de varios pasos.
- Soporte de contexto largo, hasta 262.144 tokens nativos.
- Modo de razonamiento (thinking) disponible en el modelo base; el autor evaluo IFEval con thinking desactivado.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agente local de uso de herramientas en Mac: el modelo puede gestionar seleccion de herramientas, llamadas en paralelo y cadenas secuenciales con buena fidelidad de argumentos, lo que lo hace adecuado para orquestar APIs y scripts desde un equipo de sobremesa Apple Silicon.
- Automatizacion de tareas de desarrollo en local: con function calling fiable y contexto de hasta 262.144 tokens, puede sostener sesiones largas de edicion asistida, consulta de repositorios y ejecucion de comandos a traves de herramientas.
- Analisis de documentos e imagenes: al conservar el codificador de vision, permite extraer informacion de capturas, diagramas o documentos escaneados y continuar la conversacion sobre ellos.
- Asistente conversacional de contexto largo: la ventana nativa de 262.144 tokens permite resumir o consultar corpus extensos sin truncar, con decodificacion que se mantiene por encima de 40 tok/s hasta unos 64.700 tokens de contexto en el hardware medido.
- Evaluacion y comparacion de modelos 35B-A3B: sirve como referencia reproducible en formato oMLX para comparar fidelidad de cuantizacion, latencia y calidad agentica frente a otras alternativas del mismo tamano.
- Prototipado de agentes en estaciones de trabajo Apple: con 128 GB de memoria unificada los expertos permanecen residentes y el modelo se puede mantener cargado para pruebas iterativas, con carga en frio de 18 a 36 segundos.
- Servicio de inferencia privado en local: al ejecutarse integramente en el equipo, es adecuado para flujos con datos sensibles que no deben salir de la maquina.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido por el autor sobre Apple M5 Max de 128 GB con oMLX y el perfil optimo:

| Contexto de prompt | ~0 | ~3,9k | ~7,9k | ~15,9k | ~31,9k | ~64,7k |
|---|---|---|---|---|---|---|
| Decodificacion (tok/s) | 92 | 86 | 82 | 76 | 58 | 43 |
| TTFT (s) | 0,29 | 0,92 | 0,80 | 5,0 | 1,6 | 49 |

Calidad instruccional medida localmente sobre estos pesos (thinking desactivado, verificador oficial de IFEval, 541 prompts y 834 instrucciones):

| IFEval (esta build) | prompt-strict | prompt-loose | inst-strict | inst-loose | media |
|---|---|---|---|---|---|
| Occamy-1.0 oQ8-fp16-mtp | 79,67 | 83,36 | 86,21 | 89,09 | 84,58 |

La model card del modelo base declara IFEval 91,53; la diferencia se atribuye a la cuantizacion de 8 bits y a la configuracion de evaluacion sin cadena de pensamiento. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K para esta build.

## Requisitos de hardware

- Memoria: aproximadamente 38 GB de pesos en disco y en torno a 39 GB al cargar; se recomienda un equipo con al menos 48 GB de memoria unificada y, para contexto largo con expertos residentes, 128 GB.
- Hardware medido: Apple M5 Max con 128 GB de memoria unificada.
- No es compatible con GPU NVIDIA ni con CUDA: los pesos estan en formato MLX y el motor es oMLX.
- Despliegue: exclusivamente mediante oMLX (Apple MLX); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92 tok/s de decodificacion en contexto corto, descendiendo a 43 tok/s hacia 64,7k tokens; TTFT de 0,29 s en contexto corto y de hasta 49 s en el primer prefill grande por picos de compilacion.
- Carga en frio: aproximadamente 18 a 36 segundos.
- Perfil recomendado: prefill en ANE activado (con doble ANE, GDN y CPU), TurboQuant-KV a 8 bits, ruta A8 desactivada, MTP desactivado y sin offload de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Occamy-1.0 oQ8-fp16-mtp (esta build) | 35B totales / ~3B activos | 262.144 | Apache-2.0 | MLX, Apple Silicon | IFEval 84,58 medido en esta cuantizacion; 6/6 en sonda agentica interna |
| Accio-Lab/occamy-1.0 (base) | 35B totales / ~3B activos | 262.144 | Apache-2.0 | Pesos originales | IFEval 91,53 declarado en su model card |
| Qwen3.6-35B-A3B | 35B totales / ~3B activos | no disponible | no disponible | no disponible | Referencia incluida por el autor como asiento retirado de su flota; 5/6 en la sonda interna |
| empero distill | no disponible | no disponible | no disponible | no disponible | Mencionado por el autor como sustituto en la misma clase por ser mas rapido; sin datos publicados en la informacion disponible |

## Limitaciones y advertencias

- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La cuantizacion de 8 bits reduce la calidad frente al modelo base: la propia model card reporta una caida de IFEval de 91,53 a 84,58 en esta build.
- La cabeza MTP injertada no aporta aceleracion bajo oQ8 y debe desactivarse; activarla solo anade computo de borrador desaprovechado.
- La ruta A8 degrada la decodificacion en contexto largo segun las pruebas del autor y se recomienda desactivarla.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la sonda agentica del autor es interna, con solo seis pruebas, y no es comparable con benchmarks publicos de terceros.
- Dependencia total del ecosistema Apple Silicon y de oMLX: no hay pesos GGUF ni soporte para CUDA, lo que limita el despliegue en servidores convencionales.
- El modelo base fue superado en la propia flota del autor por otra alternativa de la misma clase, lo que sugiere que no es la opcion mas rapida disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion ni sobre la estabilidad de la cabeza MTP experimental.
- El rendimiento medido corresponde a un unico equipo (M5 Max de 128 GB); en hardware con menos memoria habria que recurrir a offload de expertos, con impacto no documentado en latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NovaeonStudio/Occamy-1.0-oQ8-fp16-mtp
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Motor oMLX: https://github.com/jundot/omlx
- Novaeon.Studio: https://novaeon.studio
- Paper referenciado en los tags: arxiv:2609.11977 (no se dispone de URL verificada en la informacion proporcionada)
