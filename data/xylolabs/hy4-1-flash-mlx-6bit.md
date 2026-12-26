# Xylolabs/Hy4.1-flash-MLX-6bit

## Resumen
Hy4.1-flash-MLX-6bit es una cuantizacion en 6 bits en formato MLX del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs. El modelo base es un transformer MoE nativo multimodal que acepta texto e imagen y que, segun la model card de Tencent, suma 220B parametros totales (incluidos 64B de parametros Engram) con 12B parametros activos por token y una ventana de contexto de hasta 1M tokens. La cuantizacion emplea 6 bits, pesa 184,7 GB y esta pensada para servirse con oMLX.

La relevancia de esta ficha es practica: es una variante orientada a Mac Apple Silicon y a MLX CUDA que reduce el peso del modelo respecto a la referencia INT4 de terceros (221,1 GB) y menor divergencia KL frente al modelo BF16 en las cuatro pruebas publicadas. El repo incluye pesos safetensors y una tabla de precision con KL y tasa Top-1.

No es un modelo nuevo entrenado desde cero, sino un artefacto de cuantizacion: la arquitectura, el entrenamiento y las capacidades provienen de tencent/Hy4.1-flash. Este fichero no documenta datos de entrenamiento ni benchmarks de tareas estandar; solo metricas de fidelidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (backbone de 42 capas: 1 capa densa y 41 MoE; atencion hibrida con atencion dispersa IndexPool y sliding-window attention en ratio 1:3; LatentMoE; identity Hyper-Connections) con encoder de vision SigLIP2-So400m-Patch16-Res512 y proyector MLP; borrador integrado DFly2.1 de 5 capas |
| Parametros totales | 220B (incluidos 64B de parametros Engram), segun la model card del modelo base |
| Parametros activos | 12B por token (MoE) |
| Longitud de contexto | Hasta 1M tokens (modelo base) |
| Tipos de cuantizacion | 6-bit (MLX); existen variantes MLX 4-bit y MLX 3-bit del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (campo `license: other`, `license_name: tencent-hy-license`) |
| Formato de pesos | MLX, safetensors (biblioteca `mlx`, servido con oMLX) |

## Arquitectura y entrenamiento
El backbone de lenguaje tiene 42 capas, con una capa feed-forward densa y 41 capas MoE. La atencion es hibrida: intercala atencion dispersa (IndexPool) y sliding-window attention en proporcion 1:3, y los expertos enrutados operan en LatentMoE. El flujo de informacion entre capas se apoya en identity Hyper-Connections (iHC). Para la entrada visual se anade un encoder de vision adaptado de SigLIP2-So400m-Patch16-Res512 conectado al backbone mediante un proyector MLP. Ademas, el paquete incorpora un borrador DFly2.1 de 5 capas y 0,85B parametros que reutiliza la cache KV y los indices dispersos del modelo objetivo para decodificacion especulativa de contexto largo con coste constante y bajo.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no se ha facilitado informacion en el material disponible: no disponible. Lo que si documenta este repositorio es el proceso de cuantizacion a 6 bits en MLX. Segun el autor, esta cuantizacion presenta una divergencia KL de 0,0039 frente a la salida BF16 en sus propias respuestas, 0,0083 en WikiText-2, 0,0134 en un conjunto held-out y 0,0037 en modo thinking, con una tasa Top-1 del 98,7%; la comparativa frente a ddark-il INT4 da 0,0367, 0,0617, 0,0558 y 0,0330 respectivamente, con Top-1 del 96,2%.

## Capacidades
- Generacion de texto y razonamiento, con un modo thinking gestionado mediante etiquetas think y desactivable por peticion con `reasoning_effort: "no_think"`.
- Comprension multimodal imagen-texto (`image-text-to-text`): acepta imagenes junto a texto y genera respuesta textual.
- Conversacion multiturno con pipeline `conversational`.
- Contexto largo de hasta 1M tokens, con soporte de decodificacion especulativa de bajo coste mediante el borrador integrado DFly2.1.
- Capacidades de trabajo de conocimiento cotidiano, desarrollo frontend y uso de ordenador (computer use), segun las mejoras declaradas para el modelo base.
- Multilinguismo limitado a ingles y chino.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso
- Asistente multimodal de escritorio: el modelo recibe capturas de pantalla junto con la pregunta del usuario y mantiene el hilo gracias a su ventana de 1M tokens, lo que permite analisis de documentos extensos o conversaciones muy largas sin recorte de contexto.
- Automatizacion front-end: generacion de componentes y correccion iterativa de interfaces a partir de capturas o descripciones, integrable en un servidor OpenAI-compatible en `http://localhost:8000/v1`.
- Computer use y agentes: el modelo base declara mejoras especificas en computer use y en flujos agente, por lo que se puede usar como planificador de acciones sobre interfaces graficas en tareas encadenadas de varios pasos.
- Analisis de imagenes en idioma chino e ingles: clasificacion y extraccion de informacion de capturas, formularios o graficos en entornos双语 en/zh sin necesitar modelos separados por idioma.
- Razonamiento con esfuerzo ajustable: empleo de modo thinking para tareas que requieren cadena de razonamiento y desactivacion con `reasoning_effort: "no_think"` para respuestas rapidas de baja latencia, segun la naturaleza de la peticion.
- Evaluacion y despliegue en estaciones Apple Silicon: entorno de pruebas local en un Mac con al menos 256 GB de memoria para validar prompts, plantillas y plantillas de vision antes de llevar el modelo a servidores.
- Serve en un solo nodo con oMLX para prototipados internos, aprovechando la API compatible con OpenAI y la decodificacion especulativa para generacion de contexto largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u similares) en la informacion disponible. Las unicas metricas publicadas corresponden a fidelidad de la cuantizacion:

