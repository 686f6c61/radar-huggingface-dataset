# Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-GPTQ-LowLatency es una cuantizacion INT4 de Qwen/Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos por token, publicado por el usuario Twu31. El modelo base es de Qwen y la cuantizacion emplea una receta mixta de GPTQ con cuantizacion consciente de destilacion (QAD), orientada especificamente a reducir la latencia en decodificacion de un solo token para aplicaciones conversacionales y agentes de voz.

El checkpoint destaca por su rendimiento en streaming: 178,4-178,5 tokens de salida por segundo con un cliente y 5,14-5,15 ms entre tokens en una RTX 6000 Ada de 48 GB con vLLM y Marlin, con una latencia P95 de 21,87-22,10 ms hasta el primer token en conversaciones cortas en chino. Con ocho clientes concurrentes alcanza 731,48-733,82 tokens por segundo agregados. El modelo soporta modo de razonamiento (etiquetas think), decodificacion especulativa MTP y tool calling, y esta pensado para despliegues de baja latencia en produccion.

La relevancia actual radica en que demuestra que una cuantizacion INT4 agresiva (G32 en todos los expertos enrutados) puede mantener una tasa de acuerdo del 86,46% en top-1 con el modelo FP8 oficial en prompts fijos, ofreciendo un checkpoint de 44,72 GB desplegable en una unica GPU profesional de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 40 capas MoE, atencion hibrida GDN/QSA y HyperConnection |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (8 expertos enrutados por token de 10.240) |
| Longitud de contexto | 1.536 tokens en el perfil de chat corto del launcher; contexto nativo del base no disponible |
| Tipos de cuantizacion | INT4 G32 (W4A16) para expertos enrutados y proyecciones compartidas; W8A16 G64/G32 para proyecciones GDN y HyperConnection; INT8 G128 para el head de vocabulario; FP8 para la tabla n-gram en memoria host |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de mezcla de expertos, 10.240 expertos enrutados en total y 8 expertos activos por token, lo que da lugar a 30.720 matrices enrutadas. Ademas incorpora proyecciones de atencion GDN (120 proyecciones de entrada y 30 de salida), proyecciones QSA (40), expertos compartidos (120 proyecciones) y mecanismos HyperConnection (80 proyecciones down, 80 gates de inyeccion y proyecciones up). El modelo base se entreno con datos en ingles y chino; los detalles sobre numero de tokens, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

La cuantizacion de este checkpoint aplica una receta especifica: los 30.720 matrices de expertos enrutados se cuantizan a INT4 G32 con enrutamiento top-8 ordenado y kernel Marlin W4A16; las proyecciones compartidas, GDN de entrada y QSA usan GPTQ INT4 G32 a W4A16; las proyecciones de salida GDN y las down de HyperConnection usan W8A16; el router y las proyecciones up de HyperConnection permanecen en BF16; y el head de vocabulario se cuantiza a INT8 G128 sobre las 248.320 filas. La receta emplea cuantizacion consciente de destilacion (QAD) para preservar la fidelidad respecto al modelo FP8 oficial. Ademas, un kernel fusionado de HyperConnection acelera la decodificacion de un solo token, y la tabla n-gram FP8 reside en memoria del host (20,48 GB).

## Capacidades

