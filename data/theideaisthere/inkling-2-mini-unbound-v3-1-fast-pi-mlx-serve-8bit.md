# theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit

## Resumen

Inkling-2-Mini Unbound v3.1 Fast pi MLX Serve 8-bit es un pack de inferencia para Apple Silicon distribuido por el usuario theideaisthere, construido como una fusión a tres bandas sobre el modelo base thinkingmachines/Inkling-2-Mini. Combina el refinamiento Unbound v3.1, el delta de bucle Lucebox Fast y un LoRA pi-adapted de harness-hub, todo reempaquetado en el formato `inkling2_loop` de mlx-lm. El resultado es un modelo multimodal image-text-to-text de arquitectura MoE con expertos enrutados y mecanismo de bucle, empaquetado en safetensors de 8 bits y pensado para servirse con la librería mlx-serve.

El pack ocupa 21,18 GB en total, distribuido en 19,55 GB de shards del tronco, 0,64 GB de `mtp.safetensors` y 0,99 GB de `drafter/`, con 1.243 tensores de tronco más 54 de borrador y 81 selectores. Los parámetros totales ascienden a 33.268.353.576. Su propuesta diferencial es la eficiencia de tokens: según las mediciones del autor, resuelve un mazo de 50 preguntas duras con 99.866 tokens frente a los 621.123 de un pack Qwen4 comparable, obteniendo la misma puntuación.

Es relevante ahora porque demuestra que la combinación de tres ingredientes (LoRA pi, delta Fast y repack MLX) apila sus beneficios sin degradar el razonamiento, y porque ofrece una vía práctica de despliegue local de un modelo MoE multimodal de 33B en hardware Apple de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (`inkling2_loop`), transformer con expertos enrutados y capas recurrentes |
| Parametros totales | 33.268.353.576 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (pack nativo); expertos enrutados en NVFP4 (capas 0–19) y MXFP8 (capas 20–23); tronco denso en BF16 |
| Idiomas soportados | no disponible |
| Licencia | inkling-2-mini-unbound-terms (licencia `other`) |
| Formato de pesos | safetensors (mlx-serve), con `mtp.safetensors` y carpeta `drafter/` |
| Tamano del repo | 21,2 GB |
| Tensores | 1.243 de tronco, 54 de borrador, 81 de selector |
| Libreria de inferencia | mlx-serve >= 26.11.4 |
| Modalidad | image-text-to-text (vision) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un MoE multimodal con expertos enrutados pre-cuantizados en NVFP4 (capas 0–19) y MXFP8 (capas 20–23), con tronco denso en BF16. Sobre esa base se aplican tres transformaciones verificadas byte a byte. Primero, un LoRA pi-adapted de harness-hub con rango 32 y alfa 64 (escala 2.0), fusionado en 96 tensores de atención BF16 (wq_du, wk_dv, wv_dv, wo_ud por 24 capas) mediante W + (α/r)·B·A en F32 con redondeo único a BF16. Segundo, el delta de Lucebox Fast (LuceLoop-26B-Fast UD-Q8_K_XL), calculado como la diferencia en los 24 tensores wo_ud y añadido con norma relativa entre 0,025 y 0,074, creciente con la profundidad. Tercero, el reempaquetado al layout `inkling2_loop` de mlx-lm, que modifica 96 tensores y deja 1.148 idénticos byte a byte.

Los expertos enrutados no se tocan en ninguna de las tres fusiones: viajan verbatim desde el release original. El pack incluye decodificación especulativa mediante un borrador (`drafter/`) y un módulo `mtp.safetensors` idéntico entre todos los packs Inkling. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas originales.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text.
- Razonamiento agéntico multi-paso con soporte de tool calling y function calling, estabilizado por el delta Fast según el autor.
- Modo de razonamiento configurable (`reasoning effort high` recomendado para uso agéntico).
- Decodificación especulativa integrada mediante drafter, con ratio medido de 2,08 y 6,00 tokens por paso.
- Capacidades de visión (procesamiento de imagen y texto combinados).
- Capacidades matemáticas y de resolución de problemas tipo olimpiada (OlympiadBench 5/10).
- Capacidades multilingües: no disponible.
- Conformidad de servidor del 99% en el probe del autor.

## Casos de uso

- Despliegue local en Apple Silicon para asistentes multimodales: el pack está empaquetado para mlx-serve y aprovecha la decodificación especulativa con drafter, lo que permite servir un MoE de 33B en un M5 Max de 128 GB con 77,9 tok/s de decodificación.
- Razonamiento agéntico con tool calling: el LoRA pi está entrenado para uso agéntico con temperature 0,6, top_p 1,0 y reasoning effort high, lo que lo hace adecuado para pipelines de agentes que encadenan llamadas a herramientas.
- Evaluación de modelos con presupuesto de tokens ajustado: su eficiencia de 99.866 tokens para un mazo de 50 preguntas duras (frente a 621.123 de un pack comparable) lo hace idóneo para entornos donde el coste por consulta o el límite de contexto son críticos.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede emplearse en tareas de extracción y descripción sobre capturas, diagramas o documentos escaneados combinados con consultas en lenguaje natural.
- Investigación en eficiencia de inferencia: sirve como banco de pruebas para estudiar el apilamiento de anti-bucles (RL de v3.1 más delta Fast) y su efecto sobre el número de tokens de pensamiento (mediana de 515 frente a 1.255 por pregunta).
- Resolución de problemas matemáticos y de olimpiada en local: con 5/10 en OlympiadBench y cero paradas por longitud, es adecuado para prototipado de razonamiento matemático sin depender de la nube.
- Comparación de estrategias de cuantización: al existir packs alternativos en oQ4e y oQ8e, permite medir el impacto de la precisión sobre la calidad en hardware Apple.

