# nvidia/Qwen4-35B-NVFP4

## Resumen

NVIDIA Qwen4-35B-NVFP4 es la version cuantizada en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, publicada por NVIDIA mediante su herramienta Model Optimizer. Se trata de un transformer autorregresivo con arquitectura de mezcla de expertos (MoE) que acepta entradas de texto e imagen y genera texto, con una longitud de contexto de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que NVIDIA redistribuye un checkpoint pre-cuantizado en FP4 (W4A4) listo para despliegue en produccion sobre hardware Blackwell, reduciendo el peso del checkpoint de 113,65 GB en BF16 a 46,88 GB. El modelo esta pensado para desarrolladores que necesitan integrar un modelo multimodal de contexto largo en sistemas de agentes, chatbots y pipelines RAG sin tener que ejecutar el proceso de cuantizacion por su cuenta.

La licencia es Apache 2.0 y el modelo esta declarado como apto para uso comercial y no comercial. El modelo base no es propiedad de NVIDIA: la model card remite explicitamente a la ficha de Qwen/Qwen4-35B-A3B para los terminos y caracteristicas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Mixture of Experts (MoE) |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 35B y la model card menciona una tabla de embeddings n-gram de 20,5B parametros |
| Parametros activos | No disponible (el sufijo A3B del modelo base sugiere aproximadamente 3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en pesos y activaciones de expertos MoE enrutados; FP8 E4M3 en la tabla de embeddings n-gram (una escala compartida por 128 shards); BF16 en el resto de pesos en coma flotante; KV cache en BF16 en la evaluacion |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria Model Optimizer); tamano del repo 46,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer autorregresivo con arquitectura de mezcla de expertos, derivado de Qwen4-35B-A3B. La cuantizacion se aplica mediante NVIDIA Model Optimizer en dos regimenes distintos: los pesos y activaciones de los expertos MoE enrutados se cuantizan a NVFP4 (W4A4), mientras que la tabla de embeddings n-gram de 20,5B parametros se almacena en FP8 E4M3 con una unica escala compartida entre 128 shards. El resto de pesos en coma flotante permanecen en BF16. El resultado es un checkpoint de 46,88 GB frente a los 113,65 GB de la version BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card tampoco detalla innovaciones de inferencia como decodificacion especulativa o atencion lineal. La evaluacion publicada se realizo con cuatro GPU NVIDIA GB300, paralelismo de expertos, KV cache en BF16 y sin multi-token prediction.

## Capacidades

- Generacion de texto en modalidad texto e imagen (entrada multimodal con prompts que pueden incluir imagenes).
- Razonamiento multimodal: la model card reporta resultados en MMMU-Pro, benchmark de razonamiento multimodal.
- Razonamiento cientifico y de dominio: evaluado en GPQA Diamond y SciCode.
- Tareas de agente en terminal: evaluado en Terminal-Bench 2.1, lo que indica soporte para flujos de agente basados en terminal.
- Seguimiento de instrucciones: evaluado en IFBench.
- Razonamiento de contexto largo: evaluado en AA-LCR y con ventana de hasta 1.048.576 tokens.
- Modo de razonamiento configurable: la evaluacion usa `reasoning_effort=xhigh`, lo que implica un parametro de esfuerzo de razonamiento ajustable.
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.
- No se menciona soporte de audio ni de salida multimodal (la salida es unicamente texto).

## Casos de uso

