# Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency

## Resumen

Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency es una cuantización INT4 de Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado originalmente por Qwen (Alibaba) y adaptado por el usuario Twu31 para escenarios de baja latencia, en particular agentes de voz y conversaciones cortas. El checkpoint aplica GPTQ con cuantización W4A16/G32 sobre los 10.240 expertos enrutados y W8A16/G32 sobre 220 proyecciones adicionales, mediante quantización con destilación consciente de cuantización (QAD, quantization-aware distillation).

La propuesta principal es reducir la latencia de decodificación en inferencia de un solo token: con un kernel HyperConnection fusionado y decodificación especulativa opcional (MTP o RadixArk DFlash2), el modelo alcanza 178,4-178,5 tokens/s en un cliente único sobre una RTX 6000 Ada de 48 GB, con 5,14-5,15 ms entre tokens. En 144 conversaciones cortas en chino, la latencia P95 hasta el primer texto visible fue de 27,01-27,23 ms y de 95,23-95,55 ms hasta la respuesta completa.

Es relevante porque demuestra que es viable servir un MoE de 35B en una única GPU profesional de 48 GB con latencias compatibles con interacción conversacional en tiempo real, manteniendo una concordancia del 86,46% en top-1 con el modelo FP8 oficial en 40 prompts fijos. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer con Qwen4 MoE; kernel HyperConnection fusionado; soporte de MTP y decodificación especulativa |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | 1.536 tokens en el perfil de chat corto del lanzador vLLM incluido; el modelo base puede soportar más, pero no se especifica en la información disponible |
| Tipos de cuantizacion | INT4 (W4A16) con GPTQ y grupo G32 para los 10.240 expertos enrutados; W8A16/G32 para 220 proyecciones adicionales; QAD (quantization-aware distillation); FP8 para el índice n-gram (20,48 GB en host) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y SGLang; Marlin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste de cómputo por token comparable a un modelo denso de 3B. La versión de Twu31 aplica cuantización GPTQ INT4 con grupo de 32 (G32) sobre los 10.240 expertos enrutados y W8A16/G32 sobre 220 proyecciones adicionales, combinada con destilación consciente de cuantización (QAD) para preservar el comportamiento del modelo original. El checkpoint usa el formato compressed-tensors y kernels Marlin para vLLM.

