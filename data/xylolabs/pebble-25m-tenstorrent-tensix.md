# Xylolabs/Pebble-25M-Tenstorrent-Tensix

## Resumen

Pebble-25M-Tenstorrent-Tensix es una exportación cuantizada de los pesos del modelo base basically-ai/Pebble-25M, publicada por Xylolabs, en formatos locales de Tenstorrent (bfloat8_b y bfloat4_b empaquetados por tiles dentro del espacio Tensix). No es un modelo nuevo: es una variante de pesos derivada del checkpoint original, orientada a su despliegue sobre hardware Tenstorrent (Wormhole y Blackhole) mediante el repositorio de herramientas tensix-bfp-gptq.

El modelo subyacente, Pebble-25M, es un modelo autorregresivo híbrido Mamba2/Transformer de aproximadamente 24,5 millones de parámetros (etiquetado como 25M, con un conteo reportado de 26M en la propia model card de la exportación), 8 capas con patrón 3:1 (6 bloques Mamba2 y 2 bloques de atención), dimensión oculta de 608 y una ventana de contexto de 2048 tokens. Se entrenó sobre unos 25 mil millones de tokens procedentes de un subconjunto de FineWeb-Edu, DCLM, Cosmopedia-v2, FineMath-4+, FinePhrase y NPset.

