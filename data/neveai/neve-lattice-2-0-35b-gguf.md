# NeveAI/Neve-Lattice-2.0-35B-GGUF

## Resumen

Neve-Lattice-2.0-35B-GGUF es la distribucion cuantizada en formato GGUF del modelo Neve Lattice 2.0, desarrollado por NeveAI a partir del modelo base Qwen/Qwen4-35B-A3B. Es un modelo multimodal de tipo image-text-to-text orientado a tareas complejas, programacion agentica, razonamiento cientifico y automatizacion de flujos de trabajo multi-paso.

La arquitectura combina Mixture of Experts con Gated DeltaNet, Qwen Sparse Attention, Gated Residual y soporte multimodal. El modelo principal declara 35B parametros con 3B activos por token, a los que se suman 20B de embeddings n-gram (denominados Engram Memory) y 2B de Multi-Token Prediction, lo que eleva el total de pesos del repositorio a 56.376.690.560 parametros (42,0 GB en el Hub).

Su relevancia inmediata reside en la ventana de contexto nativa de 1.048.576 tokens, el soporte de tool calling y ejecucion autonoma de agentes, y el mecanismo Engram que permite almacenar embeddings en SSD para reducir requisitos de RAM y VRAM, lo que facilita el despliegue en entornos con memoria limitada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con Gated DeltaNet, Qwen Sparse Attention, Gated Residual y soporte multimodal |
| Parametros totales | 56.376.690.560 (35B en el modelo principal + 20B en embeddings n-gram Engram + 2B en Multi-Token Prediction) |
| Parametros activos | 3B por token (256 expertos: 8 ruteados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Capas: 40. Hidden dimension: 2048. Tamano del repositorio en el Hub: 42,0 GB.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 40 capas con hidden dimension de 2048 y 256 expertos, de los cuales 8 se rutean mas 1 compartido por token. Incorpora Gated DeltaNet (una variante de atencion lineal con estado recurrente), Qwen Sparse Attention y Gated Residual, junto con capacidad multimodal de entrada imagen-texto. Sobre el modelo principal se anaden dos componentes: Engram Memory, un conjunto de 20B parametros en forma de embeddings n-gram que amplian la capacidad efectiva y pueden residir en SSD, y un modulo de Multi-Token Prediction de 2B parametros para decodificacion especulativa o prediccion de varios tokens.

La model card no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO, por lo que esos datos no estan disponibles. Tampoco se documenta si el ajuste de la variante Lattice 2.0 fue realizado mediante fine-tuning supervisado, destilacion o entrenamiento continuo sobre el modelo base Qwen/Qwen4-35B-A3B.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas, segun la model card.
- Programacion agentica: desarrollo de software, razonamiento a nivel de repositorio, interfaces frontend, modelado 3D y desarrollo de videojuegos.
- Tool calling y function calling, con planificacion autonoma y ejecucion de flujos de trabajo complejos.
- Ejecucion de tareas en multiples etapas (multi-step reasoning).
- Control del esfuerzo de razonamiento ("Thinking Control") y preservacion del contexto de pensamiento en interacciones prolongadas.
- Entrada multimodal de imagenes y texto (pipeline image-text-to-text).
- Memoria Engram: embeddings n-gram que amplian la capacidad efectiva y permiten almacenamiento en SSD, reduciendo requisitos de RAM y VRAM.
- Multi-Token Prediction para acelerar la generacion.
- Capacidades multilingues: no disponibles (no se especifican los idiomas soportados).

## Casos de uso

- Desarrollo agentico sobre repositorios: con 1.048.576 tokens de contexto nativo, el modelo puede cargar arboles de proyecto extensos y documentacion asociada para generar parches y razonar sobre dependencias entre ficheros. El benchmark NL2Repo (51.7) respalda el uso en tareas de generacion de repositorios.
- Asistencia de programacion en produccion: integrado en pipelines de CI/CD o revision de codigo, usando tool calling para ejecutar compilaciones, tests y consultas a APIs internas, con el modulo MTP reduciendo la latencia de generacion de parches.
- Automatizacion de flujos administrativos: con AutomationBench-AA (57.9) como referencia, el modelo puede orquestar herramientas externas en tareas repetitivas de varias etapas, manteniendo el estado de la conversacion en contextos largos.
- Atencion al cliente multi-turno y de larga duracion: la ventana de 1M tokens y el "Thinking Control" permiten conservar historial extenso y controlar el esfuerzo de razonamiento por consulta, reduciendo coste en consultas simples.
- Analisis de documentacion tecnica y cientifica con apoyo visual: al aceptar entrada imagen-texto, puede procesar diagramas de arquitectura, esquemas y capturas junto con texto. El resultado de GPQA Diamond (86.9) indica competencia en razonamiento cientifico.
- Generacion de activos 3D y prototipado de juegos: el modelo declara capacitacion en modelado 3D y desarrollo de juegos dentro del bloque de coding agentico; se usaria para generar scripts de escena, codigo de motor y assets descriptivos, no para renderizado.
- Despliegue en portatiles o estaciones con GPU de gama media: gracias a la cuantizacion GGUF con imatrix y al esquema Engram con almacenamiento en SSD, puede ejecutarse con llama.cpp, Ollama o LM Studio reduciendo el pico de VRAM frente a la version en precision completa.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Categoria | Benchmark | Neve Lattice 2.0 35B | Qwen3.8-27B | Qwen3.6-35B-A3B |
|---|---|---|---|---|
| Coding | DeepSWE v1.1 | 61.8 | 42.2 | no disponible |
| Agentic Coding | NL2Repo | 51.7 | 42.3 | 29.4 |
| Reasoning | GPQA Diamond | 86.9 | 89.2 | 86.0 |
| Automation | AutomationBench-AA | 57.9 | 48.2 | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks habituales, ni datos especificos de la version GGUF frente a la version en precision completa.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repositorio GGUF ocupa 42,0 GB, por lo que la huella de pesos en disco se situa en ese orden; con cuantizaciones de menor bit-depth el tamano efectivo seria inferior, pero los niveles concretos publicados no estan disponibles.
- El esquema Engram Memory esta disenado para almacenar embeddings n-gram en SSD, lo que reduce los requisitos de RAM y VRAM frente a mantenerlos en memoria. La model card no cuantifica el ahorro.
- GPU recomendadas: no disponible. Dado el volumen de pesos y el diseno de 3B parametros activos por token, un unico acelerador de gama profesional (A100/H100) es el escenario natural para la version completa, pero no hay recomendaciones publicadas.
- Encaje en GPU de consumo: no disponible. La version GGUF con imatrix esta pensada para llama.cpp, Ollama y LM Studio, por lo que se anticipa ejecucion en GPU de consumo con cuantizaciones bajas, aunque no se especifica que modelos ni cuanta VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier herramienta compatible con GGUF; la model card menciona la plataforma autoral de NeveAI (repositorio Etamus/NeveAI) como foco de uso.
- Latencia y throughput: no disponibles. El modulo Multi-Token Prediction de 2B parametros busca reducir la latencia mediante prediccion especulativa, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks destacados | Disponibilidad |
|---|---|---|---|---|---|
| Neve-Lattice-2.0-35B-GGUF | 35B activos 3B + 20B Engram + 2B MTP | 1.048.576 tokens | Apache 2.0 | DeepSWE 61.8, NL2Repo 51.7, GPQA-D 86.9, AutomationBench-AA 57.9 | GGUF en Hugging Face |
| Qwen3.8-27B | 27B | no disponible | no disponible en la informacion | DeepSWE 42.2, NL2Repo 42.3, GPQA-D 89.2, AutomationBench-AA 48.2 | referenciado en la model card |
| Qwen3.6-35B-A3B | 35B, activos no disponibles | no disponible | no disponible en la informacion | NL2Repo 29.4, GPQA-D 86.0 | referenciado en la model card |
| Qwen/Qwen4-35B-A3B | base del modelo; 35B, activos no disponibles | no disponible | no disponible en la informacion | no disponible | modelo base en Hugging Face |

Neve-Lattice-2.0 supera a Qwen3.8-27B en DeepSWE (+19.6), NL2Repo (+9.4) y AutomationBench-AA (+9.7), mientras queda por detras en GPQA Diamond (86.9 frente a 89.2). Frente a Qwen3.6-35B-A3B la ventaja en NL2Repo es de 22.3 puntos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. La model card no documenta analisis de sesgo ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad; en tareas de programacion agentica conviene verificar el codigo y las acciones de herramientas antes de aplicarlas en produccion.
- Idiomas soportados: no disponibles. La model card esta redactada en portugues, pero no se declara la cobertura linguistica; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios. Conviene revisar igualmente las condiciones del modelo base Qwen/Qwen4-35B-A3B si se combinan componentes.
- La cuantizacion GGUF puede degradar el rendimiento frente a la version en precision completa; no se publican comparativas entre niveles de cuantizacion.
- Repositorio recien creado (30 de diciembre de 2026), con 0 descargas y 0 likes: no existe validacion independiente de la comunidad.
- Dependencia de la plataforma autoral NeveAI para el flujo recomendado de uso; los niveles de cuantizacion y las instrucciones de ejecucion no estan detallados en el Hub.
- El total de parametros almacenados (56,4B) y el tamano del repositorio (42,0 GB) implican un consumo de almacenamiento y de memoria significativamente mayor que el de un modelo denso de 27B, incluso con solo 3B activos por token.

## Enlaces

- Hugging Face: https://huggingface.co/NeveAI/Neve-Lattice-2.0-35B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub NeveAI: https://github.com/NeveIA
- Plataforma NeveAI: https://github.com/Etamus/NeveAI
- Licencia Apache 2.0: https://huggingface.co/NeveAI/Neve-Lattice-2.0-35B-GGUF/blob/main/LICENSE
