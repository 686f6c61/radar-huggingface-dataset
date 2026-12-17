# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-W4A16-LowLatency es una cuantización de baja latencia del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Twu31 en Hugging Face. El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto y conversación en inglés y chino. Esta variante aplica una receta de cuantización INT4 W4A16 con GPTQ y destilación consciente de cuantización (QAD) sobre los expertos enrutados y las proyecciones compartidas, con el objetivo de reducir la latencia en despliegues de agentes de voz y conversación.

La ficha destaca por su enfoque en latencia extrema: el autor reporta 178,4–178,5 tokens de salida por segundo por cliente único con intervalos de decodificación de 5,14–5,15 ms entre tokens sobre una RTX 6000 Ada de 48 GB, y hasta 731–733 tokens/s agregados con ocho clientes concurrentes. Incluye un kernel fusionado de HyperConnection para acelerar la decodificación de un solo token y un launcher de vLLM con configuración específica para chats cortos.

La relevancia actual radica en que demuestra que un MoE de 35B puede servirse con latencias de primera respuesta inferiores a 30 ms en P95 para conversaciones cortas, lo que lo hace viable para pipelines de voz en tiempo real sin síntesis de habla incluida. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con HyperConnection, GDN y QSA |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 1.536 tokens en el perfil de chat corto del launcher; no disponible el máximo del modelo base |
| Tipos de cuantizacion | INT4 W4A16 (Marlin) para expertos enrutados y proyecciones compartidas; W8A16 G64/G32 para proyecciones GDN y HyperConnection; BF16 para proyecciones up y router; INT8 G128 para la cabeza de vocabulario; FP8 n-gram table en memoria host |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo MoE con 40 capas MoE y 30.720 matrices enrutadas. Cada token se enruta a ocho expertos (top-8 routing). La arquitectura incluye componentes adicionales denominados HyperConnection (con proyecciones down, up, gates de inyección y router), GDN (con proyecciones de entrada y salida) y QSA (proyecciones de atención). La cuantización de esta variante comprime los 10.240 expertos enrutados con INT4 G32 (grupos de 32 pesos con una escala compartida) y aplica GPTQ G32 a 220 proyecciones adicionales, incluidas las de expertos compartidos, entrada GDN y QSA.

La receta de cuantización emplea destilación consciente de cuantización (QAD) para alinear las predicciones del modelo cuantizado con el modelo FP8 oficial de Qwen. El autor reporta una concordancia top-1 del 86,46% en 40 prompts fijos (7.189 de 8.315 posiciones) y del 74,71% en 900 turnos de diálogo (13.203 de 17.673 posiciones) respecto al modelo FP8. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en esta variante.

## Capacidades

- Generación de texto en inglés y chino con modo de razonamiento opcional (controlado mediante `enable_thinking` en la plantilla de chat).
- Conversación multi-turno optimizada para chats cortos con respuestas de aproximadamente 9,4 tokens de media en las evaluaciones del autor.
- Decodificación especulativa (MTP) disponible en el modelo, aunque desactivada en el perfil de baja latencia del launcher.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Kernel fusionado de HyperConnection para decodificación de un solo token, con proyección y SiLU fusionadas.

## Casos de uso

