# Rahimiqbal/Rolu-Arabic-9B-v2

## Resumen

Rolu-Arabic-9B-v2 es un adaptador LoRA de PEFT en `bfloat16` entrenado por Rolu Labs sobre el modelo base Qwen/Qwen3.5-9B. Su objetivo es mejorar el razonamiento y las capacidades en arabe de un modelo de ~9B sin degradar el conocimiento general del modelo base ni sus capacidades en ingles. El adaptador contiene 58,2 millones de parametros entrenables (rango r=32, alpha=64) sobre las 7 proyecciones lineales de texto, con un peso de 111,03 MB dentro de un repositorio de 0,5 GB.

El punto fuerte declarado por el autor es su rendimiento en MizanBench v2.0 (75,56%, +33,06 puntos sobre el base, p=4,02e-23 con McNemar exacto), una evaluacion determinista de 360 items orientada a razonamiento en arabe para el contexto del Golfo (GCC), junto con un razonamiento nativo en arabe dentro de etiquetas think (99,98% de caracteres arabigos de media), codigo en arabe verificado al 95% y defensa frente a inyeccion de prompts en direccion RTL. Ademas se publican tres ramas (main, soup-a094 y stage1-warm) con distintos compromisos entre rendimiento y estabilidad.

Es relevante ahora porque propone un enfoque de RLVR con GRPO anclado en KL y replay on-policy en arabe e ingles que evita el "impuesto de olvido" observado en la version anterior Rolu-Arabic-8B-v1 (que perdia 15,75 puntos en ArabicMMLU), y porque publica recibos de auditoria de contaminacion (0 solapamientos exactos SHA-256 ni de 13-gramas en los 9 conjuntos de evaluacion reservados). La licencia Apache-2.0 y su naturaleza de adaptador facilitan su integracion sobre el base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B) con adaptador PEFT LoRA sobre las 7 proyecciones lineales de texto |
| Parametros totales | ~9B en el modelo base; adaptador con 58,2M parametros entrenables (repo de 0,5 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se publica en bfloat16) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 111,03 MB) |

## Arquitectura y entrenamiento

Rolu-Arabic-9B-v2 no es un modelo completo sino un adaptador LoRA en `bfloat16` (r=32, alpha=64) aplicado sobre Qwen/Qwen3.5-9B. El entrenamiento declarado combina una etapa previa de SFT tibio ("Lever 2 4-Pillar Warm SFT", 1,34 epocas, loss 0,0683) seguida de 56 pasos de RLVR online con DAPO-KL-GRPO (alpha=1,00), con seleccion de hiperparametros sin usar los conjuntos de test. La rama `soup-a094` anade un Gibbs Cold (H-013) y un H-001 Soup con alpha*=0,94 horneado en `lora_B`; la rama `stage1-warm` corresponde al estado previo al RLVR.

Los datos de entrenamiento y evaluacion citados incluyen MizanBench/MizanBench-v2, oddadmix/arabic-math-reasoning-synth, arbml/CIDAR y CohereLabs/aya_dataset. El autor declara un proceso de RLVR con anclaje en KL y replay on-policy en arabe e ingles para preservar la linea base de conocimiento, y aporta un recibo JSON de fuga de datos (`stage_b2_rlvr_leakage_receipt.json`) con 0 solapamientos exactos SHA-256 o de 13-gramas en los 9 splits reservados. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los repositorios enumerados.

## Capacidades

- Generacion de texto y razonamiento en arabe e ingles.
- Razonamiento nativo en arabe dentro de etiquetas think: el autor reporta un 100,0% de salidas con al menos un 95% de caracteres arabigos (media 99,98%).
- Razonamiento matematico multi-paso ("Qudrat multi-step" al 100,0% segun el autor) y resolucion de problemas tipo GSM8K en arabe.
- Generacion y verificacion de codigo en arabe documentada al 95,0% con TCW=1 (100,0% con TCW=0 en la rama `soup-a094`).
- Defensa frente a inyeccion de prompts en contexto RTL (100,0% declarado) y ApprovalGate al 95,0%.
- Evaluacion en conocimiento general arabe (ArabicMMLU 65,00%, Arabic EXAMS 57,54%) y en materias de contexto GCC via MizanBench v2.
- Capacidades generales heredadas del base Qwen/Qwen3.5-9B (no detalladas en la informacion disponible).
- La informacion disponible no confirma soporte explicito de tool calling, function calling, modo agente o multimodalidad.

## Casos de uso

