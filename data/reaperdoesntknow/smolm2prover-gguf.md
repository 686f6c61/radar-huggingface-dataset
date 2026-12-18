# reaperdoesntknow/SMOLM2Prover-GGUF

## Resumen

SMOLM2Prover-GGUF es la version cuantizada en formato GGUF de SMOLM2Prover, un modelo de lenguaje de 361,8 millones de parametros especializado en generacion de demostraciones matematicas, calculo y logica mediante cadena de pensamiento (chain-of-thought). Lo desarrolla el usuario reaperdoesntknow dentro de su portfolio de Convergent Intelligence LLC: Research Division, y deriva de prithivMLmods/SmolLM2-CoT-360M, a su vez basado en la familia SmolLM2.

El modelo resuelve el problema de disponer de un generador de pruebas y razonamiento matematico de muy bajo coste computacional, ejecutable en CPU o en GPU de gama de entrada. Su relevancia practica radica en que, con solo 361 millones de parametros y una ventana de contexto de 8192 tokens, ofrece una alternativa ligera a modelos de razonamiento de miles de millones de parametros para tareas acotadas de verificacion y generacion de pasos intermedios.

La ficha se centra en la distribucion GGUF, que incluye dos ficheros: una version F16 sin cuantizar (692 MB) y una version Q4_K_M (258 MB), esta ultima recomendada por el autor para uso general con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 361.821.120 (aproximadamente 362 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | F16 (sin cuantizar) y Q4_K_M (5,94 bits por peso) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,0 GB) |

Datos arquitectonicos adicionales aportados por la model card: dimension de embedding de 960, 32 capas y 15 cabezas de atencion de consulta (Q) frente a 5 de clave/valor (KV), lo que confirma el uso de Grouped Query Attention.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo LlamaForCausalLM con 32 capas, dimension de embedding de 960 y atencion con GQA (15 cabezas Q y 5 cabezas KV). Esta arquitectura reduce el coste de memoria de la cache KV respecto a la atencion multi-cabeza tradicional, algo relevante en un modelo de 362 M de parametros orientado a despliegue en hardware modesto.

