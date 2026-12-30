# Xylolabs/Llama-3.1-8B-Instruct-tt-model

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-tt-model es un paquete de despliegue ("tt-model") que permite ejecutar el modelo meta-llama/Llama-3.1-8B-Instruct sobre hardware Tenstorrent Blackhole, concretamente una o varias chips P150 con 32 GB de GDDR6 cada una. Lo desarrolla Xylolabs Inc. como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El problema que resuelve es la puesta en marcha de un LLM de 8.000 millones de parámetros en aceleradores no-GPU (ASIC Tensix) con una interfaz compatible con OpenAI: los pesos se cargan desde un repositorio auxiliar en formato bfp8 empaquetado (9,54 GB) y se sirven mediante tensix-runner y tensix-kernels sobre ttnn 0.83.0. La arquitectura subyacente es la del transformer Llama 3.1 de 8B con 131.072 tokens de contexto nominal, aunque el paquete limita la ventana por defecto a 4.224 tokens y a un único usuario simultáneo (`max_num_seqs: 1`).

Es relevante ahora porque el modelo se actualizó el 29 de diciembre de 2026 con correcciones para tool calling y streaming, y porque permite evaluar inferencia de Llama 3.1 fuera del ecosistema CUDA con cifras de rendimiento publicadas (hasta 106 tokens/s en configuración de 4 chips).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), empaquetado en bfp8 para Tensix/Blackhole |
| Parametros totales | 8.030 millones (modelo base Llama 3.1 8B Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens en el modelo base; 4.224 tokens por defecto en este bundle |
| Tipos de cuantizacion | bfp8 empaquetado (`bfp8-packed/`, 9,54 GB de pesos) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.1 Community License (pesos) + Apache-2.0 (scripts y servidor) |
| Formato de pesos | bfp8-packed (formato Tensix/ttnn), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only denso con normalización RMSNorm, RoPE y atención con GQA, afinado por instrucciones por Meta. Este repositorio no reentrena ni modifica el modelo: lo que aporta es un bundle de despliegue que reempaqueta los pesos en precisión bfp8 empaquetada para las unidades Tensix de Blackhole y los ejecuta con tensix-runner y tensix-kernels sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. Los commits de las dependencias están fijados en `install.sh` y el entorno provisiona SFPI 7.96.0 si es necesario.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo base, ya que corresponden a la ficha original de Meta. Como innovación de despliegue, el bundle emplea decodificación en batch 1 sin MTP (multi-token prediction), con compilación previa de los kernels TT-NN en el primer arranque (el segundo arranque medido tardó 87 segundos en 4 núcleos de un Ryzen 9 9950X).

## Capacidades

- Generación de texto en inglés y otros idiomas del modelo base (la lista concreta de idiomas no está disponible en este repositorio).
- Razonamiento, matemáticas y generación de código heredados de Llama 3.1 8B Instruct.
- Tool calling / function calling, con correcciones específicas añadidas en el changelog del 30 de diciembre de 2026.
- Streaming de respuestas (corregido en la misma actualización).
- Servidor HTTP compatible con OpenAI (`tt-model serve` en el puerto 20000), con comprobación de herramientas mediante `tt-model check --tools`.
- Ejecución en una chip Blackhole P150 o escalado a 2 y 4 chips (p300, p300x2).
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en hardware Tenstorrent: el servidor compatible con OpenAI permite conectar clientes existentes sin reescribir código, con una ventana de 4.224 tokens suficiente para turnos cortos de chat.
- Automatización de agentes con tool calling: el bundle incluye `tt-model check --tools` y correcciones recientes para llamadas a herramientas, lo que permite validar pipelines de function calling sobre Blackhole antes de llevarlos a producción.
- Evaluación de rendimiento de ASIC frente a GPU: las métricas publicadas (TTFT de 162,4 ms y 49,35 tokens/s en P150; 71,2 ms y 106,02 tokens/s en p300x2) sirven para comparar latencia y consumo (88,7 W a 244,4 W) con alternativas CUDA.
- Despliegue en entornos con restricciones de consumo eléctrico: con 88,7 W en una sola P150 y 1,568 J/token, encaja en cajas de baja potencia como TT-QuietBox 2 (180 W TDP).
- Servicio de un solo usuario para demos y entornos de desarrollo: `max_num_seqs: 1` y un contexto de 4.224 tokens lo hacen adecuado para estaciones de trabajo individuales, no para servicio multi-tenant.
- Generación de código asistida en local: al derivar de Llama 3.1 8B Instruct, puede usarse como copiloto en un entorno Linux x86_64 con una chip Blackhole, siempre que el caso no requiera contextos superiores a 4.224 tokens.
- Integración en CI/CD de kernels Tensix: el bundle fija versiones de tensix-runner, tensix-kernels y ttnn 0.83.0, lo que facilita reproducir pruebas de regresión de inferencia en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Sí se publican métricas de rendimiento de inferencia:

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 162,4 | 3.152,7 | 49,35 | 88,7 | 1,568 | 1 chip bfp8-packed (d4096: 49,31) |
| p300 | 512 | 128 | 1 | 133,1 | 3.847,9 | 77,30 | 150,6 | 1,710 | 2 chips bfp8-packed (d4096: 66,96) |
| p300x2 | 512 | 128 | 1 | 71,2 | 7.192,9 | 106,02 | 244,4 | 2,180 | 4 chips bfp8-packed (d4096: 95,75) |

Medido en Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificación sin MTP, ttnn 0.83.0, telemetría hwmon a 4 Hz).

