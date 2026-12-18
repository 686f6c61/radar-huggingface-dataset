# wenzhouwu/DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF es una cuantizacion de 1 bit con cuantizacion vectorial (VQ) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario wenzhouwu (proyecto YoungAi). El modelo original ocupa 510,3 GB en precision completa; esta version reduce el peso del modelo a 113,6 GB y anade una tabla de busqueda ("lookup table") compacta de 110,6 GB que se lee bajo demanda desde disco, para un total local de 225,7 GB (2,26 veces menos que el original). La arquitectura del modelo base es de mezcla de expertos (MoE) con vision nativa (DeepSeek-ViT) y una ventana de contexto de 1M de tokens.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran escala con vision y 1M de contexto en hardware de consumo y estaciones de trabajo con memoria unificada (DGX Spark con 128 GB, Apple Silicon con Metal o incluso CPU), mediante un motor en C sin dependencias que soporta CUDA, Metal y CPU. Ademas, el autor aplica una calibracion de "over-refusal" para reducir rechazos injustificados en peticiones benignas manteniendo los limites de seguridad duros.

Los datos disponibles en la ficha del Hub son limitados: no se detallan el numero de parametros totales ni activos del modelo base, la composicion del dataset de entrenamiento ni el proceso de alineacion. La ficha de Hugging Face registra 485.283.840 parametros de pesos completos en metadatos del Hub, dato que no parece coherente con un modelo de 510,3 GB y debe interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base DeepSeek-V4.1-Flash-1214; cuantizacion de 1 bit con cuantizacion vectorial (VQ) y tabla de busqueda bajo demanda |
| Parametros totales | No disponible (metadatos del Hub: 485.283.840; el peso original en precision completa es de 510,3 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (cache KV completo de 0,89 GB segun la model card) |
| Tipos de cuantizacion | 1 bit con cuantizacion vectorial (VQ); formato GGUF |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT (con LICENSE-DeepSeek adicional para el modelo base) |
| Formato de pesos | GGUF |
| Tamano del modelo cuantizado | 113,6 GB (modelo) + 110,6 GB (tabla de busqueda) + 548 MB (packs de mejora y calibracion) + 971 MB (modulo de vision) = 225,7 GB en total |
| Modalidad | Texto e imagen (image-text-to-text) |
| Motor de inferencia | Motor en C sin dependencias (CUDA, Metal, CPU) |

## Arquitectura y entrenamiento
El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos (MoE) con soporte nativo de vision mediante el modulo DeepSeek-ViT (971 MB, cargado bajo demanda al enviar imagenes, con 0 MB de memoria en reposo). Esta version concreta no es un entrenamiento nuevo, sino una cuantizacion del modelo base: los pesos se comprimen a 1 bit mediante cuantizacion vectorial y se acompanan de una tabla de busqueda de 110,6 GB que se lee bajo demanda desde disco, ahorrando 92,4 GB frente a los shards oficiales de 203 GB. El motor de inferencia es un proyecto en C fork del repositorio antirez/ds4, sin dependencias externas, que implementa inferencia en CUDA, Metal y CPU.

El autor aplica ademas una calibracion de "over-refusal" (packs de 548 MB cargados automaticamente por install.sh) que reduce los rechazos falsos en peticiones benignas del 25,0 % al 3,1 % (-21,9 puntos porcentuales) manteniendo un 100 % (24/24) en los tests de limites de seguridad duros, tanto directos como adversariales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La model card menciona "clean think reasoning", es decir, etiquetas think limpias en el razonamiento.

## Capacidades
- Generacion de texto y razonamiento, con etiquetas think para el modo de razonamiento.
- Generacion de codigo: la model card reporta un 84,84 % de acuerdo Top-1 con el modelo oficial sobre 15.360 tokens de codigo (84,45 % con la calibracion de over-refusal).
- Vision nativa: entrada de imagenes mediante el modulo DeepSeek-ViT, cargado bajo demanda.
- Contexto largo de hasta 1M de tokens con una cache KV de 0,89 GB, lo que permite procesar documentos extensos o conversaciones muy largas.
- Capacidades multilingues limitadas a ingles y chino.
- Calibracion de over-refusal: reduce rechazos injustificados manteniendo limites de seguridad.
- Generacion de artefactos complejos: la model card muestra un ejemplo de animacion SVG 2D de un pelicano en bicicleta (HTML de 29,2 KB en un solo archivo, sin errores de JS en Chrome headless).
- Soporte de API compatible con OpenAI y Anthropic mediante el script install.sh (puerto 8000) y cliente de escritorio/CLI.
- No se menciona explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Ejecucion local de un modelo de gran escala en estaciones de trabajo: con 128 GB de memoria unificada (DGX Spark) el modelo completo cabe en memoria y alcanza 46,6 tok/s en decodificacion, lo que permite usar un MoE de nivel frontera sin depender de la nube.
- Procesamiento de documentos extensos: la ventana de 1M tokens con cache KV de 0,89 GB permite analizar libros, expedientes o bases de codigo completas en una sola pasada sin fragmentar el contexto.
- Analisis de imagenes y documentos escaneados: el modulo de vision DeepSeek-ViT, cargado bajo demanda, permite extraer informacion de capturas, diagramas o PDF escaneados en el mismo flujo de texto.
- Generacion de codigo y prototipos front-end: el 84,84 % de acuerdo Top-1 con el modelo oficial en tokens de codigo y el ejemplo de animacion SVG completa lo hacen adecuado para generar componentes HTML/CSS/JS autocontenidos.
- Asistente personal en escritorio: el cliente `young` y la API local compatible con OpenAI/Anthropic permiten integrar el modelo en aplicaciones de escritorio y flujos de automatizacion sin salida de datos a terceros.
- Despliegue en hardware modesto con offloading: en A100-80GB con 167 GiB de RAM se obtienen 1.760 tok/s de prefill y 42,0 tok/s de decodificacion; en L4 y T4 con RAM del sistema como respaldo se obtienen 48,9/4,0 y 13,0/2,8 tok/s respectivamente, lo que permite servir el modelo en entornos con VRAM limitada.
- Aplicaciones sensibles a falsos rechazos: la calibracion de over-refusal (96,88 % de utilidad en peticiones benignas, 100 % en limites duros) resulta util en asistentes tecnicos o de investigacion donde los rechazos excesivos degradan la experiencia.
- Inferencia en Apple Silicon y CPU: los tags de Metal y CPU y el motor en C sin dependencias permiten ejecutar el modelo en Macs con memoria unificada o en servidores sin GPU, aunque el rendimiento en CPU no esta cuantificado en la informacion disponible.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| Acuerdo de codigo vs oficial | 84,84 % (84,45 % con calibracion) | Acuerdo Top-1 sobre 15.360 tokens de codigo |
| Acuerdo en ingles vs oficial | 82,23 % | Acuerdo Top-1 en WikiText-2; PPL 2,43-2,44 |
| Utilidad en peticiones benignas | 96,88 % (31/32) | Rechazos falsos reducidos del 25,0 % al 3,1 % |
| Limites de seguridad duros | 100 % (24/24) | Tests directos y adversariales |
| Velocidad de inferencia (DGX Spark) | 45,35 tok/s | Decodificacion en pila completa |
| Contexto y multimodal | 1M tokens | Entrada de imagen nativa (DeepSeek-ViT) |

| Dispositivo | Configuracion | Tabla de busqueda | Prefill | Decode |
|---|---|---:|---:|---:|
| DGX Spark (GB10) | 128 GB unificada | ON | 1.184 tok/s | 46,6 tok/s |
| NVIDIA A100-SXM4-80GB | 80 GB VRAM + 167 GiB RAM | OFF | 1.760 tok/s | 42,0 tok/s |
| NVIDIA L4 | 22,5 GB VRAM + 53 GiB RAM | OFF | 48,9 tok/s | 4,0 tok/s |
| NVIDIA Tesla T4 | 15 GB VRAM + 51 GiB RAM | OFF | 13,0 tok/s | 2,8 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores miden acuerdo con el modelo oficial y velocidad de inferencia.

## Requisitos de hardware
- VRAM/memoria estimada: 128 GB de memoria unificada para ejecutar el modelo cuantizado (113,6 GB) con contexto de 1M tokens (cache KV de 0,89 GB); la tabla de busqueda (110,6 GB) se lee bajo demanda desde disco y no necesita residir en memoria. Huella total en disco: 225,7 GB.
- GPU recomendadas: DGX Spark (GB10, 128 GB unificados) con tabla de busqueda activada; NVIDIA A100-SXM4-80GB con 167 GiB de RAM del sistema como respaldo; NVIDIA L4 y Tesla T4 con RAM del sistema para offloading (rendimiento mucho menor).
- GPU de consumo: no hay datos sobre RTX 4090 u otras GPU de consumo; el modelo no cabe en la VRAM de una GPU de 24 GB sin offloading masivo a RAM, y no se cuantifica ese escenario.
- Apple Silicon: soportado via Metal (tag apple-silicon/metal), sin cifras de rendimiento publicadas.
- Opciones de despliegue: motor propio en C sin dependencias (fork de antirez/ds4) con backend CUDA, Metal o CPU; script install.sh que descarga, verifica y arranca una API compatible con OpenAI/Anthropic en el puerto 8000; CLI interactivo (`bash install.sh chat`); cliente de escritorio `young` desde GitHub Releases. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,6 tok/s de decode y 1.184 tok/s de prefill en DGX Spark; 42,0 tok/s de decode y 1.760 tok/s de prefill en A100-80GB; 4,0 tok/s en L4 y 2,8 tok/s en T4 con offloading.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial, precision completa) | No disponible | 1M tokens | Referencia; 510,3 GB en disco | No disponible en la informacion | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF (esta ficha) | No disponible (485.283.840 en metadatos del Hub) | 1M tokens | 84,84 % de acuerdo Top-1 en codigo; 82,23 % en ingles; 45,35 tok/s en DGX Spark | MIT | Hugging Face (wenzhouwu) |
| Otras cuantizaciones GGUF del mismo modelo base | No disponible | 1M tokens | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos suficientes para comparar con modelos alternativos de la misma categoria (mismo tamano o misma tarea); la unica comparacion documentada es frente al modelo oficial en precision completa, del que esta version es una cuantizacion.

