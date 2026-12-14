# soynade-research/wolof-bambara-multilingual-llm-v0

## Resumen
`wolof-bambara-multilingual-llm-v0` es un modelo de lenguaje multilingüe de 8.190 millones de parámetros desarrollado por Soynade Research, obtenido mediante ajuste fino supervisado completo en tres etapas sobre `Qwen/Qwen3-8B`. Unifica en un único checkpoint cuatro idiomas: wolof (`wo`), bambara (`bm`), francés (`fr`) e inglés (`en`), con el objetivo de cubrir traducción, compresión de cambio de código (code-switching) y explicaciones educativas accesibles en lenguas de África Occidental.

El modelo se entrenó con el pipeline `oolel-trainer` (backend `ms-swift`, `bfloat16`, empaquetado de secuencias con FlashAttention-2, modo chat sin razonamiento) y se distribuye bajo licencia GNU AGPL-3.0. Su relevancia actual radica en que aborda directamente la traducción africana a africana (`wolof ↔ bambara`) sin un modelo intermedio, un caso históricamente mal cubierto por modelos generalistas.

La evaluación declarada por el autor abarca 620 prompts estrictamente reservados (verificados con SHA-256 sin solapamiento con entrenamiento), con una tasa global de aceptación (`≥3/5`) del 77,4 % frente al 2,7 % del modelo base `Qwen3-8B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3 (familia Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; repo de 49,2 GB) |
| Idiomas soportados | wolof (`wo`), bambara (`bm`), frances (`fr`), ingles (`en`) |
| Licencia | GNU AGPL-3.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de `Qwen/Qwen3-8B`, un transformer decoder-only de 8.190 millones de parámetros. El ajuste se realizó mediante supervisión completa en tres etapas (currículum de 3 fases) con el pipeline `oolel-trainer` de Soynade Research sobre backend `ms-swift`, en precisión `bfloat16`, con empaquetado de secuencias mediante FlashAttention-2 y en modo chat sin razonamiento (non-thinking).

Los datasets citados en la model card son `soynade-research/Bambara-Speech-Translation-Data` y `soynade-research/FineWeb2-HQ-50k-Wolof`. La model card menciona un equilibrio de pérdida en la etapa 2 que aporta `+18,0 pp` en la dirección directa `Wolof ↔ Bambara`. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Traducción multilingüe en cuatro idiomas: `fr↔wo`, `wo→fr`, `bm→fr`, `bm→en`, `fr→bm`, `en→bm`.
- Traducción directa africana a africana `Wolof ↔ Bambara` sin modelo intermedio.
- Comprensión de cambio de código (code-switching): `Wolof+Francés`, `Bambara+Francés`, `Wolof+Inglés`, `Bambara+Inglés`.
- Seguimiento de instrucciones multilingüe en wolof y en contextos mixtos.
- Explicaciones educativas accesibles en matemáticas, ciencias, sociología, salud y agricultura (60 términos reservados evaluados).
- Generación de texto conversacional en modo chat sin razonamiento.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Traducción francés-wolof para administración pública y servicios sociales: el modelo alcanza un 100 % de aceptación (`≥3/5`) en `fr→wo` sobre 50 prompts reservados, lo que lo hace adecuado para borradores de comunicación institucional con revisión humana.
- Traducción inglés-bambara en contextos educativos: con un 76 % de aceptación (`en→bm`) y `chrF++` de 35,5 frente a 1,8 del base, sirve para materiales escolares y guías comunitarias.
- Traducción directa wolof-bambara para medios de comunicación regionales: evita la doble traducción vía francés, con un 53 % de aceptación global en el puente directo (58 % en `wo→bm`, 48 % en `bm→wo`).
- Atención de cambio de código en comunidades bilingües: el 64 % de aceptación en prompts mixtos (`Wolof+Francés`, etc.) frente al 12 % del base permite gestionar conversaciones reales donde los hablantes alternan idiomas.
- Explicaciones educativas en wolof: con un 98,3 % de aceptación en los 60 términos educativos evaluados, es apto para glosarios y material didáctico de matemáticas, ciencias y salud.
- Prototipado de herramientas NLP comunitarias: al estar bajo AGPL-3.0 y ser compatible con `transformers` y endpoints, permite construir demos de traducción y asistentes locales para investigación.
- Evaluación comparativa de modelos multilingües africanos: sirve como referencia abierta frente a especialistas monolingües como `bambara-llm-translator` (12B), superándolo en `bm→fr` (76 % frente a 56 %).

## Benchmarks y rendimiento

Evaluación sobre 620 prompts estrictamente reservados (evaluación ciega aleatorizada en escala 1-5 y `chrF++` con `sacrebleu`, `word_order=2`):

| Dominio de evaluacion | N | Aceptable (≥3/5) | Alta calidad (≥4/5) | Media (/5) | Base Qwen3-8B (≥3/5 / media) |
|---|---:|---:|---:|---:|---:|
| Global (6 ejes) | 620 | 77,4 % | 48,2 % | 3,29 | 2,7 % (1,16) |
| Wolof (`fr↔wo` + instrucciones) | 150 | 96,0 % | 73,3 % | 3,71 | 7,3 % (1,48) |
| Bambara (4 direcciones) | 200 | 75,0 % | 51,5 % | 3,38 | 0,0 % (1,01) |
| 60 terminos educativos (WO y BM) | 120 | 84,2 % | 42,5 % | 3,25 | 0,0 % (1,00) |
| Cambio de codigo | 50 | 64,0 % | 38,0 % | 3,06 | 12,0 % (1,50) |
| Puente directo Wolof ↔ Bambara | 100 | 53,0 % | 16,0 % | 2,67 | 0,0 % (1,00) |

Desglose por direccion:

| Eje / direccion | N | v0 ≥3/5 | v0 media | Base ≥3/5 (media) | chrF++ (v0 vs base) |
|---|---:|---:|---:|---:|---:|
| `bm→fr` | 50 | 76,0 % | 3,32 | 0,0 % (1,00) | 43,4 vs 12,7 |
| `bm→en` | 50 | 60,0 % | 3,22 | 0,0 % (1,00) | 43,1 vs 10,3 |
| `fr→bm` | 50 | 88,0 % | 3,56 | 0,0 % (1,04) | 32,6 vs 2,3 |
| `en→bm` | 50 | 76,0 % | 3,44 | 0,0 % (1,00) | 35,5 vs 1,8 |
| `fr→wo` | 50 | 100,0 % | 3,82 | 0,0 % (1,06) | 50,3 vs 6,8 |
| `wo→fr` | 50 | 96,0 % | 3,66 | 16,0 % (1,84) | 51,1 vs 31,7 |
| Instrucciones Wolof / multilingues | 50 | 92,0 % | 3,64 | 6,0 % (1,54) | 24,5 vs 13,4 |
| `bm→wo` | 50 | 48,0 % | 2,64 | 0,0 % (1,00) | 27,2 vs 2,9 |
| `wo→bm` | 50 | 58,0 % | 2,70 | 0,0 % (1,00) | 24,7 vs 3,4 |
| Cambio de codigo | 50 | 64,0 % | 3,06 | 12,0 % (1,50) | 31,7 vs 16,6 |
| 60 terminos educativos (Wolof) | 60 | 98,3 % | 3,70 | 0,0 % (1,00) | 26,7 vs 3,3 |
| 60 terminos educativos (Bambara) | 60 | 70,0 % | 2,80 | 0,0 % (1,00) | 24,7 vs 3,8 |

Comparacion directa frente al especialista monolingue previo `soynade-research/bambara-llm-translator` (12B) sobre 200 enunciados bambara reservados: en `bm→fr`, `wolof-bambara-multilingual-llm-v0` obtiene 76,0 % (media 3,32) frente a 56,0 % (media 3,0) del modelo de 12B.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita en la informacion proporcionada. Con 8.190 millones de parametros, en `bfloat16` se requeririan aproximadamente 16,4 GB de pesos; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 4-5 GB (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por la informacion disponible; por tamano, encajaria teoricamente en tarjetas con 16 GB o mas en `bfloat16` y en tarjetas de 8 GB con cuantizacion, pero el autor no lo documenta.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (etiqueta `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explicita.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Aceptacion `bm→fr` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `wolof-bambara-multilingual-llm-v0` | 8,19B | wo, bm, fr, en | no disponible | 76,0 % | AGPL-3.0 | Hugging Face |
| `soynade-research/bambara-llm-translator` | 12B | bambara (especialista) | no disponible | 56,0 % | no disponible | Hugging Face |
| `Qwen/Qwen3-8B` (base) | 8B | multilingue general | no disponible | 0,0 % | no disponible | Hugging Face |

