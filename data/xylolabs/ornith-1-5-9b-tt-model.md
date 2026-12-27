# Xylolabs/Ornith-1.5-9B-tt-model

## Resumen

Ornith-1.5-9B-tt-model es un paquete de despliegue (bundle) publicado por Xylolabs para ejecutar el modelo base ornith-ai/Ornith-1.5-9B, un transformer de 9 B parámetros, sobre hardware Tenstorrent Blackhole (chip Tensix), no sobre GPU convencionales. Incluye scripts de instalación, servidor HTTP compatible con la API de OpenAI, kernels y pesos cuantizados en formato bfp4-packed de 9,65 GB, servidos mediante tensix-runner y ttnn 0.83.0.

El problema que resuelve es la falta de una ruta de inferencia reproducible para modelos abiertos en aceleradores Tensix: el bundle integra descarga, compilación de kernels, caché de TT-NN y un endpoint de chat completions con soporte de tool calling, gestionado con herramientas de tt-model-manager. Está pensado para desarrolladores que ya disponen de una tarjeta Blackhole P150 (32 GB GDDR6) o de un TT-QuietBox 2 (p300c, 180 W TDP).

Su relevancia actual es acotada pero específica: añade soporte de decodificación bifásica con bloques bfp4 optimizados para pipeline Tensix y permite votación de tokens por bloque; la ficha se ha actualizado el 27 de diciembre de 2026 con correcciones en el formato de resultados de herramientas. No es un modelo nuevo, sino un artefacto de cuantización y empaquetado sobre Ornith-1.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base ornith-ai/Ornith-1.5-9B; detalles de capas y atención no disponibles) |
| Parametros totales | 9 B (según nombre del modelo base; desglose no disponible) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4.224 tokens por defecto (contexto máximo del base no disponible) |
| Tipos de cuantizacion | bfp4-packed (bloques de coma flotante de precisión reducida para Tensix); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos (LICENSE-MODEL); Apache-2.0 para scripts y servidor |
| Formato de pesos | bfp4-packed (9,65 GB); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

Se trata de un transformer de 9 B parámetros del que no se documentan en esta ficha el número de capas, la dimensión oculta ni el mecanismo de atención. El paquete ejecuta los pesos originales de ornith-ai/Ornith-1.5-9B tras una cuantización bfp4-packed realizada con la herramienta tensix-bfp-gptq de Xylolabs, con bloques que encajan en las unidades Tensix de Blackhole. La ejecución usa tensix-runner y tensix-kernels (commits fijados en install.sh) sobre ttnn 0.83.0, con OpenMPI y el stack TT-KMD >= 2.11.

No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni etapas de ajuste (RLHF, DPO). El bundle añade un servidor HTTP compatible con OpenAI y un modo de razonamiento opcional controlado por etiquetas think, desactivado por defecto y activable mediante chat_template_kwargs con enable_thinking a true. La telemetría de hardware se muestrea a 4 Hz y la caché de kernels compilados (TT-NN) se almacena en .tt-cache por longitud de prompt.

## Capacidades

- Generación de texto en inglés y otros idiomas (idiomas no documentados en la ficha; se asume el reparto del modelo base, sin datos).
- Razonamiento opcional mediante etiquetas think activables por petición.
- Tool calling y function calling: el bundle expone el endpoint --tools de tt-model check y conserva las etiquetas de herramientas en las respuestas desde la actualización del 27 de diciembre de 2026.
- Ejecución de agentes multi-paso en la medida que permite el contexto de 4.224 tokens y el servidor HTTP con formato OpenAI.
- Servidor HTTP local compatible con OpenAI, adecuado para integrarse con clientes existentes.
- No dispone de visión, audio ni modalidades adicionales según la documentación disponible.

## Casos de uso

