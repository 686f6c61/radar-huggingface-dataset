# oneiron-dev/Qwen3-1.7B-DFlash2-GGUF

## Resumen

Qwen3-1.7B-DFlash2-GGUF es un modelo borrador (*draft model*) para decodificación especulativa, publicado por oneiron-dev como conversión a GGUF del DFlash2 de rasyosef. No es un modelo para generar respuestas por sí solo: se ejecuta junto a Qwen3-1.7B y predice los siguientes tokens, que el modelo objetivo verifica en un solo paso. Su propósito es acelerar la inferencia de Qwen3-1.7B en llama.cpp sin cambiar el modelo base.

Según las mediciones del autor en una RTX 4090 con un único usuario y 80 prompts de MT-Bench en decodificación greedy, el par alcanza 667,61 tokens/s frente a los 434,11 tokens/s de Qwen3-1.7B en solitario, un factor de 1,54x. El rango de mejora varía según el tipo de prompt: 2,17x en matemáticas y 1,28x en humanidades. El borrador genera hasta 7 tokens candidatos por paso y el par completo ocupa unos 2,6 GB de memoria GPU.

Es relevante ahora porque la decodificación especulativa se ha consolidado como técnica práctica para reducir latencia en modelos pequeños y medianos, y esta conversión permite aplicarla directamente con `llama-server` y el tipo de borrador `draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador (drafter) para decodificación especulativa, basado en Qwen3-1.7B (transformer); arquitectura interna DFlash2 no detallada |
| Parametros totales | 304.894.976 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 4096`) |
| Tipos de cuantizacion | GGUF; archivo publicado `qwen3-17b-dflash2-q4mix-d2t64k-hQ4_0.gguf` (mezcla Q4, salida H4_0) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa derivado del DFlash2 de rasyosef, que a su vez parte de Qwen/Qwen3-1.7B con relación `drafter`. En la decodificación especulativa, el borrador propone hasta 7 tokens candidatos por paso; el modelo objetivo (Qwen3-1.7B) evalúa todos los candidatos en una sola pasada y conserva el prefijo coincidente. Esto reduce el número de pasos de decodificación necesarios para generar una secuencia.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. La conversión a GGUF la realiza oneiron-dev a partir del modelo original de rasyosef y está pensada para el tipo de borrador `draft-dflash2` de llama.cpp. El nombre del archivo (`d2t64k`) sugiere una ventana de borrador de 64k, aunque el autor no detalla ese parámetro en la información disponible.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa junto a Qwen3-1.7B.
- Hasta 7 tokens propuestos por paso (`--spec-draft-n-max 7`).
- Compatible con decodificación greedy y con muestreo probabilístico (`--spec-draft-sampling probabilistic`).
- No es un modelo de chat autónomo: no se usa solo para generar respuestas.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible (depende del modelo objetivo Qwen3-1.7B).
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del modelo.
- No incluye visión ni audio (`--no-mmproj` en el ejemplo de despliegue).

## Casos de uso

- Aceleración de inferencia local de Qwen3-1.7B: desplegar el par en llama.cpp para reducir latencia en un único usuario, con una mejora medida de 1,54x en MT-Bench y hasta 2,17x en prompts matemáticos.
- Generación de código en estación de trabajo: usar el borrador para acelerar la generación de código con Qwen3-1.7B en un entorno local con GPU de consumo, donde el par ocupa unos 2,6 GB de VRAM.
- Asistentes conversacionales de baja latencia: reducir el tiempo hasta el primer token y el tiempo total de respuesta en aplicaciones interactivas de un solo usuario.
- Razonamiento matemático interactivo: aprovechar la mejora de 2,17x observada en prompts de matemáticas para tareas de resolución paso a paso con el modelo objetivo.
- Evaluación y benchmarking de decodificación especulativa: reproducir las mediciones del autor (80 prompts de MT-Bench, greedy, RTX 4090) como referencia para comparar configuraciones de llama.cpp.
- Prototipado de pipelines de generación con contexto de 4k: el ejemplo de despliegue usa `-c 4096`, adecuado para tareas de generación de texto de longitud media.
- Servicio de un solo usuario en entornos con VRAM limitada: el par cabe en tarjetas de gama media gracias a sus ~2,6 GB de memoria GPU.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 4090, un único usuario, 80 prompts de MT-Bench, decodificación greedy:

| Configuración | Tokens/s | Factor |
|---|---|---|
| Qwen3-1.7B en solitario | 434,11 | 1,00x |
| Qwen3-1.7B + DFlash2 | 667,61 | 1,54x |

Desglose por tipo de prompt (greedy): 2,17x en matemáticas y 1,28x en humanidades. Con muestreo a temperatura 1,0: entre 1,43x y 1,50x. Memoria GPU máxima del par: 2648 MiB. El autor indica que la comparación se limita a sus propias builds y no frente a borradores de terceros.

## Requisitos de hardware

- VRAM estimada: unos 2,6 GB para el par Qwen3-1.7B (Q4_K_M) + borrador DFlash2 (Q4 mix), medidos en RTX 4090.
- GPU recomendadas: RTX 4090 (configuración medida); por el tamaño del par, cabe en la mayoría de GPU de consumo con al menos 4 GB de VRAM.
- Cabe en GPU de consumo: sí, prácticamente en cualquier tarjeta con 4 GB o más.
- Opciones de despliegue: llama.cpp con `llama-server` y soporte para `--spec-type draft-dflash2`; el ejemplo usa `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput estimado: 667,61 tokens/s con el borrador frente a 434,11 tokens/s sin él (RTX 4090, un usuario, greedy).
- Latencia: no disponible de forma explícita; la mejora de throughput implica menor tiempo por token generado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DFlash2-GGUF (este) | 304,9 M | no disponible | 667,61 tokens/s con Qwen3-1.7B (RTX 4090) | apache-2.0 | GGUF en Hugging Face |
| rasyosef/Qwen3-1.7B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo original) |
| Qwen/Qwen3-1.7B (objetivo, sin borrador) | 1,7 B | no disponible | 434,11 tokens/s (RTX 4090) | apache-2.0 | Hugging Face, GGUF vía unsloth |

El autor no compara su borrador con borradores de otros proyectos; la comparación se limita a sus propias builds.

## Limitaciones y advertencias

- El borrador solo funciona con Qwen3-1.7B; no es compatible con otros modelos.
- La decodificación especulativa puede alterar el texto generado en empates cercanos entre tokens, incluso con decodificación greedy. El autor reprodujo 32 prompts con cambios de redacción y todos correspondían a empates cercanos. Si se necesita exactamente el texto de Qwen3-1.7B en solitario, no debe usarse el borrador.
- La mejora es menor con múltiples usuarios: para servir a varios usuarios puede ser más rápido usar decodificación por lotes.
- La ganancia depende del prompt: de 1,28x en humanidades a 2,17x en matemáticas.
- Requiere una build de llama.cpp con `--spec-type draft-dflash2`.
- Idioma limitado al inglés según la etiqueta del modelo.
- No se dispone de información sobre sesgos, dataset de entrenamiento ni evaluación de alucinación del borrador.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo original (DFlash2 de rasyosef): https://huggingface.co/rasyosef/Qwen3-1.7B-DFlash2
- GGUF de Qwen3-1.7B (unsloth): https://huggingface.co/unsloth/Qwen3-1.7B-GGUF
- Metadatos de la release (JSON): https://huggingface.co/oneiron-dev/Qwen3-1.7B-DFlash2-GGUF/resolve/main/oneiron-release.json
