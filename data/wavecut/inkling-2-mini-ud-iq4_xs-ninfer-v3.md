# WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3

## Resumen

Inkling 2 Mini es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) con arquitectura de transformer con bucles ("looped transformer"), desarrollado por Thinking Machines. Cuenta con 26.400 millones de parametros totales y 3.400 millones activos por token, lo que permite una inferencia mucho mas economica que un modelo denso del mismo tamano. El modelo base se distribuye bajo licencia Apache 2.0 y esta disponible en Hugging Face.

La ficha que nos ocupa no es el modelo original, sino un artefacto cuantizado y empaquetado por WaveCut para el motor de inferencia NInfer v3 (en concreto su fork NInfer-all). El artefacto parte del GGUF UD-IQ4_XS publicado por Unsloth y conserva los bloques ggml byte a byte, sin recuantizar las matrices: el motor multiplica los bloques directamente. Ademas incluye la torre de vision en Q8_0, el borrador DSpark del release original y el borrador DFlash2 de incoai para decodificacion especulativa.

Su relevancia actual radica en que demuestra un flujo de despliegue local de un MoE multimodal con capacidades de razonamiento, tool calling y decodificacion especulativa, todo dentro de un unico archivo de aproximadamente 16,5 GB (en la revision con DFlash2) que cabe en GPUs de consumo alto o en configuraciones con memoria de host fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer MoE con atencion por ventana y sinks; vision tower ViT integrado |
| Parametros totales | 26.400 millones (26,4B) |
| Parametros activos | 3.400 millones (3,4B) por token |
| Longitud de contexto | No disponible de forma explicita; la atencion usa ventana de 1.024 posiciones en la mayoria de capas y atencion completa en las capas 5, 11, 17 y 23 |
| Tipos de cuantizacion | UD-IQ4_XS (heredada del GGUF de Unsloth); matrices en NVFP4 (20 de 24 capas), Q5_K, Q4_K, IQ4_XS, Q5_0, IQ4_NL, Q8_0, Q6_K; torre de vision en Q8_0; DFlash2 en Q8_G32 (grupos de 32); vectores y escalas en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; no compatible con llama.cpp estandar ni con NInfer upstream) |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles: 24 capas almacenadas se ejecutan como 48 visitas. El preludio (capas 0-5) se ejecuta una vez, el nucleo (capas 6-17) se ejecuta tres veces reutilizando los mismos pesos, y la coda (capas 18-23) se ejecuta una vez. Cada visita mantiene sus propias claves, valores e historiales de convolucion. La atencion usa 24 cabezas de consulta sobre 8 cabezas KV de dimension 128, sin rotacion posicional, con una tabla aprendida de 1.024 distancias y sinks; las capas 5, 11, 17 y 23 atienden a todas las posiciones y el resto a una ventana de 1.024.

La capa MoE tiene 128 expertos enrutados, 8 activos por token, con puntuaciones sigmoideas y sesgo de seleccion, activacion SiTU sobre [gate; up] de anchura 1152 y sin experto compartido. La tabla de tokens y la cabeza de salida no estan atadas: 201.024 filas, 200.058 puntuadas, con soft cap de 30. La torre de vision es un ViT con fila de clase, filas de posicion redimensionadas, cabezas con rotacion 2D, fusion 2x2, proyector de dos capas y hasta 4.096 posiciones por imagen.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El artefacto de WaveCut no reentrena el modelo: solo lo reempaqueta para NInfer-all, requantizando unicamente las proyecciones del borrador DFlash2 de BF16 a Q8_G32.

## Capacidades