- Generacion de texto en ingles y chino con modo de razonamiento opcional (etiquetas think, desactivado con `enable_thinking: false`).
- Conversacion multi-turno optimizada para baja latencia en chat corto.
- Soporte de tool calling y function calling segun las capacidades del modelo base Qwen4.
- Razonamiento multi-paso y uso en agentes conversacionales.
- Decodificacion especulativa mediante MTP (multi-token prediction), desactivada por defecto en el perfil de chat corto.
- Capacidades de codigo y matematicas heredadas del modelo base (no verificadas con benchmarks en la informacion disponible).
- Capacidades de vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de voz en tiempo real: con una latencia P95 de 21,87-22,10 ms hasta el primer token y 5,14 ms entre tokens, el modelo puede alimentar pipelines de STT-LLM-TTS donde el tiempo de respuesta percibido por el usuario debe ser inferior a 100 ms, como asistentes telefonicos o kioscos conversacionales.
- Atencion al cliente automatizada: el perfil de chat corto con contexto de 1.536 tokens y hasta 8 clientes concurrentes (731 tokens/s agregados) encaja en flujos de soporte de preguntas frecuentes y resolucion de incidencias breves.
- Despliegue en una unica GPU profesional: el checkpoint de 44,72 GB cabe en una RTX 6000 Ada de 48 GB, lo que permite servir el modelo en infraestructura de una sola tarjeta sin repartir pesos entre GPUs.
- Evaluacion de cuantizaciones: el checkpoint sirve como referencia para medir el impacto de INT4 G32 sobre la fidelidad al modelo FP8 oficial (86,46% de acuerdo top-1 en prompts fijos), util para equipos que investigan tecnicas de compresion.
- Integracion en pipelines vLLM/SGLang: los tags indican compatibilidad con vLLM y SGLang mediante compressed-tensors, lo que facilita su inclusion en infraestructuras de inferencia existentes con API compatible con OpenAI.
- Prototipado de asistentes conversacionales bilingues ingles-chino: el soporte de ambos idiomas permite desplegar un mismo checkpoint en mercados que requieran las dos lenguas sin cambiar de modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput, 1 cliente (RTX 6000 Ada 48 GB, vLLM, Marlin) | 178,43-178,49 tokens/s |
| Intervalo de decodificacion mediano, 1 cliente | 5,14-5,15 ms |
| Primer token P95, 1 cliente | 21,87-22,10 ms |
| Throughput, 8 clientes concurrentes | 731,48-733,82 tokens/s agregados |
| Intervalo de decodificacion mediano, 8 clientes | 9,69-9,70 ms |
| Primer token P95, 8 clientes | 53,29-59,34 ms |
| Latencia P95 hasta primer texto visible (144 conversaciones cortas en chino) | 27,01-27,23 ms |
| Latencia P95 hasta respuesta completa (144 conversaciones cortas en chino) | 95,23-95,55 ms |
| Tokens medios por respuesta | 9,4 |
| Acuerdo top-1 con FP8 oficial, 40 prompts fijos | 86,46% (7.189/8.315 posiciones) |
| Acuerdo top-1 con FP8 oficial, 900 turnos de dialogo | 74,71% (13.203/17.673 posiciones) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de referencia ocupa 44,72 GB; el perfil de chat corto reserva 4 GiB de KV cache en BF16, cache de indexador en BF16 y estado recurrente en FP32, por lo que se necesita una GPU de al menos 48 GB.
- GPU recomendadas: RTX 6000 Ada 48 GB (SM89, 142 SMs) es la plataforma validada por el autor; el launcher incluye binarios SM89 precompilados. Otras GPUs con 48 GB o mas (A6000, L40S, A100 80 GB, H100) no estan validadas en la informacion disponible.
- Cabe en GPU consumer: no, el checkpoint de 44,72 GB excede la VRAM de GPUs consumer actuales (maximo 24 GB en RTX 4090).
- Memoria host: se requieren al menos 20,48 GB de RAM para la tabla n-gram FP8 en memoria del host; el autor midio en un host de 64 GB.
- Opciones de despliegue: vLLM con Marlin (validado por el autor mediante el launcher incluido), SGLang (segun tags), compressed-tensors. El launcher usa `--trust-remote-code` con el tokenizador local del modelo.
- Software requerido: Linux x86-64, glibc 2.34+, Python 3.12, driver compatible con CUDA 13.2. Se pueden usar binarios SM89 incluidos o compilar desde fuente con CUDA Toolkit 13.2 (`--from-source`).
- Latencia y throughput estimados: ver tabla de benchmarks (178 tokens/s con un cliente, 5,14 ms entre tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT4-GPTQ-LowLatency (este) | 35B totales / 3B activos | 1.536 tokens (perfil chat corto) | 178 tokens/s, 5,14 ms/token en RTX 6000 Ada 48 GB | Apache 2.0 | Hugging Face, 1.110 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B totales / 3B activos | No disponible | Referencia de fidelidad (86,46% acuerdo top-1 con este checkpoint) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos base y FP8 en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantizacion INT4 G32 reduce la fidelidad respecto al modelo FP8 oficial: el acuerdo top-1 baja al 74,71% en 900 turnos de dialogo, frente al 86,46% en prompts fijos, lo que puede degradar respuestas en conversaciones largas o complejas.
- El perfil de chat corto del launcher limita el contexto a 1.536 tokens; para contextos mayores hay que usar el checkpoint `main` con una receta distinta y sin las garantias de latencia del perfil LowLatency.
- El launcher validado depende de una RTX 6000 Ada 48 GB, Linux x86-64, glibc 2.34+, Python 3.12 y CUDA 13.2; otros entornos no estan verificados.
- El despliegue requiere `--trust-remote-code` por el codigo de tokenizador local del modelo; conviene revisar el codigo antes de ejecutarlo en produccion.
- La tabla n-gram FP8 en memoria host requiere 20,48 GB de RAM adicional, lo que puede ser un cuello de botella en hosts con poca memoria.
- Idiomas soportados limitados a ingles y chino; no hay informacion sobre calidad en castellano.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar capacidades de razonamiento y codigo de forma independiente.
- Riesgo de alucinacion inherente a modelos de lenguaje; el modo de razonamiento puede activarse por defecto si se omite `enable_thinking: false`, lo que aumenta la latencia en chat corto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion deben cumplir las condiciones del autor original Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency
- Snapshot de referencia (44,72 GB, revision d2cfbf28f1125c644d3ac52733e102b05c5b4b6c): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c
- Launcher de vLLM: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/runtime/serve.sh
- Resultados agregados de evaluacion: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/evaluation
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
- Modelo FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