La innovación técnica destacable es el kernel HyperConnection fusionado, que acelera la decodificación de un solo token, junto con el soporte de decodificación especulativa: MTP (multi-token prediction) y RadixArk DFlash2, que en el perfil de respuestas largas alcanzó 303,6-308,1 tokens/s en salidas fijas de 256 tokens con un cliente. El lanzador incluido configura un contexto de 1.536 tokens, hasta 8 peticiones concurrentes, 4 GiB de KV en BF16, caché de indexador en BF16, estado recurrente en FP32 y CUDA graphs, con MTP y prefix caching desactivados en el perfil de chat corto. No se dispone de detalles sobre el dataset de entrenamiento original de Qwen4-35B-A3B ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional de baja latencia en inglés y chino.
- Razonamiento con modo de pensamiento configurable mediante `enable_thinking` en el template de chat (por defecto puede activarse; para chat corto se recomienda desactivarlo).
- Decodificación especulativa con MTP y RadixArk DFlash2 para aumentar el throughput en respuestas largas.
- Servido con vLLM (incluido lanzador propio) y SGLang; compatible con kernels Marlin y compressed-tensors.
- Soporte de streaming de tokens con latencias de primer token de ~22 ms en un cliente.
- Capacidad de atender hasta 8 clientes concurrentes con throughput agregado de 731-734 tokens/s.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Agentes de voz conversacionales: el modelo está optimizado para respuestas cortas (media de 9,4 tokens por respuesta en la evaluación) con latencia P95 de 27 ms hasta el primer texto visible, lo que lo hace adecuado para asistentes de voz que requieren respuestas casi instantáneas sin incluir la síntesis de voz.
- Atención al cliente automatizada en chino e inglés: con un contexto de 1.536 tokens y hasta 8 clientes concurrentes, puede gestionar conversaciones multi-turno breves con throughput agregado superior a 730 tokens/s en una sola RTX 6000 Ada.
- Chatbots de baja latencia en producción: el perfil de chat corto con `enable_thinking: false` y temperatura 0 ofrece respuestas deterministas y rápidas para consultas factuales simples, como preguntas de cultura general.
- Servicio de inferencia en una única GPU profesional: el checkpoint de 44,72 GB cabe en una RTX 6000 Ada de 48 GB, lo que permite desplegar un MoE de 35B sin infraestructura multi-GPU.
- Evaluación de cuantización QAD: el modelo sirve como referencia para estudiar la concordancia top-1 con el FP8 oficial (86,46% en prompts fijos, 74,71% en 900 turnos de diálogo) y el impacto de INT4 en calidad.
- Generación de respuestas largas con decodificación especulativa: usando RadixArk DFlash2 en vLLM upstream se alcanzan 303-308 tokens/s en salidas de 256 tokens, útil para resúmenes o generación de contenido extenso.
- Investigación en decodificación especulativa: el checkpoint y su lanzador permiten comparar MTP, DFlash2 y especulación desactivada en un entorno reproducible.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Output tokens/s (1 cliente, RTX 6000 Ada 48 GB, vLLM, Marlin) | 178,43-178,49 |
| Intervalo de decodificación mediano (1 cliente) | 5,14-5,15 ms |
| Primer token P95 (1 cliente) | 21,87-22,10 ms |
| Output tokens/s (8 clientes concurrentes) | 731,48-733,82 |
| Intervalo de decodificación mediano (8 clientes) | 9,69-9,70 ms |
| Primer token P95 (8 clientes) | 53,29-59,34 ms |
| Latencia P95 hasta primer texto visible (144 conversaciones cortas en chino) | 27,01-27,23 ms |
| Latencia P95 hasta respuesta completa (144 conversaciones cortas en chino) | 95,23-95,55 ms |
| Tokens medios por respuesta (evaluación de chat corto) | 9,4 |
| Concordancia top-1 con FP8 oficial (40 prompts fijos) | 86,46% (7.189/8.315 posiciones) |
| Concordancia top-1 con FP8 oficial (900 turnos de diálogo) | 74,71% (13.203/17.673 posiciones) |
| Throughput con RadixArk DFlash2 (256 tokens fijos, 1 cliente) | 303,64-308,1 tokens/s |
| Mejora de DFlash2 frente a especulación desactivada | 78,8% (primera ejecución) y 76,1% (segunda) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint de referencia ocupa 44,72 GB, por lo que requiere una GPU con al menos 48 GB de VRAM para el perfil evaluado.
- GPU recomendada: una RTX 6000 Ada de 48 GB (SM89, 142 SMs); el lanzador incluido está dirigido específicamente a esa configuración.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) con el checkpoint de 44,72 GB; se requeriría una cuantización adicional no documentada.
- RAM del host: se recomienda al menos 64 GB, ya que la tabla FP8 de n-gram ocupa 20,48 GB en host además de la carga del checkpoint.
- Entorno: Linux x86-64, glibc 2.34+, Python 3.12, CUDA 13.2 y driver compatible; los binarios SM89 incluidos evitan compilar con NVCC local, aunque Triton y vLLM siguen compilando kernels.
- Opciones de despliegue: vLLM con el lanzador incluido (`runtime/serve.sh`), vLLM upstream para el perfil de respuestas largas con RadixArk DFlash2, y SGLang según las etiquetas del modelo.
- Latencia y throughput: 178 tokens/s en un cliente y 731-734 tokens/s agregados con 8 clientes en el perfil de chat corto; 303-308 tokens/s con DFlash2 en salidas de 256 tokens.
- Nota: el repositorio ocupa 157,1 GB en total, pero el checkpoint evaluado es de 44,72 GB; el checkpoint `main` usa una receta distinta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency | 35B totales, 3B activos (no verificado) | 1.536 tokens en perfil de chat corto | 178 tokens/s (1 cliente), 731-734 tokens/s (8 clientes) en RTX 6000 Ada 48 GB | Apache 2.0 | Hugging Face, 1.236 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible en la información | No disponible | Apache 2.0 (según licencia del derivado) | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales, 3B activos | No disponible en la información | Referencia de calidad para la comparación top-1 | Apache 2.0 (según licencia del derivado) | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos | No disponible en la información | 303,64-308,1 tokens/s con DFlash2 en 256 tokens fijos | No disponible | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, 3B activos) no está verificado y procede del nombre del modelo; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El perfil de chat corto usa un contexto de solo 1.536 tokens, insuficiente para conversaciones largas o documentos extensos; el perfil de respuestas largas requiere vLLM upstream y configuración adicional.
- La concordancia top-1 con el FP8 oficial cae al 74,71% en 900 turnos de diálogo, frente al 86,46% en prompts fijos, lo que indica degradación acumulada en conversaciones multi-turno.
- Solo se soportan inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- El lanzador incluido usa `--trust-remote-code` y código nativo propio; el autor recomienda revisar el launcher, el código nativo y las dependencias antes de ejecutarlo.
- El servidor escucha en loopback por defecto; para exposición en red se requiere configuración adicional.
- El checkpoint `main` usa una receta distinta a la del checkpoint de 44,72 GB evaluado; los resultados de rendimiento solo aplican a la revisión fijada `d2cfbf28f1125c644d3ac52733e102b05c5b4b6c`.
- Las latencias reportadas excluyen la síntesis de voz.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda validación en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los términos de Qwen deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Revisión evaluada (checkpoint de 44,72 GB): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c
- Resultados agregados de evaluación: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/evaluation
- Lanzador vLLM: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/runtime/serve.sh
- Instrucciones estándar de vLLM para `main`: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/199fc3d80034e295a5ea8746db6d7e1e70c42e03/README.md#quick-start
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Qwen/Qwen4-35B-A3B-FP8 (referencia de calidad): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- RadixArk/Qwen4-35B-A3B-Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
