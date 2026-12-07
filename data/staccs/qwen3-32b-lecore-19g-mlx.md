# staccs/Qwen3-32B-lecore-19g-mlx

## Resumen

Qwen3-32B-lecore-19g-mlx es una cuantización mixta del modelo Qwen/Qwen3-32B realizada por el usuario staccs mediante la herramienta leCore Unicron `requantize`. El objetivo es reducir el peso del modelo de 32.762 millones de parámetros desde un tamaño en bf16 hasta 18,62 GB de pesos cuantizados, manteniendo la fidelidad de las distribuciones de siguiente token. El resultado es un export para la librería MLX de Apple, pensado para ejecutarse en Apple Silicon.

El modelo base Qwen3-32B es un transformer denso de 32.762 millones de parámetros desarrollado por el equipo Qwen de Alibaba, con licencia Apache 2.0 y capacidades de generación de texto, razonamiento y código. Esta versión cuantizada conserva esa arquitectura y añade un sistema de "circuitos" criptográficos residentes en los pesos (Qwencoin SHA-256 + QWork/1 y Leanify/1 Lean 4) que el autor emplea para verificar la integridad del export.

La relevancia de esta ficha radica en que el autor documenta de forma inusualmente honesta el proceso de asignación de bits y sus resultados medidos: aunque la herramienta se presenta como cuantización de precisión mixta, el presupuesto de tamaño acabó manteniendo todos los tensores lineales a 4 bits, por lo que en la práctica es una cuantización uniforme de 4 bits (grupo 64) con embeddings de 4 bits y lm_head de 6 bits. Además, el autor diagnostica una regresión severa en GSM8K atribuible a los pesos MLP cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits uniforme en tensores lineales (grupo 64), embeddings 4 bits, lm_head 6 bits; bpw efectivo 4,547 |
| Idiomas soportados | Ingles (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards), libreria MLX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-32B original: un transformer denso de 32.762 millones de parámetros. Esta ficha no dispone de los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO), por lo que se remite al autor original. Lo que sí documenta esta versión es el proceso de cuantización.

El autor cuantizó cada tensor lineal del decodificador de forma aislada con MLX affine (grupo 64) a 2, 3 y 4 bits, y midió el daño como divergencia KL entre la distribución fp16 y la cuantizada sobre una mezcla de calibración: 3066 tokens de WikiText-2 de entrenamiento, 1022 tokens de código Python y una sonda estructurada de leCore (prosa, código, SQL, markdown). La asignación de bits fue voraz: partir de 4 bits en todo y aplicar la degradación con menor daño medido por byte ahorrado hasta encajar en el presupuesto. El histograma final de tensores lineales es {'2': 0, '3': 0, '4': 448, '8': 0, '16': 0}, es decir, ningún tensor bajó de 4 bits: el export es uniforme de 4 bits, no una mezcla real. La conversión se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. El autor incorpora además circuitos criptográficos residentes en los pesos (Qwencoin SHA-256 + QWork/1 y Leanify/1 Lean 4) para verificación de integridad.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de varios pasos en estilo "thinking" largo (el autor observa que el modelo cuantizado razona correctamente pero se extiende en la fase de pensamiento).
- Generación de código Python (evaluado en perplejidad sobre código fuente).
- Capacidades matemáticas de resolución de problemas (con la salvedad de la regresión en GSM8K descrita más abajo).
- Razonamiento de conocimiento general (MMLU).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: la model card solo declara inglés.
- Capacidades de visión o audio: no disponibles.
- Verificación de integridad de pesos mediante circuitos criptográficos residentes (Qwencoin y Leanify).

## Casos de uso

- Inferencia local en Apple Silicon: el export está pensado para MLX y 18,62 GB de pesos permiten ejecutarlo en Macs con memoria unificada de 24 GB o más, usando `mlx_lm.generate` con `--max-kv-size` ajustado.
- Generación de texto conversacional en inglés: adecuado para asistentes y chatbots de uso personal o interno donde el inglés sea el idioma principal y se priorice ejecución local sin dependencia de la nube.
- Exploración e investigación de cuantización: el repositorio documenta el método de asignación de bits y las métricas de perplejidad, lo que lo convierte en un caso de estudio útil para quienes investigan técnicas de cuantización mixta y su impacto medido.
- Verificación de integridad de artefactos: los circuitos Qwencoin y Leanify permiten comprobar que los pesos no han sido alterados, útil en pipelines que distribuyen modelos entre equipos.
- Prototipado de aplicaciones de código en local: la perplejidad sobre código Python (3,9427 frente a 3,5031 en bf16) se mantiene razonablemente cerca de la referencia, lo que permite usar el modelo para autocompletado o asistencia de código en entornos de desarrollo con Mac.
- Despliegue con API compatible con OpenAI: el autor ofrece un comando `uvx qwencoin run` que levanta un endpoint `/v1`, útil para integrar el modelo en herramientas que ya hablan el protocolo de OpenAI.
- Evaluación comparativa de cuantizaciones: sirve como referencia para comparar stock MLX 3-bit frente a este export de 4 bits en tareas de perplejidad y conocimiento general.

