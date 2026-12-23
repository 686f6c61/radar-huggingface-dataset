# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency es una cuantización INT4 (W4A16) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Twu31 y orientada a agentes de voz y conversación de baja latencia. El checkpoint aplica G32 INT4 a los 10.240 expertos enrutados y G32 GPTQ a 220 proyecciones adicionales, con el objetivo de reducir el coste de memoria y acelerar la decodificación de un solo token mediante un kernel fusionado de HyperConnection.

El modelo está pensado para servir conversaciones cortas en streaming sobre una única GPU RTX 6000 Ada de 48 GB con vLLM y Marlin: reporta 178,4–178,5 tokens/s de salida con un cliente y 5,14–5,15 ms entre tokens, así que encaja en escenarios de asistente de voz donde importa el tiempo hasta el primer texto visible (P95 de 27,01–27,23 ms en 144 conversaciones cortas en chino). El repo tiene 157,1 GB, pero el perfil de baja latencia documentado usa un snapshot concreto de 44,72 GB.

Su relevancia actual radica en que demuestra una receta de cuantización agresiva (INT4 en expertos, GPTQ en proyecciones) que mantiene una tasa de acuerdo Top-1 del 86,46% con el FP8 oficial en 40 prompts fijos y del 74,71% en 900 turnos de diálogo, lo que permite desplegar un MoE de 35B en hardware de gama profesional sin perder demasiada fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con expertos enrutados y HyperConnection |
| Parámetros totales | 35B (según el nombre del modelo; no verificado) |
| Parámetros activos | A3B (3B activos, según el nombre del modelo; no verificado) |
| Longitud de contexto | 1.536 tokens en el perfil de chat corto del launcher; no disponible el máximo del modelo base |
| Tipos de cuantización | INT4 W4A16 (G32) en expertos, G32 GPTQ en 220 proyecciones, W8A16 disponible en tags, FP8 PLE |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y SGLang |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token. Esta versión cuantizada conserva la arquitectura del base y añade una receta de cuantización específica: G32 INT4 para los 10.240 expertos enrutados y G32 GPTQ para 220 proyecciones adicionales, más una tabla n-gram FP8 de 20,48 GB en host RAM y un kernel fusionado de HyperConnection para acelerar la decodificación de un solo token. Los tags indican que la cuantización se apoya en quantization-aware distillation (QAD) y compressed-tensors.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones de atención más allá de mencionar HyperConnection y el soporte de decodificación especulativa (MTP) como opción desactivada en el perfil de chat corto.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento opcional mediante etiquetas think, controlable con `enable_thinking` en el chat template.
- Decodificación de baja latencia con kernel HyperConnection y soporte de decodificación especulativa (MTP) desactivable.
- Compatibilidad con vLLM y SGLang mediante pesos compressed-tensors y kernels Marlin.
- Perfil de chat corto con contexto de 1.536 tokens y hasta ocho peticiones concurrentes.
- Perfil de salida larga con RadixArk DFlash2 para respuestas de 256 tokens fijos.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo sirve respuestas cortas con P95 de 27 ms hasta el primer texto visible y 95 ms hasta la respuesta completa en conversaciones de una frase, lo que permite integrarlo en pipelines de ASR + LLM + TTS donde el presupuesto de latencia es crítico.
- Atención al cliente automatizada: con 1.536 tokens de contexto y hasta ocho clientes concurrentes, puede gestionar diálogos multi-turno breves en inglés y chino sobre una sola RTX 6000 Ada.
- Asistentes conversacionales embebidos: el perfil de chat corto con `enable_thinking: false` reduce el consumo de tokens por respuesta (9,4 tokens de media), adecuado para dispositivos o servicios con presupuesto de cómputo ajustado.
- Generación de respuestas largas controladas: el perfil con DFlash2 alcanza 303,6–308,1 tokens/s en salidas fijas de 256 tokens, útil para resúmenes o respuestas extensas en un solo cliente.
- Evaluación de recetas de cuantización: el checkpoint incluye métricas de acuerdo Top-1 con el FP8 oficial, lo que lo convierte en referencia para comparar técnicas INT4/GPTQ en MoE.
- Despliegue en infraestructura Linux x86-64 con CUDA 13.2: el launcher incluido permite servir el modelo en loopback con vLLM y verificar el entorno antes de descargar los pesos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Throughput, 1 cliente (RTX 6000 Ada 48 GB, vLLM, Marlin) | 178,43–178,49 tokens/s |
| Intervalo de decodificación mediano, 1 cliente | 5,14–5,15 ms |
| P95 hasta primer token, 1 cliente | 21,87–22,10 ms |
| Throughput, 8 clientes concurrentes | 731,48–733,82 tokens/s |
| Intervalo de decodificación mediano, 8 clientes | 9,69–9,70 ms |
| P95 hasta primer token, 8 clientes | 53,29–59,34 ms |
| P95 hasta primer texto visible (144 conversaciones cortas en chino) | 27,01–27,23 ms |
| P95 hasta respuesta completa (144 conversaciones cortas en chino) | 95,23–95,55 ms |
| Tokens medios por respuesta | 9,4 |
| Acuerdo Top-1 con FP8 oficial, 40 prompts fijos | 86,46% (7.189 / 8.315 posiciones) |
| Acuerdo Top-1 con FP8 oficial, 900 turnos de diálogo | 74,71% (13.203 / 17.673 posiciones) |
| Throughput con DFlash2, 256 tokens fijos, 1 cliente | 303,6–308,1 tokens/s (vs. 172,43 sin especulación) |
| Ganancia de DFlash2 en un cliente | 78,8% (primera ejecución) y 76,1% (segunda) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el snapshot de baja latencia ocupa 44,72 GB en disco y está diseñado para una RTX 6000 Ada de 48 GB; el perfil de chat corto reserva 4 GiB de KV en BF16 y caché de indexador en BF16.
- GPU recomendadas: RTX 6000 Ada 48 GB (SM89, 142 SMs) es el objetivo del launcher; no se documentan otras GPU.
- Cabe en GPU consumer: no disponible; el tamaño del checkpoint (44,72 GB) supera la VRAM de las GPU consumer habituales.
- Opciones de despliegue: vLLM (con kernels Marlin y adaptador incluido), SGLang; el launcher usa `--trust-remote-code` con el tokenizador local.
- Requisitos de host: Linux x86-64, glibc 2.34+, Python 3.12, driver compatible con CUDA 13.2 y 64 GB de RAM de host para la tabla n-gram FP8 de 20,48 GB.
- Latencia y throughput: ver tabla de benchmarks; el perfil de chat corto desactiva MTP y prefix caching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency | 35B totales, 3B activos (no verificado) | 1.536 tokens (perfil corto) | 178,4 tokens/s, 1 cliente; 86,46% Top-1 vs. FP8 | apache-2.0 | Hugging Face, 1.236 descargas |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales, 3B activos (no verificado) | No disponible | Referencia oficial FP8 | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales, 3B activos (no verificado) | No disponible | 303,6–308,1 tokens/s con DFlash2 | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 reduce la fidelidad: el acuerdo Top-1 con el FP8 oficial baja al 74,71% en 900 turnos de diálogo, lo que puede degradar respuestas conversacionales.
- El perfil de chat corto limita el contexto a 1.536 tokens; conversaciones más largas requieren otra configuración no documentada.
- Solo se soportan inglés y chino; no hay evidencia de capacidades multilingües adicionales.
- El launcher incluido ejecuta código nativo y requiere `--trust-remote-code`; el autor recomienda revisar el script y las dependencias antes de ejecutarlo.
- El repo `main` tiene una receta distinta a la del snapshot de baja latencia; usar el snapshot fijado por revisión para reproducir los resultados.
- La tabla n-gram FP8 de 20,48 GB consume RAM de host y puede ser un cuello de botella en máquinas con menos de 64 GB.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y los componentes de terceros deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Snapshot de baja latencia: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c
- Launcher: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/blob/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/runtime/serve.sh
- Resultados agregados: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-GPTQ-LowLatency/tree/d2cfbf28f1125c644d3ac52733e102b05c5b4b6c/evaluation
- Modelo FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- RadixArk DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c06f0c19d9411aba77f8d5948f69ae825c7161cb/LICENSE
