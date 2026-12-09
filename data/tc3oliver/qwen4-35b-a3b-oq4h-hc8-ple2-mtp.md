# tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tc3oliver para su uso con oMLX, un runtime de inferencia para Apple Silicon. La build aplica una rotacion de Hadamard sobre los pesos y reduce a 2 bits la tabla de embeddings n-gram (el 36% de los pesos de la variante oQ4h-hc8), lo que rebaja el tamano en disco de 35,2 GB a 30,1 GB manteniendo la misma velocidad de decodificacion. El modelo base es un MoE multimodal con vision y tool calling, y esta variante conserva ambas capacidades.

La relevancia de esta ficha es practica: es un checkpoint optimizado para Macs de 48 GB o mas, con decodificacion especulativa mediante una cabeza MTP integrada y una opcion de offload de la tabla n-gram a SSD que reduce el uso de memoria del servidor a unos 22,4 GB. El autor reporta GSM8K de 0,985, HumanEval+ de 0,890 y tool calling de 0,950, con un drift respecto a BF16 (KL medio 0,042) superior al de la build de tabla a 4 bits (0,028) pero con puntuaciones de tarea equivalentes en la practica.

El modelo no es un entrenamiento nuevo: es una distribucion cuantizada del checkpoint Qwen/Qwen4-35B-A3B bajo licencia Apache 2.0. Su interes esta en el equilibrio entre tamano, velocidad y fidelidad en hardware Apple, no en mejoras de capacidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text, con cabeza MTP para decodificacion especulativa |
| Parametros totales | 29.384.309.395 (dato real de safetensors; el nombre comercial indica 35B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible (se han probado prompts de hasta 57K tokens y peticiones de 32K) |
| Tipos de cuantizacion | 4 bits con rotacion de Hadamard en los pesos principales; tabla n-gram a 2 bits; formato oQ de oMLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `mlx`) |

## Arquitectura y entrenamiento

El checkpoint base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad de entrada image-text-to-text, es decir, acepta imagenes y texto y genera texto. Esta build no reentrena el modelo: parte del checkpoint BF16 y aplica cuantizacion de 4 bits con rotacion de Hadamard (etiqueta `hadamard`), una tecnica que reduce el error de cuantizacion distribuyendo los valores atipicos antes de redondear. La tabla de embeddings n-gram, que representa el 36% de los pesos de la variante oQ4h-hc8, se almacena a 2 bits, lo que explica el ahorro de 5,1 GB en disco.

La innovacion operativa es la cabeza MTP (multi-token prediction) integrada, que actua como decodificador especulativo: propone tokens por delante y el modelo principal los valida, acelerando la decodificacion. El autor reporta que con `mtp_enabled` y `mtp_fixed_depth: 1` la velocidad es superior a MTP desactivado en todos los casos probados. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activado por defecto (se desactiva con `enable_thinking: false`).
- Generacion de codigo: HumanEval+ de 0,890 en la evaluacion del autor.
- Matematicas: GSM8K de 0,985.
- Tool calling y function calling: puntuacion de 0,950 y 100 de 100 turnos de llamada a herramienta correctos en una conversacion de 57K tokens.
- Vision: pipeline image-text-to-text, acepta imagenes como entrada.
- Capacidades de agente y razonamiento multi-paso, apoyadas en el contexto largo y el tool calling.
- Decodificacion especulativa mediante cabeza MTP.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo genera funciones y parchea codigo con HumanEval+ de 0,890 y velocidades de 90-100 tokens/s en un M4 Max de 64 GB, sin enviar codigo a la nube.
- Automatizacion de agentes con tool calling: la puntuacion de 0,950 y la fiabilidad en conversaciones de 57K tokens lo hacen adecuado para pipelines de agentes que encadenan llamadas a APIs y herramientas.
- Analisis de documentos e imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o PDFs escaneados junto a texto en una misma peticion.
- Razonamiento matematico asistido: GSM8K de 0,985 permite usarlo para resolver y explicar problemas aritmeticos en herramientas educativas o de validacion.
- Servidor OpenAI-compatible en una red local: oMLX expone `/v1/chat/completions`, de modo que se puede sustituir una API remota por este modelo en prototipos y entornos de desarrollo.
- Procesamiento de contextos largos con memoria limitada: con el offload de la tabla n-gram a SSD, el proceso ocupa unos 22,4 GB, lo que permite atender prompts de 32K tokens en Macs de 48 GB.
- Evaluacion y experimentacion con cuantizacion: util para investigadores que comparan el drift KL de distintas builds (2 bits frente a 4 bits en la tabla) sobre el mismo modelo base.

## Benchmarks y rendimiento

Calidad frente a BF16 y frente a la build de tabla a 4 bits, segun el autor:

