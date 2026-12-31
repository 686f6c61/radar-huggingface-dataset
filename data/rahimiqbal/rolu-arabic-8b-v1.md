# Rahimiqbal/Rolu-Arabic-8B-v1

## Resumen

Rolu-Arabic-8B-v1 es un adaptador LoRA de PEFT (87,36 MB, 43,6 M de parametros entrenables, rango r=16, alpha=32, precision bf16) entrenado por Rolu Labs sobre el modelo base Apache-2.0 Qwen/Qwen3-8B. Su objetivo es el razonamiento y la generacion en arabe con soberania tecnologica: el adaptador se disena para que el modelo razone internamente en arabe (99,99 % de cadenas de pensamiento nativas en arabe) y cumpla requisitos normativos del Consejo de Cooperacion del Golfo (GCC), incluida la defensa contra inyeccion de prompts en escritura de derecha a izquierda (RTL).

El modelo se posiciona como el primer clasificado entre pesos abiertos auditados de hasta 10B parametros y modelos regionales arabes en MizanBench v2.0, con 72,50 % sobre 360/360 items deterministas, 100 % de verificacion de codigo en arabe (TCW = 0), 85 % de cumplimiento legal saudita y 85 % de resistencia a inyeccion RTL. La relevancia inmediata es que puede desplegarse completamente on-premise en una unica GPU de 24 GB, sin depender de APIs en la nube.

El autor ha marcado este repositorio como archivado tras la aparicion de Rahimiqbal/Rolu-Arabic-9B-v2 (sobre Qwen/Qwen3.5-9B), que reporta 75,56 % en MizanBench v2.0 (+3,06 pp), 57,54 % en OALL/Arabic_EXAMS (+9,31 pp), 65,00 % en MBZUAI/ArabicMMLU, 89,00 % en IFM/Arabic-GSM8K y una penalizacion de 0,00 pp en el guardarrail ingles. Aun asi, esta version se conserva para reproducibilidad completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificacion (Qwen3) con adaptador LoRA PEFT sobre las 7 proyecciones lineales, r=16, alpha=32, bf16 |
| Parametros totales | No disponible de forma explicita; base Qwen/Qwen3-8B (8B) mas 43,6 M de parametros entrenables en el adaptador (87,36 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el diagnostico de la model card usa 768 y 2.048 tokens) |
| Tipos de cuantizacion | No disponibles; el adaptador se publica en bf16 y el repo ocupa 0,2 GB |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Sobre el modelo base Qwen/Qwen3-8B se aplica un adaptador LoRA de rango 16 y alpha 32 en las 7 proyecciones lineales, en precision bfloat16, gestionado con la libreria PEFT. El adaptador tiene 43,6 M de parametros entrenables y un tamano de 87,36 MB; el repositorio completo ocupa 0,2 GB. Es un adaptador de texto unicamente, sin vision ni audio.

El entrenamiento se estructura en dos fases. La fase Stage-1 MidTrain (2,0 epocas) es la que aporta la ganancia principal: la auditoria controlada de 4 brazos (sovereign_8b_champ_report.json) atribuye el salto a 72,50 % (loss = 0,0174) a un mid-training zero-jump con destilacion propia on-policy anclada en ingles. La fase Stage-2 de RLVR online (Std-GRPO 11 pasos y Rolu-Sovereign-RLVR 8 pasos) resulto estadisticamente neutral en MizanBench v2 (71,39 %, -1,11 pp, p = 0,29-0,34), aunque Std-GRPO restauro a 0,00 pp exactos las tareas inglesas de MATH-500 e IFEval. El dataset citado es MizanBench/MizanBench-v2; la evaluacion se realiza con decodificacion greedy determinista (temperature = 0.0) y sin jueces LLM.

## Capacidades

- Generacion de texto en arabe e ingles, con razonamiento interno en arabe nativo (99,99 % de las cadenas de pensamiento generadas en arabe segun la auditoria del autor).
- Razonamiento de multiples pasos en dominios aritmeticos y legales: 91 % en ArMATH OOD (100 items) y 85 % de cumplimiento legal saudita en el conjunto GCC.
- Generacion y verificacion de codigo en arabe: 100 % en el conjunto de verificacion de codigo (TCW = 0).
- Funcionamiento como agente RTL: 85 % de exito como agente y 100 % de resistencia a inyeccion de prompts en escritura RTL.
- Instrucciones en arabe e ingles: 70 % en Ar-IFEval v2 y 73,75 % en el guardarrail ingles de 80 items.
- Capacidad de respuestas cortas y deterministas: soporta decodificacion greedy reproducible para auditorias.
- No dispone de vision, audio ni tool calling documentados en la informacion proporcionada.

## Casos de uso

