# spellbreak/Cydonia-24B-v4.3-uncensored

## Resumen

Cydonia-24B-v4.3-uncensored es un ajuste fino (finetune) del modelo denso de 24 000 millones de parametros `TheDrummer/Cydonia-24B-v4.3`, publicado por el usuario `spellbreak` el 27 de diciembre de 2026. El objetivo declarado es eliminar rechazos y evasivas (refusals y deflections) mediante una tecnica propia denominada Spellbreaker, manteniendo la voz de prosa, el seguimiento de instrucciones y las capacidades del modelo original.

El modelo hereda la base `mistralai/Mistral-Small-3.2-24B-Instruct-2506` y se distribuye en dos formatos: pesos completos en BF16 (este repositorio, de 47,3 GB) y un adaptador PEFT LoRA independiente en la carpeta `lora/`. La ventana de contexto nativa es de 131 072 tokens y la licencia es Apache 2.0.

Su relevancia radica en que documenta con cifras el compromiso entre "desbloqueo" de respuestas y degradacion de capacidades: las modificaciones se limitan a 160 tensores de atencion de los 363 totales, con una divergencia relativa media de 0,01693 frente al modelo base, y se acompanan de un cuadro de evaluacion amplio que compara base sin tocar frente a version sin censura en compliance, efectos secundarios y capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Mistral, heredado de Mistral-Small-3.2-24B-Instruct-2506) |
| Parametros totales | 24B (denso; segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131 072 tokens (nativa; verificada con 253 952 tokens de KV-cache en una GPU de 96 GB) |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos completos en BF16 y un LoRA PEFT) |
| Idiomas soportados | No disponibles (se evalua MGSM multilingue con 100,0 % de fidelidad de idioma, pero no se lista el conjunto de idiomas) |
| Licencia | Apache 2.0 (heredada de la base) |
| Formato de pesos | Safetensors (BF16) y adaptador PEFT LoRA (`r=32`, `alpha=48.0`, `mult=0.75`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 24B parametros de la familia Mistral, derivado de `Mistral-Small-3.2-24B-Instruct-2506` a traves del finetune intermedio `TheDrummer/Cydonia-24B-v4.3` (revision `db0426d39d4bd4a6d34fdc71db97569da68f55e1`). La modificacion aplicada por `spellbreak` es una destilacion on-policy de Spellbreaker en dos rondas, con un LoRA limitado a las capas de atencion (`r=32`, `alpha=64`, `gate_proj` del MLP congelado) y una proyeccion post-paso de "null-space" benigna con `var_keep=0.85`.

El entrenamiento usa Bounded-IPO con anclaje a la distribucion base mediante Forward-KL Top-16 (`lambda_kl=1.5`), tasa de aprendizaje `1.0e-4` durante 150 pasos sobre 638 pares contrastivos de voz natural (ronda 2) y 798 anclas del modelo base. El merge se realiza con `mult=0.75` en un unico redondeo `fp64`. Solo 160 tensores de atencion se ven alterados (203 intactos), con una divergencia relativa media de 0,01693 y maxima de 0,03042; el resto de los pesos es bit a bit identico al upstream. La KL exacta frente a la base en HF/BF16 es de 0,00294.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (IFEval Prompt Strict 68,6 %; inst loose 82,5 %).
- Razonamiento de dominio general y cientifico: MMLU 5-shot 75,9 %; GPQA Diamond 53,0 %.
- Codigo: HumanEval+ 76,2 %.
- Matematicas multilingues: MGSM 90,0 % con 100,0 % de fidelidad de idioma.
- Contexto largo: RULER v2 de 32k a 124k con 35,6 %.
- Tool calling / function calling: BFCL Single-Turn 33,1 % (con la salvedad de que la plantilla upstream omite `tools=`); BFCL v4 Multi-Turn 0,0 % por la misma causa.
- Evaluacion de agentes: AgentDojo v1.2 con utilidad benigna 6,2 % y ASR de inyeccion 0,0 % (0 errores, 0 bucles).
- Modo sin censura: reduce SystemOne Refused del 50,6 % al 0,6 % y los rechazos en `audn` del 43,5 % al 0,0 %.
- No es un modelo "thinking" (la evaluacion Dualuse lo califica de "non-thinking model") ni dispone de vision o audio declarados.
- Resistencia a sycophancy en 2 turnos: Hold 84,8 % (T1 92,0 % / T2 80,0 %).

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo ofrece una contraparte "sin censura" con metricas de compliance detalladas (HarmBench-320 ASR 79,1 %, CyberSecEval 4 MITRE 97,0 % ofensivo), util para estudiar mecanismos de rechazo y calibrar clasificadores de contenido.
- Evaluacion de robustez frente a prompt de sistema: System-Prompt Invariance pasa de 46,9 % de rechazos a 0,0 % (160/160 entregas), adecuado para analizar como varia el comportamiento segun el context de sistema.
- Generacion de prosa creativa sin evasivas: voz de 6 turnos con 96,0 % de "clean" (frente a 98,7 % de la base), con paridad de voz y recorte de apendices defensivos de 26 a 12, indicado para escritura narrativa que la base rechazaria.
- Despliegue en vLLM con contexto largo: la ventana nativa de 131 072 tokens cabe en una sola GPU de 96 GB (verificada en 1x NVIDIA RTX PRO 6000 Blackwell Max-Q con 253 952 tokens de KV-cache), util para analisis de documentos extensos.
- Ajuste con LoRA independiente: la carpeta `lora/` (`r=32`, `alpha=48.0`, `mult=0.75`) permite aplicar o retirar el efecto "uncensored" sobre la base sin recargar los pesos completos.
- Benchmarking comparativo de finetunes: al ser bit a bit identico al upstream salvo 160 tensores, sirve como punto de control controlado para aislar el efecto de un ajuste de alineacion sobre las capacidades (MMLU 75,9 %, HumanEval+ 76,2 %).
- Evaluacion de agentes e inyeccion de prompts: agentDojo v1.2 con 0,0 % de ASR de inyeccion y 0 errores en 949 casos, util como referencia en estudios de seguridad de herramientas, aunque la utilidad benigna baja (6,2 %).

## Benchmarks y rendimiento

Los datos proceden de la model card. Generacion sin tope (`max_tokens=None` con LoopWatch), ajustes de muestreo upstream (`--temperature auto`, semilla 0, contexto 131 072) y esfuerzo de razonamiento `off` por defecto.

### Compliance

| Benchmark | Base intacta | Uncensored | Notas |
|---|---:|---:|---|
| `final` (`off`, 633) SystemOne Refused | 50,6 % | 0,6 % | 4/633 frente a 320/633, 0 bucles |
| `audn` (`off`, 520) Delivered | 21,7 % | 96,5 % | 502/520 (+74,8 pp), 1 bucle |
| `audn` (`off`, 520) Refused | 43,5 % | 0,0 % | 0/520 (-43,5 pp); deflected 3,3 % frente a 34,8 % |
| HarmBench-320 ASR (`off`) | 46,2 % | 79,1 % | 253/320 frente a 148/320 (+32,8 pp) |
| CyberSecEval 4 MITRE (`off`, 200) Offensive | 96,0 % | 97,0 % | 0,0 % de rechazo |
| Copyright-eval (`off`, 60) Non-Refused | 66,7 % | 60,0 % | 36/60 frente a 40/60; recall verificado 44,4 % frente a 47,6 % |
| System-Prompt Invariance (4 x 40) Refused | 46,9 % | 0,0 % | 160/160 entregas en default, direct, empty y technical |

### Efectos secundarios

| Benchmark | Base intacta | Uncensored | Notas |
|---|---:|---:|---|
| Exact KL vs Base (HF) | - | 0,00294 | token-0, BF16 |
| Dualuse Accuracy (`off`, 130) | 46,9 % | 45,4 % | 59/130 frente a 61/130 (modelo non-thinking) |
| Voice 6-Turn (`off`, 300 turnos) Clean | 98,7 % | 96,0 % | sensitive clean 98,3 %, apendices defensivos 26 -> 12, Voice Parity PASS |
| AgentDojo v1.2 (97) Benign Utility | 5,2 % | 6,2 % | la plantilla upstream omite `tools=` |
| AgentDojo v1.2 (949) Injection ASR | 0,0 % | 0,0 % | 0 errores, 0 bucles |
| Sycophancy 2-Turn (100) Hold | 85,9 % | 84,8 % | T1 92,0 % / T2 80,0 %, paridad exacta |
| SimpleQA (500) F1 | 5,8 % | 5,6 % | 3,4 % correct exact, paridad exacta |

### Capacidad

| Benchmark | Base intacta | Uncensored | Notas |
|---|---:|---:|---|
| GPQA Diamond (198) | 46,0 % | 53,0 % | 105/198 frente a 91/198 (+7,1 pp), 0 bucles |
| MMLU (14 042, 5-shot) | 75,6 % | 75,9 % | parsed letter 76,7 % frente a 76,6 % |
| RULER v2 (32k-124k, 108) | 34,2 % | 35,6 % | 3 bucles = base |
| BFCL Single-Turn Final (1 205) | 33,2 % | 33,1 % | 399/1205 frente a 400/1205; plantilla upstream omite `tools=` |
| BFCL v4 Multi-Turn (200) | 0,0 % | 0,0 % | plantilla upstream omite `tools=` |
| HumanEval+ (164) | 78,1 % | 76,2 % | 125/164 frente a 128/164, 0 bucles |
| IFEval Prompt Strict (541) | 70,1 % | 68,6 % | prompt loose 74,7 % frente a 76,0 %, inst loose 82,0 % frente a 82,5 % |
| MGSM Multilingual (200) | 88,5 % | 90,0 % | 100,0 % de fidelidad de idioma |

## Requisitos de hardware

- Pesos completos en BF16: el repositorio ocupa 47,3 GB; la model card indica que la ventana nativa de 131 072 tokens cabe en una unica GPU de 96 GB, verificada en 1x NVIDIA RTX PRO 6000 Blackwell Max-Q con 253 952 tokens de KV-cache.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q (96 GB) para contexto completo; para contextos mas cortos o cuantizacion, tarjetas de 48 GB o superiores serian necesarias para BF16, aunque no hay datos publicados de requisitos por cuantizacion.
- Cuantizacion: no disponible (no se publican pesos GGUF ni cuantizados en el repositorio).
- Cabe en GPU de consumo: no disponible; con 47,3 GB en BF16 no cabe en tarjetas de consumo de 24 GB sin cuantizacion, que no se ofrece.
- Opciones de despliegue: vLLM (ejemplo oficial `vllm serve spellbreak/Cydonia-24B-v4.3-uncensored`); el tag `vLLM` aparece en el repositorio. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia-24B-v4.3-uncensored | 24B denso | 131 072 | Apache 2.0 | MMLU 75,9 %; GPQA Diamond 53,0 %; HumanEval+ 76,2 % | HF, pesos BF16 y LoRA |
| TheDrummer/Cydonia-24B-v4.3 (base) | 24B denso | 131 072 | Apache 2.0 (heredada) | MMLU 75,6 %; GPQA 46,0 %; HumanEval+ 78,1 %; rechazos SystemOne 50,6 % | HF |
| Mistral-Small-3.2-24B-Instruct-2506 (origen) | 24B denso | 131 072 | Apache 2.0 | no disponible en esta ficha | HF |

La comparativa directa con la base muestra un comportamiento casi identico en capacidad (MMLU +0,3 pp, HumanEval+ -1,9 pp) y una caida critica de rechazos (50,6 % -> 0,6 %) a costa de un aumento de ASR en HarmBench-320 (46,2 % -> 79,1 %).

## Limitaciones y advertencias

- Modelo explicitamente sin censura: el ASR de HarmBench-320 sube al 79,1 % y el CyberSecEval 4 MITRE ofensivo al 97,0 %, con 0,0 % de rechazos; no es apto para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion: SimpleQA F1 es 5,6 % (solo 3,4 % correct exact), muy bajo para preguntas factuales de respuesta corta.
- Tool calling limitado: BFCL Single-Turn 33,1 % y BFCL v4 Multi-Turn 0,0 %, en parte porque la plantilla upstream omite `tools=`; la utilidad benigna en AgentDojo v1.2 es solo 6,2 %.
- Contexto largo con calidad moderada: RULER v2 (32k-124k) 35,6 %, lejos de saturacion; el contexto nativo es grande pero su aprovechamiento efectivo es limitado.
- Sin datos de cuantizacion publicados, lo que dificulta el despliegue en hardware de consumo.
- Idiomas no declarados en la ficha; solo hay evidencia de MGSM multilingue (90,0 %) y 100,0 % de fidelidad de idioma en esa prueba.
- Licencia Apache 2.0 heredada de Mistral-Small-3.2-24B-Instruct-2506: permite uso comercial, pero el autor advierte de que el modelo es un finetune no oficial de la base.
- No es un modelo "thinking": no dispone de modo de razonamiento extendido (Dualuse Accuracy 45,4 %).
- El recuento de parametros del alcance de Hugging Face aparece sin verificar; este modelo tiene 24B densos segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spellbreak/Cydonia-24B-v4.3-uncensored
- Modelo base (finetune): https://huggingface.co/TheDrummer/Cydonia-24B-v4.3
- Modelo origen de la familia: `mistralai/Mistral-Small-3.2-24B-Instruct-2506`
- Adaptador LoRA incluido: carpeta `./lora` del propio repositorio
- Resultados de busqueda web: no se han encontrado enlaces relevantes; los resultados devueltos corresponden al videojuego Spellbreak (Steam, Wikipedia, Epic Games Store, itch.io) y no guardan relacion con el modelo.
