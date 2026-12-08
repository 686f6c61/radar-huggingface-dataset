# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2 es un paquete de pesos cuantizados a 3 bits por peso (3 bpw) del modelo DeepSeek-V4.1-Flash, publicado por el usuario sousekd sobre el checkpoint EXL3 de Diffbot. No se trata de un modelo entrenado desde cero, sino de una distribución de inferencia empaquetada para el runtime HyperFlare de NVIDIA, orientada a su ejecución en dos GPUs RTX PRO 6000 (arquitectura GB202, 96 GB cada una) mediante tensor parallelism de grado 2 (TP2). El modelo original DeepSeek-V4.1-Flash es multimodal (pipeline image-text-to-text) y está pensado para tareas de razonamiento, generación de texto y comprensión de imágenes.

La relevancia de este paquete es de ingeniería de despliegue: combina una cuantización EXL3 de 3 bpw con el runtime HyperFlare, que incluye decodificación especulativa con múltiples tokens de borrador (MTP), gestión de caché de prefijos en host, tablas Engram en RAM y planificación de prefill orientada a latencia. El resultado es un artefacto de 337,2 GB en el repositorio (unos 314 GiB de disco necesarios para la descarga) que permite servir el modelo en hardware profesional de gama alta, no en GPUs de consumo.

El número de parámetros reportado en los safetensors (13.309.977) es inconsistente con el tamaño del repositorio y con el hecho de que el modelo base se sirve en dos GPUs de 96 GB a 3 bpw; se trata probablemente de un recuento parcial o de una convención de empaquetado del runtime, y no debe interpretarse como el tamaño real del modelo. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash; runtime HyperFlare con MTP) |
| Parametros totales | 13.309.977 segun safetensors (dato inconsistente con el tamano del repo; no disponible el recuento real) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el runtime configura cache de prefijos de 8G en host; no equivale a la ventana de contexto) |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado con verificacion de firma del publisher) |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repositorio | 337,2 GB (unos 314 GiB de disco recomendados) |
| Hardware objetivo | 2x NVIDIA RTX PRO 6000 (GB202), TP2 |
| Runtime | NVIDIA HyperFlare + FlashInfer/b12x |
| Modelo base | diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo original DeepSeek-V4.1-Flash en la informacion proporcionada. Lo que si documenta la model card es la capa de despliegue: el paquete se construye sobre el checkpoint EXL3 de 3 bpw publicado por Diffbot, que a su vez cuantiza el modelo DeepSeek-V4.1-Flash. La receta de conversion TP2, el ajuste y los compromisos de memoria estan documentados en el repositorio de AzallazA citado en la model card.

El runtime HyperFlare aporta varias innovaciones de inferencia: decodificacion especulativa con MTP (5 tokens de borrador por defecto, verificacion adaptativa con presupuesto maximo de 32 tokens y alpha 0,8), tablas Engram mantenidas en RAM, cache de prefijos en host con presupuesto de 8 GB y limite de disco a cero, planificacion de prefill orientada a menor time-to-first-token y fusion de colas de prefill. WynnD publico un backport de las correcciones de cache de prefijos que permite reutilizar el historial de conversacion en turnos posteriores con herramientas. No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el pipeline declarado es image-text-to-text, por lo que se asume soporte de entrada multimodal, aunque la model card no detalla las capacidades concretas.
- Comprension de imagenes: el tag image-text-to-text indica que el modelo acepta imagenes junto con texto.
- Decodificacion especulativa MTP: el runtime activa multiples tokens de borrador con verificacion adaptativa, lo que acelera la generacion autoregresiva.
- Cache de prefijos persistente: las correcciones de WynnD permiten reutilizar el historial de conversacion entre turnos, util en flujos con tool calling.
- Soporte de tool calling y agentes: la model card menciona explicitamente "later tool turns" al describir la cache de prefijos, lo que implica uso en flujos de herramientas multi-turno.
- Verificacion de integridad: el runtime comprueba firmas del publisher y puede verificar los pesos almacenados con `--verify-weights`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de inferencia multimodal en infraestructura propia: el paquete esta disenado para dos RTX PRO 6000 con TP2, por lo que encaja en un nodo de servidor dedicado que sirva peticiones image-text-to-text a traves del endpoint HTTP del runtime HyperFlare en el puerto 8000.
- Agentes con tool calling multi-turno: la cache de prefijos en host (8 GB) y las correcciones de checkpoint permiten reutilizar el historial de conversacion entre llamadas a herramientas, reduciendo el coste de reprocesar el contexto en cada turno.
- Asistentes con contexto largo: la configuracion de cache de prefijos en host y la planificacion de prefill orientada a TTFT corto favorecen conversaciones largas donde importa la latencia del primer token.
- Procesamiento por lotes de documentos con imagenes: al aceptar entradas image-text-to-text, puede emplearse para extraer informacion de capturas, formularios o documentos escaneados en pipelines internos.
- Despliegue aislado y verificable: el flujo con `--verify-weights`, firma del publisher y `--offline` permite montar el modelo en entornos sin salida a Internet y con verificacion criptografica de los pesos, adecuado para entornos regulados.
- Evaluacion e investigacion de cuantizacion: el paquete sirve como referencia reproducible para estudiar el impacto de EXL3 a 3 bpw y de la decodificacion especulativa MTP en calidad y latencia frente al checkpoint de origen.
- Servicio interactivo de baja latencia: la politica de planificador `interactive` con orden TTFT mas corto prioriza la respuesta rapida en cargas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza un archivo BENCHMARKS.md en el repositorio, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el paquete esta pensado para 2 GPUs de 96 GB (RTX PRO 6000, GB202) en TP2; no se especifica el reparto exacto por GPU.
- Almacenamiento: aproximadamente 314 GiB de disco para la descarga, sin enlaces simbolicos (`HF_HUB_DISABLE_SYMLINKS=1`).
- Memoria de host: el runtime mantiene ambas tablas Engram en RAM y reserva 8 GB para la cache de prefijos en host; se recomienda `--ulimit memlock=-1:-1`.
- GPU recomendadas: RTX PRO 6000 (GB202) en configuracion de dos unidades. No se documenta soporte para A100, H100 ni GPUs de consumo.
- GPU de consumo: no cabe en GPUs de consumo; el modelo requiere hardware profesional de 96 GB por unidad y dos unidades en total.
- Despliegue: imagen Docker `ghcr.io/wynnd/hyperflare-ds41-exl3:20261124-5ffe4d54-cachefix` sobre el runtime NVIDIA HyperFlare con FlashInfer/b12x. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente; el runtime expone opciones de planificacion (`--scheduler-policy interactive`, `--scheduler-ttft-order shortest`) y decodificacion especulativa MTP para reducir latencia, pero sin cifras publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este paquete (DeepSeek-V4.1-Flash EXL3 3 bpw HyperFlare) | no disponible | no disponible | EXL3 3 bpw | MIT | 2x RTX PRO 6000 (GB202) |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | EXL3 3 bpw | no disponible | 2x RTX PRO 6000 |
| DeepSeek-V4.1-Flash (original) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones del modelo original en la informacion proporcionada, por lo que la comparativa se limita a la cadena de derivacion del paquete.