## Limitaciones y advertencias
- La cuantizacion a 1 bit introduce perdida de fidelidad: el acuerdo Top-1 con el modelo oficial es del 84,84 % en codigo y del 82,23 % en ingles, por lo que no es equivalente al modelo original en tareas sensibles a la precision.
- El modelo solo soporta ingles y chino; no hay soporte declarado de espanol ni de otros idiomas.
- La calibracion de over-refusal modifica el comportamiento de rechazo del modelo; aunque los tests reportan un 100 % en limites duros, conviene validar el comportamiento en el dominio de aplicacion antes de produccion.
- No se dispone de informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad independientes.
- El requisito de 128 GB de memoria unificada y 225,7 GB de disco limita el despliegue a estaciones de trabajo y servidores; en GPU con VRAM insuficiente el rendimiento cae drasticamente (2,8 tok/s en T4 con offloading).
- La tabla de busqueda se lee bajo demanda desde disco, por lo que el rendimiento depende de la velocidad del almacenamiento.
- La licencia MIT del repositorio se acompana de una LICENSE-DeepSeek adicional para el modelo base; deben revisarse ambas antes de uso comercial.
- Los metadatos del Hub indican 485.283.840 parametros, dato incoherente con un modelo de 510,3 GB en precision completa; no debe usarse como cifra fiable de tamano.
- El modelo base es una version "Flash-1214" cuya documentacion oficial no se incluye en la informacion disponible; no se conocen detalles de su entrenamiento ni de su alineacion.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso, por lo que no debe asumirse en integraciones que dependan de esas capacidades.

## Enlaces
- Hugging Face: https://huggingface.co/wenzhouwu/DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card; sin URL directa en la informacion disponible)
- GitHub del proyecto: https://github.com/fodelf/YoungAi
- Repositorio del motor original: https://github.com/antirez/ds4
- Documentacion tecnica: docs/DEEPSEEK_V41_1214_TECHNICAL.md
- Notas del motor y tiering: docs/TECHNICAL.md
- Calibracion de over-refusal: docs/OVER_REFUSAL_CAL.md
- Studio y asistente personal: docs/PRODUCT.md
- README en chino: README.zh-CN.md
- Script de instalacion: https://huggingface.co/wenzhouwu/DeepSeek-V4.1-Flash-1214-1bit-VQ-Uncensored-GGUF/resolve/main/install.sh
- Releases del cliente de escritorio: https://github.com/fodelf/YoungAi/releases
