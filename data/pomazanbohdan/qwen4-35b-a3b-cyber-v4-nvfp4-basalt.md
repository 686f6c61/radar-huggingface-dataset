# pomazanbohdan/Qwen4-35B-A3B-Cyber-v4-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Cyber-v4-NVFP4-Basalt es un paquete autocontenido en formato `.basalt` (34,4 GB) que empaqueta la cuantización NVFP4 del modelo Qwen4-35B-A3B-Cyber v4, un modelo de mezcla de expertos (MoE) con capacidades de visión desarrollado por el usuario rezraf a partir de Qwen4-35B-A3B. Lo publica pomazanbohdan como repositorio independiente de cuantización, con licencia MIT, y su contenido es bit a bit idéntico al paquete upstream `basalt/Qwen4-35B-A3B-Cyber-v4-NVFP4.basalt`.

El paquete incluye los pesos cuantizados (expertos enrutados en NVFP4 calibrados con GPTQ, proyecciones densas, cabeza de salida y tabla n-gram/PLE en IQ4_NL de 10,7 GiB), dos borradores de decodificación especulativa (Cyber-DFlash2 de 395M en BF16 y el MTP 1207 de Alibaba), el proyector de visión, el tokenizador y la plantilla de chat nativa de Qwen4. Está pensado para ejecutarse en el motor Basalt (>= 0.8.0, recomendado 0.9.0+, probado en 0.10.0) y soporta contextos de hasta 262.144 tokens con KV en NVFP4.

