# Runedia/MiniCPM-o-5.5-Basalt

## Resumen

MiniCPM-o 5.5 Basalt es una conversion no oficial a 4 bits (NVFP4) del modelo multimodal openbmb/MiniCPM-o-5_5, realizada por Runedia y empaquetada en formato `.basalt` para el motor de inferencia Basalt. El modelo base es de tipo Mezcla de Expertos (MoE) y acepta entradas de texto e imagen para generar texto; en este pack se han omitido los pesos de audio, voz y video, por lo que no admite entrada de audio ni salida de voz ni video.

El empaquetado va dirigido a una bifurcacion (fork) especifica de Basalt, Runedia/basalt-minicpm-o-5.5, que anade soporte de entrada de imagen y reparto entre dos tarjetas graficas. No es un fichero GGUF y no carga en llama.cpp, Ollama, vLLM ni Transformers. Su relevancia practica es concreta: permite ejecutar un MoE multimodal en cuantizacion de 4 bits sobre tarjetas NVIDIA Blackwell (serie RTX 50), con soporte de razonamiento activable o desactivable y de llamadas a herramientas.

El pack ocupa unos 21 GiB en VRAM (22,4 GB de repositorio) y solo se ha probado en una configuracion concreta: RTX 5060 Ti de 16 GB como tarjeta principal y RTX 4080 SUPER de 16 GB como secundaria, sobre Windows. No hay descarga voluntaria de pesos a RAM del sistema, lo que impide ejecutarlo en una unica tarjeta de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion lineal, torre de vision y proyector (modelo base MiniCPM-o 5.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (estructura MoE con 40 capas x 256 expertos enrutados) |
| Longitud de contexto | 32768 tokens en la configuracion de ejemplo (`max-context`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (atencion, atencion lineal y proyecciones de expertos compartidos), FP8 E4M3 (cabeza de salida), BF16 (embeddings de tokens y routers), F32 (normas y estados pequenos), F16 (torre de vision y proyector) |
| Idiomas soportados | Ingles, chino y coreano (en, zh, ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario de Basalt; no es GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es MiniCPM-o 5.5, de OpenBMB, una arquitectura de mezcla de expertos con atencion lineal combinada con atencion estandar en un transformer. El pack conserva 40 capas con 256 expertos enrutados por capa, cuyos pesos se cuantizan a NVFP4; las proyecciones de atencion, atencion lineal y expertos compartidos pasan a Q8_0; la cabeza de salida, a FP8 E4M3; los embeddings de tokens y los routers permanecen en BF16; y las normas y parametros pequenos de estado, en F32. La torre de vision y el proyector se toman tal cual del fichero `MiniCPM-o-5_5-vision-F16.gguf` de OpenBMB, sin cambios.

La conversion parte del checkpoint original en BF16 y aplica un unico redondeo a cada peso cuantizado. El tokenizador y la plantilla de chat son los originales. Los pesos de audio, voz y duplex completo se excluyen del pack. No se incluye drafter (MTP) para decodificacion especulativa.

No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base se entreno con RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacion, con modo de razonamiento activable por defecto o desactivable mediante la plantilla de chat (`enable_thinking`).
- Entrada de imagen: redimensionado a un area maxima de aproximadamente 896x896 pixeles (unos 256 tokens), sin troceado (slicing).
- Llamada a herramientas (tool calls) soportada.
- Razonamiento multi-paso encadenado compatible con flujos de agentes.
- Capacidades multilingues en ingles, chino y coreano.
- No soporta entrada de audio, salida de voz, duplex completo ni video.
- No incluye pesos de salida de voz ni drafter MTP.

## Casos de uso

- Asistente de analisis documental con imagenes: extraccion y resumen de informacion de capturas, diagramas y documentos fotografiados, apoyandose en la entrada de imagen en 896x896 pixeles y 32k tokens de contexto.
- Automatizacion de atencion al cliente en varios idiomas: conversaciones multi-turno en ingles, chino o coreano, con funcionamiento local y sin dependencia de API externa.
- Agentes con llamada a herramientas: integracion de ciclos de razonamiento multi-paso con tool calling en un servidor compatible con OpenAI (`bin/basalt serve`), lo que permite conectar con bases de datos o APIs internas.
- Clasificacion y moderacion de contenido multimodal: envio de imagenes y texto a un modelo compacto en 4 bits ejecutado en hardware de consumo de gama alta, con privacidad por diseno (todo local).
- Generacion asistida de codigo y tutoria tecnica con modo de razonamiento activado, mediante peticiones al endpoint OpenAI-compatible con `enable_thinking` activado.
- Investigacion en cuantizacion: uso del pack como banco de pruebas para comparar NVFP4 frente a BF16 en un MoE multimodal, aunque el autor advierte que no ha medido calidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha medido la calidad frente al checkpoint original en BF16 y que el codificador de imagen no dispone de prueba de paridad contra una referencia. En una prueba privada de 257 preguntas, entre 4 y 5 respuestas contenian caracteres chinos o japoneses sueltos.

## Requisitos de hardware

- VRAM: aproximadamente 21 GiB solo para los pesos, mas la cache KV (configurable en NVFP4).
- Tarjeta principal: obligatoriamente NVIDIA Blackwell (serie RTX 50). Una RTX 40 o anterior como tarjeta principal o unica no funciona.
- Una sola tarjeta de 16 GB no funciona (los pesos solos rondan los 21 GiB).
- Una tarjeta RTX 50 de 24 GB o mas: no probado, se espera que funcione, aunque 24 GB dejan poco margen y conviene reducir `max-context`.
- Dos tarjetas RTX 50: no probado, se espera que funcione; no requiere `PEER_ADA`.
- RTX 50 principal + RTX 40 secundaria en Windows: probado con exito, compilando con `-DPEER_ADA=ON`.
- Mas de dos tarjetas o `gpu-mode split`: rechazado por el motor.
- No hay descarga de pesos a RAM del sistema: todos los pesos deben caber en la VRAM de una tarjeta o de dos en modo `gpu-mode peer`.
- Windows: probado. Linux: no probado, ni compilado ni ejecutado.
- Despliegue: obligatoriamente la bifurcacion Runedia/basalt-minicpm-o-5.5 de Basalt, compilada con `-DBASALT_MODELS=qwen35moe`. Incompatible con llama.cpp, Ollama, vLLM y Transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | MiniCPM-o 5.5 Basalt (NVFP4) | openbmb/MiniCPM-o-5_5 (BF16) | MiniCPM-o-5_5-gguf / vision-F16.gguf |
|---|---|---|---|
| Formato | `.basalt` | safetensors (BF16) | GGUF |
| Cuantizacion | 4 bits NVFP4 + Q8_0/FP8 | BF16 | F16 (torre de vision) / GGUF |
| Entrada de imagen | Si (hasta ~896x896, sin slicing) | Si | Torres de vision reutilizadas por este pack |
| Audio / voz / video | No | Si (segun caracteristicas del modelo base) | No disponible |
| Motor de inferencia | Bifurcacion Basalt (solo) | Transformers y otros | llama.cpp (via GGUF) |
| Hardware | RTX 50 obligatoria; ~21 GiB VRAM | Requiere VRAM considerable en BF16 | Mayor compatibilidad de hardware |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |

No se dispone de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad no medida frente al checkpoint BF16 original; el codificador de imagen carece de prueba de paridad formal.
- En pruebas privadas aparecen caracteres chinos o japoneses sueltos en una pequena proporcion de respuestas, lo que sugiere deriva linguistica en modelos multilingues.
- No admite audio, voz, duplex completo ni video; los pesos correspondientes no estan en el pack.
- No incluye drafter MTP para decodificacion especulativa.
- Requiere compilar una bifurcacion concreta de Basalt; no funciona con GGUF, llama.cpp, Ollama, vLLM ni Transformers.
- Solo se ha probado en una maquina (RTX 5060 Ti 16 GB + RTX 4080 SUPER 16 GB, Windows); el resto de configuraciones son inferencias del autor no validadas.
- No hay offload a RAM del sistema; usar mas de dos GPU o `gpu-mode split` esta expresamente prohibido por el motor.
- La tarjeta principal debe ser Blackwell (RTX 50); una RTX 40 o inferior como principal no funciona.
- Empaquetado no oficial, no respaldado por OpenBMB ni por los autores de Basalt; los cambios se limitan a lo descrito en la model card.
- Licencia Apache 2.0, la misma que el modelo original, con derechos de autor de OpenBMB sobre el modelo base; conviene revisar atribuciones si se redistribuye.
- El repositorio tiene 0 descargas y 0 likes, lo que apunta a un empaquetado reciente y sin validacion de terceros.

## Enlaces

- Hugging Face (pack): https://huggingface.co/Runedia/MiniCPM-o-5.5-Basalt
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Bifurcacion Basalt con soporte de imagen: https://github.com/Runedia/basalt-minicpm-o-5.5
- Guia de uso de la bifurcacion: https://github.com/Runedia/basalt-minicpm-o-5.5/blob/minicpm-o-5.5/docs/models/minicpm-o-5.5.md
- Torre de vision y proyector F16 (GGUF): https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
