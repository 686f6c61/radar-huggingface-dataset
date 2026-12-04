# ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw

## Resumen

Qwen4-35B-A3B-EXL3-6.05bpw es una cuantizacion de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma ProCreations y emplea el formato EXL3 (ExLlamaV3) a 6.05 bits por peso, generando un artefacto de 50,28 GB en disco que reduce aproximadamente a la mitad el peso del modelo en BF16 (113,7 GB) manteniendo una divergencia KL muy baja frente a la referencia.

El modelo base combina una arquitectura hibrida poco convencional: 30 capas Gated DeltaNet (atencion lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, con 256 expertos enrutados y top-8 activos, conexiones hiperbolicas de 4 flujos y una tabla de embeddings n-gram PLE de 128 dimensiones. El checkpoint cuantizado conserva esa estructura y anade protecciones de precision en `lm_head` (8 bits), routers, expertos compartidos y el esqueleto GDN/QSA.

La relevancia de esta ficha es practica: permite ejecutar un MoE de gran tamano en GPUs de consumo o en servidores de gama media con ExLlamaV3, con una perdida de calidad medida y documentada frente a BF16, FP8 oficial y NVFP4. Es una opcion a considerar cuando se necesita contexto largo, razonamiento y generacion de codigo con un coste de VRAM contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, 256 expertos enrutados (top-8), 4-stream hyper-connections, tabla PLE n-gram de 128 dimensiones |
| Parametros totales | 14.694.293.120 (segun safetensors del repo cuantizado); el nombre comercial indica 35B y el BF16 ocupa 113,7 GB |
| Parametros activos | top-8 de 256 expertos enrutados (el numero exacto de parametros activos no esta disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion cubre 8K de contexto largo) |
| Tipos de cuantizacion | EXL3 a 6.05 bpw; tabla PLE n-gram pre-cuantizada a 8 bits; `lm_head` a 8 bits; proteccion de bits altos en GDN/QSA, routers, expertos compartidos y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE hibrido que alterna 30 capas Gated DeltaNet, una variante de atencion lineal con estado recurrente que reduce el coste cuadratico en contextos largos, con 10 capas de Qwen Sparse Attention. Incorpora 256 expertos enrutados con activacion top-8, expertos compartidos, routers y cuatro flujos de hyper-connections, ademas de una tabla de embeddings n-gram PLE de 128 dimensiones. Esta combinacion busca equilibrar eficiencia en inferencia con capacidad de modelado en tareas de razonamiento y codigo.

La cuantizacion de ProCreations aplica el framework ExLlamaV3 en su rama `dev`, con soporte nativo para `Qwen4MoeForConditionalGeneration`. El proceso de calibracion usa 300 secuencias empaquetadas de 2048 tokens (unas 614K tokens) compuestas por un 40 % de trazas de razonamiento y codigo autodestiladas del propio modelo en BF16 y un 60 % de corpus disjuntos de codigo agentico, ingenieria de software, razonamiento matematico e instruction-following. La asignacion de bits se guia por 260 tensores de Hessian Fisher/KL del lado de salida (`yaqa_hessians.py`, `-s out -r 96 -n 2`), de modo que la optimizacion minimiza la divergencia KL de salida en lugar del error cuadratico medio de los pesos. El resultado es un checkpoint de 50,28 GB con protecciones de precision selectivas en las partes mas sensibles.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de razonamiento autodestiladas empleadas en la calibracion.
- Generacion de codigo, incluido codigo Python ejecutable y tareas de codificacion agentica.
- Razonamiento matematico con respuestas de enteros exactos, segun el conjunto de evaluacion de 48 prompts.
- Instruction-following general y conversacion multi-turno.
- Capacidad de contexto largo: la evaluacion incluye un dominio especifico de 8K de longitud.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base esta disenado para cargas agenticas, pero no se detalla el soporte explicito de herramientas.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card no menciona etiquetas think ni un modo de razonamiento explicito; no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con instrucciones complejas y contexto largo, aprovechando las capas Gated DeltaNet para mantener el coste de atencion contenido en dialogos extensos.
- Generacion de codigo en produccion: su rendimiento en codigo agentico y Python ejecutable permite integrarlo en pipelines de CI/CD para sugerencias, revisiones automatizadas o generacion de tests.
- Asistente de ingenieria de software: tareas de refactorizacion, explicacion de codigo y generacion de parches sobre repositorios, con la ventaja de un checkpoint de 50 GB que cabe en una sola GPU de 80 GB o en dos de 24 GB.
- Razonamiento matematico asistido: resolucion de problemas con verificacion de resultado entero, util en entornos educativos o de validacion automatica.
- Procesamiento de documentos largos: analisis de contratos, informes o expedientes de hasta 8K tokens con calidad medida frente a BF16.
- Despliegue local en estaciones de trabajo: al estar en formato EXL3, se puede servir con ExLlamaV3 en GPUs de consumo de gama alta para prototipado e investigacion sin depender de la nube.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de alta fidelidad (6.05 bpw) frente a variantes de 3.05, 4.5 y 5.05 bpw del mismo autor para estudiar el compromiso calidad/VRAM.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos estrictamente reservados (divergencia KL de 5 dominios y suite de 48 prompts verificables). Menor KLD es mejor; mayor precision es mejor.

| Checkpoint | Tamano | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios KLD | Precision 48 prompts | Longitud de tokens vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (BF16) | 113,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42 % (29/48) | 1,000x |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 60,2 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33 % (28/48) | 1,048x |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 46,9 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33 % (28/48) | 1,042x |
| ProCreations EXL3 3.05bpw | 33,00 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33 % (28/48) | 1,010x |
| ProCreations EXL3 4.5bpw | 39,02 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58 % (31/48) | 1,087x |
| ProCreations EXL3 5.05bpw | 46,25 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25 % (27/48) | 1,026x |
| ProCreations EXL3 6.05bpw | 50,28 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33 % (28/48) | 1,051x |

El checkpoint de 6.05 bpw obtiene la menor divergencia KL de todas las variantes EXL3 y se acerca al FP8 oficial en la media de 4 dominios (0,01766 frente a 0,02188), con mejor resultado en contexto largo (0,00719 frente a 0,01056) y en General (0,04103 frente a 0,04396). La precision en la suite de 48 prompts es identica a FP8 y NVFP4 (58,33 %), por debajo del 64,58 % de la variante 4.5bpw, que es un dato a tener en cuenta.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 50,28 GB en disco; en VRAM se necesita espacio para pesos, cache KV y overhead de ExLlamaV3, por lo que conviene reservar al menos 56-60 GB.
- GPU recomendadas: una A100 80 GB, H100 80 GB o L40S 48 GB (esta ultima muy justa); dos RTX 4090 de 24 GB o dos RTX 5090 de 32 GB permiten repartir el modelo.
- Cabe en consumer GPU: si, en configuraciones multi-GPU de 24 GB o superiores; en una unica RTX 4090 de 24 GB no cabe a 6.05 bpw.
- Opciones de despliegue: ExLlamaV3 (soporte nativo del formato EXL3, con `Cache(model, max_num_tokens=65536)` en el ejemplo de uso); no se confirma soporte en vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| ProCreations EXL3 6.05bpw (este) | 35B nominales, 14,69B en safetensors | no disponible | EXL3, 50,28 GB | apache-2.0 | Mejor KLD de la familia EXL3; precision 58,33 % |
| Qwen/Qwen4-35B-A3B-FP8 (oficial) | 35B nominales | no disponible | FP8, 60,2 GB | apache-2.0 | Referencia oficial; KLD media 0,02188, precision 58,33 % |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B nominales | no disponible | NVFP4, 46,9 GB | no disponible | Mas compacto, pero KLD media 0,04120 (peor) |
| ProCreations EXL3 4.5bpw | 35B nominales | no disponible | EXL3, 39,02 GB | apache-2.0 | Menor huella y mejor precision en la suite (64,58 %), pero peor KLD |

## Limitaciones y advertencias

- Modelo cuantizado: la perdida de calidad frente a BF16 es medible (KLD media de 0,01766 en 4 dominios) y puede notarse en tareas muy sensibles a la fidelidad.
- La precision en la suite de 48 prompts (58,33 %) es inferior a la de la variante 4.5bpw (64,58 %), lo que sugiere que mas bits no garantizan mejor exactitud en todas las tareas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es esperable en un modelo generativo de este tamano.
- Limitaciones de contexto o idioma: la longitud de contexto nativa no se documenta; la evaluacion solo cubre 8K y los idiomas soportados no estan disponibles.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los datos de calibracion.
- Requiere ExLlamaV3 para cargar el formato EXL3; no es portable a otros runtimes sin reconversion.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026; la validacion comunitaria es practicamente nula.
- El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); solo KLD y una suite propia de 48 prompts.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3 3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
