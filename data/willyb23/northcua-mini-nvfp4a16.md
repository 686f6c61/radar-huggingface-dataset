# willyb23/NorthCUA-Mini-NVFP4A16

## Resumen

NorthCUA-Mini-NVFP4A16 es una cuantizacion no oficial de beipo-ai/NorthCUA-Mini, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros con 3.000 millones activos, entrenado para computer use y agentes, y construido sobre Qwen3.5. La cuantizacion la ha realizado el usuario willyb23 y reduce el checkpoint de 70,2 GB a 23,9 GB mediante el esquema NVFP4A16 de compressed-tensors, almacenando los expertos enrutados en FP4 (E2M1) y manteniendo el resto en BF16.

El modelo resuelve un problema muy concreto: ejecutar un modelo de vision-lenguaje de 35B con capacidad de agente sobre una unica GPU, con margen para contextos largos. Con los pesos ocupando 22,3 GiB en vLLM, un modelo que originalmente requeria repartir carga entre varias tarjetas cabe ahora en una sola GPU Blackwell de 96 GB (RTX PRO 6000) y se sirve sin flags adicionales, eligiendo vLLM automaticamente el kernel Marlin FP4 para MoE.

Es relevante ahora para desarrolladores que quieran probar agentes que operan interfaces graficas (clic, escritura, lectura de pantalla) en local o en infraestructura propia, con licencia Apache-2.0 y un formato compatible con los endpoints de OpenAI. El modelo soporta modo de razonamiento configurable, tool calling y entrada multimodal de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer MoE con atencion lineal (Gated DeltaNet) y atencion estandar; codigo `qwen3_5_moe` |
| Parametros totales | 35.000 millones (35B) segun la model card del autor |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | hasta 65.536 tokens (flag `--max-model-len 65536` usado en la prueba) |
| Tipos de cuantizacion | NVFP4A16: expertos enrutados en FP4 (E2M1) con escala FP8 (E4M3) por cada 16 pesos y escala global FP32 por matriz; resto de pesos en BF16; activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, formato `nvfp4-pack-quantized` de compressed-tensors; tamano del repo 24,0 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y 3B activos por token, combinando atencion estandar con atencion lineal Gated DeltaNet. Cuenta con 256 expertos enrutados por capa a lo largo de 40 capas, con proyecciones gate, up y down; ademas incluye un experto compartido, router, embeddings, LM head, codificador de vision y merger, todos en BF16 en esta cuantizacion. La cuantizacion afecta unicamente a las proyecciones gate, up y down de los expertos enrutados, y las activaciones permanecen en BF16 (de ahi el sufijo A16).

