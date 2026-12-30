# shashwatai/Hasth-Fast-Computer-Use-AI

## Resumen

Hasth-Fast-Computer-Use-AI (v1) es un modelo de vision-lenguaje (VLM) especializado en GUI grounding para Windows, desarrollado por el usuario shashwatai como un fine-tune de Qwen/Qwen3.5-4B. Su tarea principal es localizar elementos de interfaz (botones, iconos, campos de texto) a partir de una captura de pantalla y una instruccion en lenguaje natural, devolviendo coordenadas normalizadas que un agente de computer-use puede ejecutar.

El modelo se entrena con LoRA en 4 bits sobre el modelo base, con solo 32,46 millones de parametros entrenables (0,71% del total) y 49 pasos de optimizacion sobre 779 muestras filtradas de GroundCUA. Se distribuye fusionado en FP16 (9,08 GB) con el adaptador como respaldo. Su relevancia radica en que ofrece un protocolo de evaluacion reproducible y auditable frente a otros modelos de la misma categoria (Qwen3.5-4B-Base, GUI-Owl-1.5-4B, Holo2-4B), con resultados publicados por aplicacion de Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | no disponible (el modelo base es Qwen3.5-4B; el autor no declara el conteo exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4; pesos publicados en FP16; no se declaran GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fusionado en FP16, 9,08 GB; incluye directorio `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (licencia Apache-2.0) y se adapta mediante LoRA en FP32 sobre una base cuantizada en 4-bit NF4. El entrenamiento consta de 32,46 millones de parametros entrenables (0,71% del total) y 49 pasos de optimizacion sobre 779 muestras filtradas del conjunto GroundCUA, con una perdida que desciende de 1,1135 a 0,7014 sin valores NaN ni muestras defectuosas. Los pesos resultantes se fusionan en FP16 y se publican junto al adaptador como respaldo.

La evaluacion se realiza bajo un protocolo unificado y auditable (`audit_metadata.json`) con prompt de sistema identico, `enable_thinking=False`, `max_pixels=1.250.000`, `max_new_tokens_1pass=64`, decodificacion determinista (`do_sample=False`) y criterio de acierto por interseccion exacta de la coordenada predicha dentro de la caja ground truth. Se filtra estrictamente por `platform == "windows"` (927 elementos; se excluyen 604 de macOS y 50 de Linux). El autor documenta una nota de runtime: `causal_conv1d_status = timeout_fallback_sdpa` y `norm_fp32_patched = true` tanto en Hasth-4B como en Qwen3.5-4B-Base.

## Capacidades

- GUI grounding en Windows: localizacion de elementos de interfaz a partir de capturas de pantalla y texto, devolviendo coordenadas normalizadas.
- Evaluacion en modo `direct_1pass` (una sola pasada) y en modo `gridzoom_thumb_fallback` (rejilla 8x6 con miniatura 384x224), aunque el segundo reduce la precision.
- Entrada image-text-to-text con pipeline `image-text-to-text`.
- Soporte de razonamiento desactivado por defecto en la evaluacion (`enable_thinking=False`).
- Capacidad multilingue: no disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes multi-paso: no documentado explicitamente; el modelo esta pensado como componente de grounding dentro de un agente de computer-use.

## Casos de uso

- Automatizacion de escritorio Windows: un agente captura la pantalla, formula una instruccion ("pulsa Guardar") y usa Hasth para obtener las coordenadas del boton; con 91,92% de acierto en ScreenSpot-v2-Desktop es adecuado para flujos de escritorio estandar.
- RPA en aplicaciones ofimaticas: en PowerPoint (51,22%) y EViews (78,00%) el modelo supera o iguala al base, por lo que sirve para automatizar tareas repetitivas en suites de oficina.
- Asistencia en herramientas de diseno y CAD: en Vivado (+10,00 pp), Blender (+7,04 pp) e Illustrator (+6,45 pp) mejora al base, lo que lo hace util en flujos de ingenieria y diseno donde otros modelos fallan.
- Agentes de computer-use con verificacion de formato: el modelo no produce fallos de formato (0,0% en todos los benchmarks evaluados), lo que simplifica el parseo de coordenadas en produccion.
- Evaluacion comparativa de VLMs de grounding: el protocolo auditable y los CSV por muestra permiten reproducir y auditar resultados frente a GUI-Owl-1.5-4B y Holo2-4B.
- Despliegue en entornos con GPU de gama media: al ser un modelo de 4B en FP16 (9,08 GB), cabe en GPUs consumer de 16 GB o superiores, lo que facilita prototipos locales de automatizacion.
- Analisis de fallos en iconos pequenos: el autor documenta que los iconos de 16-24 px caen por debajo de un patch tras el reescalado, por lo que el modelo es util como referencia para disenar pipelines de zoom-crop o enrutado UIA/MCP.

## Benchmarks y rendimiento

Resultados del shootout de 4 modelos en modo `direct_1pass` (y `gridzoom_thumb_fallback` donde se indica):

| Modelo | Modo | Benchmark | Click Acc | Text Acc | Icon Acc | Fmt Fail | Lat. mediana |
|---|---|---|---:|---:|---:|---:|---:|
| Qwen3.5-4B-Base | direct_1pass | ScreenSpot-v2-Desktop | 92,22% (308/334) | 94,33% | 89,29% | 0,0% | 2,022 s |
| Hasth-4B | direct_1pass | ScreenSpot-v2-Desktop | 91,92% (307/334) | 94,85% | 87,86% | 0,0% | 2,101 s |
| GUI-Owl-1.5-4B | direct_1pass | ScreenSpot-v2-Desktop | 90,72% (303/334) | 96,39% | 82,86% | 0,0% | 2,190 s |
| Holo2-4B | direct_1pass | ScreenSpot-v2-Desktop | 82,63% (276/334) | 86,08% | 77,86% | 11,38% | 2,389 s |
| Hasth-4B | gridzoom_thumb_fallback | ScreenSpot-v2-Desktop | 86,83% (290/334) | 91,24% | 80,71% | 0,0% | 2,827 s |
| Qwen3.5-4B-Base | direct_1pass | ScreenSpot-v2-Web | 88,10% (385/437) | 89,32% | 86,70% | 0,0% | 2,170 s |
| Hasth-4B | direct_1pass | ScreenSpot-v2-Web | 87,19% (381/437) | 89,32% | 84,73% | 0,0% | 3,258 s |
| Holo2-4B | direct_1pass | ScreenSpot-v2-Web | 83,07% (363/437) | 86,75% | 78,82% | 8,24% | 2,640 s |
| Hasth-4B | direct_1pass | OSWorld-G | 59,02% (301/510) | 52,17% | 56,09% | 0,0% | 2,610 s |
| Qwen3.5-4B-Base | direct_1pass | OSWorld-G | 55,29% (282/510) | 30,43% | 53,04% | 0,0% | 2,132 s |
| Holo2-4B | direct_1pass | OSWorld-G | 50,98% (260/510) | 43,48% | 44,78% | 15,88% | 2,616 s |
| Hasth-4B | direct_1pass | ScreenSpot-Pro-Windows | 33,87% (314/927) | 47,08% | 14,78% | 0,0% | 2,315 s |
| Qwen3.5-4B-Base | direct_1pass | ScreenSpot-Pro-Windows | 31,93% (296/927) | 43,98% | 14,51% | 0,0% | 2,244 s |
| Holo2-4B | direct_1pass | ScreenSpot-Pro-Windows | 23,84% (221/927) | 31,93% | 12,14% | 23,41% | 2,709 s |
| Hasth-4B | gridzoom_thumb_fallback | ScreenSpot-Pro-Windows | 26,00% (241/927) | 35,22% | 12,66% | 0,0% | 3,071 s |

Desglose por aplicacion en ScreenSpot-Pro-Windows (927 elementos, 16 apps de Windows, `direct_1pass`):

| App | n | Hasth-4B | Qwen3.5-4B-Base | Holo2-4B | Delta (Hasth - Base) |
|---|---:|---:|---:|---:|---:|
| vivado | 80 | 47,50% | 37,50% | 38,75% | +10,00 pp |
| blender | 71 | 36,62% | 29,58% | 32,39% | +7,04 pp |
| illustrator | 31 | 29,03% | 22,58% | 3,23% | +6,45 pp |
| fruitloops | 57 | 29,82% | 24,56% | 15,79% | +5,26 pp |
| powerpoint | 82 | 51,22% | 47,56% | 32,93% | +3,66 pp |
| origin | 62 | 25,81% | 22,58% | 19,35% | +3,23 pp |
| unreal_engine | 35 | 28,57% | 25,71% | 22,86% | +2,86 pp |
| solidworks | 77 | 18,18% | 15,58% | 1,30% | +2,60 pp |
| premiere | 52 | 32,69% | 30,77% | 28,85% | +1,92 pp |
| autocad | 34 | 14,71% | 14,71% | 0,00% | 0,00 pp |
| windows_common | 81 | 32,10% | 33,33% | 20,99% | -1,23 pp |
| stata | 49 | 26,53% | 28,57% | 24,49% | -2,04 pp |
| quartus | 45 | 24,44% | 26,67% | 15,56% | -2,23 pp |
| inventor | 70 | 21,43% | 24,29% | 11,43% | -2,86 pp |
| photoshop | 51 | 31,37% | 35,29% | 21,57% | -3,92 pp |
| eviews | 50 | 78,00% | 82,00% | 78,00% | -4,00 pp |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fusionados en FP16 ocupan 9,08 GB; con overhead de activaciones y cache de vision se requiere aproximadamente 11-13 GB para una pasada `direct_1pass` a `max_pixels=1.250.000`. No se han publicado mediciones de VRAM pico.
- GPU recomendadas: cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, RTX A4000, L4, A100, H100). El autor no publica recomendaciones explicitas.
- Cabe en GPU consumer: si, en RTX 4080/4090 (16-24 GB) y en GPUs de 16 GB con cuantizacion adicional; no se han publicado pesos GGUF para cuantizacion en 8 bits o 4 bits.
- Opciones de despliegue: no se documentan en la model card; al ser safetensors con arquitectura Qwen3.5 y pipeline `image-text-to-text`, es compatible con frameworks que soporten Qwen3.5 (vLLM, TGI, transformers). No hay confirmacion de soporte en llama.cpp ni Ollama.
- Latencia y throughput: la latencia mediana por muestra en evaluacion es de 2,101 s (ScreenSpot-v2-Desktop), 3,258 s (ScreenSpot-v2-Web), 2,610 s (OSWorld-G) y 2,315 s (ScreenSpot-Pro-Windows) en modo `direct_1pass`. No se publica throughput agregado.
- Nota de runtime: el autor indica `causal_conv1d_status = timeout_fallback_sdpa` y `norm_fp32_patched = true`, lo que sugiere que la inferencia puede requerir parches de normalizacion en FP32 y fallback a SDPA si `causal_conv1d` no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2-Desktop | ScreenSpot-Pro-Windows | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hasth-4B (este) | base 4B (fine-tune LoRA 32,46M) | no disponible | 91,92% | 33,87% | MIT | Hugging Face (15 descargas, 0 likes) |
| Qwen3.5-4B-Base | 4B | no disponible | 92,22% | 31,93% | Apache-2.0 | Hugging Face (Qwen) |
| GUI-Owl-1.5-4B | 4B | no disponible | 90,72% | no evaluado en la tabla | no disponible | no disponible |
| Holo2-4B | 4B | no disponible | 82,63% | 23,84% | no disponible | no disponible |

Hasth-4B mejora al base en ScreenSpot-Pro-Windows (+1,94 pp), OSWorld-G (+3,73 pp) y en 10 de las 16 aplicaciones de Windows, pero queda ligeramente por debajo en ScreenSpot-v2-Desktop (-0,30 pp) y ScreenSpot-v2-Web (-0,91 pp). Frente a GUI-Owl-1.5-4B solo hay comparacion en ScreenSpot-v2-Desktop, donde Hasth supera por 1,20 pp. Holo2-4B queda por debajo en todos los benchmarks y presenta tasas de fallo de formato de 8,24%-23,41%, frente al 0,0% de Hasth.

## Limitaciones y advertencias

- El modo `gridzoom_thumb_fallback` degrada la precision: -5,09 pp en ScreenSpot-v2-Desktop y -7,87 pp en ScreenSpot-Pro-Windows respecto a `direct_1pass`. El autor recomienda usar coordenadas normalizadas en una sola pasada.
- Iconos profesionales pequenos (16-24 px) rinden mal: 14,78% de acierto en iconos frente a 47,08% en texto en ScreenSpot-Pro-Windows; en CAD y SolidWorks cae a 14,7%-18,2%. Se atribuye a que los iconos quedan por debajo de un patch fusionado tras el reescalado.
- Regresiones en algunas aplicaciones: Photoshop (-3,92 pp), EViews (-4,00 pp), Inventor (-2,86 pp), Quartus (-2,23 pp), Stata (-2,04 pp) y aplicaciones comunes de Windows (-1,23 pp) rinden peor que el modelo base.
- El autor documenta un bug de evaluacion en una variante `Hasth-4B-RL`: 163 de 334 filas fallaron por CUDA OOM y se puntuaron como fallo silencioso, lo que produjo un 46,41% reportado frente a un 90,64% real sobre las 171 filas completadas. Cualquier comparacion debe auditar los CSV por muestra.
- El modelo esta especializado en Windows; la evaluacion excluye explicitamente macOS y Linux, por lo que no hay evidencia de generalizacion a otras plataformas.
- La evaluacion usa `enable_thinking=False`; no se han publicado resultados con el modo de razonamiento activado.
- Licencia MIT en los pesos, pero el modelo base Qwen3.5-4B es Apache-2.0; conviene revisar ambas condiciones para uso comercial.
- No se declaran idiomas soportados ni datos de sesgo; el riesgo de alucinacion en coordenadas no se ha cuantificado mas alla de las tasas de acierto publicadas.
- El modelo tiene 15 descargas y 0 likes, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shashwatai/Hasth-Fast-Computer-Use-AI
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