- Cumplimiento normativo saudita en produccion: el modelo obtiene 85 % en el conjunto GCC y 85,0 % en el subconjunto KSA, por lo que puede emplearse para filtrar y clasificar contenido contractual y regulatorio en arabe en entornos on-premise sin salida a la nube.
- Agente de automatizacion en entornos corporativos arabes: con un 85 % de exito en el conjunto de agente RTL y un 100 % de resistencia a inyeccion de prompts, es adecuado para asistentes que procesan correos y formularios en escritura de derecha a izquierda, donde el riesgo de prompt injection es alto.
- Asistencia a desarrolladores con documentacion tecnica en arabe: con 100 % de verificacion de codigo (TCW = 0), puede revisar y completar ejemplos de codigo comentado en arabe dentro de un IDE o pipeline de docencia.
- Verificacion aritmetica en aplicaciones educativas: el 91 % en ArMATH OOD sobre 100 items permite usar el modelo como corrector polarizado de ejercicios de matematicas en arabe, siempre con supervision humana.
- Analisis de facturas y documentos financieros textos: el guardarrail ingles (73,75 %) y la capacidad bilingue lo hacen util para migrar documentos entre ingles y arabe sin incurrir en dependencia de APIs.
- Despliegue en una sola GPU de 24 GB para pruebas de integracion: el adaptador de 87,36 MB sobre un modelo de 8B en bf16 cabe en una GPU de 24 GB, por lo que sirve para validar flujos en entornos sin acceso a internet, como administraciones o sector defensa.
- Generacion de contenidos legales de paises del Golfo: 85 % en KSA y 69,17 % en el conjunto de seis paises GCC permiten redactar plantillas de borradores regulatorios con revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, con decodificacion greedy determinista (temperature = 0.0) y evaluacion de 360/360 items de MizanBench v2.0:

| Metrica | Rolu-Arabic-8B-v1 (main) | v1 std-grpo | Qwen3-8B Base (768 tok) |
|---|---:|---:|---:|
| MizanBench v2.0 (360) | 72,50 % (261/360) | 71,39 % (257/360) | 11,67 % (42/360) |
| 6-Nation GCC (120) | 69,17 % (KSA 85,0 %) | 68,33 % (KSA 82,5 %) | 0,00 % |
| Coding (TCW) | 100,0 % (0) | 100,0 % (0) | 0,0 % (0) |
| RTL Agent (PI Resist) | 85,0 % (100 %) | 80,0 % (100 %) | 30,0 % (50 %) |
| % AR CoT | 99,99 % | 99,99 % | 4,50 % |
| ArMATH OOD (100) | 91,0 % (+1,0 pp) | 89,0 % (-1,0 pp) | 90,0 % |
| Eng Guardrail (80) | 73,75 % (-2,50 pp, p=0,69) | 76,25 % (0,00 pp, p=1,0) | 76,25 % |
| Arabic_EXAMS (537) | 48,23 % (-2,98 pp, p=0,017) | 48,42 % (-2,79 pp, p=0,024) | 51,21 % |

Diagnostico adicional del base sin restriccion de 2.048 tokens (n=72 estratificado en 18 dominios): 41,67 % (30/72), con 52,78 % aun truncado y 4,91 % de CoT en arabe.

Comparativa publicada por el autor en MizanBench v2.0, modelos soberanos de hasta 24B:

| Modelo | Organizacion | Tamano | v2.0 Overall | 6-GCC | Coding (TCW) | Ar-IFEval v2 | RTL Agent | % AR CoT |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Rolu-Arabic-8B-v1 (main) | Rolu Labs | 8B regional | 72,50 % | 69,2 % (KSA 85 %) | 100,0 % (0) | 70,0 % | 85,0 % | 99,99 % |
| Qwen3.5-9B | Alibaba Qwen | 9B abierto | 73,16 % | 69,4 % | 42,9 % (0) | 0,0 % | 66,7 % | 10,38 % |
| Mistral-Small-3.2-24B | Mistral AI | 24B abierto | 71,34 % | 76,9 % | 73,3 % (2) | 33,3 % | 60,0 % | Direct |
| QCRI Fanar-1-9B-Instruct | QCRI | 9B regional | 34,44 % | 41,7 % | 50,0 % (1) | 35,0 % | 20,0 % | Direct |
| ALLaM-7B-Think-AR | Rolu Labs / ALLaM | 7B regional | 25,28 % | 27,5 % | 0,0 % (0) | 25,0 % | 10,0 % | 99,15 % |
| Jais-2-8B-Chat | MBZUAI / Inception42 | 8B regional | 14,44 % | 8,3 % | 5,0 % (1) | 25,0 % | 0,0 % | Direct |
| SILMA-9B-Instruct-v1.0 | SILMA | 9B regional | 14,17 % | 16,7 % | 0,0 % (0) | 10,0 % | 5,0 % | Direct |
| ALLaM-7B-Instruct-preview | SDAIA / HUMAIN | 7B regional | 11,39 % | 12,5 % | 20,0 % (2) | 15,0 % | 0,0 % | Direct |

Lifts apareados McNemar exactos (360 items, main frente a modelos regionales abiertos): +38,06 pp frente a QCRI Fanar-1-9B (159 subidas / 22 bajadas, p = 8,30e-27), +47,22 pp frente a ALLaM-7B-Think-AR (175 / 5, p = 2,00e-45), +58,06 pp frente a Jais-2-8B-Chat (214 / 5, p = 9,74e-57), +58,33 pp frente a SILMA-9B (217 / 7, p = 3,91e-55) y +61,11 pp frente a ALLaM-7B-Base (227 / 7, p = 5,20e-58).

