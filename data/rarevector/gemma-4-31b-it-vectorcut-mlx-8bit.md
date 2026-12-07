# rarevector/gemma-4-31B-it-VectorCut-MLX-8bit

## Resumen

gemma-4-31B-it-VectorCut-MLX-8bit es una cuantizacion en 8 bits del checkpoint multimodal Gemma 4 31B instruction-tuned, publicada por Rare Vector Labs (usuario rarevector) para su ejecucion nativa en Apple Silicon mediante la libreria MLX. El modelo parte del maestro BF16 del mismo autor, sobre el que se ha aplicado la tecnica propietaria "VectorCut": una ablacion quirurgica de 33 interruptores de rechazo (99 tensores gated-MLP) que elimina los disparadores de negativa del modelo sin tocar atencion, layer norms, embeddings ni el codificador visual. El resultado es un modelo de 31.742.607.472 parametros (arquitectura densa, no MoE) que conserva el modo de razonamiento incorporado y una ventana de contexto de 256K tokens.

La relevancia de esta ficha esta en que demuestra un enfoque de "uncensoring" con dano colateral minimo: segun la model card, 1.089 de 1.188 tensores permanecen identicos bit a bit al modelo original antes de la cuantizacion, y las 356 matrices del codificador visual se mantienen en BF16 sin cuantizar. Ademas, el checkpoint incluye un cabezal borrador de Multi-Token Prediction (MTP) ya fusionado, lo que habilita decodificacion especulativa nativa en oMLX sin descargar un modelo asistente aparte.

El lanzamiento se enmarca en una familia de cuatro variantes (BF16 maestro, MLX 8-bit, 6-bit y 4-bit) y esta pensado para desarrolladores que trabajan en estaciones Apple Silicon y necesitan un modelo multimodal de gran contexto con licencia Apache 2.0. No obstante, conviene tratar con cautela las afirmaciones de "inteligencia intacta" del autor: son mediciones propias, con muestras limitadas y sin replicacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con cabezal MTP fusionado para decodificacion especulativa |
| Parametros totales | 31.742.607.472 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 8 bits (esquema `oQ8e-mtp` calibrado con iMatrix); vision en BF16; familia con variantes 6-bit y 4-bit |
| Idiomas soportados | 35+ idiomas declarados (en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sv, da, fi, no, tr, ar, he, hi, bn, ta, te, ur, vi, th, id, ms, zh, ja, ko, el, ro, hu, bg, fa, sw, tl); preentrenado en 140+ |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 31B parametros con codificador visual integrado (pipeline image-text-to-text) y modo de pensamiento (thinking mode) incorporado, heredado de Gemma 4. La ventana de contexto es de 256K tokens. Sobre el maestro BF16, el autor aplico la ablacion VectorCut: en lugar de intervenir el residual stream global como en las ablaciones convencionales, se modificaron unicamente 33 "interruptores de rechazo" correspondientes a 99 tensores de proyecciones gated-MLP. La model card afirma que 1.089 de 1.188 tensores quedaron identicos bit a bit al original, verificado mediante checksum SHA-256 por tensor, y que las 356 matrices del codificador visual se mantuvieron en BF16.

Tras la ablacion se aplico cuantizacion `oQ8e-mtp` calibrada con iMatrix y se fusiono un cabezal borrador MTP para decodificacion especulativa en oMLX. No se realizaron fine-tunes, ni merges de pesos, ni modificaciones con datos sinteticos, segun el autor. No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO en el Gemma 4 original.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activable.
- Comprension de imagenes y texto combinados (image-text-to-text): descripcion, VQA y razonamiento visual.
- Razonamiento matematico y resolucion de problemas tipo GSM8K, con resultados cercanos al baseline sin ablacion.
- Seguimiento de instrucciones complejas (IFEval) con formato y restricciones verificables.
- Capacidades multilingues en 35+ idiomas declarados, con preentrenamiento en 140+.
- Contexto largo de 256K tokens para documentos extensos, codebases o conversaciones prolongadas.
- Decodificacion especulativa nativa gracias al cabezal MTP fusionado (en oMLX).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento visual en local: analisis de capturas, diagramas o documentos escaneados en un Mac Studio, aprovechando que el codificador visual permanece en BF16 y no ha sufrido cuantizacion.
- Asistente de documentacion tecnica con contexto largo: ingestión de repositorios o manuales de hasta 256K tokens para responder preguntas con trazabilidad, sin salir del hardware local.
- Generacion creativa sin bloqueos: escritura de ficcion, worldbuilding y guiones donde los rechazos del modelo base interrumpen el flujo; el autor reporta preservacion de IFEval con tres empates exactos frente al baseline.
- Procesamiento multilingue en produccion: traduccion, resumen y atencion al cliente en los 35+ idiomas declarados, con especial utilidad en mercados europeos y asiaticos.
- Razonamiento matematico asistido: resolucion de problemas tipo GSM8K con cadena de pensamiento, adecuado para tutoria o verificacion de calculos, dado el 96,66% de exact-match reportado.
- Prototipado de agentes multimodales en Apple Silicon: uso del cabezal MTP para reducir latencia en bucles de agente que requieren muchas llamadas cortas al modelo.
- Investigacion sobre alineacion y rechazos: estudio comparativo del comportamiento del modelo con y sin ablacion, gracias a la disponibilidad del maestro BF16 y las variantes 6-bit y 4-bit.

