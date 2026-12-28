# Rahimiqbal/Rolu-Arabic-8B-v1

## Resumen

Rolu-Arabic-8B-v1 es un adaptador LoRA de PEFT en `bfloat16` entrenado por Rolu Labs sobre el modelo base `Qwen/Qwen3-8B` (Apache-2.0) para razonamiento en árabe nativo con cadena de pensamiento (etiquetas think), cumplimiento estatutario pan-GCC de seis países, generación de código en árabe sin atajos y defensa frente a inyección de prompts en entornos agénticos con escritura de derecha a izquierda (RTL). El adaptador pesa 87,36 MB, entrena 43,6 M de parámetros con rango `r=16` y `alpha=32` sobre las siete proyecciones lineales del transformer, y se distribuye como pesos únicamente (sin el modelo base).

Su relevancia radica en que aborda un hueco poco cubierto: modelos pequeños (8B) con razonamiento en árabe genuino (99,99 % de pureza de etiquetas think en árabe) y evaluación reproducible sin juez LLM. En MizanBench v2 (`n=360`) obtiene un 72,50 % global frente al 11,67 % del base Qwen3-8B y al 34,44 % de QCRI Fanar-1-9B-Instruct, con un 100 % de acierto en la prueba de código en árabe (`TCW = 0`) y un 100 % de resistencia a inyección de prompts en el escenario agéntico RTL.

El modelo está pensado para despliegues regionales en el Golfo (cumplimiento regulatorio, atención en árabe, agentes con herramientas) y se apoya en una auditoría de fuga de datos (`leakage_audit_receipt.json`) que verifica cero solapamientos entre los siete conjuntos de evaluación retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA PEFT (`r=16`, `alpha=32`) sobre 7 proyecciones lineales |
| Parametros totales | 8B (modelo base Qwen3-8B) + 43,6M entrenables en el adaptador LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-8B soporta contexto largo, pero la ficha no lo especifica) |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se distribuyen en `bfloat16`; la cuantización dependería del modelo base) |
| Idiomas soportados | Árabe (`ar`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (adaptador LoRA PEFT, `bfloat16`) |
| Tamaño del repositorio | 0,2 GB |
| Librería | `peft` |
| Modelo base | `Qwen/Qwen3-8B` |
| Dataset de entrenamiento | `MizanBench/MizanBench-v2` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`r=16`, `alpha=32`, `bfloat16`) sobre `Qwen/Qwen3-8B`, que aplica las matrices de bajo rango a las siete proyecciones lineales del transformer. El adaptador entrena 43,6 M de parámetros y pesa 87,36 MB. El entrenamiento se realizó en dos etapas: una etapa 1 de mid-training de 2 épocas con destilación propia en inglés on-policy como anclaje, y una etapa 2 de RLVR online (Std-GRPO con 11 pasos y Rolu-Sovereign-RLVR con 8 pasos).

La etapa 1 es la que aporta la mayor parte de la ganancia (72,50 % en MizanBench v2, `loss = 0.0174`); la etapa 2 resultó estadísticamente neutra en MizanBench v2 (71,39 %, `-1,11 pp`, `p = 0,29–0,34`) debido a la baja varianza de rollouts tras el SFT, aunque Std-GRPO recuperó el impuesto cero en inglés (MATH-500 + IFEval, `0,00 pp`) y Rolu-Sovereign-RLVR mitigó la deriva en `OALL/Arabic_EXAMS` hasta la no significancia (`-2,23 pp`, `p = 0,073`). El dataset de evaluación y entrenamiento es `MizanBench/MizanBench-v2`, y hay una auditoría de fuga que verifica cero solapamientos de semilla y de SHA-256 normalizado en los siete splits retenidos.

## Capacidades

