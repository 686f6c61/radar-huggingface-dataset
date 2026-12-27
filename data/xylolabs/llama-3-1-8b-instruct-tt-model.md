# Xylolabs/Llama-3.1-8B-Instruct-tt-model

## Resumen

Llama-3.1-8B-Instruct-tt-model es un paquete de despliegue ("tt-model bundle") publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.1-8B-Instruct sobre un chip Tenstorrent Blackhole (por ejemplo, el P150) mediante el stack tensix-runner/tensix-kernels y ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI.

No es un modelo entrenado desde cero: los pesos provienen de Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix en formato bfp8-packed (9,54 GB), es decir, una conversión del Llama 3.1 8B Instruct base (transformer denso, 8.000 millones de parámetros, 128 K de contexto nativo en el modelo original) al formato de bloques BFP8 optimizado para la arquitectura Tensix de Blackhole.

Su relevancia radica en que ofrece una alternativa de inferencia local sobre hardware acelerador no-GPU (ASIC Tenstorrent) con métricas de rendimiento publicadas (hasta 106 tokens/s de generación en 4 chips), lo que interesa a quienes evalúan despliegues en hardware no convencional. El paquete limita el servicio a un único usuario (`max_num_seqs: 1`) y 4.224 tokens de contexto por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 8B Instruct), pesos en BFP8 empaquetado para Tenstorrent Tensix |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.224 tokens por defecto en el bundle (128 K nativos en el modelo base) |
| Tipos de cuantizacion | BFP8 empaquetado (bfp8-packed, 9,54 GB de pesos) |
| Idiomas soportados | No disponible (herencia de Llama 3.1: ingles principal, multilingue parcial) |
| Licencia | Llama 3.1 Community License (pesos); scripts y servidor Apache-2.0 |
| Formato de pesos | Formato propietario del stack ttnn/tensix (bfp8-packed/), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct, un transformer decoder-only denso de aproximadamente 8.000 millones de parámetros, entrenado por Meta con datos de texto multilingües, ajuste supervisado y optimización por preferencias (RLHF/DPO según la documentación pública de Llama 3.1). El bundle de Xylolabs no modifica el entrenamiento: reempaqueta los pesos en BFP8 (formato de bloques de 8 bits con exponente compartido) para ejecutarlos en los núcleos Tensix de Blackhole.

La ejecución se realiza sobre ttnn 0.83.0 mediante los repositorios tensix-runner y tensix-kernels con commits fijados en `install.sh`, y expone un servidor HTTP compatible con OpenAI. La compilación inicial de kernels TT-NN ocurre en el primer arranque; el autor informa de 87 segundos en una segunda ejecución sobre 4 núcleos de un Ryzen 9 9950X. Requiere Linux x86_64, TT-KMD >= 2.11 y SFPI 7.96.0 (que `install.sh` instala en el entorno virtual del bundle si es necesario).

## Capacidades

- Generación de texto conversacional e instruccional en inglés y otros idiomas soportados por Llama 3.1.
- Razonamiento, resolución de problemas matemáticos y generación de código (capacidades heredadas del modelo base).
- Tool calling / function calling: el bundle incluye la comprobación `tt-model check --tools` y, según el changelog del 2026-12-27, devuelve los resultados de herramientas en el formato propio del modelo y conserva las etiquetas de herramienta en las respuestas.
- Servidor HTTP compatible con la API de OpenAI, que facilita la integración con clientes existentes.
- Compatibilidad con `tt-model` (tt-model-manager) para descarga, arranque, comprobación y parada del servicio.
- Capacidades multilingües: las del modelo base Llama 3.1, no verificadas específicamente en la información disponible.

## Casos de uso

- Prototipado de asistentes conversacionales sobre hardware Tenstorrent: con un chip Blackhole P150 y `tt-model serve`, se levanta un endpoint OpenAI-compatible para iterar en prompts y agentes sin depender de GPU.
- Evaluación de hardware Tenstorrent para despliegues locales: las métricas publicadas (TTFT, tokens/s, vatios y J/tok por chip) permiten comparar la eficiencia energética de Blackhole frente a GPU.
- Automatización de tareas con tool calling: el soporte de `--tools` y el formato de resultados de herramientas del modelo hacen viable integrarlo en pipelines de agentes simples (consulta de APIs, parsing estructurado) para cargas de un solo usuario.
- Generación de código en entornos aislados: el modelo Llama 3.1 8B Instruct es competente en Python y lenguajes comunes; sobre un nodo con Blackhole sin GPU, se puede usar como asistente local para autocompletar o explicar código en una estación de trabajo.
- Investigación en cuantización BFP8: el paquete y sus pesos bfp8-packed sirven como referencia reproducible para estudiar el impacto de BFP8 en la calidad de salida frente a FP16.
- Laboratorios de enseñanza y demostraciones: con un contexto por defecto de 4.224 tokens y un único usuario, encaja bien en talleres donde se demuestra inferencia en aceleradores no-GPU.
- Réplica de referencia para comparativas energéticas: los datos de 88,7 W (1 chip) y 244,4 W (4 chips) permiten informar de ratios de rendimiento por vatio en informes técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de rendimiento de inferencia medidas en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación simple sin MTP, ttnn 0.83.0):

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 162,4 | 3.152,7 | 49,35 | 88,7 | 1,568 | 1 chip bfp8-packed (d4096: 49,31) |
| p300 | 512 | 128 | 1 | 133,1 | 3.847,9 | 77,30 | 150,6 | 1,710 | 2 chips bfp8-packed (d4096: 66,96) |
| p300x2 | 512 | 128 | 1 | 71,2 | 7.192,9 | 106,02 | 244,4 | 2,180 | 4 chips bfp8-packed (d4096: 95,75) |

