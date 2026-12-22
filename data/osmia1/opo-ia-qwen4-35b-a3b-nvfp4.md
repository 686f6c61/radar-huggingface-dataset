# OSMIA1/OPO-IA-Qwen4-35B-A3B-NVFP4

## Resumen

OPO-IA-Qwen4-35B-A3B-NVFP4 es una re-subida en Hugging Face de `nvidia/Qwen4-35B-A3B-NVFP4`, la version cuantizada en NVFP4 (W4A4) del modelo Qwen4-35B-A3B de Alibaba. El modelo base es un transformer autorregresivo con arquitectura Mixture of Experts (MoE) que acepta texto e imagenes como entrada y genera texto, con una longitud de contexto declarada de hasta 1.048.576 tokens. La cuantizacion la realiza NVIDIA Model Optimizer, que aplica FP4 a los pesos y activaciones de los expertos enrutados (routed MoE experts).

El checkpoint ocupa 46,88 GB frente a los 113,65 GB de la version BF16, lo que reduce a menos de la mitad el espacio necesario para servir el modelo en produccion. La tabla de embeddings n-gram de 20,5B parametros se mantiene en FP8 E4M3 con una escala compartida entre 128 shards, y el resto de pesos en punto flotante permanecen en BF16. Segun la evaluacion publicada por NVIDIA, la cuantizacion NVFP4 mantiene o mejora ligeramente las puntuaciones del modelo BF16 en los benchmarks medidos.

