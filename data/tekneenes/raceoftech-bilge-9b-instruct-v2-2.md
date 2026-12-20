# tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2

## Resumen

RaceOfTech-Bilge-9B-Instruct-v2.2 es un modelo de lenguaje de 9.031.693.312 parámetros (~9B) especializado en turco e inglés, desarrollado por el usuario tekneenes como un ajuste fino (finetune) del modelo base BILGEM-AI/Bilge-9B-base, de arquitectura Qwen3 y vocabulario optimizado para turco de 144.000 tokens. El modelo está orientado a generación de texto conversacional, razonamiento y matemáticas, con un pipeline de alineamiento multi-etapa que combina SFT, DPO y variantes de GRPO (GRPO-R1, GRPO-R2, DAPO-GRPO-R3) más un micro-DPO quirúrgico final.

Su relevancia radica en ser una de las pocas alternativas abiertas de tamaño medio (9B) con entrenamiento específico para turco, un idioma con menor cobertura en modelos generalistas. El modelo se distribuye en formato safetensors (BF16) y cuenta con cuantizaciones GGUF publicadas en un repositorio separado para inferencia local con llama.cpp, Ollama y LM Studio. La licencia es bilge-community-1.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), vocab turco de 144K |
| Parámetros totales | 9.031.693.312 (~9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | BF16 (safetensors); GGUF con imatrix Q4_K_M, Q5_K_M y Q8_0 en repo separado |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia comunitaria del modelo base) |
| Formato de pesos | safetensors (BF16); GGUF en repositorio auxiliar |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3 del modelo BILGEM-AI/Bilge-9B-base, un transformer decoder-only de 9B parámetros con un vocabulario de 144.000 tokens optimizado para turco. El ajuste fino se realizó mediante un pipeline de alineamiento en varias etapas: SFT inicial, seguido de DPO, dos rondas de GRPO (GRPO-R1 y GRPO-R2), una etapa DAPO-GRPO-R3 y un micro-DPO quirúrgico final. Los datasets empleados son de licencias permisivas y comercialmente limpias (Apache-2.0, MIT, ODC-BY, CC-BY-4.0), e incluyen colecciones en turco como Marul-SFT-TR, turkish-chat-max-25k, OpenOrca-tr, Turkish-CoT-Instruct-Dataset, orpo-dpo-mix-TR-20k, gsm8k-tr y distilabel-intel-orca-dpo-pairs-tr, junto con datasets generales como aya_dataset, gsm8k, tulu-3-sft-personas-math-grade, smoltalk, ultrafeedback_binarized, HelpSteer3 y ai2_arc.

El número total de tokens de entrenamiento y la composición exacta del dataset no están disponibles en la información proporcionada. El formato de prompt es ChatML, según las etiquetas del repositorio.

## Capacidades

- Generación de texto conversacional en turco e inglés con formato ChatML.
- Razonamiento matemático y resolución de problemas aritméticos (entrenado con GSM8K y datasets de matemáticas en turco).
- Razonamiento de sentido común y conocimiento general multilingüe (evaluado en HellaSwag, ARC-Challenge y Global-MMLU-TR).
- Instrucciones complejas y conversaciones multi-turno (SFT con datasets de chat e instruct).
- Alineamiento mediante preferencias (DPO y GRPO), orientado a respuestas más útiles y seguras.
- No se menciona soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo está entrenado específicamente con datasets de chat en turco (Marul-SFT-TR, turkish-chat-max-25k) y formato ChatML, lo que lo hace adecuado para atención al cliente y asistentes virtuales en ese idioma.
- Tutoría de matemáticas en turco: con entrenamiento en GSM8K y gsm8k-tr, puede resolver y explicar problemas aritméticos paso a paso para estudiantes turcohablantes.
- Generación de contenido en turco e inglés: redacción de textos, resúmenes y respuestas a preguntas en ambos idiomas, aprovechando el vocabulario turco de 144K tokens.
- Evaluación comparativa de modelos turcos: sirve como referencia para investigaciones sobre alineamiento con DPO/GRPO en idiomas de bajos recursos.
- Despliegue local en entornos con recursos limitados: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en GPU de consumo y CPU mediante llama.cpp, Ollama o LM Studio.
- Prototipado de pipelines de razonamiento: con un rendimiento de 58,38% en GSM8K y 51,65% en Global-MMLU-TR, es útil para experimentos de razonamiento en turco antes de escalar a modelos mayores.
- Base para ajustes específicos de dominio: al ser un finetune del base Bilge-9B, puede servir como punto de partida para especializaciones (el autor publica variantes como CyberSec-Bilge-9B-v1 y Agent-Bilge-9B-v1).

## Benchmarks y rendimiento

Resultados declarados por el autor con `lm-evaluation-harness` en BF16 sobre NVIDIA L4, con conjuntos de test completos (sin límite):