## Benchmarks y rendimiento

Mediciones del autor con `llmprobe` 0.6.18 sobre mlx-serve 26.12.2, Apple M5 Max de 128 GB, muestreo greedy (temperature 0), 2026-12-08:

| Metrica | Resultado |
|---|---|
| Agentic (88 tareas) | 67/88 (76,1%) |
| Conformance | 99% |
| Capability | 37/37 |
| Fidelity | 100% (36/36) |
| Coverage | core 9/9 · extended 14/15 · frontier 6/10 |
| Decode | 77,9 tok/s (mediana) |
| Prefill | 2.113,2 tok/s |
| TTFT | 273 ms |
| Speculative ratio | 2,08 |
| Tokens por paso (speculative) | 6,00 |
| Predictable / novel tok/s | 132,6 / 63,9 |
| Tiempo total | 26,4 min (2.064.238 tokens de entrada / 68.156 de salida) |

Mazo duro de 50 preguntas (última cifra completa, 26.12.1): 41/50 con 0 paradas por presupuesto. Desglose: MMLU-Pro 27/30, LiveBench 5/5, NIST Juliet 4/5, OlympiadBench 5/10.

Comparativa de eficiencia de tokens frente a Qwen4-35B-A3B-Uncensored 8-bit (misma sesión, 26.12.1):

| Metrica | Este pack | Qwen4-35B-A3B 8-bit |
|---|---|---|
| Puntuación mazo duro | 41/50 | 41/50 |
| Tokens totales del mazo | 99.866 | 621.123 |
| Media por respuesta | 1.997 | 12.422 |
| Mediana por respuesta | 416 | 766 |
| Máximo | 20.707 | 100.000 |
| `finish_reason: length` | 0 | 4 |
| OlympiadBench | 5/10 | 4/10 |

## Requisitos de hardware

- VRAM/unified memory estimada: el repo pesa 21,2 GB; en Apple Silicon se necesita al menos 24 GB de memoria unificada, y el autor lo midió en un M5 Max de 128 GB.
- GPU recomendadas: Apple Silicon de gama alta (M5 Max, M4 Max o superiores). No está pensado para GPU NVIDIA, ya que la librería es mlx-serve.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada suficiente (24 GB o más).
- Opciones de despliegue: `mlx-serve --model theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit --serve`, con mlx-serve >= 26.11.4.
- Latencia y throughput medidos: TTFT 273 ms, prefill 2.113,2 tok/s, decode 77,9 tok/s en mediana, 6,00 tokens por paso especulativo.
- Muestreo recomendado por el autor: temperature 0,6, top_p 1,0, reasoning effort high para uso agéntico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion mazo duro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (v3.1 + Fast + pi, 8-bit) | 33,27B | no disponible | 41/50 | inkling-2-mini-unbound-terms | HF, mlx-serve |
| fritskarl (v3 + Fast + pi, oQ4e) | no disponible | no disponible | no disponible | no disponible | HF |
| vanch007 (v3.1 + pi, oQ8e) | no disponible | no disponible | no disponible | no disponible | HF |
| Qwen4-35B-A3B-Uncensored 8-bit | 35B (A3B) | no disponible | 41/50 | no disponible | HF |

Este pack es la única combinación publicada de los tres ingredientes (v3.1, Fast y pi) en la precisión nativa del release. Los otros dos builds toman solo dos de los tres. No se dispone de datos de benchmarks de los packs alternativos en la información proporcionada.

## Limitaciones y advertencias

- Licencia `other` bajo los términos inkling-2-mini-unbound-terms: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Los benchmarks presentados son mediciones del propio autor con `llmprobe`, no evaluaciones independientes; deben interpretarse con cautela.
- El ratio especulativo de 2,08 es el más bajo de los cuatro packs comparados, porque la tasa base de decodificación es la más débil (77,9 tok/s); la especulación multiplica el rendimiento existente pero no lo crea.
- El speculative lleva `reasoningCaveat: true`: la fase de pensamiento son tokens novel, por lo que el ratio subestima la ganancia real.
- Las métricas de coverage (core 9/9, extended 14/15, frontier 6/10) son idénticas en los cuatro packs porque miden el servidor, no los pesos; no deben leerse como calidad del modelo.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no hay garantía de calidad multilingüe.
- Dependencia estricta de mlx-serve >= 26.11.4 y de hardware Apple Silicon; no es portable a CUDA sin reconversión.
- El pack no re-ejecutó el mazo duro el 2026-12-08; la última cifra completa es del 26.12.1.
- El modelo base es un merge de terceros sobre thinkingmachines/Inkling-2-Mini; la trazabilidad de los datos de entrenamiento originales no está documentada en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Inkling-2-Mini-Unbound-v3.1-Fast-pi-MLX-Serve-8bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Unbound v3.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio de mlx-serve: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