La relevancia actual es doble: por un lado, demuestra que la cuantizacion FP4 de un MoE de este tamano es viable sin degradacion apreciable de calidad; por otro, la ficha original esta orientada a despliegue en hardware NVIDIA Blackwell (GB300) con vLLM o SGLang, lo que la convierte en una referencia practica para equipos que quieran servir modelos de agentes y RAG con huella de memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo con Mixture of Experts (MoE) |
| Parametros totales | No disponible (el modelo base se denomina 35B-A3B; la model card no desglosa el total) |
| Parametros activos | No disponible explicitamente; el sufijo A3B del nombre base sugiere ~3B activos, pero no se confirma en la informacion proporcionada |
| Longitud de contexto | Hasta 1.048.576 tokens (context length up to 1,048,576) |
| Tipos de cuantizacion | NVFP4 (W4A4) en pesos y activaciones de expertos enrutados; FP8 E4M3 en la tabla de embeddings n-gram; BF16 en el resto de pesos flotantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria Model Optimizer) |
| Tamano del repo | 46,9 GB (checkpoint de 46,88 GB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Entradas | Texto e imagenes (prompts con imagenes opcionales) |
| Salidas | Texto (secuencias 1D) |
| Motores de ejecucion | vLLM, SGLang |
| Hardware soportado | NVIDIA Blackwell (probado en GB300); Linux |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer autorregresivo con arquitectura Mixture of Experts. La model card de esta version cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo base de Qwen, que no se incluye en la informacion disponible.

La innovacion tecnica principal de esta ficha es la cuantizacion post-entrenamiento con NVIDIA Model Optimizer: los pesos y activaciones de los expertos enrutados se cuantizan a NVFP4 (W4A4), la tabla de embeddings n-gram de 20,5B parametros usa FP8 E4M3 con una escala compartida entre 128 shards, y el resto de pesos flotantes se conservan en BF16. El resultado es un checkpoint mixto de 46,88 GB frente a 113,65 GB en BF16. La evaluacion publicada se realizo con cuatro GPU NVIDIA GB300, paralelismo de expertos, cache KV en BF16 y sin multi-token prediction. SGLang lee la configuracion de precision mixta directamente del checkpoint, por lo que no requiere flag `--quantization`.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento multimodal: acepta prompts con imagenes opcionales como entrada, con salida en texto.
- Razonamiento y tareas de conocimiento avanzado: los benchmarks GPQA Diamond, AA-LCR e IFBench evaluan razonamiento cientifico, comprension de contexto largo e instrucciones.
- Codigo y tareas de terminal: SciCode y Terminal-Bench 2.1 miden generacion de codigo cientifico y tareas de agente en terminal.
- Razonamiento multimodal: MMMU-Pro evalua razonamiento sobre imagenes.
- Soporte de tool calling y function calling: SGLang se invoca con `--tool-call-parser qwen4`, lo que indica parser dedicado para llamadas a herramientas.
- Modo de razonamiento configurable: la evaluacion usa `reasoning_effort=xhigh`, lo que sugiere niveles de esfuerzo de razonamiento; tambien se usa `--reasoning-parser qwen4`.
- Uso en sistemas de agentes: la model card declara explicitamente el caso de uso en sistemas de agentes de IA, chatbots y sistemas RAG.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de terminal y automatizacion de operaciones: el modelo obtiene 85,67 en Terminal-Bench 2.1 en NVFP4, por lo que es adecuado para tareas de agente basadas en terminal. Se integraria mediante SGLang con `--tool-call-parser qwen4` para ejecutar comandos y encadenar pasos.
- Sistemas RAG sobre documentos extensos: la ventana de 1.048.576 tokens permite incluir corpus largos o muchos documentos recuperados en un unico prompt sin fragmentacion agresiva, lo que simplifica el pipeline de recuperacion.
- Atencion al cliente automatizada: la model card menciona chatbots como caso de uso; el modelo puede gestionar conversaciones multi-turno con contexto largo y, al estar cuantizado a NVFP4, el coste de memoria por instancia se reduce respecto a BF16.
- Razonamiento cientifico y tecnico asistido: GPQA Diamond (86,70) y SciCode (46,27) indican buen rendimiento en preguntas de posgrado y generacion de codigo cientifico, util para asistentes de investigacion.
- Analisis de imagenes con salida textual: al aceptar imagenes como entrada y obtener 73,36 en MMMU-Pro, sirve para tareas de descripcion, extraccion de informacion y razonamiento visual en pipelines documentales.
- Despliegue en produccion con vLLM o SGLang: el checkpoint esta preparado para `vllm serve` con `--data-parallel-size 4 --enable-expert-parallel --max-model-len 393216` o para SGLang con `--tp 1` o `--tp 2`, lo que facilita su integracion en infraestructura existente.
- Evaluacion de instrucciones complejas: IFBench (52,58) mide seguimiento de instrucciones; el modelo es adecuado para tareas donde se requiere cumplir restricciones detalladas en el prompt.

## Benchmarks y rendimiento

Puntuaciones medias (%), mayor es mejor. Terminal-Bench 2.1 mide tareas de agente en terminal; MMMU-Pro mide razonamiento multimodal. Baseline: Qwen4-35B-A3B. Configuracion: temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=xhigh y hasta 131.072 tokens nuevos.

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

La cuantizacion NVFP4 iguala o supera ligeramente al BF16 en cinco de los seis benchmarks; solo MMMU-Pro baja 0,30 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,88 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos, mas la cache KV en BF16 y overhead del motor. Con contexto de 393.216 tokens la cache KV puede ser muy grande; no se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: NVIDIA Blackwell, en concreto GB300. La evaluacion se realizo con cuatro GB300 con paralelismo de expertos; el ejemplo de SGLang se probo en una GB300 con `--tp 1` y tambien funciona con `--tp 2`.
- Cabe en consumer GPU: no disponible; no se menciona compatibilidad con RTX 4090 ni otras GPU consumer. La model card restringe la microarquitectura soportada a NVIDIA Blackwell.
- Opciones de despliegue: vLLM (build con soporte Qwen4 y ModelOpt mixed-precision) y SGLang (nightly `lmsysorg/sglang:dev-cu13`, probado con `nightly-dev-cu13-20261214-42783e2d`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Sistema operativo: Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-Qwen4-35B-A3B-NVFP4 (esta ficha) | 35B-A3B (MoE) | 1.048.576 | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face (re-subida de nvidia/Qwen4-35B-A3B-NVFP4) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B (MoE) | 1.048.576 | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B-A3B (MoE) | 1.048.576 | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face (origen de la re-subida) |

No se dispone en la informacion proporcionada de datos sobre otros modelos comparables de la misma categoria (por ejemplo, otros MoE cuantizados a FP4 de otros fabricantes). La comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos y contenido toxico: la model card advierte de que el modelo base se entreno con datos de internet que contienen lenguaje toxico y sesgos sociales, por lo que puede amplificarlos y devolver respuestas toxicas ante prompts toxicos.
- Alucinacion: la model card indica que el modelo puede generar respuestas inexactas; el texto de limitaciones esta truncado en la informacion disponible.
- Restriccion de hardware: la model card declara compatibilidad unicamente con NVIDIA Blackwell; no se garantiza funcionamiento en otras microarquitecturas.
- Dependencia de motores concretos: requiere un build de vLLM con soporte Qwen4 y ModelOpt mixed-precision, o SGLang nightly; no hay soporte documentado para llama.cpp, Ollama o TGI.
- Contexto practico: aunque la longitud maxima declarada es 1.048.576 tokens, el ejemplo de vLLM usa `--max-model-len 393216`, lo que sugiere que en configuraciones reales se recorta el contexto por memoria.
- Idiomas: no se especifican los idiomas soportados, por lo que no se puede garantizar calidad multilingue.
- Licencia: Apache 2.0 permite uso comercial y no comercial, pero la model card remite a los terminos de descarga de Apache 2.0 como terminos rectores.
- Re-subida de terceros: esta ficha corresponde a una re-subida por OSMIA1 del checkpoint de NVIDIA; conviene verificar la integridad de los pesos frente al repositorio original antes de usarlo en produccion.
- Pruebas de seguridad: la model card recomienda pruebas iterativas con datos especificos del caso de uso siguiendo la metodologia V-model antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-Qwen4-35B-A3B-NVFP4
- Checkpoint original de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer (GitHub): https://github.com/NVIDIA/Model-Optimizer
- vLLM (GitHub): https://github.com/vllm-project/vllm
- SGLang (GitHub): https://github.com/sgl-project/sglang
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Discord del re-subidor: https://discord.gg/hKrYsatX9X