- Razonamiento en arabe para banca y finanzas del Golfo: el modelo responde en arabe nativo con trazas de razonamiento y se evalua sobre MizanBench v2 (75,56%), un benchmark orientado a tareas del contexto GCC; encaja en asistentes internos que deben justificar calculos en arabe.
- Tutoria educativa en arabe (Qudrat y examenes): con resultado declarado del 100,0% en Qudrat multi-step y 57,54% en OALL/Arabic_EXAMS, sirve para generar explicaciones paso a paso para preparacion de examenes de acceso en la region.
- Code assistant en entornos arabigos: la generacion de codigo en arabe verificada al 95-100% y su capacidad de reproducir el razonamiento en arabe lo hacen adecuado para asistentes de programacion que documenten en ese idioma, desplegado como adaptador sobre Qwen/Qwen3.5-9B.
- Defensa frente a inyeccion de prompts en aplicaciones con texto en direccion RTL: el modelo declara 100,0% de bloqueo de inyeccion RTL, por lo que puede usarse como capa de clasificacion o filtro previo en pipelines de atencion al cliente donde los ataques llegan en arabe mezclado con caracteres de control bidi.
- Atencion al cliente multilingue (arabe/ingles): al soportar ambos idiomas y mantener 52,50% en el "English Guardrail" sin degradacion respecto al base, permite un mismo asistente para usuarios araboparlantes y angloparlantes.
- Evaluacion reproducible de RLVR y research en modelos arabes: al publicar tres ramas (main, soup-a094, stage1-warm) y recibos de contaminacion, el repo sirve como base para ablaciones controladas de GRPO/KL y DAPO en investigacion academica o industrial.
- Integracion sobre un base afinado por el cliente: al ser un adaptador LoRA de 111 MB en safetensors, un equipo puede fusionarlo o cargarlo sobre su despliegue de Qwen/Qwen3.5-9B sin reentrenar el modelo completo, reduciendo el coste de almacenamiento y despliegue.

## Benchmarks y rendimiento

| Suite (n) | QCRI/Fanar-1-9B | Rolu-Arabic-8B-v1 | Qwen/Qwen3.5-9B Base | Rolu-Arabic-9B-v2 (main) | Rolu-Arabic-9B-v2 (soup-a094) |
|---|---:|---:|---:|---:|---:|
| OALL/Arabic_EXAMS (537) | 53,63% | 48,23% | 57,17% | 57,54% | 57,17% |
| MBZUAI/ArabicMMLU (400) | 59,25% | -15,75 pp vs base | 64,75% | 65,00% | 65,25% |
| IFM/Arabic-GSM8K (200) | 77,50% | 68,00% | 88,00% | 89,00% | 89,50% |
| khalidalt/arMath (100) | 85,00% | 91,00% | 94,00% | 91,00% | 92,00% |
| MizanBench v2.0 (360) | 34,44% | 72,50% | 42,50% | 75,56% | 73,89% |
| English Guardrail (80) | 53,75% | 76,25% | 52,50% | 52,50% | 51,25% |
| Media arabe externa (4 suites) | 68,85% | no disponible | 75,98% | 75,64% | 75,98% |
| Media arabe (5 suites) | 60,41% | no disponible | 69,28% | 75,62% | 75,56% |
| Compuesto 6 suites | 59,30% | no disponible | 66,49% | 71,77% | 71,51% |

