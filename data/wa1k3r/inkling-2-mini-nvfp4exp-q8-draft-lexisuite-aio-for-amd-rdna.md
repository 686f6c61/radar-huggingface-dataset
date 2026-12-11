# Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA

## Resumen

Inkling-2-Mini es un modelo de lenguaje desarrollado por Thinking Machines Lab, distribuido originalmente en Hugging Face bajo el identificador `thinkingmachines/Inkling-2-Mini`. Esta ficha describe una cuantizacion comunitaria publicada por el usuario Wa1k3r, que empaqueta el modelo en formato GGUF de 8 bits (Q8_0) con un cabezal de borrador para decodificacion especulativa y, opcionalmente, la torre de vision del modelo original. El paquete se distribuye junto a LexiSuite, una plataforma de inferencia local escrita en Rust que incluye motor (LexiEngine), panel de control (LexiPanel), sistema operativo de arranque por USB (LexiOS) y kernel (LexiKernel), orientada especificamente a GPUs AMD RDNA.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con transformer en bucle ("looped transformer") y una ventana de contexto declarada de 524.288 tokens, segun las etiquetas del repositorio. Los pesos cuantizados suman aproximadamente 26.700 millones de parametros totales y el archivo GGUF principal ocupa 18.900 millones de bytes (17,6 GiB) en su variante con vision. El repositorio completo alcanza 151,4 GB debido a que incluye imagenes de sistema completas ademas de los pesos.