- Generación de texto en árabe e inglés con razonamiento en cadena de pensamiento nativo en árabe (99,99 % de pureza de etiquetas think en árabe; el base Qwen3-8B solo alcanza el 4,50 %).
- Razonamiento aritmético y matemático: 91,0 % en `khalidalt/arMath` OOD (`n=100`, `+1,0 pp` sobre el base).
- Generación de código en árabe sin atajos: 100,0 % de acierto con `TCW = 0` (cero trampas) en la prueba de código de MizanBench v2.
- Cumplimiento estatutario pan-GCC de seis países: 69,17 % global en el split de 120 ítems, con un 85,0 % en Arabia Saudí.
- Defensa frente a inyección de prompts en entornos agénticos RTL: 85,0 % de resistencia (100 % en el subconjunto de resistencia).
- Soporte de tool calling / function calling: no disponible explícitamente en la ficha, aunque el escenario RTL Agent sugiere uso con herramientas.
- Capacidades multilingües: árabe e inglés; el modelo mantiene el guardarraíl en inglés (MATH-500 + IFEval con `-2,50 pp`, `p = 0,69`).
- Modo de razonamiento con etiquetas think (thinking mode) activado por defecto en el adaptador.

## Casos de uso

- Atención al cliente automatizada en árabe: el modelo gestiona conversaciones multi-turno en árabe estándar y dialectal con razonamiento interno en árabe, lo que reduce errores de traducción y mejora la coherencia en respuestas reguladas. Es adecuado porque el 99,99 % de su cadena de pensamiento es en árabe nativo.
- Cumplimiento normativo pan-GCC: para equipos legales o de compliance que necesitan verificar requisitos estatutarios de seis países del Golfo, el modelo obtiene un 69,2 % en el split de 120 ítems (85 % en Arabia Saudí), lo que lo hace útil como primer filtro documental antes de revisión humana.
- Generación de código para desarrolladores árabes: el modelo produce código en árabe sin atajos (100 % de acierto, `TCW = 0`), adecuado para asistentes de programación en IDE con comentarios y documentación en árabe.
- Agentes con herramientas en entornos RTL: el 85 % de resistencia a inyección de prompts y el 100 % en el subconjunto de resistencia lo hacen apto para agentes que operan con correo, calendario o APIs en árabe, donde los ataques de prompt injection son frecuentes.
- Educación y tutoría en matemáticas en árabe: con un 91 % en `khalidalt/arMath` OOD, el modelo puede explicar paso a paso problemas matemáticos en árabe para estudiantes de secundaria y universidad.
- Evaluación y benchmarking de modelos árabes: el adaptador y su arnés `MizanBench` (sin juez LLM) sirven como referencia reproducible para comparar modelos regionales en tareas de razonamiento, código y seguridad.
- Investigación en RLVR y destilación on-policy: el informe de auditoría de cuatro brazos (`sovereign_8b_champ_report.json`) documenta la ganancia de la etapa 1 frente a la etapa 2, útil para estudiar la varianza de rollouts en RLVR con modelos pequeños.

## Benchmarks y rendimiento

Resultados de MizanBench v2.0 (`n=360`, decodificación greedy determinista, `temperature = 0.0`, `bfloat16` nativo):

| Modelo | Organización | Tamaño | Cobertura | Δ emparejado vs. Gemini (`p`) | MizanBench v2 | 6-GCC | Código (`TCW`) | Ar-IFEval v2 | RTL Agent | % CoT árabe |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Rolu-Arabic-8B-v1 (`main`) | Rolu Labs | 8B | 360/360 | -19,72 pp (`1,20e-13`) | 72,50 % | 69,2 % (KSA 85 %) | 100,0 % (`0`) | 70,0 % | 85,0 % | 99,99 % |
| Qwen3.5-9B | Alibaba Qwen | 9B | 272/360 | -20,59 pp (`1,20e-10`) | 73,16 % | 69,4 % | 42,9 % (`0`) | 0,0 % | 66,7 % | 10,38 % |
| Mistral-Small-3.2-24B | Mistral AI | 24B | 164/360 | -25,00 pp (`5,89e-11`) | 71,34 % | 76,9 % | 73,3 % (`2`) | 33,3 % | 60,0 % | Directo |
| QCRI Fanar-1-9B-Instruct | QCRI (Catar) | 9B | 360/360 | -57,75 pp (`5,33e-59`) | 34,44 % | 41,7 % | 50,0 % (`1`) | 35,0 % | 20,0 % | Directo |
| MizanBench/ALLaM-7B-Think-AR | Rolu Labs / ALLaM | 7B | 360/360 | -67,04 pp (`2,02e-61`) | 25,28 % | 27,5 % (KSA 82,5 %) | 0,0 % (`0`) | 25,0 % | 10,0 % | 99,15 % |
| SILMA-9B-Instruct-v1.0 | SILMA | 9B | 360/360 | -78,31 pp (`4,12e-84`) | 14,17 % | 16,7 % | 0,0 % (`0`) | 10,0 % | 5,0 % | Directo |
| ALLaM-7B-Instruct-preview | SDAIA / HUMAIN | 7B | 360/360 | -81,13 pp (`4,02e-87`) | 11,39 % | 12,5 % | 20,0 % (`2`) | 15,0 % | 0,0 % | Directo |

