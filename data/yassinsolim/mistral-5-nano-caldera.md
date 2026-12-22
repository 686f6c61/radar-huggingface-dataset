# yassinsolim/Mistral-5-Nano-Caldera

## Resumen

Mistral-5-Nano-Caldera es un paquete de modelo autocontenido en formato `.basalt` que empaqueta una cuantizacion del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, adaptada para ejecutarse sobre GPUs AMD mediante ROCm/HIP a traves del runtime Caldera, un port del proyecto Basalt. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, segun la nomenclatura del identificador `95B-A7B`.

El pack integra en un unico fichero de 59,2 GB los pesos cuantizados, el tokenizador, la plantilla de chat, el codificador de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa. Su relevancia radica en que habilita la inferencia de un MoE de gran escala en GPUs de consumo y profesionales AMD (RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4) con ROCm 7.x o superior, con un mecanismo de offload automatico de expertos a RAM del sistema cuando la VRAM disponible es inferior al tamano completo del modelo.

El autor del pack es `yassinsolim`, que mantiene el proyecto Caldera. El modelo se publico el 22 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 512 expertos enrutados y top 10; incluye codificador de vision y drafter MTP |
| Parametros totales | 95B (segun identificador `NemoChonk-Nano-95B-A7B-Preview`) |
| Parametros activos | ~7B (segun identificador `A7B`) |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo del servidor (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados, MXFP8 para capas densas y de atencion; KV cache en int8 (configurable) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | `.basalt` (contenedor propio de Basalt/Caldera; incluye pesos, tokenizador, chat template, vision encoder y drafter MTP) |
| Tamano del repositorio | 59,2 GB |
| Libreria / runtime | Basalt (port Caldera para ROCm/HIP) |
| GPUs soportadas | AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x+ |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture-of-Experts con 512 expertos enrutados y seleccion top 10 por token, lo que permite activar una fraccion reducida de los 95B parametros totales (~7B activos) en cada paso de inferencia. El pack anade un codificador de vision, lo que indica capacidad multimodal de entrada de imagen, y un drafter MTP para decodificacion especulativa que acelera la generacion autoregresiva.

La cuantizacion aplicada es mixta: MXFP4 (formato de punto flotante de 4 bits con escalas compartidas por bloque) para los expertos enrutados, que concentran la mayor parte del peso, y MXFP8 para las capas densas y de atencion, donde la precision adicional es mas critica para la calidad. La KV cache se almacena en int8 en la configuracion de ejemplo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

Una innovacion operativa del runtime es el offload automatico de expertos: cuando el modelo no cabe integramente en VRAM, los expertos MoE que no residen en GPU se mantienen en RAM del sistema y se transfieren bajo demanda, lo que permite ejecutar el modelo en GPUs con 32 GB o mas de VRAM.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto configurable de hasta 32.768 tokens en la configuracion de ejemplo.
- Procesamiento de imagenes mediante el codificador de vision incluido en el pack (capacidad multimodal de entrada).
- Decodificacion especulativa mediante el drafter MTP integrado, orientada a reducir la latencia de generacion.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes y frameworks existentes.
- Ejecucion en GPUs AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 mediante ROCm/HIP.
- Gestion de memoria hibrida GPU/RAM para modelos que exceden la VRAM disponible.
- Soporte de tool calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en estaciones de trabajo AMD: el pack permite ejecutar el modelo en GPUs RDNA 3 o RDNA 4 con 32 GB o mas de VRAM, descargando a RAM los expertos que no caben, lo que evita depender de hardware NVIDIA o de infraestructura en la nube.
- Servicio de chat compatible con OpenAI: el servidor `basalt serve` expone `/v1/chat/completions`, de modo que aplicaciones existentes construidas sobre el SDK de OpenAI pueden apuntar al endpoint local sin cambios de codigo.
- Asistente multimodal con entrada de imagen: el codificador de vision empaquetado permite enviar imagenes junto con texto en la misma peticion, util para tareas de descripcion, extraccion de informacion o soporte tecnico visual.
- Generacion de texto de contexto largo: con `max-context` configurado a 32.768 tokens y KV cache en int8, el modelo puede mantener conversaciones o procesar documentos extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones y runtimes: `basalt-bench` permite medir throughput y latencia del pack MXFP4/MXFP8 frente a otras configuraciones, util para decidir despliegues en produccion.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP integrado reduce la latencia por token, lo que resulta relevante en bucles agenticos con muchas llamadas cortas al modelo.
- Despliegue en entornos con GPUs heterogeneas AMD: al soportar RDNA 2 a RDNA 4 bajo el mismo runtime, permite reutilizar flotas de GPUs de gama mixta con un unico binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima: 32 GB o mas, con offload de expertos a RAM del sistema para los expertos que no quepan en GPU.
- Tamano del pack en disco: 59,2 GB (fichero `.basalt` unico).
- GPUs recomendadas: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior. No se declara soporte para GPUs NVIDIA en este pack.
- Cabe en GPU de consumo: si, en modelos AMD de gama alta con 32 GB o mas de VRAM (por ejemplo, la familia RDNA 4 de 32 GB), siempre que se acepte el offload a RAM.
- Opciones de despliegue: runtime Caldera (port de Basalt para ROCm/HIP), con servidor HTTP compatible con OpenAI (`basalt serve`) y herramienta de benchmark (`basalt-bench`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor recomienda usar `basalt-bench` para medirlos en el hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime / hardware | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Caldera (este pack) | 95B totales, ~7B activos (MoE) | 32.768 tokens (configuracion de ejemplo) | Mistral 5 Ecosystem Open-Weight License | Basalt/Caldera sobre ROCm/HIP (AMD RDNA 2-4) | Hugging Face, 0 descargas |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95B totales, ~7B activos (MoE) | no disponible | Mistral 5 Ecosystem Open-Weight License | Formatos nativos de Mistral; no disponible en detalle | Hugging Face (modelo base) |
| `jesdga/Mistral-5-Nano-Basalt` | 95B totales, ~7B activos (MoE) | no disponible | Mistral 5 Ecosystem Open-Weight License | Basalt (orientado a CUDA) | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base mencionadas en la model card; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con otros MoE de tamano similar.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" con terminos propios; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- El pack esta orientado exclusivamente a GPUs AMD con ROCm 7.x+; no se declara compatibilidad con CUDA ni con Apple Silicon.
- El offload de expertos a RAM del sistema degrada el throughput respecto a la ejecucion integra en VRAM; el rendimiento real dependera del ancho de banda de la memoria del sistema.
- La cuantizacion MXFP4 en los expertos enrutados puede introducir perdida de calidad frente a los pesos originales en precision completa; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No se declaran idiomas soportados ni resultados de benchmarks, por lo que no es posible verificar el rendimiento en castellano ni en tareas estandar.
- El modelo puede alucinar; no se documentan mecanismos de mitigacion ni datos de entrenamiento que permitan evaluar sesgos.
- El repositorio no registra descargas ni valoraciones, y el runtime Caldera es un proyecto de terceros; conviene auditar su madurez antes de usarlo en produccion.
- El limite de contexto de 32.768 tokens corresponde a la configuracion de ejemplo del servidor, no necesariamente al maximo nativo del modelo base.

## Enlaces

- Repositorio del pack en Hugging Face: https://huggingface.co/yassinsolim/Mistral-5-Nano-Caldera
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Runtime Caldera (ROCm/HIP): https://github.com/yassinsolim/caldera
- Proyecto Basalt original: https://github.com/jesdga95/basalt
- Pack Basalt de referencia: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