Su relevancia es de nicho: combina un modelo de extremadamente baja huella (repo de 0,1 GB) con cuantización específica para la arquitectura Tensix de Tenstorrent (bfp8 y bfp4), lo que permite comparar la fidelidad de pesos del packed frente al checkpoint original en un caso realista de despliegue en hardware de inferencia de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 / Transformer (patrón 3 bloques Mamba2 : 1 bloque de atención, repetido) |
| Parametros totales | ~24,5 M (modelo base; contaje reportado de 26M en la card de la exportación) |
| Parametros activos | No aplica (denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | bfloat8_b empaquetado (`bfp8-packed/`) y bfloat4_b empaquetado (`bfp4-packed/`); el checkpoint base usa fp32 como pesos maestros con autocast bf16 |
| Idiomas soportados | No disponible (vocabulario BPE a nivel de byte de 2048 tokens; sin lista explícita de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con packing de tiles Tensix (estructuras `bfp8-packed/` y `bfp4-packed/`), más pesos sin cuantizar para embeddings, normas, conv1d y capas `in_proj` no alineadas a 32 |

Distribución de capas: 6 bloques Mamba2 y 2 bloques de atención. Vocabulario: 2048 tokens (BPE a nivel de byte personalizado). Matrices cuantizadas: 14 matrices lineales alineadas a tile (Mamba2 y atención). Tamaños de exportación: 63,98 MB (bfp8-packed) y 57,32 MB (bfp4-packed).

## Arquitectura y entrenamiento

La arquitectura es un híbrido que alterna bloques de espacio de estados Mamba2 con bloques de atención clásica en proporción 3:1, con 8 capas totales y una dimensión oculta de 608. Los bloques Mamba2 aportan procesamiento secuencial de complejidad lineal en longitud de contexto, mientras que los dos bloques de atención permiten recuperar dependencias de largo alcance dentro de la ventana de 2048 tokens. El entrenamiento del modelo base empleó un esquema de optimización mixto: Muon para los pesos ocultos 2D y AdamW para embeddings, normas y escalares, con pesos maestros en fp32 y autocast en bf16.

El modelo base se entrenó sobre 25 mil millones de tokens con la siguiente composición declarada: FineWeb-Edu (7,50B, 30%), DCLM (5,00B, 20%), Cosmopedia-v2 (3,75B, 15%), FineMath-4+ (3,75B, 15%), FinePhrase (3,00B, 12%) y NPset (2,00B, 8%). No se documenta en la información disponible el uso de RLHF, DPO u otras fases de alineamiento. La variante Tenstorrent-Tensix es una cuantización de sólo pesos (weight-only) documentada como relación `base_model_relation: quantized` sobre la revisión `9abce57d0017` del checkpoint original, sin indicación de calibración mediante datos de activaciones (el nombre del repositorio herramientas sugiere GPTQ, pero la card reporta métricas de paridad en espacio de pesos).

## Capacidades

- Generación de texto autorregresiva en inglés (datos de entrenamiento mayoritariamente anglófonos: FineWeb-Edu, DCLM, FinePhrase).
- Vocabulario byte-level BPE cerrado de 2048 tokens, pensado para modelos ultracompactos y tokenización caracteres/bytes.
- Ventana de contexto corta de 2048 tokens, adecuada para tareas de generación fragmentada.
- Evaluación en razonamiento de sentido común y aritmética mediante las benchmarks PIQA, ARC-Easy, ARC-Challenge, HellaSwag, ArithMark-2.0 y ArithMark-3.0 (resultados en la sección de benchmarks).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión, audio ni capacidades multimodales.
- No se documentan capacidades multilingües específicas; la card no incluye lista de idiomas.
- Capacidad específica de la variante: pesos empaquetados para el formato Tensix bfloat8_b/bfloat4_b, pensados para ejecutarse en hardware Tenstorrent, con herramientas de verificación y desempaquetado a BF16.

## Casos de uso

- Evaluación de fidelidad de cuantización en hardware Tenstorrent: el modelo permite medir la paridad de pesos frente al checkpoint original (PCC mínimo 0.999926 para bfp8, 0.992845 para bfp4) antes de aplicar el packed a modelos mayores. Es un banco de pruebas de bajo coste para validar el pipeline tensix-bfp-gptq.
- Prototipado de modelos híbridos Mamba2/atención en GPUs convencionales: al desempaquetar bfp8 o bfp4 a BF16 mediante `tensix_bfp.packed unpack`, se obtiene un checkpoint ejecutable en PyTorch con kernels CUDA/Triton (causal-conv1d y mamba-ssm), útil para experimentar con arquitecturas SSM sin entrenar desde cero.
- Enseñanza y estudios académicos de arquitecturas de espacio de estados: con 24,5M parámetros y 8 capas, el modelo cabe en una sola GPU de consumo y permite inspeccionar el comportamiento de bloques Mamba2 frente a bloques de atención en un mismo modelo.
- Investigación sobre tokenizadores extremadamente pequeños: el vocabulario de 2048 tokens byte-level BPE permite estudiar el equilibrio entre tamaño de vocabulario, longitud efectiva de secuencia y calidad en tareas concretas de generación.
- Generación de texto de baja latencia en dispositivos con presupuesto de memoria muy ajustado: 63,98 MB (bfp8) o 57,32 MB (bfp4) permiten cargar el modelo completo en memoria y ejecutar generación local en entornos donde modelos de 7B o superiores no son viables.
- Pruebas de infraestructura de despliegue de pesos cuantizados: el repositorio incluye carpetas `bfp8-packed/` y `bfp4-packed/` y un `MANIFEST`, lo que facilita realizar pruebas de integración de pipelines de carga de pesos, verificación de manifiestos y comparación frente al checkpoint de referencia (`quant_report.json`, `BENCHMARKS.md`).

## Benchmarks y rendimiento

Resultados de evaluación del modelo base Pebble-25M publicados en la card (zero-shot, elección múltiple, sin fine-tuning específico de tarea):

| Benchmark | Pebble-25M | Pebble-25M Chat | Pebble-10M | BananaMind-2-Mini | Random |
|---|---:|---:|---:|---:|---:|
| PIQA | 59,25% | 53,37% | 58,43% | 59,63% | 50,00% |
| ARC-Easy | 38,17% | 26,68% | 37,29% | 39,86% | 25,00% |
| ARC-Challenge | 18,60% | 19,62% | 18,60% | 25,68% | 25,00% |
| HellaSwag | 27,62% | 25,63% | 26,81% | 29,72% | 25,00% |
| ArithMark-2.0 | 27,60% | 26,20% | 27,64% | 27,52% | 25,00% |
| ArithMark-3.0 | 33,80% | 28,80% | 32,80% | 34,90% | 25,00% |

Notas: PIQA, ARC-Easy, ARC-Challenge y HellaSwag se evaluaron en sus splits de test; ArithMark-2.0 y ArithMark-3.0 se evaluaron en train por falta de un split de test adecuado.

Paridad de pesos de la exportación Tenstorrent-Tensix frente al checkpoint original (PyTorch 2.15.0, CPU, 14 matrices lineales empaquetadas):

| Carpeta | Tamaño | Matrices empaquetadas | PCC mínimo | PCC medio | Error relativo L2 medio |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 63,98 MB | 14 | 0,999926 | 0,999970 | 0,00770 |
| `bfp4-packed/` | 57,32 MB | 14 | 0,992845 | 0,993770 | 0,11131 |

No se han publicado resultados de benchmarks de tareas (PIQA, ARC, etc.) evaluados sobre los pesos cuantizados de esta exportación en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB. Los pesos empaquetados ocupan 63,98 MB (bfp8) o 57,32 MB (bfp4); desempaquetados a BF16 ocupan más, aunque siguen siendo inferiores a 100 MB.
- Inferencia en GPU convencional: el modelo base requiere CUDA y kernels Triton (`causal-conv1d` y `mamba-ssm`), con GPU Ampere o superior recomendada por la card. Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en GPU de centro de datos (A100, H100).
- Inferencia en hardware Tenstorrent: la exportación está pensada para ejecutarse en aceleradores con bloques Tensix (Wormhole, Blackhole) usando el formato tile-packed bfp8/bfloat4_b; no se distribuye software de ejecución específico en esta card, sólo los pesos.
- Opciones de despliegue: `tensix_bfp.packed verify` y `unpack` para manipular los pesos, seguido de carga mediante `transformers` con `trust_remote_code=True`. No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI en la información disponible (la arquitectura Mamba2/Transformer híbrida con código remoto es un obstáculo para estos motores).
- Latencia y throughput: no disponibles. La model card no publica medidas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Pebble-25M (base) | ~24,5 M | 2048 | Híbrido Mamba2/Transformer 3:1 | Apache-2.0 | HF: basically-ai/Pebble-25M |
| Pebble-25M-Tenstorrent-Tensix | ~24,5 M | 2048 | Híbrido + cuantización Tensix bfp8/bfp4 | Apache-2.0 | HF: Xylolabs/Pebble-25M-Tenstorrent-Tensix |
| Pebble-10M | ~10 M | no disponible | Híbrido Mamba2/Transformer (variante menor) | Apache-2.0 | HF (según referencias de la card) |
| BananaMind-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible en la card |

En rendimiento en las benchmarks de la card, BananaMind-2-Mini supera a Pebble-25M en PIQA (59,63% vs 59,25%), ARC-Easy (39,86% vs 38,17%), ARC-Challenge (25,68% vs 18,60%), HellaSwag (29,72% vs 27,62%) y ArithMark-3.0 (34,90% vs 33,80%); Pebble-25M queda ligeramente por encima en ArithMark-2.0 (27,60% vs 27,52%). Pebble-25M frente a Pebble-10M gana en PIQA, ARC-Easy, ARC-Challenge y HellaSwag, y empata prácticamente en ArithMark-2.0 y aritmética 3.0.

## Limitaciones y advertencias

- Modelo base de 25M parámetros con rendimiento por encima del azar pero muy alejado de modelos de varios miles de millones; en ARC-Challenge y HellaSwag, Pebble-25M está en el entorno o por debajo del 25% de azar.
- No se documenta alineamiento (RLHF/DPO); es un modelo base, con expectativas de uso en generación sin salvaguardas de contenido y alto riesgo de incoherencias y alucinaciones.
- Contexto muy corto (2048 tokens), lo que limita aplicaciones de conversación multi-turno o documentos largos.
- Vocabulario extremadamente reducido (2048 tokens), con sesgo hacia textos de entrenamiento anglófonos y posible fragmentación excesiva en otros idiomas.
- Evaluaciones del modelo base en ArithMark-2.0 y ArithMark-3.0 realizadas sobre split de entrenamiento, lo que puede sobreestimar sus capacidades aritméticas.
- La exportación Tenstorrent-Tensix no incluye métricas de rendimiento end-to-end: sólo paridad de pesos; el impacto en calidad final de tareas no está medido.
- Requiere `trust_remote_code=True` para cargar el modelo y el tokenizador (código personalizado para la arquitectura Mamba2/Transformer); conviene auditar el código antes de usarlo en producción.
- Dependencias de kernels CUDA/Triton (`causal-conv1d`, `mamba-ssm`) no triviales en entornos sin GPU apta (señalado: Ampere o superior recomendada); en CPU no se documenta ejecución funcional para generación.
- El proyecto está declarado como proyecto comunitario independiente y no está afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus respectivos propietarios.
- La licencia Apache-2.0 se mantiene respecto a basically-ai/Pebble-25M; no se indican restricciones adicionales de uso comercial, pero conviene consultar `NOTICE` por las modificaciones realizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Pebble-25M-Tenstorrent-Tensix
- Modelo base (Pebble-25M): https://huggingface.co/basically-ai/Pebble-25M
- Revisión del checkpoint base referenciada: https://huggingface.co/basically-ai/Pebble-25M/tree/9abce57d0017d9eb2f344579edf7bd09a61e6b0f
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks de la exportación: BENCHMARKS.md (en el repo del modelo)
- Informe de cuantización: quant_report.json (en el repo del modelo)
- Manifiesto: MANIFEST (en el repo del modelo)
- Licencia: LICENSE (Apache-2.0, en el repo del modelo)
- Avisos: NOTICE (en el repo del modelo)