## Benchmarks y rendimiento

Perplejidad medida sobre los pesos enviados (tensores MLX dequantizados con `mx.dequantize`, ejecutados en bf16 en GPU), secuencia 512:

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32704 tok) | Python-code ppl (8176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 9,7287 | 3,5031 |
| Este repo (leCore Unicron mix) | 18,62 | 4,547 | 11,4757 | 3,9427 |
| Stock MLX 3-bit, grupo 64 | 14,33 | 3,500 | 39,0780 | 7,4644 |

Benchmarks con lm-eval-harness 0.4.9 sobre los pesos enviados dequantizados a bf16 en GPU. MMLU 5-shot sobre las primeras 10 preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los primeros 100 problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo esperado de ±2 a 4 puntos:

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 85,3% | 27,0% | 34,0% |
| Stock 3-bit affine, grupo 64 (simulado) | 80,9% | 83,0% | 78,0% |

Diagnóstico de la regresión en GSM8K sobre los primeros 20 problemas:

| Configuracion | strict | flexible |
|---|---|---|
| bf16 | 70% | 80% |
| Este export | 25% | 30% |
| Este export con MLP en bf16 | 75% | 75% |
| Este export con embeddings en bf16 | 25% | 25% |
| Este export con lm_head en bf16 | 20% | 15% |

## Requisitos de hardware

- VRAM/RAM mínima: 24 GB o más según la model card; el footprint base de safetensors es de 17,35 GiB y los pesos cuantizados suman 18,62 GB.
- GPU recomendadas: el export es para MLX, es decir, Apple Silicon con memoria unificada. No está pensado para GPUs NVIDIA, aunque el autor menciona `vllm serve` para servir los safetensors en crudo, lo que requeriría hardware compatible con vLLM y capacidad suficiente.
- Cabe en GPU de consumo: en el ecosistema Apple, sí, en equipos con 24 GB o más de memoria unificada; en NVIDIA consumer (por ejemplo RTX 4090 con 24 GB) el margen es muy ajustado y la librería MLX no es aplicable.
- Opciones de despliegue: `mlx_lm.generate` (MLX), `uvx qwencoin run` (con API `/v1` compatible con OpenAI), `vllm serve` para safetensors en crudo, y el servicio web aichat.fyi para prueba en navegador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | MMLU | GSM8K strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-32B-lecore-19g-mlx (este repo) | 32,76 B | No disponible | 4 bits uniforme, grupo 64 | 85,3% | 27,0% | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-32B (bf16) | 32,76 B | No disponible | bf16 | No disponible en esta ficha | 70% (muestra de 20) | Apache 2.0 | Hugging Face |
| Stock MLX 3-bit, grupo 64 | 32,76 B | No disponible | 3 bits affine, grupo 64 | 80,9% (simulado) | 83,0% | Apache 2.0 | Hugging Face, MLX |

La comparación directa con el bf16 original en MMLU no está disponible en la información proporcionada; solo se dispone del 70% strict en la muestra de 20 problemas de GSM8K del diagnóstico. El stock 3-bit supera a este export en GSM8K pese a tener peor perplejidad, lo que el autor atribuye a que el modelo cuantizado razona en un estilo largo que agota el límite de 320 tokens antes de escribir la respuesta.

## Limitaciones y advertencias

- La regresión en GSM8K es severa: 27,0% strict frente al 83,0% del stock 3-bit simulado y al 70% del bf16 en la muestra de 20. El autor la atribuye a los pesos MLP cuantizados; dejar el MLP en bf16 recupera el 75% strict en esa muestra.
- Aunque se presenta como cuantización de precisión mixta, el export es en la práctica uniforme de 4 bits; la comparación justa es contra stock MLX 4-bit, no contra 3-bit.
- El modelo cuantizado tiende a razonar en estilo "thinking" largo, lo que puede agotar límites de generación cortos antes de producir la respuesta final.
- La model card solo declara inglés; no hay información sobre otros idiomas.
- No hay datos publicados sobre sesgos, alucinación o comportamiento en tool calling y agentes para esta versión.
- Los benchmarks de MMLU y GSM8K son subconjuntos con ruido de muestreo de ±2 a 4 puntos; la perplejidad de contexto corto no predice del todo la calidad en tareas downstream.
- El repositorio incluye circuitos criptográficos propietarios (Qwencoin, Leanify) cuyo propósito y funcionamiento no están detallados más allá de la verificación de integridad; conviene evaluar si su presencia es aceptable en el entorno de producción.
- La licencia Apache 2.0 del modelo base se mantiene, pero el autor no aclara si los circuitos añadidos imponen condiciones adicionales.
- El despliegue está orientado a MLX y Apple Silicon; el uso en GPUs NVIDIA requiere servir los safetensors con vLLM y no está validado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-19g-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Chat en navegador: https://aichat.fyi/?model=staccs/Qwen3-32B-lecore-19g-mlx
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Qwen3-32B-lecore-19g-mlx
- Script de arranque: https://aichat.fyi/run.sh