La cuantizacion se realizo sin datos de calibracion (data-free), mediante redondeo al mas cercano con las funciones NVFP4 de compressed-tensors, procesando una matriz de experto cada vez. Los expertos originales estan almacenados fusionados y aqui se separan por experto. Las proyecciones gate y up de cada experto comparten una escala global, de modo que vLLM puede fusionarlas en una unica matriz con una sola escala. El error relativo de pesos medido (norma de Frobenius en expertos muestreados de todos los shards) es del 9,49% de media y del 9,55% maximo, valor tipico del redondeo NVFP4 al mas cercano. El checkpoint parte de los pesos BF16 publicados en la revision `ca2b95a` del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensar activado por defecto; el chat template de Mini lo controla con la clave `reasoning_effort` (no con `enable_thinking`, que es la que usa Nano).
- Entrada multimodal imagen-texto: procesa capturas de pantalla y dialogs, con pipeline `image-text-to-text`.
- Computer use orientado a agentes GUI: el modelo emite coordenadas normalizadas en espacio 0-1000 (`normalized_1000`) que el NorthCUA Harness convierte a pixeles.
- Tool calling y function calling, compatible con los parsers `qwen3_coder` de vLLM.
- Razonamiento multi-paso y uso como agente dentro de un bucle de acciones sobre interfaz.
- Matematicas sencillas en modo razonamiento (ejemplo de la model card: tren que recorre 240 km en 3 horas).
- Compatibilidad con endpoints de OpenAI a traves de vLLM (`/v1`, cliente `openai`).
- Decodificacion especulativa nativa con drafter DFlash de 0,77 GB (`z-lab/Qwen3.5-35B-A3B-DFlash`), que acelera la generacion hasta aproximadamente el doble manteniendo la salida generada por Mini.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de automatizacion de escritorio: el modelo lee capturas de pantalla y devuelve coordenadas normalizadas en el rango 0-1000, que el NorthCUA Harness traduce a pixeles para ejecutar clics y escritura. Es adecuado por su entrenamiento especifico en computer use.
- Soporte tecnico con capturas: analizar capturas de dialogs o errores y responder que pide la interfaz y que botones ofrece, con modo de pensamiento desactivado para respuestas directas y bajas en tokens.
- Automatizacion RPA en produccion: integrar el endpoint OpenAI-compatible de vLLM en pipelines que gestionen formularios o flujos de aplicacion, aprovechando el tool calling con el parser `qwen3_coder`.
- Asistentes con acceso a herramientas: exponer funciones de consulta (clima, bases de datos, APIs internas) mediante tool calling y dejar que el modelo orqueste llamadas en varios pasos.
- Despliegue en una sola tarjeta: con 22,3 GiB de pesos y hasta 65.536 tokens de contexto, un solo servidor Blackwell puede atender cargas de agentes multi-turno con historial largo sin repartir el modelo entre GPUs.
- Generacion acelerada con decodificacion especulativa: acoplar el drafter DFlash de 0,77 GB en vLLM 0.32 para casi duplicar la velocidad en interacciones interactivas donde la latencia percibida importa.
- Evaluacion e investigacion en local: al ser Apache-2.0 y cargarse con transformers y vLLM sin codigo remoto para el drafter, sirve para prototipar agentes antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Dato de calidad | Valor |
|---|---|
| Error relativo de pesos (Frobenius, expertos muestreados, media) | 9,49% |
| Error relativo de pesos (Frobenius, maximo) | 9,55% |
| Tamano del checkpoint | 23,9 GB (desde 70,2 GB) |
| Memoria de pesos en vLLM | 22,3 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 22,3 GiB en vLLM; por defecto vLLM reserva el 92% de la memoria de la GPU, por lo que cabe con holgura en una tarjeta de 48 GB o una Blackwell de 96 GB. Con `--gpu-memory-utilization 0.8` (o menos) se deja margen si la tarjeta tiene otro uso.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB como configuracion probada (vLLM 0.32.0, un solo dispositivo). El formato exige soporte de NVFP4 y del kernel Marlin FP4 MoE, por lo que se asume hardware Blackwell como destino principal.
- Cabe en GPU consumer: no hay datos que confirmen compatibilidad con GPUs consumer; los kernels NVFP4 de vLLM estan orientados a Blackwell, y la memoria estimada por pesos y activaciones de atencion a 65.536 tokens no se ha detallado para tarjetas de 24 GB.
- Opciones de despliegue: vLLM 0.32.0 (probado, con eleccion automatica de kernel y soporte nativo de DFlash), Docker `vllm/vllm-openai:v0.32.0`, clientes `openai` para la API compatible. No se mencionan llama.cpp, Ollama ni TGI para este formato NVFP4.
- Flags documentados: `--max-model-len 65536`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice --tool-call-parser qwen3_coder`, `--gpu-memory-utilization 0.8`.
- Latencia y throughput: no disponibles numericamente; se menciona una aceleracion de hasta aproximadamente el doble con la decodificacion especulativa DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / tamano | Notas |
|---|---|---|---|---|---|
| beipo-ai/NorthCUA-Mini (original) | 35B totales, 3B activos | no disponible | Apache-2.0 | BF16, 70,2 GB | Modelo base; reqiere mas memoria para el mismo despliegue |
| willyb23/NorthCUA-Mini-NVFP4A16 | 35B totales, 3B activos | hasta 65.536 tokens (configuracion vLLM) | Apache-2.0 | NVFP4A16 compressed-tensors, 23,9 GB | Cuantizacion comunitaria sin calibracion; errores de pesos de ~9,5% |
| Qwen3.5-35B-A3B (base) | 35B totales, 3B activos | no disponible | no disponible | BF16 | Base de NorthCUA-Mini; compatible con el drafter DFlash de z-lab |

El rendimiento comparado en tareas de computer use no esta disponible; la model card del autor recomienda leer la del modelo original para capacidades y uso como agente.

## Limitaciones y advertencias

- Es una cuantizacion no oficial y comunitaria: no esta afiliada ni respaldada por el equipo de NorthCUA ni por Qwen.
- Al ser data-free y sin calibracion, el error relativo de pesos es del 9,49% de media y del 9,55% maximo; la degradacion de calidad frente al BF16 original no esta cuantificada en benchmarks.
- El hardware de destino esta condicionado al formato NVFP4 (Blackwell): no hay evidencia documentada de ejecucion en GPUs consumer.
- El modo de pensamiento viene activado por defecto; con el parser `qwen3` de vLLM 0.32, la respuesta llega al campo `reasoning` y `content` queda vacio si solo se envia `reasoning_effort`: hay que enviar tambien `enable_thinking: false`. El chat template de Mini lee `reasoning_effort`, no `enable_thinking`.
- Para computer use hay que usar el NorthCUA Harness y mantener las coordenadas en el espacio normalizado 0-1000; el modelo emite esas coordenadas, que el Harness convierte a pixeles.
- Idiomas soportados no disponibles en la informacion, por lo que no se puede garantizar calidad en castellano.
- Riesgo de alucinacion y sesgos: no hay evaluacion publicada en la informacion proporcionada; un modelo de computer use puede emitir acciones incorrectas sobre la interfaz y requiere supervision o validacion en produccion.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos del modelo base y de los pesos de Qwen subyacentes, no documentados aqui.
- El repo ocupa 24,0 GB, coherente con el checkpoint de 23,9 GB; la descarga y el almacenamiento deben planificarse.
- Este aviso de especulacion DFlash requiere el drafter `z-lab/Qwen3.5-35B-A3B-DFlash` (0,77 GB) y vLLM 0.32; no se mencionan alternativas fuera de vLLM.

## Enlaces

- Modelo cuantizado: https://huggingface.co/willyb23/NorthCUA-Mini-NVFP4A16
- Modelo base: https://huggingface.co/beipo-ai/NorthCUA-Mini
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.5-35B-A3B-DFlash
- NorthCUA Harness (repositorio): https://github.com/china-qijizhifeng/NorthCUA-Harness
- compressed-tensors (repositorio): https://github.com/vllm-project/compressed-tensors
- Revision de pesos BF16 referenciada en la model card: `ca2b95a`
