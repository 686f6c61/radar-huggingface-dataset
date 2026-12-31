# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen
SMOLM2Prover-GGUF es la version cuantizada en formato GGUF del modelo SMOLM2Prover, un ajuste fino (SFT) orientado a generacion de demostraciones formales y razonamiento de cadena de pensamiento (CoT) sobre matematicas, calculo y logica. Lo publica el usuario reaperdoesntknow, bajo el paraguas de Convergent Intelligence LLC: Research Division, y parte del modelo base prithivMLmods/SmolLM2-CoT-360M, a su vez derivado de la familia SmolLM2.

El modelo resuelve el problema de ejecutar tareas de razonamiento simbolico y demostracion matematica en hardware muy limitado: con 361,8 millones de parametros, arquitectura LlamaForCausalLM y una ventana de contexto de 8192 tokens, cabe en CPU y en cualquier GPU consumer. La publicacion en GGUF (F16 y Q4_K_M) permite desplegarlo directamente con llama.cpp, Ollama o LM Studio, sin necesidad de infraestructura de inferencia dedicada.

Su relevancia actual reside en dos factores: por un lado, la popularizacion de modelos pequenos especializados tras los flujos de investigacion sobre test-time compute y cadenas de razonamiento; por otro, la disponibilidad de la version cuantizada Q4_K_M (258 MB), que reduce el peso un 63 % respecto al F16 y facilita su integracion en entornos locales y pipelines automatizados. La licencia Apache 2.0 del modelo base permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 361.821.120 (361,8 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 (sin cuantizar) y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo original) |

Datos arquitectonicos adicionales de la model card: dimension de embedding 960, 32 capas, 15 cabezas de atencion query y 5 de KV (GQA), modelo base prithivMLmods/SmolLM2-CoT-360M, formato de cuantizacion Q4_K_M a 5,94 bits por peso (BPW) con fallback Q5_0 para tensores no divisibles por 256 y Q6_K/Q8_0 en algunas capas criticas.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura LlamaForCausalLM, un transformer decoder-only con atencion Grouped-Query Attention (GQA) y 32 capas. Es un ajuste supervisado (SFT) realizado con TRL sobre el checkpoint prithivMLmods/SmolLM2-CoT-360M, que ya incorpora capacidades de cadena de pensamiento; la model card lo enmarca dentro de una linea de ajuste fino orientada a "proof", "cot", "calculus" y "logic".

El dataset de entrenamiento declarado es AI-MO/NuminaMath-1.5, un corpus matematico con abundantes problemas resueltos paso a paso. La etiqueta language es solely en. No se informan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplico RLHF o DPO adicional sobre el SFT. El autor enmarca el desarrollo dentro de su marco teorico "Discrepancy Calculus" (DISC), con conceptos como "Discrepancy Operator", "Jump Sets" y "Ghost Imprinting"; se trata de descripciones conceptuales del autor sin datos cuantitativos de entrenamiento publicados.

## Capacidades
- Generacion de texto en ingles con modo de cadena de pensamiento (etiquetas think) orientada a razonamiento.
- Resolucion de problemas de matematicas, calculo y logica, con tendencia a producir justificaciones paso a paso.
- Generacion de demostraciones y argumentos estructurados ("proof").
- Soporte de conversacion multi-turno basica en idioma ingles.
- Formato GGUF compatible con runtimes de inferencia locales (llama.cpp, Ollama, LM Studio).
- No se documentan en la model card: capacidad de vision, audio, tool calling, function calling, agentes multi-paso ni multilingue mas alla del ingles.