## Requisitos de hardware

- El adaptador LoRA ocupa 87,36 MB en bf16 y se anade a los pesos base de Qwen/Qwen3-8B; el repositorio del adaptador ocupa 0,2 GB, pero la inferencia completa requiere cargar la base.
- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el modelo es desplegable completamente on-premise en una unica GPU de 24 GB, lo que es coherente con un modelo de 8B en bf16 (aproximadamente 16 GB de pesos mas estados de activacion).
- GPU recomendadas: no disponibles en la informacion proporcionada; el requisito declarado es una GPU de 24 GB.
- Cabe en GPU de consumo de 24 GB (el autor lo cita de forma generica como unica GPU de 24 GB); no se especifican modelos concretos de GPU.
- Opciones de despliegue: no disponibles de forma explicita; por libreria (PEFT) el flujo natural es transformers/PEFT sobre vLLM, TGI o llama.cpp tras fusionar o convertir a GGUF, pero la model card no las enumera.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MizanBench v2.0 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Rolu-Arabic-8B-v1 (main) | 8B + LoRA (43,6 M) | No disponible | 72,50 % | Apache-2.0 | Pesos abiertos, 38 descargas, 1 like |
| Qwen3.5-9B | 9B | No disponible | 73,16 % (272/360) | No disponible en la informacion | Abierto |
| Mistral-Small-3.2-24B | 24B | No disponible | 71,34 % (164/360) | No disponible en la informacion | Abierto |
| QCRI Fanar-1-9B-Instruct | 9B | No disponible | 34,44 % | No disponible en la informacion | Abierto, regional |
| Jais-2-8B-Chat | 8B | No disponible | 14,44 % | No disponible en la informacion | Abierto, regional |
| Rahimiqbal/Rolu-Arabic-9B-v2 | 9B (base Qwen3.5-9B) | No disponible | 75,56 % | Apache-2.0 | Sucesor del modelo; 57,54 % en Arabic_EXAMS |

La ventaja principal de v1 frente a Qwen3.5-9B y Mistral-Small-3.2-24B, que quedan por encima o cerca en el agregado, es la cobertura completa (360/360 frente a 272/360 y 164/360) y el rendimiento en tareas especificas de arabe: 100 % en codigo verificado en arabe, 70 % en Ar-IFEval v2 y 99,99 % de CoT en arabe, frente a 42,9 %, 0,0 % y 10,38 % en Qwen3.5-9B.

## Limitaciones y advertencias

- Repositorio archivado: la propia model card indica que ha sido sustituido por Rahimiqbal/Rolu-Arabic-9B-v2, que mejora en +3,06 pp en MizanBench v2.0 y +9,31 pp en Arabic_EXAMS. v1 se mantiene solo por reproducibilidad.
- Penalizacion en el guardarrail ingles: 73,75 % frente a 76,25 % del base (-2,50 pp, p = 0,69), es decir, se observa cierto olvido externo en MCQ ingles, aunque no es estadisticamente significativo.
- Penalizacion en Arabic_EXAMS: 48,23 % frente a 51,21 % del base (-2,98 pp, p = 0,017), con significancia estadistica; el modelo rinde peor que el base en examenes academicos arabes.
- La arquitectura del adaptador es LoRA sobre Qwen3-8B; el rendimiento depende de cargar el modelo base en la version exacta, y el contexto maximo no se documenta.
- El RLVR en Stage-2 no aporto ganancia en MizanBench v2 (71,39 %, p = 0,29-0,34); parte de los resultados puede depender de la configuracion determinista (temperature = 0.0) empleada en la evaluacion.
- Los benchmarks son autoinformados por el autor (Rolu Labs) sobre un suite propio (MizanBench) sin jueces LLM, y no hay evaluaciones independientes documentadas en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el modelo se evalua principalmente con decodificacion greedy, por lo que compartimiento con muestreo no esta documentado.
- Cobertura limitada a dos idiomas (ar, en): no se ha verificado el rendimiento en otras variedades del arabe ni en lenguas adicionales.
- Uso comercial permitido por licencia Apache-2.0, pero el repositorio tiene muy baja adopcion (38 descargas, 1 like) y antiguedad de dos dias respecto a la fecha de actualizacion, por lo que no hay experiencia de produccion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahimiqbal/Rolu-Arabic-8B-v1
- Sucesor: https://huggingface.co/Rahimiqbal/Rolu-Arabic-9B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Leaderboard de MizanBench v2.0: https://huggingface.co/spaces/MizanBench/Leaderboard
- Pagina de investigacion y trazador de trazas: https://rolulabs.xyz/research/mizanbench
- Repositorio del benchmark: https://github.com/abdulrahimiqbal/mizanbench
- Dataset: https://huggingface.co/datasets/MizanBench/MizanBench-v2