## Requisitos de hardware

- Hardware obligatorio: un chip Tenstorrent Blackhole (32 GB GDDR6), por ejemplo el P150 o la tarjeta p300c de TT-QuietBox 2; TT-KMD >= 2.11 y Linux x86_64.
- Escalado: los perfiles publicados cubren 1 chip (p150), 2 chips (p300) y 4 chips (p300x2), con aumentos de throughput de 49,35 a 106,02 tokens/s.
- VRAM: los pesos ocupan 9,54 GB en bfp8-packed; la memoria es la GDDR6 de 32 GB del propio chip Blackhole, no se requiere GPU.
- No cabe en GPU de consumo de forma nativa porque los pesos están en formato bfp8-packed para tensix; ejecutar el modelo base Llama 3.1 8B Instruct en GPU requiere los pesos originales (no incluidos en este bundle).
- Despliegue: `tt-model pull`, `tt-model serve` y `tt-model stop` (tt-model-manager); servidor HTTP OpenAI-compatible.
- Latencia: TTFT de 162,4 ms (1 chip), 133,1 ms (2 chips) y 71,2 ms (4 chips) para ISL 512/OSL 128.
- Consumo: 88,7 W (1 chip), 150,6 W (2 chips), 244,4 W (4 chips), con ratios de 1,568 a 2,180 J/tok.
- Arranque: la primera ejecución compila los kernels TT-NN; un segundo arranque tardó 87 segundos en 4 núcleos de Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-tt-model (Xylolabs) | 8 B denso | 4.224 en bundle (128 K base) | 49-106 tok/s segun chips | Llama 3.1 Community | Blackhole Tenstorrent |
| meta-llama/Llama-3.1-8B-Instruct | 8 B denso | 128 K | No disponible en esta ficha | Llama 3.1 Community | GPU (FP16/BF16/INT8) |
| Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8 B denso | No disponible | Pesos bfp8-pack (origen) | Llama 3.1 Community | Blackhole Tenstorrent |
| Otros modelos 8B (Qwen, Mistral) | ~7-9 B | 32 K-128 K | No disponible | Variadas (Apache, etc.) | GPU y CPU |

La comparación con GPU convencionales no es directa porque este paquete es específico de Blackhole y no ofrece pesos en safetensors o GGUF para vLLM/llama.cpp en GPU.

## Limitaciones y advertencias

- Servicio de un solo usuario: `max_num_seqs: 1`; no soporta concurrencia real.
- Contexto por defecto de 4.224 tokens, muy inferior a los 128 K del Llama 3.1 base; las conversaciones largas o documentos extensos no caben sin ampliar configuración (no documentada en la información disponible).
- Dependencia fuerte de hardware y software: exige Linux x86_64, chip Blackhole con 32 GB GDDR6, TT-KMD >= 2.11, SFPI 7.96.0 y ttnn 0.83.0; no hay alternativa CPU ni GPU en este bundle.
- La primera ejecución compila kernels TT-NN y puede tardar varios minutos; no es apto para entornos efímeros sin cache persistente.
- Licencia Llama 3.1 Community comienza con aceptación de la licencia y la política de uso aceptable; restricciones para usos prohibidos y para servicios de más de 700 millones de usuarios mensuales (cláusula estándar de Llama).
- Riesgo de alucinación inherente a un modelo 8B de propósito general; la cuantización BFP8 puede degradar ligeramente la calidad respecto a FP16, aunque no se documentan evaluaciones.
- No existe soporte probado en la información disponible de vision, audio ni multimodalidad; es un modelo estrictamente de texto.
- Los scripts y el servidor son Apache-2.0, pero el modelo base puede estar sujeto a las obligaciones de atribución de Llama.
- El proyecto es independiente y no está afiliado ni respaldado por Tenstorrent Inc., cuyas marcas se mencionan con fines descriptivos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Pesos bfp8-packed (Tenstorrent Tensix): https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Gestor de despliegue tt-model: https://github.com/tenstorrent/tt-model-manager
