# nvidia/Qwen4-35B-A3B-NVFP4

## Resumen

NVIDIA Qwen4-35B-A3B-NVFP4 es la version cuantizada en NVFP4 (W4A4) del modelo Qwen4-35B-A3B de Alibaba, publicada por NVIDIA mediante su herramienta Model Optimizer. Se trata de un transformer autorregresivo con arquitectura Mixture of Experts (MoE) que acepta texto e imagenes como entrada y genera texto, con una longitud de contexto de hasta 1.048.576 tokens.

El checkpoint reduce el peso de 113,65 GB en BF16 a 46,88 GB en NVFP4, lo que facilita el despliegue en produccion de sistemas de agentes, chatbots y pipelines RAG. Los pesos de los expertos MoE enrutados y sus activaciones se cuantizan a NVFP4, la tabla de embeddings n-gram de 20,5B parametros usa FP8 E4M3 con una escala compartida entre 128 fragmentos, y el resto de pesos en coma flotante permanece en BF16.

La relevancia actual reside en que permite ejecutar un modelo MoE de gran tamano con contexto de un millon de tokens sobre hardware NVIDIA Blackwell usando vLLM con soporte de precision mixta de ModelOpt, manteniendo metricas de evaluacion equivalentes o ligeramente superiores a la version BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | no disponible (el nombre del modelo indica 35B; la model card solo detalla una tabla de embeddings de 20,5B parametros) |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere ~3B activos, sin confirmar en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos MoE enrutados; FP8 E4M3 en tabla de embeddings; BF16 en resto de pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria Model Optimizer) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer autorregresivo con arquitectura Mixture of Experts. NVIDIA no entrena el modelo desde cero: aplica cuantizacion post-entrenamiento (PTQ) con Model Optimizer sobre el checkpoint oficial de Qwen. La cuantizacion afecta a los pesos y activaciones de los expertos MoE enrutados, que pasan a NVFP4 (4 bits en pesos y activaciones), mientras que la tabla de embeddings n-gram de 20,5B parametros se almacena en FP8 E4M3 con una unica escala compartida entre 128 fragmentos y el resto de pesos en coma flotante se mantiene en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La evaluacion publicada se realizo con cuatro GPU NVIDIA GB300 usando paralelismo de expertos, cache KV en BF16 y sin prediccion multi-token, con temperatura 1.0, top_p 0.95, top_k 20, reasoning_effort=xhigh y hasta 131.072 tokens nuevos.

## Capacidades

- Generacion de texto autorregresiva con contexto de hasta 1.048.576 tokens.
- Entrada multimodal: acepta prompts de texto con imagenes opcionales.
- Razonamiento multimodal evaluado en MMMU-Pro (73,36% en NVFP4).
- Razonamiento cientifico y de dominio evaluado en GPQA Diamond (86,70%) y SciCode (46,27%).
- Tareas de agente en terminal evaluadas en Terminal-Bench 2.1 (85,67%).
- Seguimiento de instrucciones evaluado en IFBench (52,58%).
- Razonamiento de largo contexto evaluado en AA-LCR (82,44%).
- Modo de razonamiento configurable mediante el parametro reasoning_effort (la evaluacion uso xhigh).
- No se documenta soporte explicito de tool calling, function calling ni capacidades de audio en la informacion disponible.

## Casos de uso