Su relevancia radica en que demuestra la viabilidad de servir un MoE de 35B parámetros totales con 3B activos en una GPU de consumo (RTX 5090 Laptop de 24 GB) gracias a la combinación de cuantización NVFP4, decodificación especulativa y offload de la tabla PLE a RAM del host, alcanzando velocidades de decodificación superiores a 250 tokens por segundo en las pruebas del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con proyector de visión y decodificación especulativa integrada |
| Parámetros totales | 35B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parámetros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens (probado con KV en NVFP4) |
| Tipos de cuantización | NVFP4 (expertos enrutados, calibrado con GPTQ), IQ4_NL (tabla PLE/n-gram de 10,7 GiB), KV cache en NVFP4, borrador Cyber-DFlash2 en BF16 |
| Idiomas soportados | Inglés (en) y ruso (ru) |
| Licencia | MIT (este release); pesos base upstream Apache-2.0 |
| Formato de pesos | `.basalt` (paquete único autocontenido de 10 secciones, 34.384.266.794 B / 32,023 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE Qwen4-35B-A3B (35B parámetros totales, 3B activos) en su variante "Cyber" v4 publicada por rezraf, que a su vez parte de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` y `Qwen/Qwen4-35B-A3B` (Apache-2.0), parcheado con la cabeza MTP "1207" de Alibaba (diciembre). La cuantización NVFP4 de los expertos enrutados se calibró con GPTQ usando 1.200 conversaciones, con precisión IEEE-FP32 sin TF32, calibrando 10.236 de 10.240 expertos con una mediana de 30.023 tokens por experto y un mecanismo de salvaguarda PSD de Higham.

El paquete integra dos borradores para decodificación especulativa: el Cyber-DFlash2, un borrador de bloques on-policy de 395M en BF16 con tamaño de bloque 8, entrenado durante 2.500 pasos sobre 1.736 trayectorias en vivo del modelo v4; y el MTP 1207 de Alibaba. Las tasas de aceptación reportadas son del 59,7 % / 56,3 % (Cyber-DFlash2) y del 64,5 % / 68,1 % (MTP 1207) en los conjuntos A/B. La tabla PLE/n-gram se almacena en IQ4_NL (10,7 GiB) y se carga en RAM del host mediante `ple-io: ram`, lo que permite reducir la huella de VRAM. La configuración de generación recomendada es `temp=1.0`, `top_p=0.95`, `top_k=20`, con `reasoning-effort: high` y ventana de verificación de 8.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (`high`, `xhigh`).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante proyector de visión integrado.
- Generación de código y matemáticas (capacidades inferidas del modelo base Qwen4; no se detallan métricas específicas).
- Decodificación especulativa integrada con dos borradores seleccionables (`--drafter dflash2` o `--drafter mtp`).
- Soporte multilingüe limitado a inglés y ruso.
- Compatible con el protocolo de chat nativo de Qwen4 y plantilla de chat incluida.
- Contexto largo de hasta 262.144 tokens con KV en NVFP4.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Servicio de inferencia en GPU de consumo: el modelo cabe en una RTX 5090 Laptop de 24 GB gracias a la cuantización NVFP4 y al offload de la tabla PLE a RAM, lo que permite desplegar un MoE de 35B en hardware no empresarial.
- Asistentes conversacionales con contexto largo: con 262.144 tokens de ventana y KV en NVFP4, es adecuado para conversaciones multi-turno extensas, análisis de documentos largos o resúmenes de repositorios completos.
- Análisis de imágenes con descripción textual: el proyector de visión integrado permite tareas de image-text-to-text como descripción de capturas, extracción de información de documentos escaneados o moderación visual.
- Evaluación de decodificación especulativa: el paquete incluye dos borradores comparables (Cyber-DFlash2 y MTP 1207) y un harness de evaluación, útil para investigadores que estudien técnicas de speculative decoding.
- Generación de código asistida en entornos con recursos limitados: la combinación de 3B parámetros activos y cuantización NVFP4 reduce el coste computacional por token, adecuado para autocompletado o generación de código en local.
- Prototipado de modelos "uncensored": al derivar de una variante sin censura, puede emplearse en investigación sobre alineación, seguridad y comportamiento de modelos sin restricciones, con las advertencias oportunas.
- Inferencia multilingüe inglés-ruso: útil para aplicaciones bilingües en esos dos idiomas, aunque no cubre otros idiomas.

## Benchmarks y rendimiento

Los resultados publicados son pruebas internas del autor (hardbench A+B, 2026-12-20) para depuración y evaluación de velocidad, no benchmarks independientes. Se ejecutaron con muestreo (`temp=1.0, top_p=0.95, top_k=20`) en una RTX 5090 Laptop de 24 GB.

| Modo | A | B | Total | Tiempo A+B | TTFT A/B | Decode A/B (t/s) | Prefill A/B (t/s) |
|---|---|---|---|---|---|---|---|
| high, Cyber-DFlash2 (por defecto) | 59/61 | 77/80 | 136/141 | 59 s (38+21) | 0,55 / 0,60 s | 266,2 / 249,1 | 10.747 / 10.949 |
| high, MTP 1207 | 58/61 | 73/80 | 131/141 | 61 s (38+23) | 0,55 / 0,60 s | 271,5 / 274,4 | 10.740 / 10.907 |
| xhigh, Cyber-DFlash2 | 59/61 | 75/80 | 134/141 | 164 s (74+90) | 0,56 / 0,60 s | 256,7 / 310,1 | 10.523 / 10.832 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 32,023 GiB en disco; con `resident-budget=8GiB` y la tabla PLE (10,7 GiB) en RAM del host, la huella en VRAM se reduce notablemente. El autor lo probó con éxito en una GPU de 24 GB.
- GPU recomendadas: NVIDIA RTX 5090 Laptop 24 GB (Blackwell `sm_120`) fue el hardware de prueba. Se requiere soporte de NVFP4, lo que apunta a GPUs Blackwell (serie RTX 50 y B200) o arquitecturas con soporte de FP4.
- Cabe en GPU de consumo: sí, en RTX 5090 Laptop de 24 GB según las pruebas del autor. No se confirma compatibilidad con GPUs de generaciones anteriores sin NVFP4.
- Host: se probó con 63,4 GB de RAM y Windows.
- Opciones de despliegue: motor Basalt (>= 0.8.0, recomendado 0.9.0+, probado en 0.10.0). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,55-0,60 s, decodificación de 249-310 tokens/s y prefill de ~10.500-10.950 tokens/s en el hardware probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-v4-NVFP4-Basalt (este) | 35B totales / 3B activos | 262.144 | MIT | `.basalt` (NVFP4) | Hugging Face, motor Basalt |
| rezraf/Qwen4-35B-A3B-Cyber (upstream) | 35B / 3B | no disponible | MIT | safetensors/GGUF (según upstream) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | Apache-2.0 | safetensors | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B | no disponible | no disponible | GGUF | Hugging Face |

La comparativa se limita a los modelos de la misma familia referenciados en la model card; no se dispone de datos de rendimiento de los alternativos para comparar directamente.

## Limitaciones y advertencias

- Los benchmarks publicados son pruebas internas del autor con una sola muestra y muestreo estocástico; no son independientes ni reproducibles de forma fiable.
- El modelo deriva de una variante "uncensored", por lo que puede producir contenido sin las salvaguardas habituales; debe evaluarse antes de uso en producción.
- Idiomas soportados limitados a inglés y ruso; el rendimiento en castellano no está verificado.
- Requiere el motor Basalt (>= 0.8.0) y GPUs con soporte NVFP4 (Blackwell); no es desplegable en ecosistemas estándar como vLLM o llama.cpp según la información disponible.
- La tabla PLE/n-gram (10,7 GiB) debe cargarse en RAM del host, lo que exige un host con memoria suficiente (se probó con 63,4 GB).
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- Aunque la licencia del paquete es MIT, los pesos base upstream son Apache-2.0; deben respetarse ambas condiciones de atribución.
- No se menciona soporte explícito de tool calling ni de agentes, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pomazanbohdan/Qwen4-35B-A3B-Cyber-v4-NVFP4-Basalt
- Modelo base (upstream): https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uncensored GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