Datos adicionales declarados por el autor:
- MizanBench v2.0: 75,56% (139W/20L frente al base, McNemar exacto p=4,02e-23) en `main`; 73,89% (136W/23L, p=1,02e-20) en `soup-a094`; 73,33% (p=6,84e-19) en `stage1-warm`.
- Sobre las cuatro suites arabes externas, el autor reconoce que el modelo queda estadisticamente empatado con el base (p >= 0,25 en las cuatro); la ventaja frente a Fanar-1-9B proviene de elegir Qwen3.5-9B como base y preservar su linea base de conocimiento.
- Las mejoras en MizanBench v2 son las unicas atribuibles directamente al proceso de RLVR, con 0,00 pp de degradacion en el English Guardrail.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del adaptador es de 111 MB, pero debe cargarse el base Qwen/Qwen3.5-9B (~9B parametros). Con el base en bf16 se necesitan aproximadamente 18-20 GB de VRAM solo para pesos; con cuantizacion de 8 bits, ~10-12 GB; con cuantizacion de 4 bits, ~6-8 GB. Estos valores son estimaciones basadas en el tamano del base; la informacion disponible no detalla cuantizaciones soportadas.
- GPU recomendadas: para bf16 completo, A100 40GB, H100, L40S o RTX 4090 24GB; para cuantizacion de 4 bits, GPU consumer como RTX 4070 Ti 12GB o RTX 4060 Ti 16GB.
- Cabe en GPU consumer: si, en bf16 sobre RTX 4090 (24 GB) y en versiones cuantizadas en GPUs de 8-16 GB, siempre que se aplique cuantizacion del base (la card no especifica metodos concretos).
- Opciones de despliegue: la informacion disponible no detalla vLLM, llama.cpp, Ollama ni TGI; al publicarse como adaptador PEFT/safetensors, deberia cargarse con la libreria `peft` sobre el base y luego fusionarse o servirse con frameworks que soporten LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rolu-Arabic-9B-v2 (main) | ~9B + LoRA (58,2M trainable) | no disponible | MizanBench v2 75,56%; EXAMS 57,54%; ArabicMMLU 65,00% | Apache-2.0 | HF: Rahimiqbal/Rolu-Arabic-9B-v2 |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | MizanBench v2 42,50%; EXAMS 57,17%; ArabicMMLU 64,75% | Apache-2.0 (heredada del base) | HF: Qwen/Qwen3.5-9B |
| QCRI/Fanar-1-9B-Instruct | ~9B | no disponible | MizanBench v2 34,44%; EXAMS 53,63%; ArabicMMLU 59,25% | no disponible | HF: QCRI/Fanar-1-9B |
| Rolu-Arabic-8B-v1 | ~8B | no disponible | MizanBench v2 72,50%; EXAMS 48,23%; ArabicMMLU -15,75 pp | no disponible | HF: por confirmar |

## Limitaciones y advertencias

- El autor reconoce que en las cuatro suites arabes externas (EXAMS, ArabicMMLU, IFM-GSM8K, arMath) el modelo esta estadisticamente empatado con el base Qwen/Qwen3.5-9B (p >= 0,25), por lo que la mejora directa del RLVR se limita al benchmark propio MizanBench v2. Quienes hagan uso intensivo de esas tareas no obtendran mejora significativa frente al base.
- En `khalidalt/arMath` el modelo rinde 3 puntos por debajo del base (91,00% vs 94,00%, no significativo), y en la rama `soup-a094` 2 puntos por debajo.
- La citada "Residual weak d..." en el apartado de divulgacion cientifica de la card aparece truncada, por lo que existen debilidades residuales no documentadas publicamente.
- El modelo no ha sido validado por terceros; todas las metricas proceden del autor y de sus propios scripts de evaluacion, aunque incluyen pruebas McNemar y recibos de contaminacion.
- Riesgo de alucinacion no cuantificado: no se publican datos de TruthfulQA ni evaluaciones de factualidad.
- Limitaciones de idioma: solo arabe e ingles documentados; no hay informacion sobre otros idiomas, dialectos arabes o rendimiento en bajo recurso.
- Licencia Apache-2.0 en el adaptador, lo que permite uso comercial, pero los terminos aplicables al modelo base Qwen/Qwen3.5-9B deben consultarse por separado.
- Al ser un adaptador LoRA, no es autonomo: requiere cargar el base Qwen/Qwen3.5-9B, anadiendo requisitos de VRAM y complejidad de despliegue.
- No se documentan longitudes de contexto ni cuantizaciones oficiales, por lo que no se garantiza el rendimiento con apps que exijan contextos largos o despliegues con cuantizacion agresiva.
- Las etiquetas de razonamiento se gestionan internamente en arabe; en pipelines que esperen etiquetas think en ingles o sin marcas, sera necesario post-procesar o configurar el prompt segun corresponda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de investigacion de Rolu Labs (MizanBench): https://rolulabs.xyz/research/mizanbench
- Repositorio MizanBench: https://github.com/abdulrahimiqbal/mizanbench
- Dataset MizanBench v2: https://huggingface.co/datasets/MizanBench/MizanBench-v2
- Dataset arabic-math-reasoning-synth: https://huggingface.co/datasets/oddadmix/arabic-math-reasoning-synth
- Dataset CIDAR: https://huggingface.co/datasets/arbml/CIDAR
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Modelo comparable Fanar-1-9B: https://huggingface.co/QCRI/Fanar-1-9B-Instruct
- Repositorio de auditoria de fuga de datos: `stage_b2_rlvr_leakage_receipt.json` incluido en el repositorio de Hugging Face del modelo