- Generacion de texto y razonamiento, con bloques de razonamiento propios del modelo (etiquetas think).
- Tool calling y function calling: los bloques JSON de llamada a herramienta se devuelven como llamadas OpenAI; soporta argumentos estrictos y salida estructurada.
- Razonamiento multi-paso y uso como agente.
- Vision: entrada image-text-to-text mediante torre ViT incluida en el artefacto, hasta 4.096 posiciones por imagen.
- Decodificacion especulativa con el borrador DSpark del release (activo por defecto con una sola peticion), con DFlash2 (`--spec dflash2`) o por busqueda en contexto.
- Decisiones tipadas y reranking.
- Concurrencia de una a ocho peticiones con reutilizacion de prefijo de prompt.
- Enrutado de expertos configurable: en GPU, en memoria de host fijada o leido desde el archivo.
- Capacidades multilingues: no disponibles de forma explicita en la informacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos y devolver respuestas estructuradas; la reutilizacion de prefijo de prompt reduce el coste en sesiones largas.
- Agentes de codigo en pipelines de CI/CD: el soporte de argumentos estrictos y salida estructurada permite invocar herramientas de build, tests y despliegue de forma fiable dentro de un flujo automatizado.
- Analisis de documentos con imagenes: la torre de vision integrada permite extraer informacion de capturas, diagramas o formularios y combinarla con razonamiento textual en una sola pasada.
- Reranking y clasificacion tipada: las decisiones tipadas y el reranking nativos lo hacen adecuado para ordenar resultados de busqueda o clasificar tickets con etiquetas predefinidas.
- Despliegue local en estacion de trabajo: con un archivo de unos 16,5 GB y enrutado de expertos en memoria de host, puede ejecutarse en GPUs de consumo alto sin depender de la nube.
- Prototipado de asistentes multimodales con razonamiento: los bloques de razonamiento propios y la decodificacion especulativa permiten iterar rapido en tareas de analisis complejo con latencia reducida.
- Servicio de inferencia con concurrencia moderada: de una a ocho peticiones simultaneas con reutilizacion de prefijo encaja en equipos con una o dos GPUs para cargas de equipo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa aproximadamente 16,5 GB (revision con DFlash2); la variante sin DFlash2 son 16.595.277.824 bytes y la de torre BF16 son 16.790.806.016 bytes. El repo completo ocupa 67,1 GB por incluir revisiones antiguas.
- GPU recomendadas: no disponibles de forma explicita; por tamano, encaja en GPUs de 24 GB o superiores (RTX 4090, A100 40/80 GB, H100) si los expertos se mantienen en GPU o en memoria de host fijada.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y modelos equivalentes, con enrutado de expertos en memoria de host fijada o leido desde archivo si la VRAM es ajustada.
- Opciones de despliegue: exclusivamente NInfer-all (rama master de iamwavecut/ninfer-all), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream y llama.cpp estandar rechazan el archivo. El borrador DSpark requiere llama.cpp commit `603a99ca` o posterior (release `2026-11-24.1`); DFlash2 requiere release `2026-11-24.7` o posterior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini (base) | 26,4B | 3,4B | No disponible | Apache 2.0 | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling 2 Mini UD-IQ4_XS (Unsloth GGUF) | 26,4B | 3,4B | No disponible | Apache 2.0 | Hugging Face (unsloth/Inkling-2-Mini-GGUF) |
| Este artefacto (WaveCut NInfer v3) | 26,4B | 3,4B | No disponible | Apache 2.0 | Hugging Face (WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3) |

No se dispone de datos de rendimiento comparado con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all; NInfer upstream y llama.cpp estandar lo rechazan. Requiere releases concretas segun el borrador especulativo usado.
- El modelo base es de reciente publicacion y no se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real no esta verificado de forma independiente.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion del modelo base.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue mas alla de lo indicado por el autor del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto depende de un fork mantenido por un particular que solicita patrocinio para costear las GPUs; el mantenimiento a largo plazo no esta garantizado.
- El repositorio incluye revisiones antiguas que elevan el tamano total a 67,1 GB; conviene fijar la revision concreta al descargar.
- El enrutado de expertos en memoria de host o desde archivo puede degradar la latencia respecto a mantenerlos en GPU.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/WaveCut/Inkling-2-Mini-UD-IQ4_XS-NInfer-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork usado): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor del artefacto: https://selit.ski/#contact