- Prueba local de modelos de 9 B en hardware Tensix: un desarrollador con Blackhole P150 puede descargar el bundle con tt-model pull --with-weights y probar el modelo sin configurar vLLM ni CUDA; los 9,65 GB de pesos bfp4 caben en los 32 GB del chip.
- Automatización de agentes de código en estaciones sin GPU: el servidor OpenAI-compatible y el soporte de herramientas permiten conectar asistentes de programación a un TT-QuietBox 2 encolado tras una máquina x86_64 Linux; sin embargo, la ventana de 4.224 tokens limita prompts largos.
- Evaluación de rendimiento y eficiencia energética: la tabla de perfiles p150 (77,7 W, 58 tok/s), p300 (131,7 W, 77,7 tok/s) y p300x2 (236,2 W, 119,6 tok/s) permite comparar coste energético por token en entornos de laboratorio con telemetría a 4 Hz.
- Generación asistida en entornos aislados (air-gapped): al cargar pesos desde el repositorio b0c2a7070b5e y ejecutarse íntegramente en TT-KMD, no requiere GPUs ni servicios externos una vez descargado el bundle.
- Clasificación y extracción de datos por lotes con pocos usuarios: con single-user serving (max_num_seqs 1) y contexto de 4.224 tokens, es apto para tareas secuenciales pequeñas como resúmenes, etiquetado o extracción estructurada, siempre que se acepte una única petición concurrente.
- Arranque de razonamiento paso a paso cuando se necesita: activando enable_thinking en la petición se obtiene un modo think con mayor coste de tokens, útil para depuración de prompts o comparación de calidad frente al modo rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de inferencia en Blackhole:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | Consumo (W) | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 170,7 | 2.999,1 | 58,05 | 77,7 | 1,246 | 1 chip, bfp4-packed (d4096: 55,41) |
| p300 | 512 | 128 | 1 | 175,3 | 2.920,0 | 77,74 | 131,7 | 1,485 | 2 chips, bfp4-packed (d4096: 77,68) |
| p300x2 | 512 | 128 | 1 | 92,2 | 5.554,3 | 119,62 | 236,2 | 1,807 | 4 chips, bfp4-packed (d4096: 118,19) |

Mediciones en Blackhole p300c (TT-QuietBox 2, 180 W TDP), batch 1, decodificación sin MTP, ttnn 0.83.0.

## Requisitos de hardware

- Hardware obligatorio: Linux x86_64, una tarjeta Tenstorrent Blackhole (P150, 32 GB GDDR6) y TT-KMD >= 2.11. Requiere SFPI 7.96.0, que install.sh instala en el venv del bundle.
- No cabe en GPU consumer (RTX 4090, 3090, etc.): el modelo no se distribuye en GGUF ni safetensors, solo en formato bfp4-packed para Tensix.
- VRAM/DRAM: 9,65 GB de pesos bfp4 en los 32 GB del chip P150.
- Despliegue: tt-model pull/serve/check/stop (tt-model-manager), con servidor HTTP OpenAI-compatible en el puerto 20000; no se ofrecen opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: TTFT de 92,2 a 175,3 ms; generación de 58,05 a 119,62 tok/s según el número de chips; consumo de 77,7 a 236,2 W; eficiencia de 1,246 a 1,807 J/tok.
- Limitación de concurrencia: single-user serving (max_num_seqs 1); la primera ejecución compila kernels TT-NN por longitud de prompt en .tt-cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-tt-model | 9 B | 4.224 tokens | Tenstorrent Blackhole (1-4 chips) | MIT (pesos) / Apache-2.0 (scripts) | Bundle HF con pesos bfp4-packed |
| Ornith-1.5-9B (base) | 9 B | no disponible | GPU convencional (formato no especificado) | MIT | Hugging Face (ornith-ai) |
| Ornith-1.5-9B-Tenstorrent-Tensix | 9 B | no disponible | Blackhole | MIT | Repositorio de pesos b0c2a7070b5e |
| Otros modelos de 7-9 B (p. ej. Llama-3.1-8B, Qwen2.5-7B) | 7-8 B | 32.768-128.000 tokens | GPU NVIDIA/AMD | Licencias propias | Hugging Face, GGUF/safetensors |

No hay datos de benchmarks que permitan comparar calidad de forma cuantitativa. El artefacto se distingue de los modelos de catálogo general por su ejecución exclusiva en Blackhole y no por sus capacidades.

## Limitaciones y advertencias

- Servicio monousuario (max_num_seqs 1) y contexto por defecto de 4.224 tokens: inadecuado para cargas concurrentes o prompts largos.
- La primera inferencia compila kernels TT-NN en .tt-cache; la latencia inicial puede dispararse en prompts con longitudes no vistas.
- No se documentan sesgos, idiomas ni comportamiento en dominios específicos del modelo base.
- Riesgo de alucinación no cuantificado; sin benchmarks de evaluación.
- Restricción de licencia: scripts y servidor Apache-2.0 (Copyright Xylolabs Inc.); pesos MIT con LICENSE-MODEL; debe conservarse el aviso de licencia al redistribuir.
- Requisitos estrictos: solo Linux x86_64, TT-KMD >= 2.11, chip Blackhole P150 y SFPI 7.96.0; no hay rutas alternativas documentadas para CUDA, ROCm o CPU.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; Blackhole, Tensix, Wormhole y Tenstorrent son marcas registradas de Tenstorrent.
- El último cambio (27 de diciembre de 2026) modifica el formato de resultados de herramientas y la gestión de errores; es necesario volver a descargar el bundle para obtener las correcciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-tt-model
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Pesos Tensorrent Tensix (b0c2a7070b5e): https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio de imágenes del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