- Sistemas de agentes autonomos en terminal: el modelo esta evaluado en Terminal-Bench 2.1 (85,67 en NVFP4), por lo que es adecuado para agentes que ejecutan comandos, interpretan salida de shell y encadenan pasos multi-turno sobre un entorno Linux.
- Analisis de documentos extensos y RAG de gran escala: con 1.048.576 tokens de contexto puede ingerir repositorios completos, expedientes o bases documentales sin troceado agresivo, lo que simplifica pipelines RAG que de otro modo requeririan recuperacion fina.
- Asistentes tecnicos con entrada de imagenes: al aceptar prompts con imagenes, sirve para soporte tecnico que recibe capturas de pantalla, diagramas o fotografias de componentes y debe razonar sobre ellas junto a texto.
- Razonamiento cientifico asistido: los resultados en GPQA Diamond (86,70) y SciCode (46,27) lo hacen utilizable como copiloto en tareas de fisica, quimica y generacion de codigo cientifico.
- Generacion de codigo en pipelines de CI/CD: con 46,88 GB de checkpoint y despliegue en vLLM, puede servirse como endpoint de generacion de codigo y revision automatizada en infraestructura con GPU Blackwell.
- Chatbots de atencion al cliente multi-turno: la ventana de contexto larga permite mantener historiales extensos y documentacion de producto en el mismo prompt, reduciendo perdida de contexto en conversaciones largas.
- Evaluacion de instrucciones complejas: el resultado en IFBench (52,58) lo hace apto para tareas donde el cumplimiento estricto de restricciones de formato y contenido es critico.

## Benchmarks y rendimiento

Puntuaciones medias (%), mas alto es mejor. La evaluacion se realizo con temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=xhigh y hasta 131.072 tokens nuevos.

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 (base Qwen4-35B-A3B) | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

La cuantizacion NVFP4 mantiene o mejora ligeramente el rendimiento del modelo base en cinco de los seis benchmarks, con una caida de 0,30 puntos en MMMU-Pro. La reduccion de tamano del checkpoint es de 113,65 GB a 46,88 GB.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 46,88 GB en disco; la VRAM necesaria para inferencia es mayor por el KV cache y las activaciones, pero no se proporciona una cifra concreta. La evaluacion se realizo con KV cache en BF16 y contexto maximo de 393.216 tokens en el comando de ejemplo, lo que implica requisitos de memoria adicionales proporcionales al contexto.
- GPU recomendadas: NVIDIA Blackwell (la model card declara compatibilidad con microarquitectura Blackwell). La evaluacion uso cuatro NVIDIA GB300 con paralelismo de expertos.
- GPU de consumo: no se indica compatibilidad con GPU de consumo; la microarquitectura requerida (Blackwell) y el tamano del checkpoint hacen improbable el despliegue en una unica GPU de consumo.
- Opciones de despliegue: vLLM con soporte de Qwen4 y de precision mixta de ModelOpt. Comando de ejemplo de la model card: `vllm serve nvidia/Qwen4-35B-NVFP4 --data-parallel-size 4 --enable-expert-parallel --max-model-len 393216`.
- Sistema operativo: Linux.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA Qwen4-35B-NVFP4 | 35B (nominal, MoE) | 1.048.576 | Apache 2.0 | safetensors NVFP4 | Cuantizado W4A4, checkpoint 46,88 GB, requiere Blackwell |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (nominal, MoE) | 1.048.576 | Apache 2.0 | safetensors BF16 | Modelo base, checkpoint 113,65 GB, rendimiento de referencia en la tabla de benchmarks |
| Alternativas de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Sesgos: el modelo base se entreno con datos de internet que contienen lenguaje toxico y sesgos sociales; la model card advierte de que puede amplificar esos sesgos y devolver respuestas toxicas ante prompts toxicos.
- Alucinacion: la model card reconoce que el modelo puede generar respuestas inexactas, omitir informacion clave o incluir texto irrelevante o redundante, incluso con prompts no ofensivos.
- Idioma: no se especifican los idiomas soportados; no hay garantia documentada de calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial y no comercial, pero el uso esta sujeto a los terminos del modelo base Qwen4-35B-A3B, que la model card enlaza como referencia.
- Hardware: la model card declara compatibilidad unicamente con NVIDIA Blackwell y Linux; no hay soporte documentado para otras arquitecturas de GPU ni para CPU.
- Contexto: aunque el modelo admite hasta 1.048.576 tokens, el ejemplo de despliegue limita `--max-model-len` a 393.216, lo que sugiere que el contexto maximo efectivo depende de la memoria disponible.
- Produccion: la model card recomienda pruebas iterativas especificas del caso de uso (metodologia V-model) antes del despliegue, y no se proporcionan datos de latencia ni throughput.
- Dato no verificado: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Reporte de vulnerabilidades y problemas de IA de NVIDIA: https://www.nvidia.com/en-us/support/submit-security-vulnerability/