## Limitaciones y advertencias

- El recuento de parametros de los safetensors (13.309.977) es incompatible con un repositorio de 337,2 GB y con el despliegue en dos GPUs de 96 GB; no debe usarse como referencia del tamano real del modelo.
- El paquete esta atado a un hardware muy concreto (2x RTX PRO 6000 GB202, TP2) y a un runtime especifico (HyperFlare). No es portable a otros backends sin reconversion.
- Requiere aproximadamente 314 GiB de disco y descarga sin enlaces simbolicos; el espacio debe planificarse antes de iniciar.
- El arranque interactivo solicita aprobacion de la clave del publisher; en modo desatendido hay que pasar `--dangerously-approve-key` y `--dangerously-accept-publisher`, lo que relaja las comprobaciones de confianza si no se usa un trust store persistente.
- La licencia MIT se declara en el repositorio, pero se desconoce la licencia del modelo base DeepSeek-V4.1-Flash; conviene verificar los terminos del modelo original antes de un uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La cuantizacion a 3 bpw puede degradar la calidad respecto al modelo original; no se aportan datos comparativos en la informacion disponible.
- La cache de prefijos en host esta limitada a 8 GB y el limite de disco a cero, lo que acota el historial reutilizable en conversaciones muy largas.
- La informacion disponible no incluye datos de entrenamiento ni evaluaciones, por lo que no es posible valorar su comportamiento en dominios especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2
- Checkpoint EXL3 de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Receta TP2 y guia de exportacion de AzallazA: https://github.com/AzallazA/RTX-PRO-6000-TP3-Inference-Recipes/tree/bc4716dd66eff58151c2eccc60e77cb7c28fa327/DeepSeek-V4.1-Flash%20Hyperflare-tp2-exl3-20261124
- Runtime NVIDIA HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- FlashInfer/b12x de Local Inference Lab: https://github.com/local-inference-lab/flashinfer
- Backport de cachefix de WynnD: https://github.com/WynnD/hyperflare-inference/compare/5ffe4d54...ds41-20261124-cachefix
- Commit de correccion de snapshot: https://github.com/WynnD/hyperflare-inference/commit/2ade67665ac3ca5df5ca90a7350c47847b41d875
- Backport de checkpoint-pricing: https://github.com/WynnD/hyperflare-inference/commit/63ea3fdaeebd922fb58af7f565b0997f9487f4a5
- Benchmarks: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/main/BENCHMARKS.md
- Notas de construccion: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/main/BUILD.md
- Licencia del modelo: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/20261124/LICENSE
- Avisos de terceros: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/20261124/NOTICE
- Paquete anterior (revision 20261117): https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-HyperFlare-GB202-TP2/blob/20261117/README.md
- Paquete WARMIND DUO: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2