| Benchmark | Configuración | Resultado |
|---|---|---|
| ARC-Challenge | 0-shot, FULL n=1.172, acc_norm | 50,26% ± 1,46% (acc bruta: 46,42%) |
| GSM8K | 5-shot, FULL n=1.319, strict-match | 58,38% ± 1,36% (flexible-extract: 58,30%) |
| HellaSwag | 0-shot, FULL n=10.042, acc_norm | 68,56% ± 0,46% (acc bruta: 51,19% ± 0,50%) |
| Global-MMLU-TR | 0-shot, FULL n=14.042, acc | 51,65% ± 0,41% |
| Media de 4 tareas (FULL) | Sin límite | 57,21% |

Comparativa head-to-head declarada por el autor (mismas condiciones, BF16, L4, test completos):

| Benchmark (FULL) | RaceOfTech v2.2 | AlperKTS/KTS-Bilge-9B-Sohbet | DenizDius/Bilge-9B-Talimat | v2.2 vs KTS |
|---|---|---|---|---|
| ARC-Challenge (0-shot, acc_norm) | 50,26% ± 1,46% | 49,57% ± 1,46% | 49,66% ± 1,46% | +0,69p |
| GSM8K (5-shot, strict-match) | 58,38% ± 1,36% | 55,80% ± 1,37% | 61,26% ± 1,34% | +2,58p |
| HellaSwag (0-shot, acc_norm) | no disponible en el fragmento | no disponible | no disponible | no disponible |
| Global-MMLU-TR (0-shot, acc) | no disponible en el fragmento | no disponible | no disponible | no disponible |

El autor indica una media de 57,21% frente a 56,32% de KTS-Bilge-9B-Sohbet (4/4 victorias, +0,90p). Los benchmarks en turco (GSM8K-TR, TQuad2) y las evaluaciones por cuantización GGUF están pendientes según la model card. Todos los resultados están marcados como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos (tamaño del repo: 18,1 GB), por lo que se necesita una GPU con al menos 20-24 GB de VRAM para cargar el modelo completo con margen para el contexto.
- Con cuantización GGUF Q4_K_M: aproximadamente 5-6 GB de VRAM, apto para GPU de consumo como RTX 3060 12GB, RTX 4060 Ti 16GB o RTX 4070.
- Con Q5_K_M: aproximadamente 6-7 GB; con Q8_0: aproximadamente 9-10 GB.
- GPU recomendadas para BF16: NVIDIA L4 (usada por el autor en las evaluaciones), A10, A100, H100 o RTX 4090 (24 GB).
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles, llama.cpp, Ollama y LM Studio mediante el repositorio GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (media 4 tareas FULL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaceOfTech-Bilge-9B-Instruct-v2.2 | ~9B | no disponible | 57,21% | bilge-community-1.0 | HF (safetensors + GGUF) |
| AlperKTS/KTS-Bilge-9B-Sohbet | ~9B (base Bilge-9B) | no disponible | 56,32% | no disponible | HF |
| DenizDius/Bilge-9B-Talimat | ~9B (base Bilge-9B) | no disponible | no disponible (GSM8K 61,26%) | no disponible | HF |
| BILGEM-AI/Bilge-9B-base | ~9B | no disponible | no disponible (modelo base) | bilge-community-1.0 | HF |

Los tres modelos comparados derivan del mismo base Bilge-9B de TÜBİTAK BİLGEM, por lo que comparten arquitectura Qwen3 y vocabulario turco. La principal diferencia está en el pipeline de alineamiento y en los resultados declarados en benchmarks.

## Limitaciones y advertencias

- Los benchmarks declarados están marcados como no verificados (`verified: false`) y fueron medidos por el autor; conviene reproducirlos antes de tomar decisiones de producción.
- La longitud de contexto no está documentada en la información disponible, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está evaluado.
- La licencia bilge-community-1.0 es una licencia comunitaria con condiciones específicas; es necesario revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación inherente a modelos de 9B; no se han publicado tasas de alucinación.
- No se documenta soporte de tool calling, agentes ni visión; para esas capacidades el autor publica modelos separados (Agent-Bilge-9B-v1, CyberSec-Bilge-9B-v1).
- Los benchmarks en turco (GSM8K-TR, TQuad2) y las evaluaciones por cuantización GGUF están pendientes según la model card.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2
- Cuantizaciones GGUF: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Discusión con resultados comparativos: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v2.2/discussions/1
- Generación anterior: https://huggingface.co/tekneenes/RaceOfTech-Bilge-9B-Instruct-v1
- Variante de ciberseguridad: https://huggingface.co/tekneenes/CyberSec-Bilge-9B-v1
- Variante de agentes: https://huggingface.co/tekneenes/Agent-Bilge-9B-v1
- Modelo comparable KTS: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Modelo comparable Talimat: https://huggingface.co/DenizDius/Bilge-9B-Talimat
