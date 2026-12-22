# ubm/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere es un paquete todo-en-uno en formato `.basalt` (29,1 GB) que empaqueta una cuantizacion GSQ-RCO `IQ3_S` (~3,50 bpw) del fine-tune sin censura Swift-Qwen4-35B-A3B, derivado a su vez del modelo base Qwen4-35B-A3B de Alibaba Cloud. El paquete esta optimizado para GPUs NVIDIA Ampere (`sm_86`, serie RTX 30) y se ejecuta sobre el motor de inferencia Basalt.

El modelo emplea una arquitectura MoE (`qwen4exp`) con 35.000 millones de parametros totales y 3.000 millones activos por token, soporta contexto de hasta 262.144 tokens y modalidades de texto e imagen. Su interes practico reside en que integra en un unico contenedor el proyector de vision, la tabla n-grama Engram comprimida (`hc8`) y un borrador de decodificacion especulativa DFlash2, eliminando la necesidad de descargar shards GGUF separados.

El autor reporta una configuracion verificada de 8 GB de VRAM junto con 32 GB de DDR4 que alcanza unos 130 tokens/s de generacion y contexto activo de mas de 132K tokens, lo que lo convierte en una opcion relevante para desplegar un MoE de 35B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (`qwen4exp`) |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 262.144 tokens (256K); verificado en uso activo a 132K+ |
| Tipos de cuantizacion | GSQ-RCO `IQ3_S` (~3,50 bpw) + tabla n-grama `hc8` comprimida a 8 bits |
| Idiomas soportados | Ingles (en), aleman (de), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor unico `BASALTMF` (29,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) de la familia Qwen4 (`qwen4exp`), con 35B parametros totales y 3B activos por token. Sobre el modelo base Qwen/Qwen4-35B-A3B se aplico un fine-tune derivado (Swift-Qwen4-35B-A3B) de tipo uncensored/abliterated, con guardarrailes de rechazo reducidos respecto a las versiones estandar de Qwen4. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica principal de este paquete no esta en el entrenamiento sino en el empaquetado y la inferencia: cuantizacion mixta GSQ-RCO `IQ3_S` de ISTA-DASLab, tabla n-grama Engram `hc8` integrada para acceso directo por I/O, proyector de vision incluido (`vision/mmproj`) y pesos de un borrador de decodificacion especulativa DFlash2 embebidos. El perfil "Swift Thinking" reduce los tokens de razonamiento redundantes entre un 48 % y un 54 %, segun el autor.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas en modo thinking y modo directo.
- Perfil Swift Thinking: reduce tokens de razonamiento redundantes (48-54 % menos) manteniendo rendimiento en codigo, matematicas y tareas agenticas.
- Soporte multimodal texto-imagen (`image-text-to-text`) mediante proyector de vision integrado, ejecutable en CPU.
- Decodificacion especulativa DFlash2 embebida para acelerar la generacion.
- Contexto largo de hasta 262.144 tokens con cache KV cuantizada (`k8v4`).
- Capacidades multilingues en ingles, aleman y chino.
- Fine-tune uncensored/abliterated con guardarrailes de rechazo reducidos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: con hasta 262.144 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada, manteniendo coherencia en tareas de resumen y extraccion de informacion.
- Asistente de codigo local en estacion de trabajo: el MoE de 3B activos permite ejecutar generacion de codigo en una RTX 3060/3080 con 8 GB de VRAM, integrándose en editores y terminales sin depender de la nube.
- Procesamiento de imagenes y documentos escaneados: el proyector de vision integrado permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas, con el encoder de vision ejecutandose en CPU para liberar VRAM.
- Atencion al cliente multilingue: soporte de ingles, aleman y chino en un mismo paquete, adecuado para despliegues con usuarios de varios idiomas y conversaciones de multiples turnos.
- Razonamiento agentico de varios pasos: el perfil Swift Thinking reduce tokens intermedios sin penalizar tareas agenticas, lo que abarata bucles de planificacion y ejecucion de herramientas.
- Investigacion sobre alineacion y seguridad: al tratarse de un fine-tune abliterated, sirve como material de estudio para evaluar el efecto de la eliminacion de rechazos en modelos MoE.
- Prototipado de pipelines multimodales en hardware de consumo: el contenedor unico simplifica el despliegue en entornos con una sola GPU Ampere y 32 GB de RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de inferencia: aproximadamente 130 tokens/s de generacion con 8 GB de VRAM y 32 GB de DDR4, usando decodificacion especulativa DFlash2, cache KV `k8v4` y contexto verificado por encima de 132K tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB verificados con cuantizacion `IQ3_S` (~3,50 bpw), cache KV cuantizada `k8v4` y reserva de 384 MiB para el sistema.
- GPU recomendadas: NVIDIA Ampere `sm_86` (RTX 3060, 3070, 3080, 3090); el paquete esta optimizado para esta arquitectura.
- RAM del sistema: 32 GB DDR4 en la configuracion probada, necesarios para el streaming directo de la tabla Engram y el offload de vision.
- Cabida en GPU de consumo: si, en RTX 30-Series con 8 GB o mas de VRAM.
- Opciones de despliegue: servidor OpenAI-compatible del motor Basalt (`basalt serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~130 tokens/s de generacion en la configuracion probada; latencia no disponible.
- Flags relevantes: `--vision cpu`, `--kv k8v4`, `--vram-reserve-mib 384`, `--ple-io direct`, `--max-context 262144`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere | 35B totales / 3B activos | 262.144 | BASALTMF (29,1 GB) | Apache-2.0 | Optimizado para Ampere `sm_86`, vision, Engram y DFlash2 integrados |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Modelo base oficial de Alibaba Cloud, con guardarrailes estandar |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GGUF | no disponible | Fine-tune Swift en GGUF; requiere shards y assets separados |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GGUF | no disponible | Cuantizacion GSQ-RCO de referencia sin fine-tune Swift |

## Limitaciones y advertencias

- El modelo es un fine-tune uncensored/abliterated con guardarrailes de rechazo reducidos: puede generar contenido que las versiones estandar rechazarian. Requiere uso responsable y conforme a la legislacion aplicable.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La cuantizacion `IQ3_S` (~3,50 bpw) introduce perdida de fidelidad frente a pesos de mayor precision, aunque el autor la situa por encima de `IQ3_XXS`.
- El paquete esta optimizado para NVIDIA Ampere `sm_86`; el rendimiento en otras arquitecturas (Ada, Hopper, AMD) no esta documentado.
- La ejecucion depende del motor Basalt, un proyecto de terceros; no hay soporte documentado en vLLM, llama.cpp u otros runtimes.
- El offload de vision a CPU y el streaming directo de Engram exigen RAM del sistema (32 GB en la configuracion probada); con menos RAM el comportamiento no esta verificado.
- Idiomas soportados limitados a ingles, aleman y chino; el rendimiento en castellano no esta documentado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del paquete.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones legales del fine-tune uncensored deben evaluarse por caso.

## Enlaces

- Hugging Face: https://huggingface.co/ubm/Swift-Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt-Ampere
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Derivado Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Autor del empaquetado: https://huggingface.co/ubm