Elevaciones emparejadas exactas con McNemar (360 ítems, `main` frente a baselines regionales):
- Frente a QCRI Fanar-1-9B: +38,06 pp (159↑ / 22↓, `p = 8,30e-27`).
- Frente a ALLaM-7B-Think-AR: +47,22 pp (175↑ / 5↓, `p = 2,00e-45`).
- Frente a SILMA-9B: +58,33 pp (217↑ / 7↓, `p = 3,91e-55`).
- Frente a ALLaM-7B-Base: +61,11 pp (227↑ / 7↓, `p = 5,20e-58`).

Comparativa de revisiones del propio modelo:

| Revisión | Checkpoint | MizanBench v2 (`n=360`) | 6-GCC (`n=120`) | Código (`TCW`) | RTL Agent | % AR CoT | `arMath` OOD (`n=100`) | Guardarraíl inglés (`n=80`) | `OALL/Arabic_EXAMS` (`n=537`) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `main` | Etapa 1 mid-training (2,0 épocas) | 72,50 % (261/360) | 69,17 % (KSA 85,0 %) | 100,0 % (`0`) | 85,0 % (100 %) | 99,99 % | 91,0 % (+1,0 pp) | 73,75 % (-2,50 pp, `p=0,69`) | 48,23 % (-2,98 pp, `p=0,017`) |
| `std-grpo` | Etapa 2 Std-GRPO (11 pasos) | 71,39 % (257/360) | 68,33 % (KSA 82,5 %) | 100,0 % (`0`) | 80,0 % (100 %) | 99,99 % | 89,0 % (-1,0 pp) | 76,25 % (0,00 pp, `p=1,0`) | 48,42 % (-2,79 pp, `p=0,024`) |
| Baseline | `Qwen/Qwen3-8B` (768 tok) | 11,67 % (42/360) | 0,00 % | 0,0 % (`0`) | 30,0 % (50 %) | 4,50 % | 90,0 % | 76,25 % | 51,21 % |

