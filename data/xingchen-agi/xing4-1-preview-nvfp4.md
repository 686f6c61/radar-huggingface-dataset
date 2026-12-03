# XingChen-AGI/Xing4.1-Preview-NVFP4

## Resumen

Xing4.1-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology (Beijing) Co., Ltd., dentro de la familia Xing (anteriormente TeleChat). El modelo está disenado especificamente para tareas de codigo agentico y flujos de trabajo de agentes de largo horizonte, con una ventana de contexto nativa de 1M tokens. Emplea una arquitectura que combina Multi-head Latent Attention (MLA) con DeepSeek Sparse Attention (DSA), tomada de DeepSeek V3.2.

La relevancia tecnica del modelo reside en su co-diseno hardware-software para los aceleradores Ascend 910C de Huawei: fue entrenado con 8.192 chips Ascend 910C y el framework MindSpore, con decisiones arquitectonicas (atencion dispersa basada en operaciones matriciales, arquitectura ancha y poco profunda de 45 capas) orientadas a maximizar la utilizacion de las unidades Cube del hardware. Esto lo convierte en un caso de referencia para el ecosistema de computo no-NVIDIA.

El checkpoint publicado en este repositorio es una conversion a formato PyTorch (safetensors) cuantizada en NVFP4 (8-bit, mediante modelopt), con 144.009 millones de parametros almacenados. La model card indica 285B parametros totales y 17B activos por token; la discrepancia con el dato de safetensors debe tenerse en cuenta al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (MoE) con MLA + DeepSeek Sparse Attention (DSA), transformer de 45 capas |
| Parametros totales | 285B (segun model card); 144.009.019.904 en safetensors del repo NVFP4 |
| Parametros activos | 17B por token |
| Longitud de contexto | 1M tokens (nativo) |
| Tipos de cuantizacion | NVFP4 (8-bit, modelopt) en este repo; pesos nativos en MindSpore; formato PyTorch disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch/Transformers); MindSpore nativo en repo separado |
| Hidden size | 4096 |
| Dense FFN intermediate | 18432 |
| Vocabulario | Personalizado para agentes y codigo (reduce tokens un 16% en agentes y 23% en codigo) |
| Hardware de entrenamiento | 8.192 Ascend 910C + MindSpore |
| Tamano del repo | 184,2 GB |

## Arquitectura y entrenamiento

Xing4.1-Preview es un transformer MoE disperso que integra Multi-head Latent Attention (MLA), que comprime las representaciones Key-Value para reducir el coste de memoria en contexto largo, junto con DeepSeek Sparse Attention (DSA), que reduce la complejidad computacional de la atencion en secuencias largas. La eleccion de DSA frente a alternativas de atencion lineal hibrida (KDA, GDN) se justifica porque DSA se apoya principalmente en operaciones de multiplicacion matricial, mejor alineadas con las unidades Cube de los Ascend 910C, cuyo rendimiento vectorial esta mas limitado.