- Agentes de voz en tiempo real: el modelo alcanza 27,01–27,23 ms en P95 hasta el primer texto visible y 95,23–95,55 ms hasta la respuesta completa en conversaciones cortas en chino, lo que permite integrarlo en pipelines de reconocimiento de voz y síntesis de habla con baja latencia percibida.
- Atención al cliente automatizada: con 1.536 tokens de contexto en el perfil de chat corto y hasta ocho clientes concurrentes con 731–733 tokens/s agregados, es adecuado para gestionar conversaciones multi-turno breves en inglés y chino.
- Asistentes conversacionales embebidos: el checkpoint de 44,72 GB cabe en una única GPU RTX 6000 Ada de 48 GB, lo que permite desplegar asistentes locales sin infraestructura multi-GPU.
- Evaluación de cuantizaciones para producción: la comparación de concordancia top-1 con el modelo FP8 oficial (86,46% en prompts fijos y 74,71% en diálogos) sirve como referencia para decidir si la pérdida de precisión es aceptable en tareas de chat.
- Generación de respuestas cortas de baja latencia: con intervalos de decodificación de 5,14–5,15 ms por token, es adecuado para aplicaciones que requieren respuestas de una o dos frases, como consultas de dominio o confirmaciones.
- Investigación en decodificación especulativa y kernels fusionados: el repositorio incluye código nativo y un launcher de vLLM que permite reproducir las mediciones y experimentar con MTP y cachés de prefijo.
- Despliegue con vLLM o SGLang: los tags del repositorio indican compatibilidad con ambos motores de inferencia, lo que facilita su integración en infraestructuras existentes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Output tokens/s (1 cliente, RTX 6000 Ada 48 GB, vLLM, Marlin) | 178,43–178,49 |
| Intervalo de decodificación mediano (1 cliente) | 5,14–5,15 ms |
| First-token P95 (1 cliente) | 21,87–22,10 ms |
| Output tokens/s (8 clientes concurrentes) | 731,48–733,82 |
| Intervalo de decodificación mediano (8 clientes) | 9,69–9,70 ms |
| First-token P95 (8 clientes) | 53,29–59,34 ms |
| P95 hasta primer texto visible (144 conversaciones cortas en chino) | 27,01–27,23 ms |
| P95 hasta respuesta completa (144 conversaciones cortas en chino) | 95,23–95,55 ms |
| Tokens medios por respuesta | 9,4 |
| Concordancia top-1 con FP8 oficial (40 prompts fijos) | 86,46% (7.189/8.315 posiciones) |
| Concordancia top-1 con FP8 oficial (900 turnos de diálogo) | 74,71% (13.203/17.673 posiciones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las mediciones de latencia excluyen la síntesis de habla y se obtuvieron con MTP desactivado y dos arranques independientes.

## Requisitos de hardware

- VRAM estimada: el checkpoint de referencia ocupa 44,72 GB, por lo que requiere al menos 48 GB de VRAM para cargar los pesos completos. El perfil de chat corto usa 4 GiB de KV en BF16, caché de indexador en BF16 y estado recurrente en FP32.
- GPU recomendadas: una RTX 6000 Ada de 48 GB (SM89, 142 SMs) es la configuración validada por el autor. No se han probado otras GPU en la información disponible.
- Cabe en GPU consumer: no disponible; el tamaño del checkpoint (44,72 GB) supera la VRAM de las GPU consumer habituales (RTX 4090 con 24 GB), por lo que no cabe en una sola unidad consumer.
- Opciones de despliegue: vLLM con el launcher incluido (`runtime/serve.sh`), SGLang (según los tags del repositorio), y compilación desde fuente con CUDA Toolkit 13.2 mediante `--from-source`. El launcher requiere Linux x86-64, glibc 2.34+, Python 3.12 y un driver compatible con CUDA 13.2.
- Memoria host: se recomienda al menos 64 GB de RAM para alojar la tabla n-gram FP8 de 20,48 GB y la carga del checkpoint.
- Latencia y throughput: 178,4–178,5 tokens/s por cliente único y 731–733 tokens/s con ocho clientes, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-INT4-W4A16-LowLatency (este) | 35B totales / 3B activos | 1.536 tokens (perfil chat corto) | 178,4–178,5 tokens/s (1 cliente); concordancia 86,46% con FP8 | Apache 2.0 | Hugging Face (Twu31) |
| Qwen4-35B-A3B-FP8 (oficial) | 35B totales / 3B activos | No disponible | Referencia de precisión; sin datos de latencia en la información | Apache 2.0 (según enlace de licencia) | Hugging Face (Qwen) |
| Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency (main) | 35B totales / 3B activos | No disponible | Receta distinta a la de esta ficha; sin datos comparables | Apache 2.0 | Hugging Face (Twu31) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 introduce pérdida de precisión: la concordancia top-1 con el modelo FP8 oficial baja al 74,71% en turnos de diálogo, lo que puede afectar a tareas que requieren alta fidelidad.
- El perfil de chat corto limita el contexto a 1.536 tokens; no es adecuado para documentos largos o conversaciones extensas sin reconfigurar el launcher.
- Los idiomas soportados son únicamente inglés y chino; no hay evidencia de buen rendimiento en castellano.
- Las mediciones de latencia excluyen la síntesis de habla y se obtuvieron en una configuración muy específica (RTX 6000 Ada, vLLM, Marlin, MTP desactivado); el rendimiento en otros entornos puede diferir.
- El launcher usa `--trust-remote-code` y código nativo incluido en el repositorio; se recomienda revisar el código y las dependencias antes de ejecutarlo en producción.
- La plantilla de chat puede activar el razonamiento si no se envía `enable_thinking: false`, lo que aumenta la latencia y el número de tokens generados.
- El repositorio ocupa 157,1 GB, aunque el checkpoint de referencia es de 44,72 GB; es necesario descargar la revisión correcta y verificar los hashes SHA256.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación en la información disponible.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el enlace al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Checkpoint de referencia LowLatency (revisión d2cfbf28): https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c
- Launcher de vLLM: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/runtime/serve.sh
- Resultados agregados de evaluación: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/evaluation
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