La relevancia de esta publicacion es doble: por un lado, demuestra que es posible ejecutar un modelo MoE de ~26.700 millones de parametros con contexto de 524.288 tokens en una unica GPU de consumo AMD (Radeon RX 7900 XTX, 24 GB) mediante Vulkan; por otro, ilustra un modelo de distribucion "todo en uno" que integra sistema operativo, motor y pesos en una imagen USB arrancable. La version del paquete documentada es `ad31b74` (6 de diciembre de 2026), aunque la version `4431349` (12 de octubre de 2026) no publico archivos nuevos para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer en bucle ("looped transformer") |
| Parametros totales | 26.706.544.272 (~26,7 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 524.288 tokens (declarado en etiquetas; verificado en 24 GB segun el autor) |
| Tipos de cuantizacion | Q8_0 (8 bits) con cabezal de borrador; etiqueta adicional "nvfp4" en el nombre del archivo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `lexisuite-license` (licencia propia, enlazada en el repositorio LexiSuite) |
| Formato de pesos | GGUF (dos variantes: con y sin torre de vision) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines Lab, se describe en las etiquetas como una mezcla de expertos (MoE) construida sobre un transformer en bucle, es decir, un transformer cuyas capas se reutilizan en varias pasadas internas para incrementar la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. La ventana de contexto declarada es de 524.288 tokens, lo que situa al modelo en la categoria de contexto largo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de Wa1k3r introduce dos elementos tecnicos destacables. Primero, un cabezal de borrador ("draft head") que habilita decodificacion especulativa: un modelo pequeno propone tokens que el modelo principal verifica en paralelo, reduciendo la latencia por token generado. Segundo, una variante que incorpora la torre de vision del modelo original, lo que permite entrada de imagenes; esta torre se ejecuta en el procesador (CPU), no en la GPU, segun la model card. El motor de inferencia, LexiEngine, esta escrito en Rust y utiliza Vulkan como backend sobre GPUs AMD RDNA (probado en RDNA3, RX 7900 XTX). No se detalla la composicion del dataset de entrenamiento del modelo base ni innovaciones adicionales como atencion lineal o decodificacion especulativa nativa mas alla del cabezal de borrador anadido en esta cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline declarado `text-generation` y etiqueta `conversational`.
- Razonamiento multi-paso y contexto largo: ventana de 524.288 tokens, adecuada para documentos extensos o conversaciones prolongadas.
- Entrada de imagenes en la variante con torre de vision (`Inkling-2-Mini-NVFP4exp-Q8-draft-vision.gguf`); la torre se ejecuta en CPU.
- Decodificacion especulativa mediante cabezal de borrador integrado, orientada a reducir latencia.
- Ejecucion local en GPUs AMD RDNA mediante Vulkan, sin dependencia de CUDA.
- Integracion con LexiAgent, el agente propio de LexiSuite (55 crates, ~81.000 lineas, 989 tests), supervisado desde LexiPanel.
- Soporte de speech en el paquete completo: sintesis de voz con Kokoro y reconocimiento de voz en streaming con Moonshine (modelos separados incluidos en la imagen todo en uno).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en local: con 524.288 tokens de contexto, el modelo puede ingerir manuales tecnicos, expedientes o bases de codigo completas en una sola pasada, sin fragmentacion, en una estacion de trabajo con GPU AMD.
- Asistente conversacional privado en ingles: desplegado sobre LexiOS desde USB, permite conversaciones multi-turno sin conexion a internet ni envio de datos a terceros, adecuado para entornos con requisitos de confidencialidad.
- Analisis de imagenes en el puesto de trabajo: la variante con torre de vision permite describir capturas, diagramas o documentos escaneados, con la torre ejecutandose en CPU y el resto del modelo en GPU.
- Automatizacion agente supervisada: mediante LexiAgent y LexiPanel, se pueden orquestar tareas multi-paso (consulta de archivos, ejecucion de comandos, resumen de resultados) con supervision humana desde el panel.
- Evaluacion e investigacion de decodificacion especulativa: el cabezal de borrador incluido permite medir ganancias de latencia frente a decodificacion autoregresiva estandar en hardware RDNA3.
- Prototipado de pipelines de voz a texto y texto a voz: la imagen todo en uno integra Kokoro y Moonshine, de modo que se puede construir un asistente hablado completo sin instalar dependencias adicionales.
- Despliegue en hardware de consumo: una Radeon RX 7900 XTX de 24 GB ejecuta el modelo Q8_0 con contexto completo, lo que habilita laboratorios pequenos y desarrolladores individuales sin acceso a GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta cifras de tamano de archivo y verificacion de arranque en maquina virtual (`VM-QUALIFICATION-inkling.json`, nueve comprobaciones), sin metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q8_0 con vision ocupa 18,9 GB (17,6 GiB); la variante sin vision, 18,26 GB (17,0 GiB). Con overhead de contexto y KV cache, se recomienda una GPU de 24 GB para la ventana completa de 524.288 tokens.
- GPU verificada por el autor: AMD Radeon RX 7900 XTX (24 GB, RDNA3) mediante Vulkan.
- Compatibilidad declarada: GPUs AMD RDNA (etiquetas `radeon`, `rdna3`, `rx-7900-xtx`). No se menciona soporte para NVIDIA CUDA ni Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas AMD de 24 GB; no se documenta comportamiento en tarjetas de 16 GB o menos.
- Opciones de despliegue: LexiEngine (motor propio en Rust sobre Vulkan), arranque desde imagen USB con LexiOS y LexiKernel (Linux 7.4-rc4), panel LexiPanel. El formato GGUF sugiere compatibilidad potencial con llama.cpp, pero no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa con cabezal de borrador esta disenada para reducir latencia, pero no se publican cifras de tokens por segundo.
- Almacenamiento: imagen todo en uno de 24,7 GB tras descompresion (requiere USB de 32 GB o mayor); imagen sola de 4,2 GB.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base pertenece a la categoria de MoE de ~26.700 millones de parametros con contexto muy largo, pero no se dispone de cifras comparativas verificadas.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: `lexisuite-license`, una licencia propia distinta de las licencias estandar de codigo abierto; es imprescindible revisar sus terminos antes de cualquier uso comercial. La licencia del modelo base (`thinkingmachines/Inkling-2-Mini`) puede imponer condiciones adicionales.
- Estado de desarrollo: la propia model card marca el estado como "development" y senala que ninguna maquina fisica ha arrancado la version `ad31b74`; las comprobaciones de arranque se ejecutaron en maquina virtual.
- Verificacion de integridad: los archivos incluyen sumas SHA-256; se recomienda verificarlas antes de escribir la imagen en un USB.
- Secure Boot: requiere inscribir el certificado de desarrollo `LexiSuite-Development-SecureBoot.der`/`.pem`; es un certificado de desarrollo, no de produccion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de fidelidad factual; como en cualquier modelo generativo, debe validarse la salida en aplicaciones criticas.
- Sesgos: no se dispone de informacion sobre evaluaciones de sesgo o seguridad del modelo base.
- Dependencia de hardware: el paquete esta optimizado para AMD RDNA con Vulkan; no se documenta soporte para otras plataformas, lo que limita la portabilidad.
- Parametros activos desconocidos: al ser un MoE, el coste computacional real por token depende de los expertos activados, dato no publicado; las estimaciones de VRAM se basan en el tamano del archivo, no en el compute.
- La torre de vision se ejecuta en CPU, lo que puede penalizar la latencia en el procesamiento de imagenes.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Wa1k3r/Inkling-2-Mini-NVFP4exp-Q8-draft-LexiSuite-AIO-for-AMD-RDNA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite
- Licencia LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite/blob/main/LICENSE