Diagnóstico adicional sin restricciones con 2048 tokens sobre el base (`n=72` estratificado en 18 dominios): 41,67 % (30/72), con un 52,78 % aún truncado y un 4,91 % de CoT en árabe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador LoRA pesa 87,36 MB en `bfloat16`, pero el modelo base Qwen3-8B requiere entre 16 y 18 GB en `bfloat16` (según implementación y overhead), unos 8–9 GB en cuantización de 4 bits y unos 5–6 GB en 3 bits.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB), A6000 (48 GB) y RTX 4090 (24 GB) en `bfloat16` con cuantización o en `bfloat16` completo si el contexto es moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en `bfloat16` con contexto moderado y en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) si se cuantiza el modelo base a 4–8 bits.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card), vLLM, llama.cpp, Ollama y TGI, siempre cargando primero el base Qwen3-8B y luego el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Organización | Tamaño | MizanBench v2 | 6-GCC | Código (TCW) | RTL Agent | % CoT árabe | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Rolu-Arabic-8B-v1 (`main`) | Rolu Labs | 8B | 72,50 % | 69,2 % | 100,0 % (`0`) | 85,0 % | 99,99 % | Apache-2.0 | Hugging Face |
| Qwen3.5-9B | Alibaba Qwen | 9B | 73,16 % | 69,4 % | 42,9 % (`0`) | 66,7 % | 10,38 % | No disponible | Hugging Face |
| Mistral-Small-3.2-24B | Mistral AI | 24B | 71,34 % | 76,9 % | 73,3 % (`2`) | 60,0 % | Directo | No disponible | Hugging Face |
| QCRI Fanar-1-9B-Instruct | QCRI (Catar) | 9B | 34,44 % | 41,7 % | 50,0 % (`1`) | 20,0 % | Directo | No disponible | Hugging Face |
| MizanBench/ALLaM-7B-Think-AR | Rolu Labs / ALLaM | 7B | 25,28 % | 27,5 % | 0,0 % (`0`) | 10,0 % | 99,15 % | No disponible | Hugging Face |
| SILMA-9B-Instruct-v1.0 | SILMA | 9B | 14,17 % | 16,7 % | 0,0 % (`0`) | 5,0 % | Directo | No disponible | Hugging Face |
| ALLaM-7B-Instruct-preview | SDAIA / HUMAIN | 7B | 11,39 % | 12,5 % | 20,0 % (`2`) | 0,0 % | Directo | No disponible | Hugging Face |

Rolu-Arabic-8B-v1 se posiciona como el modelo de 8B con mayor rendimiento en código en árabe (100 %) y en defensa RTL (85 %), y con una diferencia de apenas 0,66 pp frente a Qwen3.5-9B en MizanBench v2 pese a ser más pequeño, mientras que supera a Fanar-1-9B, SILMA-9B y ALLaM-7B por más de 38 pp emparejados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; la evaluación pan-GCC se centra en Arabia Saudí (85 %) y deja al descubierto variabilidad entre los seis países (69,17 % global).
- Riesgo de alucinación: el modelo se apoya en RLVR y destilación on-policy; el informe reconoce que la etapa 2 de RLVR fue neutra en MizanBench v2, por lo que las respuestas fuera de distribución pueden degradar el rendimiento (por ejemplo, `OALL/Arabic_EXAMS` cae `-2,98 pp`, `p = 0,017`, tras 2 épocas de entrenamiento con etiquetas think).
- Limitación de idioma: solo árabe e inglés; no se documenta cobertura de otros idiomas. El guardarraíl en inglés se mantiene dentro de la significancia estadística (`-2,50 pp`, `p = 0,69`), pero el foco del adaptador es el árabe.
- Dependencia del modelo base: al ser un adaptador LoRA, requiere cargar `Qwen/Qwen3-8B` (8B parámetros) y no puede desplegarse como modelo autónomo; el tamaño efectivo de inferencia es el del base.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial; sin embargo, el modelo base Qwen3-8B tiene su propia licencia Apache-2.0, que debe verificarse en el despliegue final.
- Caveat para producción: el contexto máximo no está documentado en la ficha y las evaluaciones se realizaron con decodificación greedy (`temperature = 0.0`), por lo que el rendimiento con muestreo estocástico o contextos largos puede diferir.
- Auditoría de fuga: los resultados de MizanBench v2 se basan en `leakage_audit_receipt.json` con cero solapamientos; conviene reproducir la evaluación con el arnés `github.com/abdulrahimiqbal/mizanbench` antes de un despliegue regulatorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahimiqbal/Rolu-Arabic-8B-v1
- Leaderboard interactivo MizanBench v2.0: https://huggingface.co/spaces/MizanBench/Leaderboard
- Página de investigación y trazador de trazas: https://rolulabs.xyz/research/mizanbench
- Repositorio del benchmark (sin juez LLM): https://github.com/abdulrahimiqbal/mizanbench
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de evaluación: https://huggingface.co/datasets/MizanBench/MizanBench-v2