## Casos de uso
- Tutoria matematica offline en local: el modelo puede generar explicaciones paso a paso para problemas de calculo y logica en una maquina sin GPU dedicada, con los 8192 tokens de contexto para mantener el enunciado y varios intentos.
- Generacion de borradores de demostraciones: uso en entornos docentes o de investigacion para obtener esquemas iniciales de demostracion que un humano revise despues, por su entrenamiento sobre NuminaMath-1.5 y sus etiquetas de proof/cot.
- Preprocesado de ejercicios en pipelines educativos: integracion con llama.cpp en un script que lee los problemas de un repositorio y produce soluciones preliminares; el tamano de 258 MB en Q4_K_M lo hace viable en lotes sobre CPU.
- Validacion de razonamiento como paso de filtrado: usar el modelo para generar justificaciones y filtrar problemas mal formados antes de pasarlos a modelos mayores, aprovechando su bajo coste de inferencia.
- Prototipado rapido de agentes de razonamiento: en entornos de desarrollo, usar Ollama con un Modelfile para probar prompts de cadena de pensamiento antes de migrar al modelo mayor.
- Documentacion tecnica asistida: con prompts bien acotados, generar resumenes de pasos matematicos o reformulacion de enunciados en ingles; util en herramientas de estudio o generacion de apuntes.
- Experimentos reproducibles sobre modelos pequenos: al estar disponible F16 y Q4_K_M con metadatos completos, sirve como banco de pruebas para estudiar cuantizacion y calidad de CoT en modelos de menos de 400 M de parametros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas con MMLU, HumanEval, GSM8K ni evaluaciones equivalentes para SMOLM2Prover ni para su version GGUF.

## Requisitos de hardware
- VRAM estimada: del orden de 0,3 a 0,5 GB para el Q4_K_M (258 MB) y 0,7 a 1,0 GB para el F16 (692 MB), considerando peso y overhead de contexto.
- Cabe en cualquier GPU consumer actual (RTX 3060, RTX 4090, e incluso iGPU y Raspberry Pi 5 con llama.cpp); tambien en CPU pura a velocidades razonables dado el tamano.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (via Modelfile), LM Studio, o cualquier runtime compatible con GGUF; el modelo original en safetensors se puede cargar con transformers.
- Latencia y throughput: no se publican mediciones en la model card; con 361,8 M de parametros y Q4_K_M, el throughput tipico en CPU moderna es del orden de decenas de tokens por segundo, aunque el valor exacto depende del hardware y de la longitud del contexto.
- RAM: 2-4 GB suele bastar para Q4_K_M con 8192 tokens de contexto en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SMOLM2Prover-GGUF (este) | 361,8 M | 8192 | Apache 2.0 | GGUF |
| prithivMLmods/SmolLM2-CoT-360M (base) | ~361 M | hasta 8192 | Apache 2.0 | safetensors |
| Qwen2.5-0.5B-Instruct | ~494 M | 32 768 | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct | ~1,24 B | 131 072 | Llama 3.2 Community License | safetensors, GGUF |
| SmolLM2-360M-Instruct (original) | ~362 M | 8192 | Apache 2.0 | safetensors, GGUF |

La comparativa no incluye datos de rendimiento porque no hay benchmarks publicados; la diferencia de contexto y licencia son los datos objetivos disponibles. El modelo base es de la misma familia que SmolLM2-360M-Instruct, pero la especializacion en proof/math y la cuantizacion GGUF son los aportes propios de esta ficha.

## Limitaciones y advertencias
- Idioma: solo ingles; no hay datos que respalden uso fiable en castellano ni en otros idiomas.
- Tamano: con 361,8 M de parametros, la capacidad de razonamiento complejo es limitada; las demostraciones deben verificarse antes de darlas por buenas.
- Alucinacion: en tareas matematicas y logicas es esperable que el modelo produzca cadenas plausibles pero incorrectas, especialmente en problemas largos o ambiguos.
- Sesgos: no hay evaluacion de sesgos en la model card; el dataset NuminaMath-1.5 tiene un dominio y una distribucion sesgados hacia problemas de competicion, no hacia matematicas aplicadas generales.
- Uso comercial: la licencia es Apache 2.0; hay que heredar tambien las condiciones del modelo base y del dataset original si se redistribuye.
- Mantenimiento: la model card es de un autor unico con un portfolio de 41-48 modelos pequenos; no hay garantia de soporte, correcciones ni futuras versiones.
- El marco teorico DISC y las etiquetas "symbioticai" o "convergentintel" son afirmaciones del autor sin validacion independiente en la informacion disponible.
- Las cuantizaciones disponibles son solo F16 y Q4_K_M; no hay Q8_0 ni Q5_K_M, lo que limita el ajuste fino calidad/tamano.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original (safetensors): https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Discrepancy Calculus (DOI): 10.57967/hf/8194 — https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Structure Over Scale (DOI): 10.57967/hf/8165 — https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- DualMind Methodology: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
