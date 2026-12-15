# rezraf/Cyber-Mini-9B-GGUF

## Resumen

Cyber-Mini-9B-GGUF es la distribucion en formato GGUF del modelo rezraf/Cyber-Mini-9B, un modelo denso de 9B parametros (8.953.803.264 pesos segun los metadatos del Hub) especializado en ciberseguridad defensiva y desarrollado por rezraf. Se construye sobre XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (licencia MIT) y se distribuye bajo licencia MIT, con soporte para llama.cpp, Ollama y LM Studio.

El modelo emplea una arquitectura hibrida con 24 capas recurrentes Gated DeltaNet (linear_attn) combinadas con capas de atencion, lo que segun la model card obliga a proteger esas capas con cuantizacion Q8_0 para evitar bucles de repeticion en modo greedy. Precisamente por eso el autor descarta Q4_K_M y publica Q5_K_M (6,70 GiB) y Q8_0 (8,87 GiB), ambos verificados con 0/12 bucles en llama-server. Es relevante ahora porque ofrece un modelo de ciberseguridad con vision (pipeline image-text-to-text) ejecutable en GPU de 8 GB y portatiles de 16 GB.

La model card reporta resultados propios en evaluaciones de seguridad (SecBench EN 80,5%, Rook 94,8%, SecLog 25,0%) y soporte de dos idiomas (ingles y ruso). No hay informacion publicada sobre longitud de contexto nativa mas alla del ejemplo de despliegue con `-c 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 24 capas recurrentes Gated DeltaNet (linear_attn) + capas de atencion; base MiMo-V2.6-Distill-Qwen-9B |
| Parametros totales | 8.953.803.264 (~9,4B segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible como spec oficial; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | Q5_K_M (con capas GDN+Attn en Q8_0), Q8_0; proyector vision mmproj en BF16 |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF BF16 para vision; Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo base Cyber-Mini-9B es un transformer denso de ~9,4B parametros derivado de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. La particularidad estructural es la presencia de 24 capas recurrentes Gated DeltaNet (linear_attn), un mecanismo de atencion lineal recurrente que sustituye a la atencion cuadratica en parte de la red. Segun la model card, estas capas son sensibles a la cuantizacion agresiva: con Q4_K_M naive aparecen bucles de repeticion en decodificacion greedy, motivo por el que el autor aplico una politica de cuantizacion con capas GDN y de atencion protegidas en Q8_0 (`--tensor-type ssm=q8_0 attn=q8_0`).

El autor denomina "Frozen-GDN" a su metodologia de entrenamiento orientada a eliminar bucles, y afirma que todos los releases de la familia comparten evaluacion estrictamente held-out. Los datasets citados en la model card incluyen DSFFGFG456/fable-5-coding-and-debugging-traces (CC BY 4.0), nuhmanpk/rook-secops-decisions (Apache 2.0), nvidia/OpenCodeReasoning, open-r1/OpenR1-Math-220k, Archangel-system/glaive-function-calling-v2-openai-native, HuggingFaceTB/smoltalk, secbench-hf/SecBench y SecLog-Bench-216 (CC BY 4.0). No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento y resolucion de problemas de codigo (la model card reporta 9/12 en una evaluacion de Python).
- Ciberseguridad defensiva: auditoria AppSec, remediacion de vulnerabilidades, deteccion Blue Team (reglas YARA y Sigma, triaje SOC).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-Cyber-Mini-9B-v3-BF16.gguf`.
- Soporte de function calling y trazas de tool calling, segun los datasets de entrenamiento citados (glaive-function-calling-v2).
- Capacidad conversacional multi-turno con plantilla Jinja (`--jinja`).
- Modo de decodificacion greedy estable (0/12 bucles) en las cuantizaciones publicadas.

## Casos de uso

- Triaje SOC y analisis de logs: el modelo puede clasificar y resumir eventos de seguridad en flujos multi-turno; la model card reporta 25,0% en SecLog, por lo que es adecuado como asistente de primera linea con revision humana.
- Generacion y revision de reglas de deteccion: redaccion de reglas YARA y Sigma para pipelines Blue Team; la evaluacion Sigma reportada es 2/6, de modo que conviene usarlo como borrador asistido.
- Auditoria AppSec en revision de codigo: analisis de fragmentos de codigo para identificar vulnerabilidades y proponer remediaciones, con 9/12 en la prueba de Python reportada.
- Asistente de ingenieria de software segura en local: despliegue en portatiles de 16 GB o GPU de 8 GB con Q5_K_M (6,70 GiB) para asistencia de codigo sin salida de datos a la nube.
- Analisis de capturas y diagramas de red: gracias al proyector de vision, puede interpretar imagenes tecnicas junto con texto para tareas de documentacion de infraestructura.
- Chatbot interno de consultas de seguridad en ingles y ruso: atencion a equipos tecnicos bilingues con contexto de hasta 32K tokens en el ejemplo de despliegue.
- Evaluacion de decisiones SecOps: el modelo reporta 94,8% en Rook con Q5_K_M, lo que lo hace util para clasificar decisiones operativas de seguridad en entornos controlados.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluacion propia, no verificada de forma independiente):

