# nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 es un modelo de lenguaje de 4.116.202.816 parámetros (aproximadamente 4B) desarrollado por NVIDIA, publicado el 22 de diciembre de 2026 bajo la licencia OpenMDW 1.1. Su rasgo diferencial es que se trata de un modelo "looped": en lugar de apilar capas únicas, reutiliza un bloque compartido de 24 capas aplicado k veces entre un bloque de entrada de 14 capas y un bloque de salida de 14 capas, lo que permite escalar el cómputo por token en tiempo de inferencia sin añadir parámetros ni cambiar de checkpoint.

La arquitectura es un híbrido de Gated Delta Product (GDP) y atención, entrenado con "Elastic Latent Recurrence", mecanismo que permite elegir k entre 1 y 4 por petición para ajustar el equilibrio entre precisión y coste computacional. El modelo soporta hasta 256K tokens de contexto, está orientado a razonamiento general y compite con modelos notablemente más grandes en tareas de razonamiento matemático, agentes y resolución de problemas de software.

Es relevante ahora porque demuestra dos ideas prácticas para despliegue en producción: el cómputo elástico con un único modelo (ajustable por petición) y la decodificación autoespeculativa (el mismo checkpoint genera borradores con 1 bucle y los verifica con un número mayor de bucles), además de soportar caché KV de último bucle para mantener el consumo de memoria de atención constante independientemente de k. Está disponible en BF16, NVFP4 y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + attention; bloque compartido de 24 capas ejecutado k veces (k entre 1 y 4), con bloque de entrada (14 capas) y bloque de salida (14 capas) |
| Parámetros totales | 4.116.202.816 (≈4B) |
| Parámetros activos | No aplica (modelo denso; el bloque compartido se reutiliza en bucle, no es un MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantización | BF16 (este repo), NVFP4, GGUF |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW License Agreement, versión 1.1 |
| Formato de pesos | safetensors (repo de 8,3 GB), tambi��n GGUF y NVFP4 |

## Arquitectura y entrenamiento

Dory2.0 se apoya en una arquitectura "looped" o recurrente en la que el mismo bloque de 24 capas se ejecuta k veces (de 1 a 4) sobre la secuencia de representaciones. Entre iteraciones, el modelo suma de nuevo la salida del bloque de entrada (h^in) y recibe una condición de bucle (c_i) que codifica tanto la posición del bucle como el presupuesto de bucles solicitado. Esa condición es lo que permite que un mismo checkpoint opere de forma coherente con distintos k, técnica denominada Elastic Latent Recurrence. La hibridación con Gated Delta Product combina mecanismos de atención con capas de estado lineal recurrentes, un patrón habitual para manejar contexto muy largo (256K) con menor coste de memoria.

Los conjuntos de datos declarados en el repo son `nvidia/nemotron-pre-training-datasets` (preentrenamiento) y `nvidia/nemotron-post-training-v3` (postentrenamiento). La model card no detalla número exacto de tokens de entrenamiento, composición del dataset ni si se usó RLHF/DPO, por lo que esos datos no están disponibles en la información proporcionada. Sí se documentan dos innovaciones operativas: la caché KV de último bucle (una única caché por capa de atención recurrente, de modo que el consumo de memoria de atención no crece con k) y la decodificación autoespeculativa (el modelo genera borradores con k=1 y los verifica con un k superior).

## Capacidades

- Generación de texto y razonamiento general en inglés, destinado a "general-purpose reasoning on a small footprint".
- Razonamiento matemático competitivo: AIME25, AIME26 e IMO-AnswerBench en la tabla de benchmarks del autor.
- Resolución de tareas de software: SWE-bench Verified reportado por el autor (sube de 47,1 con k=1 a 65,5 con k=4).
- Uso agéntico: resultados en τ³-Banking y GDPval (trabajo de conocimiento, Elo); el modelo se presenta para tareas de agentes.
- Comprensión de contexto largo: AA-LCR y ventana de hasta 256K tokens.
- Cómputo elástico en inferencia: el bucle k se elige por petición (1 a 4) para equilibrar precisión y latencia, sin cambiar de checkpoint.
- Decodificación autoespeculativa con el propio modelo (borrador a k=1, verificación a k mayor).
- Razonamiento más eficiente en tokens: el autor reporta menos tokens generados al aumentar los bucles.
- Soporte de "etiquetas think" está implícito en el estilo de razonamiento (la model card cita el pensamiento en espacio latente); no se detalla en la información disponible un word de thinking mode explícito.
- Multilingüe: no; solo inglés.

No se documentan en la información proporcionada capacidades de visión, audio, tool calling/function calling explícito ni un modo agente formal más allá de los benchmarks agénticos.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo (hasta 256K tokens) para mantener el historial completo del cliente; el modelo está entrenado solo en inglés, por lo que el escenario es aplicable a flujos en inglés.
- Asistente de razonamiento matemático en producción: tareas de AIME/IMO-like con presupuesto de cómputo ajustable por petición (k=2 para tráfico normal, k=4 para consultas difíciles), usando un único checkpoint.
- Agentes de automatización bancaria o de trabajo de conocimiento: el modelo se evalúa en τ³-Banking y GDPval, por lo que encaja en flujos multi-paso con herramientas gestionadas externamente.
- Copiloto de reparación de bugs y tareas de software (SWE-bench Verified con 47,1-65,5 según k): útil para pipelines de revisión de parches donde el coste por tarea resuelta importa, aprovechando que el autor reporta menor coste por tarea resuelta con k=2 en la mayoría de benchmarks.
- Procesamiento de documentos largos en inglés: análisis de contratos, informes o código fuente de gran extensión gracias a la ventana de 256K y a la caché KV de último bucle que mantiene la memoria de atención constante.
- Despliegue en centros de datos con GPU Blackwell (NVFP4) o en entornos locales/consumer con GGUF: el mismo modelo puede servirse en distintos formatos según hardware, con self-speculative decoding para acelerar la decodificación sin modelo borrador adicional.
- Servicio de razonamiento con precios por tramo de cómputo: asignar k=1 a peticiones sencillas y k=4 a las complejas, ofreciendo distintos presupuestos de calidad con un único artefacto de modelo.

## Benchmarks y rendimiento

La tabla de la model card solo está parcialmente disponible en la información proporcionada (fila "GDPval" truncada). Los únicos números confirmados literales son:

| Benchmark | Dory2.0-4B k=1 | Dory2.0-4B k=4 | Modelos comparados |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B, Qwen3.6 35B-A3B |
| SWE-bench Verified | 47,1 | 65,5 | (misma comparativa) |
| GDPval (Elo) | 651 | no disponible en el extracto | (misma comparativa) |

El autor declara que, con 4 bucles, Dory2.0-4B obtiene la puntuación más alta entre los modelos comparados en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR, incluidos modelos con muchos más parámetros. Los valores completos por benchmark y k no están disponibles en el extracto proporcionado, por lo que no se reproducen.

## Requisitos de hardware

- VRAM estimada para BF16: el repo ocupa 8,3 GB (4.116.202.816 parámetros a 2 bytes/peso más overhead), por lo que la inferencia en BF16 requiere aproximadamente 8-10 GB de VRAM según el runtime y la longitud de contexto.
- NVFP4: versión cuantizada a 4 bits publicada por el autor; el footprint de pesos baja a unos 2-3 GB (estimación habitual para 4B en 4 bits; no confirmada en la documentación).
- GGUF: disponible, lo que permite cuantizaciones adicionales de tipos típicos (p. ej. Q4_K_M, Q8_0) y ejecución en GPU consumer; el inventario concreto de cuantizaciones GGUF no está disponible.
- GPU recomendadas: NVIDIA menciona NVFP4, lo que sugiere GPU Blackwell para ese formato; para BF16, una RTX 4090 (24 GB) o superior es suficiente en cuanto a VRAM, y GPUs de centro de datos (L40S, H100, B200) son el destino natural para servicio production-grade con 256K de contexto.
- Cabe en consumer GPU: sí, en BF16 cabe en tarjetas con ≥10-12 GB y en GGUF cuantizado cabe en tarjetas de 8 GB, aunque la ventana de 256K requiere planificar el presupuesto de atención (la caché KV de último bucle mantiene el footprint de atención en el de un solo bucle).
- Opciones de despliegue: transformers (library declarada), más GGUF (llama.cpp/Ollama) y NVFP4; no se confirma soporte de vLLM, TGI ni otros runtimes en la información proporcionada.
- Latencia y throughput: no disponibles numéricamente; el autor afirma que el self-speculative decoding acelera la decodificación y que más bucles reducen los tokens generados, pero no publica cifras concretas en el extracto.

## Comparativa con modelos similares

Modelos comparados en la tabla del autor: Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. No están disponibles en la información proporcionada los parámetros activos, contextos ni licencias de esos modelos; la comparativa se limita a lo que el autor afirma.

| Modelo | Parámetros | Contexto | Rendimiento (según tabla del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B | 4,1B | 256K | Mejor en τ³-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR con k=4 | OpenMDW 1.1 (uso comercial permitido según el autor) | BF16, NVFP4, GGUF |
| Qwen3.5 4B | no disponible | no disponible | por debajo de Dory2.0 en los benchmarks citados | no disponible | no disponible |
| Qwen3.5 9B | no disponible | no disponible | por debajo de Dory2.0 en los benchmarks citados | no disponible | no disponible |
| Gemma4 12B / 26B-A4B | no disponible | no disponible | por debajo de Dory2.0 en los benchmarks citados | no disponible | no disponible |
| Qwen3.6 35B-A3B | no disponible (35B totales, MoE A3B) | no disponible | por debajo de Dory2.0 en los benchmarks citados | no disponible | no disponible |

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: en`; no hay soporte multilingüe documentado.
- Riesgo de alucinación: es un modelo de 4B orientado a razonamiento; no se publica información sobre tasas de alucinación ni datos de mitigación.
- Sesgos conocidos: no se documentan sesgos específicos ni evaluación de seguridad en la información disponible.
- Fechas de corte de datos: la model card incluye marcadores TODO para las fechas de corte de preentrenamiento y postentrenamiento, por lo que no están disponibles.
- Licencia: OpenMDW 1.1; la model card afirma que el modelo está listo para uso comercial y no comercial, pero las condiciones exactas deben leerse en el enlace de la licencia.
- Cómputo elástico: el rendimiento depende de k; hay que fijar una política de bucles por tipo de petición y presupuesto de latencia en producción, y validar la calidad con k=1 frente a k=2-4.
- Caché KV de último bucle: es una optimización documentada pero no se detalla en la información disponible cómo se configura en cada runtime concreto.
- Ficha basada en la model card; los benchmarks completos y las cifras de latencia/throughput no se pudieron verificar por el truncado de la información.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Paper: https://arxiv.org/abs/2610.12582 ("One Model to Loop Them All: Elastic Latent Recurrence for Language Models")
- Blog: https://research.nvidia.com/labs/nemotron/dory2.0/
- Licencia: https://openmdw.ai/license/1-1/ y https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Página de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Discord NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Datasets declarados: `nvidia/nemotron-pre-training-datasets`, `nvidia/nemotron-post-training-v3` (en Hugging Face)
