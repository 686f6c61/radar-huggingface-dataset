# safestack/Qwen4-35B-A3B-NVFP4

## Resumen

Safestack Qwen4-35B-A3B-NVFP4 es una verificacion de cuantizacion en NVFP4 del modelo Qwen4-35B-A3B de Alibaba, un modelo de lenguaje autorregresivo de arquitectura transformer con mezcla de expertos (MoE). La cuantizacion la realiza NVIDIA Model Optimizer, que convierte los pesos y activaciones de los expertos enrutados a NVFP4 (W4A4), mantiene la tabla de embeddings n-gram de 20,5B parametros en FP8 E4M3 y conserva el resto de pesos flotantes en BF16. El checkpoint resultante ocupa 46,88 GB frente a los 113,65 GB de la version BF16, lo que reduce el peso a menos de la mitad.

El modelo admite contexto de hasta 1.048.576 tokens (1M) y entradas multimodales de texto e imagen, y esta pensado para despliegue en sistemas de agentes, chatbots y RAG. Su relevancia practica reside en que la cuantizacion no degrada la calidad: en las evaluaciones publicadas por NVIDIA, la version NVFP4 iguala o supera ligeramente a la BF16 en todas las pruebas (GPQA Diamond 86,70 frente a 86,53; Terminal-Bench 2.1 85,67 frente a 83,71). La licencia Apache 2.0 permite uso comercial sin restricciones y los motores de inferencia soportados son vLLM y SGLang sobre GPU NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | No disponible el desglose completo; la tabla de embeddings n-gram cuenta con 20,5B parametros |
| Parametros activos | No disponible (el sufijo A3B del nombre base sugiere unos 3B activos, dato no confirmado) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) para expertos MoE enrutados; FP8 E4M3 para la tabla de embeddings n-gram (una escala compartida entre 128 fragmentos); BF16 para el resto de pesos flotantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 46,88 GB) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer autorregresivo con capa de mezcla de expertos: el checkpoint cuantizado distingue entre pesos de los expertos enrutados, la tabla de embeddings n-gram y el resto de pesos flotantes, que reciben precisiones diferentes. La cuantizacion posterior al entrenamiento se realiza con NVIDIA Model Optimizer, que aplica NVFP4 a los pesos y activaciones enrutados (W4A4) y FP8 E4M3 a la tabla de embeddings, que con 20,5B parametros es una fraccion muy significativa del modelo. Este esquema mixto permite retener calidad de representacion en los modulos sensibles mientras se comprime de forma agresiva la parte dominante en computo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO del modelo base. La model card indica unicamente que el modelo base es Qwen/Qwen4-35B-A3B de Alibaba y que fue entrenado con datos rascados de internet que contienen lenguaje toxico y sesgos sociales.

## Capacidades

- Generacion de texto en un solo turno y en conversaciones multi-turno.
- Razonamiento multimodal: acepta prompts con imagenes opcionales, con evaluacion MMMU-Pro publicada.
- Razonamiento cientifico y de dominio experto (GPQA Diamond, SciCode).
- Ejecucion de tareas de agente en terminal (Terminal-Bench 2.1).
- Seguimiento de instrucciones de alta precision (IFBench).
- Razonamiento de contexto largo (AA-LCR, ventana de hasta 1M tokens).
- Soporte de razonamiento configurable: la evaluacion usa `reasoning_effort=xhigh` y el parser `qwen4` de SGLang; no se detalla en la informacion disponible si existe un modo de pensamiento explicito con etiquetas think.
- Tool calling y function calling: SGLang incluye `--tool-call-parser qwen4`.
- Multilingue: no hay datos publicados sobre idiomas soportados.

## Casos de uso

- Agentes de terminal y automatizacion DevOps: el modelo alcanza 85,67 en Terminal-Bench 2.1 en precision NVFP4, por encima de la version BF16, por lo que es adecuado para agentes que ejecutan comandos y resuelven tareas de shell y sistemas.
- Analisis de documentos extensos: la ventana de 1.048.576 tokens permite cargar manuales tecnicos, expedientes o repositorios completos en un solo prompt para tareas de extraccion y resumen, con evaluacion AA-LCR de 82,44.
- RAG sobre base documental: la combinacion de contexto de 1M tokens y salida de texto permite construir pipelines de recuperacion aumentada con muchos fragmentos en contexto, gracias al checkpoint de 46,88 GB que reduce las necesidades de memoria frente a BF16.
- Asistencia cientifica y calculo tecnico: las puntuaciones de 86,70 en GPQA Diamond y 46,27 en SciCode respaldan usos de resolucion de problemas de grado universitario y generacion de codigo cientifico.
- Atencion a cliente multimodal: la entrada admite imagenes junto a texto, de modo que el modelo puede procesar capturas de pantalla, fotos de productos o documentos escaneados en flujos de soporte.
- Automatizacion con tool calling: SGLang expone un parser de llamadas a herramientas (`--tool-call-parser qwen4`), lo que permite integrar el modelo en orquestadores de agentes que consultan APIs externas o bases de datos a traves de function calling.
- Despliegue en infraestructura Blackwell: el modelo esta optimizado para GPU NVIDIA Blackwell y se sirve con vLLM o SGLang, lo que encaja en entornos de produccion con GB300 o generaciones equivalentes.

