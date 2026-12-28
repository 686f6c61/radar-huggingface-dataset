# Xylolabs/Ling-3.0-tiny-tt-model

## Resumen
Ling-3.0-tiny-tt-model es un paquete de despliegue, publicado por Xylolabs, que permite ejecutar el modelo inclusionAI/Ling-3.0-tiny sobre hardware Tenstorrent Blackhole P150 (un chip). Incluye un servidor HTTP compatible con la API de OpenAI gestionado por tensix-runner sobre ttNN 0.83.0, de modo que se puede servir el modelo como endpoint de chat o generación de texto sin escribir código específico de la arquitectura.

El repositorio no contiene pesos propios, sino la configuración, scripts y manifiesto que cargan los pesos cuantizados de Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix (formato bfp4, 15,80 GB) y compilan los kernels TT-NN necesarios para el acelerador. El modelo base Ling-3.0-tiny pertenece a la familia Ling 3.0 de inclusionAI, con arquitectura híbrida misturas de atención y tecnología de capas descrita en los tags como bailing_hybrid.

Su relevancia radica en que demuestra una ruta de inferencia completa y reproducible para modelos Ling 3.0 sobre silicio Tenstorrent: descarga, compilación de kernels, arranque del servidor, comprobación de tool calling y parada del servicio con comandos de tt-model-manager. Para desarrolladores que evalúan hardware alternativo a GPU, ofrece una alternativa concreta con arranque en caliente de unos 15 segundos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ling-3.0-tiny (base inclusionAI); tags bailing_hybrid, ejecutada sobre TT-NN en Tenstorrent Blackhole P150 |
| Parametros totales | no disponible en la información proporcionada |
| Parametros activos | no disponible en la información proporcionada |
| Longitud de contexto | 4096 tokens (max_model_len del servidor) |
| Tipos de cuantizacion | bfp4 (weights de referencia, 15,80 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos del modelo base; Apache-2.0 para scripts y manifiesto del bundle |
| Formato de pesos | bfp4 empaquetado como bundle tt-model (repositorio de pesos separado); servidor compatible con OpenAI sobre tensix-runner |

## Arquitectura y entrenamiento
El modelo base Ling-3.0-tiny pertenece a la familia Ling de inclusionAI y los tags del repositorio lo clasifican como bailing_hybrid, lo que indica una arquitectura híbrida. La información disponible no detalla la composición de capas, el número de parámetros ni el número de tokens de entrenamiento. El bundle de Xylolabs no redistribuye los pesos en safetensors ni en GGUF, sino que los referencia desde Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix con cuantización bfp4 y un total de 15,80 GB.

La innovación técnica principal de este paquete está en el stack de ejecución: tensix-runner compila kernels TT-NN (ttnn 0.83.0) para el chip Blackhole P150 y los persiste en el directorio .tt-cache del bundle. El primer arranque compila los kernels y tarda un tiempo variable; los siguientes arrancan en aproximadamente 15 segundos sobre 4 núcleos de Ryzen 9 9950X. El servidor expone una API HTTP compatible con OpenAI con una única secuencia concurrente (max_num_seqs = 1) y una longitud máxima de modelo de 4096 tokens.

## Capacidades
- Generación de texto de propósito general como base de la familia Ling 3.0.
- Modo de razonamiento opcional: el pensamiento está desactivado por defecto y se activa pasando `chat_template_kwargs` con `enable_thinking` a true en la petición.
- Soporte de tool calling: el servidor incluye comprobación de herramientas con `tt-model check --tools` y desde el 27 de diciembre de 2026 devuelve resultados tool en el formato del propio modelo y conserva las etiquetas tool en las respuestas.
- Conversación multi-turno en chat a través de la API compatible con OpenAI, limitada a 4096 tokens de contexto por petición.
- Ejecución íntegra en dispositivo Tenstorrent Blackhole P150 sin dependencia de GPU NVIDIA.
- Servidor HTTP local gestionado por tt-model-manager: arranque, comprobación, parada y descarga con pesos.

## Casos de uso
- Chat local de propósito general en máquinas con una Blackhole P150: se sirve como endpoint OpenAI y se consume desde clientes estándar (curl, bibliotecas openai) sin adaptaciones, aprovechando el contexto de 4096 tokens.
- Aplicaciones de agentes en entorno embedded/Tenstorrent: la combinación de tool calling y modo de pensamiento opcional permite orquestar llamadas a funciones  calculadas en local, sin salir del dispositivo.
- Evaluación de hardware Tenstorrent frente a GPU: el paquete permite medir latencia de arranque (unos 15 s en caliente), consumo y rendimiento en el chip frente a los informes publicados en el repositorio de pesos, que se pueden usar como comparación.
- Prototipado offline y entornos de laboratorio con conectividad limitada: al cargar los pesos desde un bundle local y ejecutar el servidor en loopback, se puede trabajar sin dependencia de servicios en la nube una vez descargado.
- Asistente interno de documentación o consulta técnica con información acotada al contexto: el límite de 4096 tokens obliga a diseñar un pipeline de recuperación (RAG) que seleccione fragmentos breves antes de la generación.
- Generación de texto para pipelines de evaluación de modelos base Ling 3.0: permite obtener salidas del modelo completo en hardware Tenstorrent para comparar calidad y templates frente a las versiones en GPU.
- Base para demos y tutoriales de serving OpenAI-compatible: los comandos de tt-model pull, serve, check y stop documentan una pila reproducible que sirve como plantilla para otros modelos del catálogo de Tenstorrent.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información proporcionada. La model card indica que las mediciones de benchmark y los informes de precisión se publican en Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix, por lo que deben consultarse allí. Del paquete solo se conoce el tiempo de arranque en caliente (unos 15 segundos sobre 4 núcleos de Ryzen 9 9950X) y la restricción de una sola secuencia concurrente en el servidor.

## Requisitos de hardware
- Dispositivo Tenstorrent Blackhole P150 obligatorio; no hay soporte para GPU NVIDIA ni para CPU en este bundle.
- Sistema operativo Linux x86_64.
- Driver TT-KMD versión 2.11 o superior.
- tt-model-manager (tt-model) instalado.
- Toolchain SFPI 7.96.0; install.sh lo provisiona en el entorno virtual del bundle si es necesario.
- Almacenamiento para los pesos cuantizados bfp4 (15,80 GB en el repositorio Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix) más los kernels compilados del directorio .tt-cache.
- Memoria del host no especificada; el arranque de referencia consume 4 núcleos de un Ryzen 9 9950X y completa en unos 15 segundos tras la primera compilación.
- Opciones de despliegue: servidor HTTP compatible con OpenAI integrado en tensix-runner sobre ttnn 0.83.0, más tt-model-manager para descarga, arranque y verificación.
- Límites del servidor: max_num_seqs = 1, max_model_len = 4096.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Dispositivo | Parámetros | Contexto | Cuantización | Licencia |
|---|---|---|---|---|---|
| Ling-3.0-tiny-tt-model | Tenstorrent Blackhole P150 | no disponible | 4096 | bfp4 | MIT (pesos) y Apache-2.0 (bundle) |
| inclusionAI/Ling-3.0-tiny (modelo base) | GPU/CPU típicas | no disponible | no disponible | no disponible | MIT |
| Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix (pesos) | Tenstorrent Blackhole P150 | no disponible | no disponible | bfp4 (15,80 GB) | MIT |
| Alternativa de despliegue estándar en GPU (p. ej. vLLM con pesos bf16) | GPU | no disponible | no disponible | bf16/GGUF | no disponible |

La comparación relevante no es solo de parámetros o contexto, sino de destino de ejecución: este paquete es una ruta de inferencia para silicio Tenstorrent, mientras que el modelo base y sus conversiones habituales están orientados a GPU y CPU. Los datos de rendimiento comparativos no están publicados en la información disponible.

## Limitaciones y advertencias
- El servidor limita a una única secuencia concurrente (max_num_seqs = 1) y a 4096 tokens de contexto; no es adecuado para cargas con alto paralelismo ni conversaciones muy largas.
- El primer arranque compila kernels TT-NN y puede tardar bastante; no muestra progreso, por lo que en automatizaciones conviene precompilar el caché.
- Los pesos bfp4 reducen la precisión frente a formato completo; no hay datos publicados de la magnitud de la pérdida de calidad en la información proporcionada.
- La información sobre idiomas soportados, sesgos y alucinación del modelo base Ling-3.0-tiny no está disponible en este repositorio y debe consultarse en la model card del modelo base.
- Licencia del bundle (Apache-2.0) y de los pesos (MIT) son distintas: cualquier redistribución debe respetar ambas y los avisos de NOTICE.
- Restricción a Linux x86_64 con driver TT-KMD >= 2.11 y un dispositivo Blackhole P150; no es portátil a GPU ni a Apple Silicon sin otras conversiones.
- Marca registrada: el proyecto es comunitario e independiente, no está afiliado ni patrocinado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- El modelo se descargó 0 veces y no tiene likes en la fecha de la consulta, lo que indica un proyecto nuevo sin validación de la comunidad; conviene revisar los informes de precisión publicados en el repositorio de pesos antes de usarlo en producción.

## Enlaces
- Hugging Face del bundle: https://huggingface.co/Xylolabs/Ling-3.0-tiny-tt-model
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Pesos cuantizados para Tenstorrent: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tenstorrent-Tensix
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.0-tiny-tt-model/
- Repositorio tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner (rama/commit referenciados en la card): https://github.com/XylolabsInc/tensix-runner/tree/9941a1df401628eb7399368373cc5fa127e7bc3c
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