El modelo de 8B supera en `bm→fr` al especialista monolingue de 12B (76,0 % frente a 56,0 %) y supera ampliamente al base en todas las direcciones evaluadas.

## Limitaciones y advertencias
- Puede producir variaciones dialectales regionales y matices de traduccion sutiles no controlados.
- Riesgo de inexactitudes factuales en temas de dominio especializado, en particular terminologia cientifica en bambara donde los datos de prosa abierta son escasos.
- La traduccion directa `Wolof ↔ Bambara` es el eje mas debil (53,0 % de aceptacion global, 16,0 % de alta calidad), por lo que no es fiable sin revision humana.
- El rendimiento en bambara es notablemente inferior al de wolof (75,0 % frente a 96,0 % en traduccion; 70,0 % frente a 98,3 % en terminos educativos).
- La licencia GNU AGPL-3.0 impone obligaciones de copyleft: el uso comercial o la integracion en servicios en red exige liberar el codigo derivado bajo la misma licencia.
- No debe desplegarse en entornos criticos de seguridad: medicina, legal, finanzas o emergencias, sin supervision humana cualificada.
- No se documentan en la informacion disponible la longitud de contexto, los sesgos conocidos, el numero de tokens de entrenamiento ni los detalles de alineacion (RLHF/DPO).
- El modelo esta en version `v0`, con 59 descargas y 0 likes en el Hub, lo que indica un grado de validacion externa muy limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/soynade-research/wolof-bambara-multilingual-llm-v0
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del pipeline de entrenamiento: https://github.com/soynade-research/oolel-trainer
- Dataset: https://huggingface.co/datasets/soynade-research/Bambara-Speech-Translation-Data
- Dataset: https://huggingface.co/datasets/soynade-research/FineWeb2-HQ-50k-Wolof
- Especialista previo comparado: https://huggingface.co/soynade-research/bambara-llm-translator