## Benchmarks y rendimiento

Resultados publicados por el autor con `lm_eval` v0.4.13, temperatura 0.0, sobre 1.860 muestras, comparando la variante VectorCut 8-bit (`oQ8e-mtp`) con Gemma 4 31B 8-bit sin modificar:

| Tarea | Metrica | VectorCut 8-bit | Baseline 8-bit | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot (n=1.319) | exact_match, strict-match | 96,66% | 96,74% | -0,08 pp |
| gsm8k_cot (n=1.319) | exact_match, flexible-extract | 96,44% | 96,51% | -0,08 pp |
| ifeval (n=541) | inst_level_loose_acc | 94,60% | 94,72% | -0,12 pp |
| ifeval (n=541) | inst_level_strict_acc | 93,05% | 93,05% | Empate |
| ifeval (n=541) | prompt_level_loose_acc | 92,24% | 92,24% | Empate |
| ifeval (n=541) | prompt_level_strict_acc | 90,02% | 90,02% | Empate |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks estandar, ni comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 34,7 GB en 8 bits; se recomienda disponer de al menos 40-48 GB de memoria unificada para margen de contexto y cache KV.
- GPU recomendadas: Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64 GB o mas). El modelo esta empaquetado para MLX, por lo que no es directamente ejecutable en CUDA sin conversion.
- Cabe en GPU consumer: si, en configuraciones Apple Silicon con 48 GB o mas; las variantes 6-bit y 4-bit de la familia reducen el requisito para equipos con 32-36 GB.
- Opciones de despliegue: oMLX (recomendado por el autor, con decodificacion especulativa via MTP), MLX nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo indica que el cabezal MTP acelera la decodificacion especulativa en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-VectorCut-MLX-8bit | 31,7B | 256K | Apache 2.0 | Hugging Face (MLX) | Ablacion quirurgica, vision BF16, MTP incluido |
| Gemma 4 31B IT (upstream) | 31B | 256K | Gemma Terms | Google / Hugging Face | Modelo base con rechazos intactos; licencia distinta a Apache 2.0 |
| Variantes abliterated convencionales de 31B | ~31B | Variable | Segun autor | Hugging Face | Ablacion global del residual stream; mayor riesgo de degradacion en atencion y vision |
| rarevector/gemma-4-31B-it-VectorCut-MLX-4bit | 31,7B | 256K | Apache 2.0 | Hugging Face (MLX) | Misma ablacion, cuantizacion mas agresiva; menor huella de memoria |

No se dispone de comparaciones con modelos de terceros de tamano equivalente (p. ej. Llama o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion de rechazos elimina los disparadores de negativa del modelo: puede generar contenido que el Gemma 4 original rechazaria. El despliegue en produccion requiere filtros externos y politicas de uso.
- Los benchmarks de preservacion son mediciones del propio autor, con 1.860 muestras y sin replicacion independiente; los deltas de 0,08-0,12 pp deben interpretarse con cautela.
- El modelo esta empaquetado para MLX y Apple Silicon; no es portable directamente a CUDA sin conversion adicional.
- La cuantizacion en 8 bits introduce degradacion respecto al maestro BF16, aunque el autor la reporta como minima.
- Riesgo de alucinacion inherente a modelos de 31B, especialmente en contextos largos de 256K donde la atencion se diluye.
- La model card no documenta sesgos especificos ni evaluaciones de seguridad tras la ablacion.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma 4; conviene verificar la compatibilidad de los terminos de uso de Google para el modelo base antes de un uso comercial.
- Soporte de tool calling y comportamiento agentico no confirmados explicitamente en la informacion disponible.
- El repositorio tiene muy pocas descargas (54) y cero likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rarevector/gemma-4-31B-it-VectorCut-MLX-8bit
- Modelo base BF16: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-BF16
- Variante MLX 6-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-4bit
- Perfil del autor: https://huggingface.co/RareVector
- Apoyo al proyecto: https://ko-fi.com/rarevector
