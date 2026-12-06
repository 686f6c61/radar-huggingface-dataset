# orphytype/Qwen4-35B-A3B-UD-IQ3_S-kestrel

## Resumen

Qwen4-35B-A3B-UD-IQ3_S-kestrel es un paquete de pesos preformateados del modelo Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos), redistribuido por el usuario orphytype a partir de la cuantizacion UD-IQ3_S publicada por unsloth. No se trata de un modelo nuevo ni de un fine-tune: es una conversion de formato orientada a un motor de inferencia concreto, kestrel, desarrollado por el mismo autor y disenado para GPUs Intel Arc de la generacion Xe2 (B580, B570, Pro B50, B60, B65, B70) sobre Windows.

El problema que resuelve es de despliegue: los pesos GGUF convencionales obligan a repartir capas densas y expertos MoE con kernels genericos (SYCL o Vulkan en el caso de llama.cpp), lo que en una GPU de 12 GB como la B580 implica cuellos de botella de ancho de banda y, en algunos flujos, decenas de gigabytes de espacio temporal en disco para el repacking. Este paquete entrega las capas densas ya convertidas a Q8_0_XE2 y los expertos MoE a Q4_0_XE2 alineados a 4K, de modo que kestrel puede ejecutarlos con kernels nativos Level Zero y XMX sin traduccion intermedia.

La relevancia es acotada pero clara: demuestra que un MoE de 35B puede correr a entre 43 y 57,8 tokens por segundo en decodificacion sobre hardware de consumo Intel, con 262K de contexto y vision multimodal, sin usar SSD durante la inferencia. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); detalles de capas y atencion no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (262K), con cache KV en Q4_0 |
| Tipos de cuantizacion | UD-IQ3_S (origen); repacking interno a Q8_0_XE2 en capas densas y Q4_0_XE2 en expertos MoE; proyector multimodal mmproj-F16.gguf |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.kestrel` (propietario del motor kestrel), derivado de GGUF; sidecar PLE y mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional por paso a costa de mantener una huella de memoria considerable. La model card no detalla el numero de capas, la dimension del estado oculto, el numero de expertos por capa ni la estrategia de enrutamiento, por lo que esos datos figuran como no disponibles. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica de este paquete no esta en el entrenamiento sino en el formato. Las capas densas se reempaquetan a Q8_0_XE2 para aprovechar las unidades XMX y DP4A de la arquitectura Xe2 de Intel, mientras que los expertos MoE se almacenan como Q4_0_XE2 con alineacion a 4K, lo que permite streaming directo y ejecucion hibrida GPU + AVX2 con Level Zero. El resultado es una ejecucion sin copias intermedias (zero-copy) y sin el paso de repacking en la maquina del usuario, que en el flujo GGUF habitual requiere unos 50 GB de disco temporal. El motor kestrel mantiene los expertos calientes en VRAM y transfiere los frios sin saturar el SSD.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Vision multimodal: el paquete incluye el proyector mmproj-F16.gguf, por lo que el servidor kestrel puede procesar imagenes ademas de texto.
- Contexto largo: ventana de 262K tokens con cache KV cuantizada en Q4_0, adecuada para documentos extensos o conversaciones multi-turno prolongadas.
- Servidor HTTP compatible con la API de OpenAI, integrado en el binario de kestrel, lo que facilita sustituir backends existentes sin cambiar el codigo cliente.
- Ejecucion hibrida GPU + CPU (AVX2) para los expertos MoE, lo que permite operar en GPUs con menos VRAM que el tamano completo del modelo.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base, no documentadas aqui.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU Intel Arc: un equipo con B580 de 12 GB, Ryzen 5 5600 y 32 GB de DDR4 puede servir el modelo a mas de 43 tok/s en decodificacion, suficiente para asistentes interactivos sin depender de la nube.
- Procesamiento de documentos largos: con 262K de contexto se pueden ingerir contratos, informes o bases de codigo completas en una sola pasada, sin troceado agresivo ni perdida de coherencia entre fragmentos.
- Analisis de imagenes en local: gracias al proyector mmproj-F16, el servidor puede recibir imagenes por la API OpenAI-compatible y devolver descripciones o extraccion de datos, util en entornos con requisitos de privacidad que impiden enviar capturas a servicios externos.
- Backend de desarrollo con API compatible OpenAI: al exponer el endpoint en localhost:8080, se puede apuntar cualquier SDK oficial de OpenAI o herramienta tipo LangChain al motor kestrel y cambiar de proveedor sin reescribir la aplicacion.
- Prototipado de asistentes sobre hardware de consumo: el bajo numero de parametros activos (3B) permite iterar rapidamente en una sola maquina, con tiempos de prefill de casi 600 tok/s en el benchmark publicado.
- Evaluacion de rendimiento de motores de inferencia: el paquete sirve como referencia reproducible para comparar kestrel frente a llama.cpp con backends SYCL y Vulkan sobre el mismo hardware Intel.
- Despliegue en entornos Windows sin contenedores: el binario de kestrel es autocontenido y sin dependencias, lo que simplifica la instalacion en equipos de escritorio corporativos donde Docker no esta disponible.

## Benchmarks y rendimiento

Carga de trabajo: prompt de 34.137 tokens mas generacion de 256 tokens, sobre Intel Arc B580 (12 GB) con Ryzen 5 5600 y 32 GB DDR4, Windows 11.

| Motor | Tiempo total | Prefill | Decodificacion en caliente | Uso de SSD | Relativo a kestrel |
|---|---:|---:|---:|---:|---:|
| kestrel | 65,2 s | 596,6 tok/s | 43,0–57,8 tok/s | 0 % | 1,00x (referencia) |
| llama.cpp (SYCL) | 209,4 s | no disponible | no disponible | no disponible | 3,21x mas lento |
| llama.cpp (Vulkan) | 218,2 s | no disponible | no disponible | no disponible | 3,35x mas lento |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores miden exclusivamente rendimiento de inferencia.

## Requisitos de hardware

- VRAM: la configuracion de referencia usa una Intel Arc B580 de 12 GB; el modelo completo en UD-IQ3_S no cabe integramente en esa VRAM, de ahi la ejecucion hibrida que mantiene expertos calientes en GPU y transfiere los frios.
- GPU compatibles segun la model card: Intel Arc B580, B570, Pro B50, B60, B65 y B70 (arquitectura Xe2). No se menciona soporte para GPUs NVIDIA o AMD.
- CPU: se requiere AVX2 para la parte hibrida; el benchmark usa un Ryzen 5 5600.
- Memoria del sistema: 32 GB de DDR4 en la configuracion medida.
- Almacenamiento: el paquete evita los ~50 GB de espacio temporal que exige el repacking GGUF convencional; el uso de SSD durante la inferencia medida es del 0 %.
- Sistemas operativos: Windows (binario de kestrel sin dependencias). No se documenta soporte para Linux.
- Opciones de despliegue: motor kestrel (MIT) con servidor HTTP compatible OpenAI integrado. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.kestrel` es propietario.
- Latencia y throughput: prefill de 596,6 tok/s y decodificacion de 43,0 a 57,8 tok/s en la configuracion de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---:|---|---|---|
| Qwen4-35B-A3B-UD-IQ3_S-kestrel | 35B | 3B | 262K | `.kestrel` / kestrel | Apache 2.0 | Optimizado para Intel Xe2; 43–57,8 tok/s en B580 |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ3_S) | 35B | 3B | no disponible en esta ficha | GGUF / llama.cpp, Ollama, etc. | Apache 2.0 | Mismo modelo base; portable a multiples backends, pero 3,2–3,35x mas lento en el benchmark del autor |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible en esta ficha | safetensors / frameworks de entrenamiento | Apache 2.0 | Pesos sin cuantizar; requiere hardware de mayor capacidad |