## Benchmarks y rendimiento

Resultados publicados en la model card (media en %, mayor es mejor; temperatura 1,0, top_p 0,95, top_k 20, `reasoning_effort=xhigh` y hasta 131.072 tokens nuevos):

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 (base Qwen4-35B-A3B) | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

La version NVFP4 supera a la BF16 en cinco de las seis pruebas y queda 0,30 puntos por debajo en MMMU-Pro. La evaluacion se realizo en cuatro GPU NVIDIA GB300 con paralelismo de expertos, KV cache en BF16 y sin prediccion multi-token.

## Requisitos de hardware

- El unico dato de VRAM publicado es el tamano del checkpoint: 46,88 GB frente a 113,65 GB en BF16. La model card no indica cifras de VRAM de inferencia (debe sumarse la cache KV en BF16 y los buffers de activacion).
- Hardware compatible: microarquitectura NVIDIA Blackwell. La model card solo lista esta familia.
- La evaluacion de referencia se ejecuto en cuatro NVIDIA GB300 con `--data-parallel-size 4 --enable-expert-parallel` y `--max-model-len 393216`.
- SGLang se probo en una sola GPU GB300 con `--tp 1`; segun la model card, `--tp 2` tambien funciona. No se indica si cabe en GPU consumer como RTX 4090; no hay dato al respecto, pero la compatibilidad de microarquitectura restringida a Blackwell y el propio formato NVFP4 lo hacen improbable en esas tarjetas.
- Motores de despliegue: vLLM (con soporte Qwen4 y mixed-precision de ModelOpt) y SGLang (docker `lmsysorg/sglang:dev-cu13`, version nightly). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GPQA Diamond / Terminal-Bench 2.1) | Licencia | Formatos |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (NVIDIA) | MoE; embeddings n-gram de 20,5B; total no disponible | 1.048.576 | 86,70 / 85,67 | Apache 2.0 | NVFP4 + FP8 + BF16 (safetensors) |
| Qwen4-35B-A3B (base, BF16) | MoE; total no disponible | 1.048.576 | 86,53 / 83,71 | Apache 2.0 | BF16 (safetensors, 113,65 GB) |
| Safestack Qwen4-35B-A3B-NVFP4 | Uso del mismo origen (base Qwen/Qwen4-35B-A3B) | 1.048.576 en la model card de referencia | Mismo esquema de cuantizacion NVFP4 | Apache 2.0 | safetensors, 46,9 GB |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada. La comparativa relevante es con el propio modelo base en BF16, que es el que ofrece la referencia para medir la perdida por cuantizacion.

## Limitaciones y advertencias

- Sesgos: el modelo base fue entrenado con datos rascados de internet que contienen lenguaje toxico y sesgos sociales, y la model card advierte de que el modelo puede amplificar esos sesgos y devolver respuestas toxicas ante prompts toxicos.
- Alucinacion: la model card reconoce que el modelo puede generar respuestas inexactas, omitir informacion clave o incluir texto irrelevante o redundante aunque el prompt no sea ofensivo.
- Contexto e idioma: la longitud de contexto publicada (1.048.576) se demostro con `--max-model-len 393216` en vLLM durante la evaluacion; los idiomas soportados no se detallan.
- Licencia: Apache 2.0 debe gobernar la descarga y el uso; se permite uso comercial y no comercial segun la model card, pero cualquier despliegue en produccion requiere pruebas adicionales con datos del caso de uso, siguiendo la metodologia V-model que menciona NVIDIA.
- Hardware: la compatibilidad se limita a microarquitectura BLACKWELL de NVIDIA y a Linux; el checkpoint depende de builds especificos de vLLM o SGLang con soporte de Qwen4 y ModelOpt mixed-precision.
- Integracion: el README de SGLang usa `nvidia/Qwen4-35B-A3B-NVFP4` como ruta y el de vLLM `nvidia/Qwen4-35B-NVFP4`; hay que verificar el identificador correcto antes de desplegar.
- Reputacion del repo: la ficha corresponde a `safestack/Qwen4-35B-A3B-NVFP4` con 0 descargas y 0 likes en el momento de la extraccion; el aviso de NVIDIA indica que el modelo no es propiedad de NVIDIA y que este safetack puede estar replicando un checkpoint, con lo que la trazabilidad debe confirmarse.
- El dato de parametros activos no esta verificado; no debe inferirse el tamano ni la VRAM solo a partir del nombre "A3B".

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/safestack/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Documentacion de vLLM: https://github.com/vllm-project/vllm
- Documentacion de SGLang: https://github.com/sgl-project/sglang
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