El entrenamiento se realizo mediante ajuste supervisado (SFT) con la libreria TRL de Hugging Face, partiendo del modelo prithivMLmods/SmolLM2-CoT-360M y utilizando el dataset AI-MO/NuminaMath-1.5, orientado a problemas matematicos con trazas de razonamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. El autor enmarca el desarrollo en su marco teorico "Discrepancy Calculus" (DISC), una aproximacion de teoria de la medida al analisis de la brecha entre comportamiento esperado y observado durante el entrenamiento; se trata de una propuesta metodologica del propio autor sin validacion independiente en la informacion disponible.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento paso a paso (cadena de pensamiento).
- Generacion de demostraciones y pruebas matematicas, con especial atencion a calculo y logica segun las etiquetas del modelo.
- Resolucion de problemas matematicos de tipo escolar y universitario acotados, apoyada en el entrenamiento sobre NuminaMath-1.5.
- Conversacion multi-turno basica (etiqueta conversational en el Hub).
- Formato de pesos GGUF compatible con llama.cpp, Ollama y LM Studio.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Generacion de explicaciones paso a paso para problemas de calculo: el modelo produce trazas de razonamiento intermedias que pueden mostrarse a estudiantes o revisarse por un docente antes de publicarse, aprovechando su entrenamiento especifico en cadenas de pensamiento sobre NuminaMath.
- Asistente de estudio en local sin conexion: al caber en 258 MB en Q4_K_M, puede ejecutarse en un portatil sin GPU mediante llama.cpp u Ollama, sirviendo como tutor de matematicas basicas en entornos con restricciones de privacidad o conectividad.
- Filtrado previo de problemas matematicos en pipelines de datos: el modelo puede clasificar o generar borradores de solucion para grandes lotes de ejercicios antes de pasarlos a un modelo mayor, reduciendo el coste computacional del pipeline.
- Prototipado rapido de aplicaciones educativas: desarrolladores que quieran integrar un generador de pasos intermedios en una app web pueden desplegarlo con LM Studio o llama.cpp sin infraestructura GPU dedicada.
- Generacion de borradores de demostraciones formales simples en logica proposicional: util como primer paso en un flujo donde un verificador simbolico (por ejemplo, un asistente de pruebas) valida o rechaza la salida del modelo.
- Evaluacion comparativa de metodos de ajuste fino: al ser un modelo pequeno con receta de SFT documentada (TRL, NuminaMath-1.5), sirve como banco de pruebas reproducible para investigar tecnicas de destilacion o ajuste en modelos de menos de 500 M de parametros.
- Experimentos academicos de razonamiento en modelos pequenos: investigadores pueden medir la degradacion de la cadena de pensamiento al reducir el tamano del modelo, usando las dos cuantizaciones (F16 y Q4_K_M) como variables controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en F16 y 0,3 GB en Q4_K_M para los pesos; a esto se suma la cache KV, que con 8192 tokens de contexto y GQA (5 cabezas KV, 32 capas) es del orden de decenas de megabytes en F16.
- GPU recomendadas: cualquier GPU con 1 GB o mas de VRAM es suficiente; el modelo esta disenado para ejecutarse tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (mediante Modelfile), LM Studio y cualquier runtime compatible con GGUF. La model card no menciona soporte especifico para vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| SMOLM2Prover-GGUF | 362 M | 8192 | Pruebas matematicas y CoT | Apache 2.0 | GGUF |
| prithivMLmods/SmolLM2-CoT-360M (modelo base) | 362 M | no disponible | CoT general | no disponible | safetensors |
| SmolLM2-360M (familia base) | 362 M | no disponible | Proposito general | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32768 | Proposito general, multilingue | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a modelos de tamano comparable; no se dispone de datos de rendimiento de SMOLM2Prover-GGUF para establecer comparaciones cuantitativas con estas alternativas. Frente a SmolLM2-360M y Qwen2.5-0.5B-Instruct, SMOLM2Prover esta especializado en razonamiento matematico y solo cubre ingles, mientras que Qwen2.5-0.5B-Instruct ofrece contexto mucho mayor y soporte multilingue.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion elevado en un modelo de 362 M de parametros, especialmente en problemas matematicos que requieran varios pasos o conocimiento avanzado; las salidas deben verificarse.
- El entrenamiento se realizo sobre un unico dataset (NuminaMath-1.5) con SFT; no hay evidencia de etapas de alineacion (RLHF/DPO) que mitiguen sesgos o comportamientos indeseados.
- La model card no documenta sesgos conocidos, evaluaciones de seguridad ni datos de composicion del dataset de entrenamiento.
- El marco teorico "Discrepancy Calculus" que el autor cita como base metodologica no cuenta con validacion independiente en la informacion disponible; debe tratarse como material promocional del autor.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de SmolLM2 conviene revisar tambien las condiciones del modelo base original.
- El contexto maximo de 8192 tokens limita el razonamiento encadenado largo; problemas que requieran trazas extensas pueden truncarse.
- El modelo no dispone de soporte documentado de tool calling ni de integracion con agentes, por lo que no es adecuado para flujos que dependan de llamadas a funciones.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/reaperdoesntknow/SMOLM2Prover-GGUF
- Modelo original SMOLM2Prover: https://huggingface.co/reaperdoesntknow/SMOLM2Prover
- Modelo base prithivMLmods/SmolLM2-CoT-360M: https://huggingface.co/prithivMLmods/SmolLM2-CoT-360M
- Dataset AI-MO/NuminaMath-1.5: https://huggingface.co/datasets/AI-MO/NuminaMath-1.5
- Portfolio del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus (DOI): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Documento Structure Over Scale (DOI): https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Documento Three Teachers to Dual Cognition (DOI): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
