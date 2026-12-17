# prithivMLmods/sabi-noema-1.5-GGUF

## Resumen

sabi-noema-1.5-GGUF es la version cuantizada en formato GGUF del modelo sabi-noema-1.5, desarrollado por sabicap y cuantizado por prithivMLmods. Se trata de un modelo de 27B parametros orientado a uso agentico y generacion de codigo, construido sobre Qwen/Qwen3.8-27B con una ventana de contexto nativa de 256K. Su rasgo tecnico mas distintivo es LoopRes (R=2), un mecanismo que anade una segunda pasada enrutada a traves de las capas intermedias mediante 23 tensores de enrutador en FP32, con cache KV y estados Gated DeltaNet separados por pasada.

El modelo se publica bajo licencia Apache 2.0 y esta especializado en verificacion, testing y disciplina multi-turno, con soporte explicito de tool calling y flujos agenticos. La cuantizacion GGUF permite desplegarlo con llama.cpp en hardware de consumo, algo relevante dado que el peso completo en FP16 ronda los 54 GB. Es importante senalar que la ejecucion correcta de ambas pasadas de LoopRes requiere el plugin vllm-loopres o los parches proporcionados para SGLang y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion hibrida (Gated DeltaNet) y LoopRes (R=2) |
| Parametros totales | 26.908.027.144 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K nativos |
| Tipos de cuantizacion | Q3_K_L, Q3_K_M, Q4_K_M, Q4_K_S, Q5_K_M, Q5_K_S, Q8_K_XL |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 130,3 GB en total) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27B parametros con 256K de contexto nativo y atencion hibrida basada en Gated DeltaNet. Sobre esa base se incorpora LoopRes con R=2: una segunda pasada enrutada a traves de las capas intermedias controlada por 23 tensores de enrutador en FP32 alojados en `loopres_adapter/`, con cache KV y estados Gated DeltaNet independientes para cada pasada. Esta innovacion incrementa la profundidad efectiva de computo sin aumentar el numero de parametros del modelo.

El post-entrenamiento se realizo a partir de Sabi-Noema con enfasis en verificacion, testing y disciplina multi-turno, empleando datos sinteticos de codigo abierto e internos, seguido de fusion de modelos (model merging). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta decodificacion especulativa sin reentrenamiento mediante el draft model `incoai/Qwen3.8-27B-DFlash2`, con una aceleracion de 2,95x en peticion unica y 2,10x de throughput a concurrencia 16 sobre 1x B200.

## Capacidades

- Generacion de texto conversacional en ingles con contexto de hasta 256K tokens.
- Razonamiento avanzado y resolucion de problemas complejos (90,9 en GPQA-Diamond).
- Generacion y verificacion de codigo, con enfasis en testing y disciplina multi-turno.
- Tool calling y function calling para integracion en pipelines agenticos.
- Razonamiento multi-paso y comportamiento de agente (agentic), con soporte de LoopRes para mayor profundidad de computo.
- Capacidades de terminal y entornos de linea de comandos (78,7 en Terminal-Bench 2.1).
- Resolucion de tareas de ingenieria de software en repositorios reales (77,3 en SWE-bench Multilingual, 50,4 en DeepSWE).
- Decodificacion especulativa compatible con draft model Qwen3.8-27B-DFlash2.
- Capacidad multilingue limitada: el modelo declara unicamente ingles como idioma soportado, aunque reporta 77,3 en SWE-bench Multilingual.

## Casos de uso

- Agentes autonomos de ingenieria de software: el modelo puede planificar, editar y verificar cambios en repositorios reales, apoyandose en su rendimiento en SWE-bench Multilingual y DeepSWE y en su disciplina multi-turno para iterar sobre errores de compilacion o tests fallidos.
- Asistentes de terminal y automatizacion DevOps: con 78,7 en Terminal-Bench 2.1, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen rutas en entornos Linux.
- Generacion de codigo con verificacion integrada: su enfasis en testing permite usarlo en pipelines de CI/CD para generar parches acompanados de tests, reduciendo la tasa de regresiones.
- Atencion al cliente tecnica multi-turno: la ventana de 256K tokens permite mantener conversaciones largas con historial extenso y documentacion de producto en contexto.
- Sistemas de tool calling en produccion: su soporte de function calling y su puntuacion de 92,1 en tau2-bench lo hacen apto para orquestar APIs y flujos de negocio con llamadas a herramientas.
- Analisis de documentos extensos: la ventana de 256K tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada, con 83,0 en AA-LCR.
- Razonamiento cientifico y tecnico asistido: con 90,9 en GPQA-Diamond, puede emplearse como apoyo en tareas de dominio STEM que requieran razonamiento de varios pasos.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (16,6 GB) y Q5_K_M (19,2 GB) permiten ejecutar el modelo en GPUs de gama alta para consumo o en estaciones de trabajo con RAM suficiente.