La comparacion con modelos de otros fabricantes del mismo rango no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.kestrel` es propietario y solo lo lee el motor kestrel; no se puede cargar en llama.cpp, Ollama, vLLM ni TGI, lo que limita la portabilidad y crea dependencia de un unico proyecto.
- El soporte de hardware esta restringido a GPUs Intel Arc Xe2 y a Windows; no hay evidencia de funcionamiento en NVIDIA, AMD, macOS ni Linux.
- El paquete tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado con 16 segundos de diferencia: no hay validacion independiente de la comunidad.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento por idioma; se desconoce la cobertura linguistica real.
- El benchmark publicado lo firma el propio autor del motor, sin comparacion de terceros ni reproduccion externa; conviene tratarlo como indicativo.
- El rendimiento en decodificacion depende de la mezcla de expertos activados por prompt: la horquilla de 43,0 a 57,8 tok/s refleja esa variabilidad.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar por separado las condiciones del modelo base Qwen4 y del motor kestrel (MIT).
- No se dispone de informacion sobre tool calling, modo thinking ni capacidades de agente del modelo base, por lo que no deben asumirse en produccion sin pruebas propias.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/orphytype/Qwen4-35B-A3B-UD-IQ3_S-kestrel
- Modelo base en GGUF (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor de inferencia kestrel: https://github.com/orphytype/kestrel