| Benchmark | Q5_K_M (GDN+Attn Q8) | Q8_0 | Notas |
|---|---|---|---|
| SecBench EN | 80,5% (81,7% single) | No disponible | +4,0% frente a la version anterior segun el autor |
| Bucles en decodificacion greedy | 0/12 (12/12 EOS) | 0/12 | Verificado en llama-server b13145 |
| Python | 9/12 | No disponible | — |
| Rook | 94,8% | No disponible | — |
| SecLog | 25,0% | No disponible | — |
| Sigma | 2/6 | No disponible | — |
| BF16 (referencia) | — | — | 17/18, 0/18 bucles |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~7,2 GB para Q5_K_M (6,70 GiB de pesos) y ~9,5 GB para Q8_0 (8,87 GiB); sumar ~0,9 GB si se carga el proyector de vision BF16.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q5_K_M; 12-16 GB para Q8_0. La model card orienta Q5_K_M a GPU de 8 GB y portatiles de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) con Q5_K_M; Q8_0 requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 999 -c 32768 --jinja --temp 0.6 --top-p 0.95 --top-k 20`), Ollama (Modelfile incluido), LM Studio. No se menciona soporte de vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Cyber-Mini-9B-GGUF (este) | ~9,4B densos | 32K en ejemplo de despliegue | Ciberseguridad defensiva, vision | MIT | GGUF |
| rezraf/Qwen4-35B-A3B-Cyber-GGUF | MoE 35B-A3B | No disponible | Ciberseguridad, familia superior | No disponible en la informacion | GGUF Q4_K_M / IQ4_XS / IQ3_XXS |
| rezraf/Qwen4-REAP192-Cyber-GGUF | MoE podado (256 a 192 expertos) | No disponible | Ciberseguridad, 16 GB GPU | No disponible en la informacion | GGUF Q4_K_M / IQ4_XS |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | ~9B | No disponible | Modelo base generalista | MIT | No disponible |

La comparativa con modelos de otras familias (por ejemplo Llama o Qwen de tamano similar) no esta disponible en la informacion proporcionada. Dentro de la propia familia, Cyber-Mini-9B es la variante densa sin PLE orientada a 8-16 GB, mientras que las variantes Qwen4-35B-A3B-Cyber y REAP192 requieren 13-32 GiB segun cuantizacion.

## Limitaciones y advertencias

- Modelo con muy baja traccion en el Hub (0 descargas, 1 like en el momento de la consulta) y evaluaciones reportadas por el propio autor sin verificacion independiente.
- La cuantizacion Q4_K_M fue descartada por el autor por bucles de repeticion; usar cuantizaciones mas agresivas que Q5_K_M puede degradar la estabilidad.
- SecLog (25,0%) y Sigma (2/6) son resultados bajos; no es fiable como unico sistema de deteccion sin revision humana.
- Solo ingles y ruso; no hay soporte declarado de castellano.
- Riesgo de alucinacion no cuantificado; en tareas de seguridad conviene validar toda salida (reglas, remediaciones, comandos) antes de aplicarla.
- Uso previsto estrictamente defensivo segun el autor; no se documentan salvaguardas tecnicas frente a usos ofensivos.
- Licencia MIT permisiva: permite uso comercial, pero el modelo base y los datasets tienen atribuciones propias (MIT, CC BY 4.0, Apache 2.0) que deben respetarse.
- La longitud de contexto no esta declarada oficialmente; el valor de 32K proviene solo del ejemplo de despliegue.
- La etiqueta `qwen3_5` y la referencia a `Qwen4-35B-A3B-Cyber` en la model card no estan verificadas de forma independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Modelo base: https://huggingface.co/rezraf/Cyber-Mini-9B
- Variante MLX 4-bit: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Modelo origen: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Familia Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Familia FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Familia MLX 4-bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Familia GGUF: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante REAP192 MLX: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