## Benchmarks y rendimiento

| Benchmark | sabi-noema-1.5 |
|---|---|
| tau2-bench | 92,1 |
| GPQA-Diamond | 90,9 |
| LiveCodeBench v6 | 87,4 |
| AA-LCR | 83,0 |
| Terminal-Bench 2.1 | 78,7 |
| SWE-bench Multilingual | 77,3 |
| DeepSWE | 50,4 |
| Nous Research Propaganda Eval (tasa de banderas) | 0,07% |

Segun la model card, el modelo supera a Inkling 2 Mini y Gemma 4 31B en todos los benchmarks reportados, y vence a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad. No se proporcionan las cifras concretas de esos modelos comparados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_M ~13,3 GB, Q3_K_L ~14,4 GB, Q4_K_S ~15,6 GB, Q4_K_M ~16,6 GB, Q5_K_S ~18,7 GB, Q5_K_M ~19,2 GB, Q8_K_XL ~32,6 GB (sin contar overhead de cache KV, que crece con el contexto).
- El peso completo en FP16 ronda los 54 GB, por lo que la version sin cuantizar requiere multiples GPUs o una GPU de 80 GB.
- GPU recomendadas: B200 (usada en las mediciones de decodificacion especulativa), H100, A100 80 GB para la version sin cuantizar; RTX 4090 (24 GB) puede ejecutar cuantizaciones Q4 y Q5 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q3 y contexto reducido.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), vLLM con el plugin vllm-loopres, SGLang con los parches proporcionados, y text-generation-inference (etiqueta declarada en el repo).
- Latencia y throughput: con decodificacion especulativa y el draft model incoai/Qwen3.8-27B-DFlash2 se reporta 2,95x de aceleracion en peticion unica y 2,10x de throughput a concurrencia 16 sobre 1x B200. No se detallan latencias absolutas.
- Nota critica: es necesario el plugin vllm-loopres o los parches de SGLang/llama.cpp para que ambas pasadas de LoopRes se ejecuten correctamente en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sabi-noema-1.5 | ~27B | 256K | tau2-bench 92,1; GPQA-D 90,9; LiveCodeBench v6 87,4 | Apache 2.0 | GGUF en Hugging Face |
| Inkling 2 Mini | no disponible | no disponible | Inferior en todos los benchmarks reportados | no disponible | no disponible |
| Gemma 4 31B | ~31B | no disponible | Inferior en todos los benchmarks reportados | no disponible | no disponible |
| GPT-6 Luna | no disponible | no disponible | Superado en 8 de 11 benchmarks de capacidad | propietaria | API |
| Claude Haiku 5.5 | no disponible | no disponible | Superado en 8 de 11 benchmarks de capacidad | propietaria | API |

Los datos de los modelos comparados provienen unicamente de las afirmaciones de la model card; no se dispone de sus cifras concretas ni de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el modelo declara una tasa de 0,07% en el Nous Research Propaganda Eval, pero no se detalla la metodologia.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como todo LLM de 27B, es susceptible de generar contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado, aunque reporta resultados en SWE-bench Multilingual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las obligaciones de la licencia del modelo base Qwen/Qwen3.8-27B.
- Caveat critico de produccion: la ejecucion correcta de LoopRes (R=2) exige el plugin vllm-loopres o los parches de SGLang/llama.cpp; sin ellos, solo se ejecutaria una pasada y el rendimiento degradaria respecto a los benchmarks publicados.
- Las cuantizaciones Q3 tienen calidad reducida segun la propia model card; para produccion se recomienda Q4_K_M o superior.
- El repo GGUF ocupa 130,3 GB en total; la descarga selectiva de un unico archivo es necesaria en entornos con espacio limitado.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria practicamente inexistente.
- La fecha de creacion indicada (2026-12-17) y las referencias a modelos como GPT-6 Luna o Claude Haiku 5.5 no son verificables con la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/sabi-noema-1.5-GGUF
- Modelo base: https://huggingface.co/sabicap/sabi-noema-1.5
- Modelo base de arquitectura: https://huggingface.co/Qwen/Qwen3.8-27B
- Draft model para decodificacion especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
