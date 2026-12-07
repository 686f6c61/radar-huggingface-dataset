# Synapsr/troer-max-v4

## Resumen

Troer Max v4 es un adaptador PEFT (LoRA) de traducción automática especializado en bretón y gallo, desarrollado por Synapsr sobre el modelo base `google/translategemma-12b-it`. Resuelve un problema concreto y poco cubierto: la traducción de alta calidad entre las variedades del bretón (peurunvan estándar, gwenedeg/vannetais, KLT oral) y el gallo (haute-bretagne) hacia y desde el francés, un par de lenguas minoritarias con escasísima representación en los sistemas comerciales. El adaptador pesa 548 MB (repo de 0,6 GB) y se aplica sobre un transformer de 12B parámetros, con un rango LoRA de 32 en las 48 capas.

El modelo se presenta como la versión de producción recomendada de la familia Troer y su relevancia radica en que supera, según el autor, a herramientas ampliamente usadas en Bretaña como el Portail Numérique OPAB, Google Translate, Apertium o DeepL, además de a modelos abiertos genéricos como MADLAD-400 3B o M2M-100 418M. Todo el despliegue es local y offline, lo que resulta atractivo para instituciones, editoriales y proyectos de preservación lingüística que no pueden depender de APIs en la nube.

La ficha se basa en la model card y los benchmarks declarados por el autor (no verificados de forma independiente). El modelo se distribuye bajo licencia Gemma, derivada del modelo base, y soporta únicamente los idiomas `br` y `fr`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre TranslateGemma-12B-IT (transformer decoder-only de Gemma 3) |
| Parámetros totales | 12B (modelo base); adaptador de 548 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el autor menciona variantes "Peak" y "Fast", sin detallar cuantización) |
| Idiomas soportados | bretón (`br`, incluye gwenedeg/vannetais, peurunvan y KLT oral) y francés (`fr`); gallo como variedad tratada |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 en las 48 capas |
| Modelo base | `google/translategemma-12b-it` |
| Librería | peft |
| Tamaño del repo | 0,6 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de profundidad completa (48 capas, rank 32) entrenado mediante QLoRA sobre `google/translategemma-12b-it`, un transformer decoder-only de la familia Gemma 3 adaptado por Google para traducción. El adaptador se inyecta en el modelo base y se distribuye en formato PEFT estándar, por lo que es compatible con `transformers`, `peft` y `vLLM` sin modificaciones.

El autor declara el uso de recursos terminológicos específicos: 75.046 topónimos de KerOfis 2026 (licencia ODbL) y aproximadamente 139.000 entradas de glosario depuradas, orientados a fijar la terminología y la toponimia bretona. La model card menciona dos variantes de inferencia, "Peak" y "Fast", con métricas ligeramente distintas, pero no detalla la composición exacta del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO. La evaluación se realizó sobre BrezhBench v1, un conjunto auditado de 48 ítems sin fuga de datos (zero leakage).

## Capacidades

- Traducción automática bidireccional bretón-francés y gallo-francés, incluyendo la dirección difícil FR → BR.
- Cobertura de variedades dialectales del bretón: peurunvan (estándar), gwenedeg/vannetais y registro oral KLT.
- Manejo de mutaciones consonánticas y sintaxis bretona, con una fidelidad gramatical simbólica declarada del 99,52 %.
- Terminología especializada y toponimia mediante integración de KerOfis 2026 y glosario propio.
- Traducción de gallo (haute-bretagne), variedad romance de Alta Bretaña.
- Despliegue local y offline, sin dependencia de APIs externas.
- Compatibilidad con tooling estándar de Hugging Face (PEFT, Transformers, vLLM).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción editorial de textos bretones: el modelo permite verter artículos, literatura o documentación institucional al francés y viceversa con calidad superior a Google Translate según la evaluación del autor, manteniendo terminología consistente gracias al glosario integrado.
- Localización de webs públicas y administrativas: organismos de Bretaña pueden traducir contenido oficial al bretón estándar (peurunvan) de forma local, sin enviar textos a servicios en la nube.
- Preservación de variedades dialectales: la mejora declarada en gwenedeg (53,94 chrF++) lo hace adecuado para digitalizar y traducir materiales en vannetais, una variedad con poca cobertura en herramientas comerciales.
- Subtitulado y transcripción de radio en bretón oral (KLT): el modelo declara resultados específicos en el track de radio oral, útil para medios de comunicación bretones que necesitan subtítulos en francés.
- Traducción de patrimonio toponímico: con 75.046 topónimos de KerOfis, encaja en señalización, cartografía y catálogos turísticos que requieren nombres de lugar normalizados.
- Investigación lingüística y corpus paralelos: investigadores pueden generar traducciones de referencia en bretón y gallo para estudios comparativos o para ampliar corpus de lenguas minoritarias.
- Atención al ciudadano bilingüe: despliegue en vLLM para un servicio de traducción interno en oficinas públicas o associaciones culturales, con inferencia local y sin coste por token.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre BrezhBench v1 (48 ítems, 6 tracks, zero leakage). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| chrF++ (global, 6 tracks, 48 ítems) | 63,73 |
| BLEU (global) | 44,91 |
| Fidelidad gramatical simbólica | 99,52 |
| chrF++ (solo bretón, 40 ítems) | 68,74 |
| chrF++ (peurunvan estándar) | 76,50 |
| chrF++ (mutaciones y sintaxis) | 78,11 |
| chrF++ (radio oral / KLT) | 58,31 |
| chrF++ (vannetais / gwenedeg) | 53,94 |
| chrF++ (terminología y topónimos) | 76,53 |
| chrF++ (gallo) | 36,35 |

