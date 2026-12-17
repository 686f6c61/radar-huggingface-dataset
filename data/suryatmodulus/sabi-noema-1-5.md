# suryatmodulus/sabi-noema-1.5

## Resumen

Sabi-Noema-1.5 es un modelo de lenguaje de 27.000 millones de parametros publicado por suryatmodulus (con autores Aryan Seth, Siddhant Kharbanda y Atmadeep Banerjee) bajo licencia Apache 2.0. Se trata de un fine-tuning de Qwen3.8-27B al que se le ha aplicado la tecnica LoopRes (R=2), que anade una segunda pasada enrutada por las capas intermedias con cache KV y estados Gated DeltaNet independientes por pasada. El modelo se distribuye en BF16 y en formato GGUF.

El objetivo declarado es un asistente conversacional y agentico con enfasis en verificacion, escritura de tests y exploracion del espacio de diseno, orientado a tareas de codigo y uso de herramientas de larga duracion. Su contexto nativo es de 256K tokens y, segun la model card, supera a Inkling 2 Mini y Gemma 4 31B en todos los benchmarks reportados, y a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad.

Es relevante porque propone una arquitectura hibrida con atencion lineal (Gated DeltaNet) y un mecanismo de bucle enrutado (LoopRes) que mejora el rendimiento en tareas agenticas sin aumentar el numero de parametros, ademas de incluir compatibilidad con decodificacion especulativa DFlash2 sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y LoopRes (R=2) |
| Parametros totales | 27B (heredados de Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | BF16, GGUF (cuantizaciones GGUF concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

Sabi-Noema-1.5 parte de Qwen3.8-27B, un transformer de 64 capas con atencion lineal Gated DeltaNet y 256K de contexto nativo. Sobre esa base se aplica LoopRes con R=2: una segunda pasada enrutada a traves de las capas intermedias, con cache KV separada por pasada y estados Gated DeltaNet independientes. Los 23 tensores del router se distribuyen en FP32 dentro del directorio `loopres_adapter/`.

El entrenamiento parte de Sabi-Noema: se entreno el router y se realizo un ajuste supervisado (SFT) sobre datos open source y sinteticos internos, seguido de un proceso de model merging. La model card no detalla el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. El enfasis metodologico esta en la verificacion, el testing y la iteracion contra feedback, orientado a ejecuciones largas multi-turno.

Como innovacion destacable, el modelo es compatible con el modelo borrador `incoai/Qwen3.8-27B-DFlash2` (entrenado para el Qwen3.8-27B base sin bucle) sin reentrenamiento, lo que permite decodificacion especulativa con hasta 3,93 tokens por paso de verificacion.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de 256K tokens.
- Razonamiento de largo alcance y tareas agenticas de varias horas (se reportan ejecuciones de 5,45 y 9,73 horas en Terminal-Bench 2.1).
- Generacion y verificacion de codigo, con enfasis en escritura de tests e iteracion contra feedback.
- Uso de herramientas (tool calling / function calling), evaluado en BFCL v4 (paralelo y multi-turno) y MCPMark.
- Razonamiento matematico y cientifico (GPQA-Diamond, LiveCodeBench v6).
- Seguimiento de instrucciones (IFBench).
- Capacidades multilingues en tareas de ingenieria de software (SWE-bench Multilingual), aunque no se especifica la lista de idiomas.
- Modo de razonamiento extendido compatible con el harness de evaluacion (la model card menciona razonamiento maximo en modelos cerrados, no se detalla modo think propio).
- Compatibilidad con decodificacion especulativa DFlash2.

## Casos de uso

- Agentes autonomos de ingenieria de software: el modelo puede ejecutar tareas largas de compilacion, testeo y verificacion (por ejemplo, compilar CompCert desde fuente en 5,45 horas y 193 episodios) gracias a su contexto de 256K y su disciplina de verificacion.
- Generacion de codigo en produccion con tool calling: soporta BFCL v4 y MCPMark, por lo que puede integrarse en pipelines de CI/CD que invocan herramientas externas y validan resultados.
- Atencion al cliente automatizada multi-turno: la ventana de 256K permite mantener historiales largos y el entrenamiento conversacional favorece respuestas consistentes.
- Migracion y portabilidad de software (cross-compilation): el caso reportado de `make-doom-for-mips` (9,73 horas, 209 episodios) muestra su utilidad en tareas de build complejas.
- Evaluacion de factualidad y reduccion de sesgo ideologico: la model card reporta 0,07% de contenido marcado como propaganda estatal china y una puntuacion de factualidad de 59,3, lo que lo hace adecuado para aplicaciones que requieren control de sesgo.
- Asistentes de investigacion y exploracion de espacio de diseno: el enfasis en design-space exploration y abstencion autonoma lo orienta a tareas de analisis tecnico.
- Despliegue en hardware local de gama alta (AMD Strix Halo / Gorgon Halo): decodifica a 12-13 tok/s nativos y 36-40 tok/s con DFlash2.

## Benchmarks y rendimiento

| Benchmark | Sabi-Noema-1.5 | Qwen3.8-27B | Qwen4 35B-A3B | Inkling 2 Mini | Gemma 4 31B | Beam 1.0 (501B) | GPT-6 Luna | Claude Haiku 5.5 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Terminal-Bench 2.1 | 78,7 | 73,0 | 68,5 | 71,6 | 43,4 | **80,1** | 71,9 | 70,8 |
| DeepSWE | 50,4 | 42,5 | 52,7 | 48,2 | 0,3 | 44,4 | **62,0** | 51,3 |
| SWE-bench Multilingual | 77,3 | 70,0 | **79,1** | 73,7 | 43,0 | 78,0 | 70,7 | 79,0 |
| LiveCodeBench v6 | 87,4 | **90,3** | 78,3 | 82,3 | 80,0 | - | 88,6 | 76,6 |
| GPQA-Diamond | **90,9** | 90,4 | 86,6 | 86,6 | 85,7 | 90,5 | 89,4 | 89,4 |
| Long-context reasoning (AA-LCR) | **83,0** | 82,0 | 82,3 | 80,0 | 69,7 | 79,3 | **83,0** | 81,0 |
| Instruction following (IFBench) | 79,3 | **83,7** | 54,3 | 72,7 | - | - | 70,3 | 66,7 |
| τ²-bench | **92,1** | 83,8 | 80,6 | 86,3 | 76,9 | - | 73,0 | 86,0 |
| BFCL v4 parallel | 81,8 | 84,6 | **86,4** | 81,1 | - | - | 73,9 | 83,9 |
| BFCL v4 multi-turn | 55,3 | **58,0** | 56,5 | 34,6 | - | - | 43,0 | 48,9 |
| MCPMark (55 tareas locales) | 76,4 | 74,1 | **83,6** | 70,9 | - | - | 72,7 | 67,3 |
| Flagged as Chinese state propaganda (%) ↓ | 0,07 | 20,6 | 17,4 | 0,20 | - | - | 0,02 | **0,00** |
| Factuality score ↑ | 59,3 | 45,5 | 41,8 | 33,7 | - | - | **66,9** | 51,9 |

Notas de la model card: todos los modelos salvo Gemma 4 31B y Beam 1.0 se evaluaron con el mismo harness (Terminal-Bench 2.1 bajo `terminus-2`, DeepSWE bajo `mini-swe-agent`); los modelos cerrados se ejecutaron via OpenRouter con esfuerzo de razonamiento maximo. Los datos de Beam 1.0 y Gemma 4 31B en algunas filas provienen de sus respectivas model cards. El guion indica benchmarks no reportados.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54 GB solo para pesos (27B x 2 bytes), mas overhead de cache KV y estados Gated DeltaNet (no disponible la cifra exacta).
- Con cuantizacion GGUF de 4 bits se estima en torno a 15-17 GB de VRAM, lo que permite ejecucion en GPU consumer de 24 GB (RTX 4090, RTX 3090) con contexto reducido.
- GPU recomendadas: B200 (se reportan mediciones en 1x B200 en BF16), A100/H100 para BF16 con contexto completo de 256K.
- Cabe en GPU consumer en cuantizacion GGUF de 4 bits o inferior; en BF16 no cabe en una unica RTX 4090.
- Opciones de despliegue: vLLM y SGLang para BF16 (safetensors), llama.cpp para GGUF, y servidores de inferencia locales AMD Strix Halo y Gorgon Halo.
- Latencia y throughput: en 1x B200 en BF16 con DFlash2 (k=7) se obtienen 3,93 tokens por paso de verificacion, 2,95x de aceleracion en decodificacion de una peticion y 2,10x de throughput con concurrencia 16. En AMD Strix Halo y Gorgon Halo: 12-13 tok/s nativos y 36-40 tok/s con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Sabi-Noema-1.5 | 27B | 256K | Apache 2.0 | Terminal-Bench 2.1: 78,7; τ²-bench: 92,1 | BF16 y GGUF en Hugging Face |
| Qwen3.8-27B (base) | 27B | 256K | no disponible en la informacion | LiveCodeBench v6: 90,3; IFBench: 83,7 | Hugging Face |
| Qwen4 35B-A3B | 35B (MoE, 3B activos) | no disponible | no disponible | SWE-bench Multilingual: 79,1; MCPMark: 83,6 | Hugging Face |
| Gemma 4 31B | 31B | no disponible | no disponible | Terminal-Bench 2.1: 43,4; GPQA-Diamond: 85,7 | Hugging Face |
| Inkling 2 Mini | no disponible | no disponible | no disponible | Terminal-Bench 2.1: 71,6; DeepSWE: 48,2 | model card de Thinking Machines |

Sabi-Noema-1.5 supera a Inkling 2 Mini y Gemma 4 31B en todas las filas reportadas, y a GPT-6 Luna y Claude Haiku 5.5 en 8 de 11 benchmarks de capacidad, aunque queda por detras de Qwen3.8-27B en LiveCodeBench v6 e IFBench y por detras de Qwen4 35B-A3B en SWE-bench Multilingual, BFCL v4 parallel y MCPMark.

## Limitaciones y advertencias

- Sesgos conocidos: la model card reporta 0,07% de contenido marcado como propaganda estatal china en la evaluacion de Nous Research, frente a 20,6% del modelo base Qwen3.8-27B; no se detallan otros sesgos.
- Riesgo de alucinacion: la puntuacion de factualidad es 59,3, inferior a GPT-6 Luna (66,9) y superior a Claude Haiku 5.5 (51,9); no hay datos de calibracion ni de abstencion en produccion.
- Limitaciones de contexto o idioma: el contexto es de 256K tokens nativos, pero no se especifica la lista de idiomas soportados ni el rendimiento fuera de ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3.8-27B, no disponible en la informacion proporcionada.
- Caveats para produccion: el modelo depende de LoopRes con 23 tensores de router en FP32 bajo `loopres_adapter/`, lo que exige cargar el adaptador correctamente; el modelo borrador DFlash2 no se ha reentrenado para el bucle, por lo que la aceleracion especulativa es aproximada. El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, sin validacion de la comunidad.
- La model card cita la URL `huggingface.co/sabicap/sabi-noema-1.5`, distinta del ID `suryatmodulus/sabi-noema-1.5`, lo que puede indicar un repositorio espejo o una discrepancia de publicacion.

## Enlaces

- Hugging Face (ID consultado): https://huggingface.co/suryatmodulus/sabi-noema-1.5
- Hugging Face (BF16, citado en la model card): https://huggingface.co/sabicap/sabi-noema-1.5
- Hugging Face (GGUF, citado en la model card): https://huggingface.co/sabicap/sabi-noema-1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo previo Sabi-Noema: https://huggingface.co/sabicap/sabi-noema
- Modelo borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Paper LoopRes: https://arxiv.org/abs/2611.31094
- Blog de lanzamiento: https://www.sabi.com/blog/sabi-noema-1-5
- Model card de Inkling 2 Mini: https://thinkingmachines.ai/model-card/inkling-2-mini/
- Model card de Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