El diseno adopta una arquitectura "ancha y poco profunda" (45 capas, hidden size 4096, FFN denso de 18432) para incrementar la intensidad aritmetica y la reutilizacion de datos en los operadores matriciales, reduciendo a la vez la sobrecarga secuencial por capa (normalizacion, activaciones, movimiento de datos). El entrenamiento empleo una estrategia de paralelismo hibrido ("shard dentro de super-pods, replica entre super-pods") que elimina el pipeline parallelism y solapa comunicacion AllGather/ReduceScatter/AllReduce con el computo backward. El vocabulario fue personalizado mediante estadisticas de subpalabras, frecuencias y pointwise mutual information sobre corpus de trayectorias de agentes, tool calls y repositorios de codigo.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Codigo agentico: generacion de frontend, analisis de datos y comprension de documentos largos.
- Razonamiento complejo y tareas de agentes de largo horizonte (long-horizon agent tasks).
- Integracion con harnesses de agentes: evaluado con Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Soporte de tool calling / function calling (implicito en el diseno para trayectorias de agentes y tool calls).
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad con frameworks de inferencia SGLang y vLLM ademas de Transformers.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede operar dentro de harnesses como Claude Code o Codex para resolver tareas de programacion multi-paso, gracias a su contexto de 1M tokens que permite mantener el estado del repositorio y el historial de herramientas.
- Generacion de frontend: adecuado para producir interfaces web completas a partir de especificaciones, aprovechando su entrenamiento especifico en codigo y su vocabulario optimizado (23% menos tokens en escenarios de codigo).
- Analisis de datos agentico: puede encadenar tool calls para consultar fuentes, procesar resultados y generar informes, con contexto suficiente para mantener datasets y resultados intermedios.
- Comprension de documentos largos: lectura y razonamiento sobre documentos de cientos de miles de tokens (informes, bases de codigo, expedientes) sin truncado, gracias al contexto nativo de 1M.
- Automatizacion de pipelines CI/CD: integracion via vLLM o SGLang para tareas de revision de codigo, generacion de tests y correccion automatizada con soporte de function calling.
- Asistentes tecnicos bilingues (en/zh): atencion a desarrolladores en entornos donde se mezclan documentacion en ingles y chino, con un tokenizador adaptado a ambos dominios.
- Despliegue en infraestructura Ascend: organizaciones con clusters Ascend 910C pueden usar los pesos MindSpore nativos sin depender del ecosistema NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card menciona evaluaciones cualitativas en cargas agenticas (analisis de datos, generacion de frontend, comprension de documentos largos) y con multiples harnesses (Codex, OpenCode, Pi, Claude Code, WorkBuddy), pero no se proporcionan cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el repo NVFP4 ocupa 184,2 GB, por lo que la inferencia en 8-bit requiere al menos ~185 GB de memoria agregada, distribuida en multiples GPU.
- GPU recomendadas: no cabe en una sola GPU consumer. Requiere configuraciones multi-GPU tipo 4x A100 80GB, 4x H100 80GB o superior para el checkpoint NVFP4; los pesos sin cuantizar (285B) requieren agregados mucho mayores.
- GPU consumer: no es viable en RTX 4090 (24 GB) ni en configuraciones de una sola tarjeta consumer; seria necesario un cluster de varias GPU de 24-48 GB con cuantizacion adicional y offloading, con latencia muy alta.
- Hardware nativo: Ascend 910C con pesos MindSpore para el entorno de entrenamiento original.
- Opciones de despliegue: Transformers, SGLang y vLLM (segun la model card). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xing4.1-Preview | 285B (MoE) | 17B | 1M | Apache 2.0 | Entrenado en Ascend 910C/MindSpore; MLA + DSA |
| DeepSeek V3.2 | no disponible en la informacion | no disponible | no disponible | no disponible | Fuente de las tecnicas MLA y DSA adoptadas por Xing4.1 |
| Alternativas MoE de codigo agentico | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La informacion disponible solo permite establecer la relacion tecnica con DeepSeek V3.2 (origen de MLA y DSA). No se han proporcionado datos de otros modelos comparables para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Discrepancia de parametros: la model card indica 285B totales, mientras que el safetensors del repo NVFP4 registra 144B; verificar el checkpoint antes de dimensionar infraestructura.
- Cuantizacion NVFP4: la cuantizacion a 8-bit puede degradar la calidad frente a los pesos nativos; para maxima fidelidad usar el checkpoint MindSpore o PyTorch sin cuantizar.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad factual.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineacion (RLHF/DPO) en la informacion disponible.
- Contexto largo: aunque se declara 1M nativo, no se aportan mediciones de rendimiento (needle-in-a-haystack, etc.) que confirmen la calidad en el extremo de la ventana.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de implementaciones de inferencia (SGLang, vLLM) cuyas licencias deben verificarse por separado.
- Dependencia de hardware: el diseno esta optimizado para Ascend 910C; el rendimiento en GPU NVIDIA puede diferir del reportado por el autor.
- Fecha de publicacion: el modelo se presenta como "Preview" y con fecha de creacion en 2026, lo que sugiere un estado no final.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/XingChen-AGI/Xing4.1-Preview-NVFP4
- Hugging Face (modelo base): https://huggingface.co/XingChen-AGI/Xing4.1-Preview
- Pesos MindSpore: https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview-MindSpore
- GitHub: https://github.com/XingChen-AGI/Xing4.1-Preview
- ModelScope: https://modelscope.cn/models/XingChen-AGI/Xing4.1-Preview
- Modelers: https://modelers.cn/user/XingChen-AGI
- AtomGit: https://atomgit.com/XingChen-AGI
- TeleAI Open Platform: https://www.teleai.com.cn/
- Informe tecnico (arXiv): https://huggingface.co/papers/2611.22115