| Metrica | Esta build (tabla 2 bits) | oQ4h-hc8 (tabla 4 bits) | BF16 |
|---|---|---|---|
| KL medio vs BF16 | 0,04225 | 0,02820 | referencia |
| KL p99 vs BF16 | 0,5827 | 0,3693 | referencia |
| Acuerdo top-1 con BF16 | 0,8624 | 0,8749 | referencia |
| Perplejidad | 6,951 | 6,927 | 6,923 |
| GSM8K | 0,985 (n=200) | 0,970 (n=200) | no ejecutado |
| HumanEval+ | 0,890 (n=164) | 0,915 (n=164) | no ejecutado |
| Tool calling | 0,950 (n=200) | 0,950 (n=200) | no ejecutado |

KL por categoria (media / p99 / top-1):

| Categoria | Esta build | Build de tabla 4 bits |
|---|---|---|
| Codigo | 0,0090 / 0,120 / 0,962 | 0,0073 / 0,095 / 0,965 |
| Prosa | 0,0257 / 0,173 / 0,702 | 0,0207 / 0,126 / 0,717 |
| JSON de tool call | 0,0273 / 0,488 / 0,920 | 0,0120 / 0,142 / 0,931 |
| Wikitext | 0,1070 / 1,234 / 0,866 | 0,0728 / 0,803 / 0,886 |

Velocidad en Apple M4 Max de 64 GB, una peticion simultanea, 256 tokens de salida:

| Offload | Tokens de prompt | Primer token (s) | Decodificacion (tok/s) |
|---|---|---|---|
| off | 1.133 | 0,70 | 99,5 |
| off | 8.475 | 5,00 | 93,6 |
| off | 33.460 | 20,10 | 89,8 |

## Requisitos de hardware

- VRAM o memoria unificada: 30,1 GB de pesos con la tabla n-gram en memoria; 22,4 GB con `qwen4_ple_ssd_offload` activado. La memoria de contexto se suma aparte.
- Memoria de proceso observada: 27,8 GB de pico en peticiones en frio con offload desactivado; 27,7-27,9 GB con la tabla residente frente a 32,3-32,6 GB de la build de tabla a 4 bits.
- Mac recomendado: 48 GB o mas con offload activado (el autor reporta 3 de 3 peticiones de 32K completadas bajo un limite de 32 GB, con 20 s hasta el primer token). Para 64 GB, esta build o la de tabla a 4 bits segun se priorice tamano o fidelidad. En Macs de 32 GB el autor recomienda la variante oQ3.5h-hc8-ple2.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato esta pensado para MLX en Apple Silicon.
- Despliegue: oMLX (`omlx serve`, puerto 8000 por defecto) con API compatible con OpenAI; requiere `trust_remote_code: true` porque el tokenizer y la plantilla de chat son ficheros Python del modelo base.
- Throughput: 89,8-99,5 tok/s de decodificacion en M4 Max de 64 GB; latencia de primer token de 0,70 s con prompts de 1,1K y 20,10 s con 33K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (oQ4h-hc8-ple2-mtp) | 29,4B (MoE) | no disponible | KL 0,042; GSM8K 0,985; HumanEval+ 0,890 | Apache 2.0 | Hugging Face, 97 descargas |
| Qwen4-35B-A3B-oQ4h-hc8-mtp | 29,4B (MoE) | no disponible | KL 0,028; GSM8K 0,970; HumanEval+ 0,915 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-oQ3.5h-hc8-ple2-mtp | no disponible | no disponible | KL 0,063 | Apache 2.0 | Hugging Face, para Macs de 32 GB |
| Qwen4-35B-A3B-BF16 | 29,4B (MoE) | no disponible | referencia de fidelidad | Apache 2.0 | Hugging Face; demasiado grande para la maquina de pruebas del autor |

## Limitaciones y advertencias

- El drift respecto a BF16 es mayor que en la build de tabla a 4 bits (KL medio 0,042 frente a 0,028), y el peor caso p99 en JSON de tool call sube a 0,488 frente a 0,142; el autor advierte que las puntuaciones de tarea no reflejan ese deterioro, por lo que puede aparecer en produccion con llamadas a herramientas complejas.
- La categoria wikitext es la mas afectada (KL medio 0,107, p99 1,234), lo que sugiere mayor degradacion en texto enciclopedico o de estilo formal.
- El modelo base no ha sido evaluado contra BF16 en tareas por falta de memoria en la maquina de pruebas; las comparaciones de tarea son subconjuntos muestreados, no ejecuciones de leaderboard, con intervalos del 95% al tamano indicado.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo Python del repositorio (tokenizer y plantilla de chat); conviene revisarlo antes de desplegar en entornos sensibles.
- Dependencia de oMLX y Apple Silicon: no es directamente portable a vLLM, llama.cpp o TGI sin conversion.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse en su repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-ple2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de tabla a 4 bits: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp
- Build para Macs de 32 GB: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-ple2-mtp
- Runtime oMLX: https://github.com/jundot/omlx