## Requisitos de hardware

- VRAM: 32 GB de GDDR6 por chip Blackhole P150; los pesos en bfp8 empaquetado ocupan 9,54 GB.
- GPU/aceleradores recomendados: Tenstorrent Blackhole P150 (1 chip), p300 (2 chips) o p300x2 (4 chips). No se soportan GPU NVIDIA/AMD en este bundle.
- No cabe en GPU de consumo: el requisito es hardware Tenstorrent, no CUDA.
- Sistema operativo y controladores: Linux x86_64, TT-KMD >= 2.11; SFPI 7.96.0 se provisiona automáticamente si falta.
- Despliegue: `tt-model pull ... --with-weights`, `tt-model serve ... --port 20000` y `tt-model check`; servidor HTTP compatible con OpenAI sobre ttnn 0.83.0. No se mencionan vLLM real, llama.cpp, Ollama ni TGI (la etiqueta `vllm` aparece en los tags, pero el servidor descrito es el de tt-model).
- Latencia y throughput: TTFT de 162,4 ms (p150) a 71,2 ms (p300x2); generación de 49,35 a 106,02 tokens/s; consumo de 88,7 a 244,4 W; 1,568 a 2,180 J/token.
- Arranque: el primer lanzamiento compila los kernels TT-NN; el segundo tardó 87 segundos en 4 núcleos de Ryzen 9 9950X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-tt-model | 8,03B | 4.224 por defecto (131.072 base) | Llama 3.1 + Apache-2.0 (scripts) | Blackhole P150/p300/p300x2 | 49,35-106,02 tok/s; TTFT 71,2-162,4 ms |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 131.072 | Llama 3.1 Community License | GPU CUDA (no incluido en este bundle) | No disponible en la informacion proporcionada |
| Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix | 8,03B | No disponible | Llama 3.1 Community License | Blackhole (repositorio de pesos) | No disponible |
| Otros motores de despliegue de Llama 3.1 8B (vLLM, llama.cpp) | 8,03B | 131.072 | Llama 3.1 | GPU CUDA / CPU | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Contexto efectivo reducido: aunque el modelo base admite 131.072 tokens, este bundle sirve 4.224 tokens por defecto, lo que limita casos de uso con documentos largos.
- Un solo usuario concurrente (`max_num_seqs: 1`): no apto para servicio multi-tenant sin cambios adicionales.
- Dependencia de hardware propietario: requiere una chip Tenstorrent Blackhole (32 GB GDDR6), Linux x86_64 y TT-KMD >= 2.11; no hay soporte para GPU convencionales.
- Precisión bfp8: la cuantización puede degradar la calidad respecto a los pesos originales en fp16/bf16; no se publican benchmarks de calidad que cuantifiquen la pérdida.
- Primer arranque lento por compilación de kernels TT-NN; el segundo arranque medido fue de 87 segundos.
- Riesgo de alucinación inherente a un modelo de 8B: no se documentan evaluaciones de fiabilidad en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia: los pesos están bajo Llama 3.1 Community License con su Acceptable Use Policy, con restricciones de uso comercial y de redistribución; los scripts y el servidor son Apache-2.0. Es necesario revisar ambas antes de producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Idiomas soportados no documentados en este repositorio: conviene consultar la ficha original de Meta para confirmar cobertura multilingüe.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-tt-model
- Pesos bfp8: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-tt-model/
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: LLAMA_LICENSE.txt (en el repositorio)
- Política de uso aceptable: USE_POLICY.md (en el repositorio)
