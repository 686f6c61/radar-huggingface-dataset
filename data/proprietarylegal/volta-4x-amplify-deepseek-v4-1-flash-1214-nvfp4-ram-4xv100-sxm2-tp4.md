# ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4

## Resumen

Volta 4X AmPLIfy es un paquete de despliegue, no un modelo nuevo: permite servir DeepSeek-V4.1-Flash-1214 (un transformer MoE de DeepSeek, en su revision NVFP4 de LibertAIDAI) sobre una placa de cuatro Tesla V100-SXM2 de 32 GB (128 GiB de VRAM en total) con offload de todos los expertos a memoria del host. Lo desarrolla Nick Mermiges (PLI Labs / ProprietaryLegal), y publica scripts de instalacion, conversion y arranque que reconstruyen localmente los pesos a partir de checkpoints publicos.

El reto tecnico es el tamano: los 15.360 expertos enrutados ocupan 260 GiB en cuantizacion NVFP4/MXFP4 de 4 bits, casi el doble de la VRAM disponible, de modo que todos residen en RAM del host, dos quintas partes se replican en GPU y el resto se computa en CPU. El motor es una copia modificada de 1Cat-vLLM con kernels v100-skinny para sm70, decodificacion especulativa y atencion de contexto largo.

Es relevante porque demuestra inferencia de un MoE de cientos de miles de millones de parametros sobre hardware de 2018 sin descartar expertos ni cuantizar por debajo de los 4 bits originales, con 114-133 tokens/s de generacion y 524.288 tokens de contexto por chat (tres chats concurrentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (15.360 expertos), tablas Engram y drafter de decodificacion especulativa |
| Parametros totales | no disponible (no se indica el numero de parametros, solo el tamano de los pesos: 260 GiB solo en expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens por chat (se miden 128K en las pruebas de lectura); hasta 3 chats concurrentes |
| Tipos de cuantizacion | NVFP4 / MXFP4 (4 bits), pack original de DeepSeek via LibertAIDAI; sin cuantizacion adicional de los expertos |
| Idiomas soportados | Ingles (tag `en` en el modelo base) |
| Licencia | Codigo Apache-2.0; pesos del modelo base MIT (segun la model card) |
| Formato de pesos | Checkpoint original de 429 GB convertido localmente a 421 GB para el motor; no se publican pesos en esta pagina |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer MoE que incluye 15.360 expertos enrutados, matrices densas, tablas Engram (diseno de memoria de DeepSeek) y un modelo drafter para decodificacion especulativa. El checkpoint de 429 GB proviene de `LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4` (revision `cfb4d6fa`) y la configuracion de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f4`); una tabla de ranking de 55 MB para la cabeza del drafter proviene de `Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4`.

El aporte del paquete es el sistema de ejecucion: un motor derivado de 1Cat-vLLM con soporte para V100 (sm70) mediante kernels v100-skinny, gestion de expertos con offload a RAM del host y reparto de los expertos entre GPU y CPU segun la conversacion. Segun el autor, en 38 textos (22.098 posiciones) el primer token generado coincide con los expertos exactos y matrices densas de DeepSeek en el 96,3 % de las posiciones. No se documentan datos de entrenamiento ni tecnicas de alineacion (RLHF/DPO), ya que el trabajo no entrena el modelo.

## Capacidades

- Generacion de texto en ingles con contexto largo (hasta 524.288 tokens por chat).
- Razonamiento multi-turno extenso: la model card mide la primera palabra de una pregunta corta en un chat de 128K tokens en 0,33 segundos.
- Decodificacion especulativa integrada con drafter propio, con mejor velocidad en codigo que en prosa.
- Computo de expertos en CPU (AVX2) para los expertos no residentes en GPU.
- Concurrencia de hasta 3 chats simultaneos, cada uno de hasta 524.288 tokens.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Modo de razonamiento opcional (la medicion se hace "thinking off" en el caso citado).

## Casos de uso

- Reposicion de un chat de codigo con contexto muy largo: permite mantener conversaciones de hasta 524.288 tokens sobre un repositorio completo usando hardware V100 existente, aprovechando que el drafter acelera la generacion de codigo (133 tokens/s en las mediciones).
- Analisis de documentos extensos (contratos, expedientes): carga de prompts de 128K en 19 segundos y respuesta con latencia de primera palabra de 0,33 segundos, adecuado para consultas sobre un documento de gran tamano.
- Evaluacion y pruebas de inferencia de MoE en GPU antigua: banco de pruebas para investigadores que quieran medir el rendimiento de offload a RAM en sm70 antes de invertir en GPUs mas nuevas.
- Despliegue on-premise con aislamiento de datos: el motor se ejecuta sobre una estacion local con 308-411 GiB de RAM y cuatro V100, sin enviar informacion a servicios externos.
- Servicio de atencion en tres hilos concurrentes: hasta 3 chats simultaneos comparten el nodo, util para prototipos de asistente con un equipo reducido.
- Reproducibilidad de un checkpoint comunitario: los scripts convierten y verifican cada archivo contra un checksum, lo que sirve para auditorias y para reconstruir el entorno exacto de pruebas.
- Investigacion academica sobre atencion de largo contexto: el sistema expone el comportamiento de un MoE con expertos en RAM en contextos de 128K a 524K, un punto de partida para estudios de latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Si aparecen mediciones de rendimiento propias del sistema, medidas el 2026-12-26 en cuatro V100-SXM2 32 GB a 200 W, con Threadripper PRO de 12 nucleos y temperatura 0:

| Metrica | Valor |
|---|---|
| Generacion de texto (prosa) | 114 tokens/s |
| Generacion de texto (codigo) | 133 tokens/s |
| Lectura de prompt de 128K tokens | 19 s |
| Primera palabra de seguimiento en chat de 128K (thinking off) | 0,33 s |
| Chats concurrentes | 3 (cada uno hasta 524.288 tokens) |
| Coincidencia del primer token con el modelo exacto | 96,3 % (38 textos, 22.098 posiciones) |

## Requisitos de hardware

- VRAM: cuatro Tesla V100-SXM2 de 32 GB en una unica placa NVLink, 128 GiB en total; los 260 GiB de expertos se reparten entre VRAM (dos quintas partes) y RAM del host.
- RAM del host: 308 GiB minimo, 411 GiB recomendado; el primer arranque carga 289 GB de expertos en memoria.
- CPU: ocho nucleos con AVX2 (en las pruebas, Threadripper PRO de 12 nucleos).
- GPU: solo V100-SXM2; no se documenta soporte para A100, H100 ni RTX 4090 en esta version.
- Almacenamiento: unos 890 GB de disco para el checkpoint, la conversion y el entorno.
- Driver NVIDIA: de 550 a 580; sistema probado Ubuntu 24.04.
- Opciones de despliegue: motor propio (copia modificada de 1Cat-vLLM); no se indica soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 114-133 tokens/s en generacion, 19 s para un prompt de 128K y 0,33 s de primera palabra en un seguimiento de 128K. Los chats concurrentes se reparten la velocidad de uno.
- Riesgo: no se han probado la descarga completa de 429 GB y la conversion en una sola pasada ni otros procesadores, memorias o drivers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Volta 4X AmPLIfy (DeepSeek-V4.1-Flash-1214 NVFP4) | no disponible (260 GiB solo en expertos) | 524.288 tokens | NVFP4/MXFP4 (4 bits) | Apache-2.0 (codigo), MIT (pesos) | 4x V100-SXM2 32 GB, NVLink, 308-411 GiB RAM |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | no disponible | no disponible |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | no disponible |
| Volta 8X AmPLIfy (EXL3, 8x V100, PP2xTP4) | no disponible | no disponible | EXL3 | no disponible | 8x V100-SXM2 |

Las cifras de los modelos de referencia no se detallan en la informacion proporcionada; la comparativa solo se apoya en el nombre y la configuracion del despliegue.

## Limitaciones y advertencias

- La velocidad depende del tipo de texto: el codigo se redacta mas rapido que la prosa; un tema nuevo arranca mas lento hasta que sus expertos se cargan en las GPUs.
- Los chats que escriben a la vez se turnan, por lo que una respuesta puede pausarse varios segundos.
- El primer arranque lee 289 GB de expertos en memoria, con una espera inicial muy alta.
- La coincidencia con el modelo original es del 96,3 % en el primer token, pero no se han publicado mediciones de calidad en tareas (MMLU, HumanEval, GSM8K, etc.).
- Solo se han probado: cuatro V100-SXM2 32 GB con NVLink, Threadripper PRO de 12 nucleos, driver 550-580 y Ubuntu 24.04; otros entornos no estan validados.
- La model card no contiene los archivos de pesos: todo se descarga y convierte localmente a partir de paginas de terceros; es necesario verificar checksums.
- Idioma: unicamente ingles.
- Uso comercial: el codigo es Apache-2.0 y los pesos MIT segun la model card; comprobar las licencias de los checkpoints de origen antes de usar en produccion.
- Riesgo de alucinacion: no hay informacion evaluada; un modelo de esta familia puede generar contenido incorrecto en contextos muy largos o en dominios poco cubiertos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4
- Repositorio GitHub del motor y scripts: https://github.com/ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4
- Tablas de rendimiento detalladas: https://github.com/ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4/blob/main/docs/speed.md
- Creditos: https://github.com/ProprietaryLegal/Volta-4X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-RAM-4xV100-SXM2-TP4/blob/main/CREDITS.md
- Checkpoint NVFP4 de origen: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Configuracion del modelo DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante Volta 8X (EXL3): https://huggingface.co/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Motor base 1Cat-vLLM: https://github.com/1CatAI/1Cat-vLLM
- Kernels v100-skinny: https://github.com/dnv2003/v100-skinny
- PLI Labs: https://proprietarylegal.ai/labs.html y https://proprietarylegal.ai