| Cuantizacion | Tamano | KL (respuestas propias) | KL WikiText-2 | KL held-out | KL thinking | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 184,7 GB | 0,0039 | 0,0083 | 0,0134 | 0,0037 | 98,7% |
| ddark-il INT4 para oMLX | 221,1 GB | 0,0367 | 0,0617 | 0,0558 | 0,0330 | 96,2% |

Menor KL es mejor. Top-1 indica la frecuencia con la que ambos modelos eligen el mismo token.

## Requisitos de hardware
- Memoria: 184,7 GB solo para los pesos, mas el contexto; el autor indica un minimo de 256 GB de memoria Apple Silicon (Mac).
- GPU recomendadas: no se especifican modelos concretos de NVIDIA; la model card menciona MLX CUDA en versiones 0.32.5 y 0.33.0 como opcion para GPU NVIDIA.
- Ajuste en GPU consumer: no disponible; el tamano de 184,7 GB de pesos excluye su carga en GPU de consumo habitual.
- Despliegue: oMLX 0.8.9 o superior (`omlx serve --model-dir ~/models`, API en `http://localhost:8000/v1`, nombre de modelo `Hy4.1-flash-MLX-6bit`). Tambien existen libras de inferencia para el modelo base: vLLM y SGLang, y soporte de Transformers.
- Nota para CUDA: en NVIDIA GPU el autor recomienda `--max-concurrent-requests 1` (MLX CUDA 0.32.5 y 0.33.0 mezcla peticiones concurrentes) y, en CUDA 0.32.5, reducir el tamano de los chunks de prompt de oMLX de 4.096 a 2.048 tokens.
- Latencia y throughput estimados: no disponible.
- Alternativas de menor huella del mismo autor: MLX 4-bit y MLX 3-bit, que reducen la memoria necesaria a cambio de mayor perdida de fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Fidelidad (KL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash-MLX-6bit (Xylolabs) | 220B totales, 12B activos | 1M tokens | 6-bit MLX | 0,0039 / 98,7% | Tencent Hy License 1.0 | Hugging Face, oMLX |
| Hy4.1-flash-MLX-4bit (Xylolabs) | 220B totales, 12B activos | 1M tokens | 4-bit MLX | no disponible | Tencent Hy License 1.0 | Hugging Face |
| Hy4.1-flash-MLX-3bit (Xylolabs) | 220B totales, 12B activos | 1M tokens | 3-bit MLX | no disponible | Tencent Hy License 1.0 | Hugging Face |
| Hy4.1-flash-INT4-oMLX-g64 (ddark-il) | 220B totales, 12B activos | 1M tokens | INT4 | 0,0367 / 96,2% | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4.1-flash (BF16 base) | 220B totales, 12B activos | 1M tokens | BF16 | referencia | Tencent Hy License 1.0 | Hugging Face, ModelScope, AtomGit |

## Limitaciones y advertencias
- Es una cuantizacion de un modelo base; cualquier limitacion, sesgo o fallo del modelo Hy4.1-flash se hereda. No se ha documentado la composicion del dataset de entrenamiento ni las medidas de mitigacion de sesgos.
- Riesgo de alucinacion no cuantificado en el material disponible; no hay evaluaciones de tareas que permitan estimarlo.
- Idiomas: solo ingles y chino. El castellano no figura como idioma soportado.
- Licencia: Tencent Hy License, Version 1.0 (campo `license: other`). Se deben consultar LICENSE y NOTICE antes de cualquier uso comercial; no se proporciona en la informacion disponible una descripcion de las restricciones concretas.
- Requisito de memoria muy alto (minimo 256 GB segun el autor), lo que limita el despliegue a equipos Apple Silicon de gama alta o a infraestructura con GPU NVIDIA de gran capacidad.
- Limitacion conocida de MLX CUDA en las versiones 0.32.5 y 0.33.0 con peticiones concurrentes; hay que forzar concurrencia 1 y reducir chunks de prompt con la 0.32.5.
- El modo thinking es el comportamiento por defecto; para respuestas sin razonamiento hay que enviar `reasoning_effort: "no_think"`.
- El recuento de parametros del repo no esta verificado; no debe usarse para inferir el tamano del archivo ni la VRAM (el propio autor indica que el tamano del recuento de parametros no esta verificado).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente, sin validacion comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Modelo base en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- oMLX: https://github.com/jundot/omlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-3bit
- Variante INT4 de terceros para oMLX: https://huggingface.co/ddark-il/Hy4.1-flash-INT4-oMLX-g64
- Documentacion de benchmarks en el repo: https://huggingface.co/Xylolabs/Hy4.1-flash-MLX-6bit/blob/main/BENCHMARKS.md