- Sistemas de agentes autonomas: el modelo esta disenado explicitamente para despliegue en sistemas de agentes de IA, con soporte de tareas multi-paso evaluado en Terminal-Bench 2.1 (85,67%), lo que lo hace adecuado para agentes que operan en entornos de terminal y ejecutan secuencias de comandos.
- Chatbots de atencion al cliente: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historial extenso y documentacion de soporte adjunta sin truncar el contexto.
- Pipelines RAG de gran volumen: la combinacion de contexto de un millon de tokens y cuantizacion NVFP4 reduce el coste de memoria por instancia, permitiendo recuperar y procesar muchos documentos por consulta en un unico prompt.
- Analisis de documentos e imagenes: al aceptar imagenes como entrada, puede procesar capturas, diagramas o paginas escaneadas junto con texto, con razonamiento multimodal medido en MMMU-Pro (73,36%).
- Asistencia en programacion cientifica: SciCode (46,27%) y GPQA Diamond (86,70%) indican capacidad para tareas de codigo y razonamiento tecnico, util en entornos de investigacion que requieren asistencia sobre calculos o scripts.
- Despliegue en produccion con vLLM: el checkpoint esta integrado con vLLM y soporta paralelismo de datos y de expertos, lo que permite servir el modelo con `--data-parallel-size 4 --enable-expert-parallel` en clusters Blackwell.
- Evaluacion de instrucciones complejas: IFBench (52,58%) lo hace util en aplicaciones donde el cumplimiento estricto de instrucciones es critico, como generacion de informes con formato fijo.

## Benchmarks y rendimiento

Puntuaciones medias (%), mayor es mejor. Baseline: Qwen4-35B-A3B en BF16.

| Precision | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

Configuracion de evaluacion: temperature=1.0, top_p=0.95, top_k=20, reasoning_effort=xhigh, hasta 131.072 tokens nuevos. La cuantizacion NVFP4 iguala o supera ligeramente a BF16 en cinco de las seis metricas y queda 0,30 puntos por debajo en MMMU-Pro.

## Requisitos de hardware

- El checkpoint ocupa 46,88 GB en disco frente a 113,65 GB en BF16.
- La evaluacion oficial se ejecuto en cuatro GPU NVIDIA GB300 con paralelismo de expertos y cache KV en BF16.
- Microarquitectura soportada: NVIDIA Blackwell. No se declara soporte para generaciones anteriores (Ampere, Hopper) en la informacion disponible.
- Sistema operativo soportado: Linux.
- Motor de ejecucion: vLLM con soporte de Qwen4 y precision mixta de ModelOpt.
- No se proporcionan datos de latencia ni throughput.
- No se confirma que el modelo quepa en GPU de consumo; la arquitectura Blackwell requerida y el peso de 46,88 GB apuntan a despliegue en centros de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B (segun nombre) | 1.048.576 | Apache 2.0 | safetensors NVFP4/FP8/BF16 | Cuantizado por NVIDIA, requiere Blackwell y vLLM con ModelOpt |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (segun nombre) | 1.048.576 | Apache 2.0 | safetensors BF16 | Modelo base, 113,65 GB, sirve de referencia en benchmarks |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion de alternativas en la busqueda proporcionada |

## Limitaciones y advertencias

- El modelo base se entreno con datos de internet que contienen lenguaje toxico y sesgos sociales, por lo que puede amplificar esos sesgos y devolver respuestas toxicas ante prompts toxicos.
- Riesgo de alucinacion: la model card advierte de respuestas inexactas, omision de informacion clave o texto irrelevante o redundante, incluso con prompts no ofensivos.
- La cuantizacion NVFP4 penaliza ligeramente MMMU-Pro (73,36 frente a 73,66 en BF16); el resto de metricas se mantiene o mejora.
- Requiere hardware NVIDIA Blackwell y Linux; no se declara compatibilidad con otras microarquitecturas.
- Requiere una build de vLLM con soporte de Qwen4 y precision mixta de ModelOpt; no se mencionan llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre idiomas soportados ni sobre soporte de tool calling.
- El modelo no es propiedad de NVIDIA; ha sido desarrollado por Qwen y cuantizado por NVIDIA segun requisitos de terceros.
- Licencia Apache 2.0: permite uso comercial y no comercial, pero el despliegue exige pruebas especificas por caso de uso segun la metodologia V-model indicada por NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Reporte de vulnerabilidades NVIDIA: https://www.nvidia.com/en-us/support/submit-security-vulnerability/
