# umutayb/ez-qwen4

## Resumen

ez-qwen4 es un paquete de despliegue publicado por umutayb que empaqueta el modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen) en una unica imagen Docker con vLLM, parcheado con la serie qwen4-fast de extra2byte para habilitar decodificacion especulativa DFlash2. No es un modelo nuevo, sino una receta de inferencia reproducible que detecta la GPU disponible, elige el checkpoint adecuado (NVFP4 o FP8 con expertos en MXFP4), dimensiona la cache KV a la memoria libre y arranca un servidor compatible con la API de OpenAI en el puerto 8000.

El modelo base es un transformer MoE de 35B parametros totales con aproximadamente 3B activos por token, equipado con Qwen Sparse Attention (solo 10 de sus 40 capas mantienen cache KV; las otras 30 usan Gated DeltaNet con estado fijo) y una ventana de contexto nativa de 1M tokens. La propuesta de ez-qwen4 es hacer viable ese modelo en una sola GPU de consumo: en una RTX 5090 de 32 GB reporta 22,97 GiB de pesos en memoria, una cache KV de 4,5 GiB para 619.776 tokens y velocidades de 268-466 tok/s en un solo stream.

Su relevancia actual es practica: demuestra que un MoE de 35B con contexto de un millon de tokens y capacidad multimodal (hasta 8 imagenes por peticion) puede servirse en hardware consumer con cuantizacion NVFP4, cache KV tambien en NVFP4 y decodificacion especulativa, sin renunciar a atencion en BF16 para preservar el recall en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Qwen Sparse Attention (10 de 40 capas con cache KV) y Gated DeltaNet en 30 capas |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | aproximadamente 3B (MoE, segun el sufijo A3B del modelo base) |
| Longitud de contexto | 1M tokens nativo; en RTX 5090 el paquete dimensiona hasta 560k-720k tokens; 619.776 tokens medidos |
| Tipos de cuantizacion | NVFP4 (checkpoint nativo 4-bit), FP8 con expertos convertidos a MXFP4 en carga; cache KV en NVFP4; atencion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (checkpoints NVFP4 y FP8 servidos por vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. Su rasgo arquitectonico principal es Qwen Sparse Attention: solo 10 de las 40 capas mantienen cache KV, mientras que las 30 restantes emplean Gated DeltaNet con un estado fijo pequeno. Esto reduce drasticamente el coste de memoria del contexto largo: segun el autor, la cache NVFP4 consume aproximadamente 8 GiB por millon de tokens.

ez-qwen4 no entrena el modelo, sino que lo sirve. La imagen integra el build de vLLM para Qwen4 con la serie de parches qwen4-fast, que anade decodificacion especulativa DFlash2 con un drafter de 7 tokens de borrador, en lugar de la cabeza MTP. Ademas, mantiene fuera de la GPU la tabla N-gram de 20B parametros (19 GiB, en memoria de host fijada) y el embedding de entrada, y aplica cuantizacion de 4 bits solo donde el autor considera seguro (expertos y cache KV), dejando la atencion en BF16 porque, segun sus pruebas, los pesos de atencion en 4 bits degradan el recall en contexto largo. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto, razonamiento y codigo, con niveles de esfuerzo de razonamiento configurables: `low`, `high`, `xhigh` y `off` (no admite `medium`).
- Procesamiento multimodal: hasta 8 imagenes por peticion; el autor reporta 8/8 imagenes leidas correctamente en una unica peticion.
- Contexto largo de hasta 1M tokens nativo, con recall medido de 10/10 hechos en codigo Python real desde 200k hasta 606.546 tokens.
- Servidor compatible con la API de OpenAI (nombre de modelo `qwen4`, puerto 8000), lo que facilita la integracion con clientes existentes.
- Decodificacion especulativa DFlash2 con 7 tokens de borrador y prefix caching para acelerar la inferencia.
- Soporte de multiples peticiones concurrentes (por defecto 4 streams) y modo solo texto (`MAX_IMAGES=0`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 619.776 tokens de contexto medidos en RTX 5090, el modelo puede ingerir un proyecto entero y responder preguntas sobre el, con recall verificado de 10/10 hechos en codigo Python real hasta 606.546 tokens.
- Asistencia de codigo en produccion sobre hardware consumer: el paquete arranca un endpoint compatible con OpenAI en una unica GPU, lo que permite integrarlo en entornos de desarrollo o pipelines internos sin infraestructura de centro de datos.
- Procesamiento de documentacion extensa: contratos, informes o expedientes de cientos de miles de tokens caben en una sola ventana, evitando estrategias de troceado y recuperacion.
- Analisis de imagenes en lote pequeno: con hasta 8 imagenes por peticion, sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos de trabajo moderados.
- Despliegue en estaciones de trabajo con GPU unica: la imagen detecta la GPU (RTX 5090, RTX 6000 Ada, L40S, H100) y ajusta checkpoint y cache automaticamente, lo que simplifica el aprovisionamiento en equipos individuales.
- Entornos de evaluacion y prototipado: el modo `--dry-run` muestra que haria el script sin descargar pesos ni arrancar el servidor, util para validar requisitos antes de invertir en hardware o almacenamiento.
- Servicio multiusuario ligero: con 4 streams concurrentes y unos 639 tok/s agregados en RTX 5090, es adecuado para equipos pequenos con cargas moderadas.

## Benchmarks y rendimiento

| Metrica (RTX 5090, 32 GB) | Resultado |
|---|---|
| Modelo en GPU | 22,97 GiB |
| Pool KV / contexto | 4,5 GiB / 619.776 tokens |
| Velocidad, un stream (prosa) | aproximadamente 268 tok/s |
| Velocidad, un stream (codigo) | aproximadamente 466 tok/s |
| Velocidad, un stream (razonamiento) | aproximadamente 454 tok/s |
| Cuatro streams, total | aproximadamente 639 tok/s |
| Recall: 10 hechos en codigo Python real | 10/10 de 200k a 606.546 tokens |
| 8 imagenes en una peticion | 8/8 leidas correctamente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Solo la ruta Blackwell fue ejecutada en GPU real; la ruta Ada/Hopper se calcula a partir de las mismas mediciones y de los resultados de qwen4-fast, y no ha sido probada.

## Requisitos de hardware

- VRAM estimada: 22,97 GiB de pesos en RTX 5090 (checkpoint NVFP4) mas 4,5 GiB de cache KV para 619.776 tokens; margen por defecto de 0,5 GiB (`MARGIN_GIB`).
- GPU soportadas: RTX 5090 (Blackwell, 32 GB) con NVFP4 nativo; RTX 6000 Ada, L40S y H100 (Ada/Hopper, 48 GB o mas) con FP8 y expertos en MXFP4, ventana completa de 1M tokens.
- GPU de 24 GB: rechazadas explicitamente por falta de espacio para modelo mas cache KV.
- GPU anteriores a Ada: rechazadas por ausencia de kernels FP8 o FP4.
- RAM de host: unos 24 GiB libres para mantener la tabla N-gram en memoria; con menos, se lee desde disco y el rendimiento baja. En WSL2 conviene vigilar la "Shared GPU memory" de Task Manager, que debe mantenerse cerca de los 22 GiB fijados y no crecer.
- Despliegue: imagen Docker con vLLM parcheado; API compatible con OpenAI en el puerto 8000. No se mencionan llama.cpp, Ollama ni TGI como alternativas.
- Throughput medido: 268-466 tok/s por stream y aproximadamente 639 tok/s con cuatro streams en RTX 5090.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El paquete no ha sido probado en la ruta Ada/Hopper: el autor indica que esas cifras se calculan a partir de las mediciones en Blackwell y de los resultados de qwen4-fast, sin validacion en GPU real.
- En GPUs de 24 GB y en hardware anterior a Ada el despliegue se rechaza directamente; no hay ruta de fallback a cuantizaciones menores.
- Requiere unos 24 GiB de RAM de host para funcionar a plena velocidad; con menos, la lectura de la tabla N-gram desde disco penaliza el rendimiento.
- En WSL2, Windows puede respaldar la GPU con RAM del sistema de forma silenciosa y degradar la velocidad sin aviso; es necesario comprobar la memoria compartida tras la primera carga.
- El nivel de razonamiento `medium` no esta soportado; solo `low`, `high`, `xhigh` y `off`.
- La serie de parches esta fijada a una version concreta de vLLM (`0.1.dev26393+gf247de72b`) y la imagen base a un digest especifico, lo que limita la actualizacion independiente de componentes.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica del modelo base en la documentacion proporcionada.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no detalla condiciones adicionales sobre los checkpoints NVFP4 o el drafter de RadixArk.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umutayb/ez-qwen4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Serie de parches qwen4-fast: https://github.com/extra2byte/qwen4-fast
