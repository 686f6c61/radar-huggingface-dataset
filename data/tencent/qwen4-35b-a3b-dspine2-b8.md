# tencent/Qwen4-35B-A3B-DSpine2-b8

## Resumen

DSpine2 para Qwen4-35B-A3B es un modelo borrador (draft model) de decodificacion especulativa en paralelo desarrollado por Tencent, disenado especificamente para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B. No es un modelo de proposito general: se trata de un adaptador que propone hasta 7 tokens candidatos por paso de decodificacion (`B = 7`, equivalente a `--speculative-num-draft-tokens 8` en SGLang), que el modelo objetivo verifica despues en una sola pasada.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en la tecnica principal para reducir la latencia de modelos MoE de gran tamano, y los borradores basados en ventana deslizante degradan su tasa de aceptacion cuando la secuencia crece por encima de 2K tokens. DSpine2 aborda ese problema con una arquitectura de doble ruta de memoria que lee directamente la cache de atencion dispersa del modelo objetivo y avanza los estados lineales recurrentes GDN en paralelo, sin asignar una cache KV propia al borrador.

El checkpoint ocupa 2,3 GB en safetensors, declara arquitectura `Qwen4DSpine2DraftModel` de 5 capas y reutiliza las embeddings de tokens y la LM head congeladas del modelo objetivo. Se publica bajo licencia Apache 2.0 y su integracion oficial es mediante el plugin DSpine sobre SGLang 1.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4DSpine2DraftModel` (5 capas), borrador de decodificacion especulativa paralela con doble ruta de memoria y token spine |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como valor propio del borrador; hereda la lectura de la cache del objetivo (la configuracion de ejemplo de SGLang usa `--context-length 8192`) |
| Tipos de cuantizacion | el ejemplo oficial usa `unquant` (sin cuantizar); no se listan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 2,3 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: adapter) |
| Tamano de bloque de borrador | `B = 7` tokens (`--speculative-num-draft-tokens 8` en SGLang) |
| Pesos compartidos | embeddings de tokens y LM head del modelo objetivo (congeladas) |
| Descargas / likes | 14.397 descargas, 56 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-29 |

## Arquitectura y entrenamiento

DSpine2 es un borrador de 5 capas que se acopla al modelo objetivo MoE Qwen4-35B-A3B y combina tres mecanismos. La doble ruta de memoria lee en su sitio la cache de atencion dispersa del objetivo mientras avanza en paralelo sus estados lineales recurrentes GDN (recurrent GDN linear states) a lo largo de las posiciones del borrador, de modo que empareja la consulta de contexto lejano con el estado resuelto por la consulta sin reservar una cache KV independiente para el borrador. El token spine propaga expectativas dispersas de tokens en el espacio nativo de embeddings del objetivo antes de las capas superiores de feed-forward, permitiendo que las posiciones posteriores del borrador condicionen sus elecciones lexicas dentro de una misma pasada paralela. Por ultimo, el fused readout reutiliza las embeddings de tokens y la LM head congeladas del objetivo para hacer una preseleccion paralela de candidatos y un refinamiento ligero de predecesor a un salto, todo dentro de un unico CUDA Graph estatico.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card si indica que todos los borradores comparados en las tablas se entrenaron con los mismos datos on-policy y el mismo presupuesto de entrenamiento, y presenta un grafico de escalado de tokens de entrenamiento a gran escala sobre Qwen4-35B-A3B.

## Capacidades

- Generacion de tokens borrador en paralelo para decodificacion especulativa: hasta 7 tokens candidatos por paso (`B = 7`).
- Lectura directa de la cache de atencion dispersa del modelo objetivo, sin cache KV propia del borrador.
- Avance paralelo de estados lineales recurrentes GDN del objetivo a traves de las posiciones del borrador.
- Condicionamiento entre posiciones dentro de una sola pasada paralela mediante token spine en el espacio de embeddings nativo.
- Preseleccion de candidatos y refinamiento de predecesor a un salto con las embeddings y la LM head congeladas del objetivo.
- Inferencia dentro de un CUDA Graph estatico, lo que reduce el overhead de lanzamiento en decodificacion.
- Integracion con SGLang 1.0.0 a traves del plugin DSpine (`--speculative-algorithm DSPINE2`).
- No es un modelo de chat, razonamiento ni generacion autonoma: su salida son tokens candidatos que valida el modelo objetivo.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B con baja latencia: desplegar el objetivo con DSpine2 como borrador en SGLang para reducir el tiempo por token en produccion; la model card reporta hasta 3,15 veces de aceleracion de decodificacion de extremo a extremo.
- Tareas agente de horizonte largo: los flujos de agentes con muchas llamadas a herramientas y contexto acumulado son el escenario donde la aceptacion del borrador se mantiene; el diagnostico SpecDiag mide 4,43 de longitud media aceptada en la categoria Agent & Struct.
- Generacion de codigo y tareas SWE en pipelines de CI/CD: la categoria Code & SWE alcanza 4,56 de longitud media aceptada en SpecDiag y 4,39 en LongSWE, lo que hace viable servir completions de codigo con contexto largo.
- Razonamiento matematico y STEM interactivo: con 3,84 en Math & STEM en SpecDiag y 4,83 en GSM8K como longitud aceptada, el borrador es adecuado para asistentes de resolucion de problemas con muchas iteraciones de decodificacion.
- Sistemas RAG con contexto extenso: leer en su sitio la cache del objetivo evita la caida de aceptacion que sufren los borradores de ventana deslizante mas alla de 2K tokens, algo critico cuando se concatenan muchos fragmentos recuperados.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el checkpoint sirve como referencia reproducible frente a MTP nativo, DFlash2, DFly2, DMTP y Nikolai/DSpark bajo el mismo presupuesto de entrenamiento on-policy.
- Despliegue con memoria restringida en GPU unica: el borrador no asigna una cache KV separada y comparte embeddings y LM head con el objetivo, lo que reduce el presupuesto de memoria adicional frente a un borrador independiente.

## Benchmarks y rendimiento

Longitud media aceptada en 3.000 trayectorias de horizonte largo en SGLang (SpecDiag):

| Modelo | Code & SWE | Agent & Struct. | Math & STEM | RAG & Chat | Overall (Greedy) | Overall (Sampling) |
|---|---|---|---|---|---|---|
| Native MTP-617 | 2,76 | 2,74 | 2,55 | 2,54 | 2,67 | 2,60 |
| DFlash2-B | 3,65 | 3,38 | 3,17 | 2,84 | 3,05 | 2,93 |
| DFlash2-C (`B = 15`) | 3,91 | 3,55 | 3,29 | 2,89 | 3,15 | 3,02 |
| DMTP | 4,16 | 4,07 | 3,45 | 3,32 | 3,83 | 3,67 |
| DSpine2 | 4,56 | 4,43 | 3,84 | 3,60 | 4,24 | 4,14 |

Longitud media aceptada en ocho benchmarks (`B = 7` tokens de borrador, mismo presupuesto de entrenamiento on-policy para todos los borradores):

| Modelo | GSM8K | MATH-500 | MBPP | HumanEval | MT-Bench | LongSpec | CodeSpan | LongSWE | Macro-8 (`T = 0 / 1`) |
|---|---|---|---|---|---|---|---|---|---|
| DSpark | 3,97 | 4,35 | 3,63 | 3,84 | 2,26 | 2,66 | 2,84 | 3,28 | 3,35 / 3,15 |
| DFlash2 | 4,16 | 4,46 | 3,74 | 4,02 | 2,34 | 2,84 | 3,10 | 3,46 | 3,51 / 3,25 |
| DFly2 | 4,54 | 4,78 | 4,10 | 4,42 | 2,55 | 3,47 | 4,11 | 4,16 | 4,02 / 3,82 |
| DSpine2 | 4,83 | 5,00 | 4,33 | 4,68 | 2,73 | 3,70 | 4,34 | 4,39 | 4,25 / 4,04 |

Nota metodologica: estas cifras miden longitud media aceptada de tokens borrador, no calidad de la generacion final; la calidad la determina el modelo objetivo Qwen4-35B-A3B. La aceleracion maxima declarada en SGLang es de 3,15x.

## Requisitos de hardware

- VRAM del borrador: no disponible como cifra oficial. El repositorio pesa 2,3 GB en safetensors y el ejemplo oficial de SGLang lo carga sin cuantizar (`--speculative-draft-model-quantization unquant`); a partir del peso en disco puede estimarse el consumo de pesos, pero la model card no publica una cifra de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. La configuracion de ejemplo usa `--tp-size 1`, es decir, una sola GPU, con `--mem-fraction-static 0.88`, `--max-running-requests 32` y `--cuda-graph-max-bs-decode 32`.
- Encaje en GPU de consumo: no se indica. El presupuesto dominante es el del modelo objetivo Qwen4-35B-A3B (35B parametros totales, MoE), no el del borrador.
- Opciones de despliegue: SGLang 1.0.0 con el plugin DSpine (`--speculative-algorithm DSPINE2`). No se documentan rutas para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de servidor relevantes en el ejemplo oficial: `--mamba-radix-cache-strategy extra_buffer`, `--max-mamba-cache-size 160`, `--context-length 8192`, `--max-total-tokens 32768`, `--chunked-prefill-size 4096`, `--disable-prefill-cuda-graph`, `--no-ple-offload-embedding`, `--trust-remote-code`.
- Latencia y throughput: la model card solo reporta la aceleracion de extremo a extremo de hasta 3,15 veces en SGLang y 4,25 de longitud media aceptada en Macro-8; no se publican valores absolutos de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

Comparativa frente a otros borradores para el mismo objetivo y con el mismo presupuesto de entrenamiento on-policy:

| Modelo | Bloque de borrador | Macro-8 (`T = 0`) | Overall SpecDiag (Greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpine2 | `B = 7` | 4,25 | 4,24 | apache-2.0 | Hugging Face (repo tencent/Qwen4-35B-A3B-DSpine2-b8) |
| DFly2 | `B = 7` | 4,02 | no disponible | no disponible | no disponible |
| DFlash2-C | `B = 15` | 3,51 (DFlash2, `B = 7`) | 3,15 | no disponible | no disponible |
| DMTP | no disponible | no disponible | 3,83 | no disponible | no disponible |
| Native MTP-617 | no disponible | no disponible | 2,67 | no disponible | nativo en el modelo objetivo |

Frente al borrador nativo MTP-617 del modelo objetivo, DSpine2 sube la longitud media aceptada de 2,67 a 4,24 en SpecDiag (ganancia de 1,57 tokens por paso). Frente a DFlash2-C, que usa un bloque de borrador mas del doble de grande (`B = 15`), DSpine2 obtiene 4,24 frente a 3,15 con `B = 7`.

## Limitaciones y advertencias

- No es un modelo autonomo: `inference: false` en la model card. Requiere el modelo objetivo Qwen4-35B-A3B y el plugin DSpine; no puede usarse con la libreria `transformers` estandar ni como generador independiente.
- Acoplamiento fuerte al framework: la unica ruta documentada es SGLang 1.0.0 con el plugin DSpine y la bandera `--speculative-algorithm DSPINE2`. No hay soporte documentado en otros servidores.
- Acoplamiento fuerte al objetivo: solo es valido para Qwen/Qwen4-35B-A3B; sus pesos de embeddings y LM head son los del objetivo congelados, y la arquitectura depende de su cache de atencion dispersa y de sus estados GDN.
- Las metricas publicadas miden tasa de aceptacion y aceleracion, no calidad de respuesta; no deben interpretarse como evaluaciones de MMLU, HumanEval o GSM8K del propio borrador.
- Riesgo de alucinacion: no aplica en el sentido habitual, porque el modelo objetivo verifica todos los tokens candidatos; el unico efecto de un borrador debil es perdida de velocidad, no degradacion de la salida.
- Idiomas soportados: no disponibles. No se puede confirmar que la tasa de aceptacion se mantenga igual en castellano que en ingles, dado que las evaluaciones publicadas son en conjuntos mayoritariamente en ingles.
- Sesgos: no disponibles; el borrador hereda el espacio de embeddings del objetivo y no se han publicado analisis de sesgo especificos.
- Licencia Apache 2.0 con `trust-remote-code` necesario en SGLang, lo que implica ejecutar codigo remoto del repositorio; conviene revisar el plugin DSpine antes de desplegarlo en entornos regulados.
- Los resultados de aceleracion dependen de la carga (lotes concurrentes, longitud de contexto, prefill fragmentado) y de la configuracion de cache mamba (`--max-mamba-cache-size 160`); con otras configuraciones las cifras de hasta 3,15x pueden no reproducirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe tecnico (arXiv 2612.42290): https://arxiv.org/pdf/2612.42290
- Pagina del proyecto DSpine: https://dspine-project.github.io
- Repositorio GitHub de DSpine: https://github.com/Tencent/DSpine
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/dspine