Comparativa declarada por el autor en el mismo conjunto de 48 ítems:

| Solución | chrF++ global | Bretón (40) | Gallo |
|---|---:|---:|---:|
| Troer Max v4 (Peak) | 63,73 | 68,74 | 36,4 |
| Troer Max v4 (Fast) | 62,26 | 66,93 | 36,9 |
| Portail OPAB (éd. 2026) | 54,29 | 62,11 | no disponible |
| Google Translate | 50,09 | 57,30 | no disponible |
| Troer Pro v1 (3B) | 49,30 | 51,69 | 36,2 |
| Troer Mini v2 (484M) | 48,44 | 52,46 | 26,5 |
| M2M-100 418M | 30,08 | 31,61 | no disponible |
| TranslateGemma-12B base | 30,02 | 30,31 | 28,4 |
| MADLAD-400 3B | 26,73 | 26,65 | no disponible |
| Apertium | 12,63 | 14,71 | no disponible |

El autor también declara un resultado de 55,95 chrF++ en el benchmark externo Tatoeba-Challenge bre-fra (120 ítems bidireccionales, sin fuga), frente a 54,24 de Google Translate.

## Requisitos de hardware

- El adaptador LoRA pesa 548 MB, pero requiere cargar el modelo base TranslateGemma-12B-IT completo para inferencia.
- VRAM estimada: en FP16, en torno a 24 GB para los 12B parámetros más overhead de contexto; en cuantización de 8 bits, aproximadamente 13-14 GB; en 4 bits, alrededor de 7-8 GB (estimaciones orientativas, el autor no publica cifras oficiales).
- GPU recomendadas: A100 40 GB o H100 para FP16 con lotes grandes; RTX 4090 (24 GB) para FP16 ajustado o 8 bits; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo con cuantización de 8 o 4 bits (RTX 3060 12 GB en 4 bits, con margen limitado).
- Opciones de despliegue: `transformers` + `peft`, `vLLM` (soporte declarado), llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles; el autor menciona una variante "Fast" con métricas ligeramente inferiores, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | chrF++ global (BrezhBench v1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Troer Max v4 | 12B (LoRA) | no disponible | 63,73 | Gemma | Hugging Face, local |
| Troer Pro v1 | 3B (T5) | no disponible | 49,30 | Apache-2.0 | Hugging Face, local |
| Troer Mini v2 | 484M | no disponible | 48,44 | MIT | Hugging Face, CPU/móvil |
| Google Translate | propietario | no disponible | 50,09 | propietaria | API en la nube |
| MADLAD-400 3B | 3B | no disponible | 26,73 | abierta (ver model card) | Hugging Face, local |

Troer Max v4 es la opción de mayor calidad declarada de la familia, a costa de un modelo base de 12B y licencia Gemma más restrictiva que las variantes Pro (Apache-2.0) y Mini (MIT). Frente a Google Translate, ofrece mejor rendimiento declarado en bretón y gallo, pero requiere infraestructura propia.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; el campo `verified` es `false` en todas las métricas.
- El rendimiento en gallo es notablemente inferior (36,35 chrF++) al del bretón (68,74), lo que limita su uso en producción para esa variedad.
- La cobertura de idiomas se restringe a bretón y francés (con gallo como variedad); no es un modelo multilingüe general.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de un despliegue comercial.
- Riesgo de alucinación y de traducciones plausibles pero incorrectas en terminología muy especializada o en textos con jerga no cubierta por el glosario.
- El conjunto de evaluación es pequeño (48 ítems), por lo que las métricas pueden tener alta varianza.
- No se documentan sesgos específicos ni el proceso de filtrado del corpus de entrenamiento.
- El despliegue requiere cargar el modelo base de 12B, con el coste de hardware asociado, a pesar del reducido tamaño del adaptador.
- No se detalla la longitud de contexto soportada, lo que dificulta planificar el procesamiento de documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/Synapsr/troer-max-v4
- Modelo base: https://huggingface.co/google/translategemma-12b-it
- Perfil del autor: https://huggingface.co/Synapsr
- Repositorio de evaluación citado en la model card: `eval/benchmark_competitors_48.json` (dentro del repo del modelo)
- Portail Numérique OPAB: https://niverel.brezhoneg.bzh
- KerOfis (topónimos, ODbL): no disponible como enlace directo en la información proporcionada
- Tatoeba-Challenge: no disponible como enlace directo en la información proporcionada
