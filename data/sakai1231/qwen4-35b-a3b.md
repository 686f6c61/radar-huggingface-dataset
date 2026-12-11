# sakai1231/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) publicado en Hugging Face por el usuario sakai1231 bajo licencia Apache 2.0. Segun la model card, reproduce la arquitectura Qwen4 de la familia Qwen y combina un decodificador causal con un codificador de vision, orientado a tareas agenticas de horizonte largo y a la generacion de codigo para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos).

Su diseno es un MoE muy disperso: 35.000 millones de parametros en el modelo de lenguaje con solo 3.000 millones activos, mas 20.000 millones de parametros de embeddings n-gram y 2.000 millones de un modulo MTP (Multi-Token Prediction). El repositorio declara 56.823.261.843 parametros reales en safetensors, lo que cuadra con la suma de los tres bloques. La arquitectura hibrida alterna capas de atencion lineal (Gated DeltaNet) con capas de atencion dispersa (Qwen Sparse Attention) para reducir el coste de cache en secuencias largas.

El dato mas relevante es su ventana de contexto nativa de 1.048.576 tokens, pensada para agentes que mantienen estado durante muchas interacciones. La model card lo presenta como una version abierta de las tecnicas de la serie Qwen4, con mejoras en eficiencia de tokens y en razonamiento multi-paso. Conviene senalar que el repositorio no tiene descargas ni likes y que la model card incluye banners promocionales de terceros, por lo que la procedencia oficial de los pesos no esta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (Gated DeltaNet + Qwen Sparse Attention) con MoE y codificador de vision |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible (la model card no detalla variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado en 10 bloques de 4 capas: tres capas de Gated DeltaNet seguidas de una capa de Qwen Sparse Attention, cada una acompanada de su capa MoE. La dimension oculta es 2048. Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la atencion dispersa emplea 16 cabezas de consulta y 2 de clave-valor con dimension 256, RoPE de 64 dimensiones y un indexador MQA (4 cabezas de consulta, 1 de clave compartida, dimension 128) con presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con dimension intermedia 512. Anade un residual con puerta de 4 ramas y rango de cuello de botella 256, y embeddings n-gram de bigramas y trigramas en la capa 2 (10 millones de entradas).

El modulo MTP consta de una capa entrenada con multiples pasos, actualizada el 2026/12/07 para mejorar la velocidad de generacion sin tocar los pesos principales. La model card indica que el modelo paso por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Tampoco especifica la arquitectura del codificador de vision mas alla de su existencia.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento (thinking) claramente separados.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de entrada visual para tareas de graficos y documentos.
- Generacion de codigo, con enfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de horizonte largo: la ventana de 1M tokens permite mantener estado en tareas prolongadas.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Compatibilidad con tool calling y function calling a traves de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API Qwen Cloud.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Modo de razonamiento con etiquetas think segun la model card.

## Casos de uso

- Agentes de codigo en produccion: con 1M tokens de contexto y MTP, el modelo puede mantener el estado de un repositorio completo y encadenar ediciones multi-archivo en pipelines de CI/CD sin perder el hilo entre iteraciones.
- Desarrollo frontend asistido: la model card destaca su rendimiento en entregables visuales; se usaria para generar componentes, maquetacion y estilos a partir de capturas o especificaciones, aprovechando la entrada de imagen.
- Modelado 3D y videojuegos: generacion de scripts y assets procedurales integrados en herramientas profesionales, donde el contexto largo permite arrastrar la convencion de un proyecto entero.
- Analisis de documentos largos con imagenes: informes, contratos o manuales tecnicos de cientos de paginas con graficos, procesados en una sola pasada gracias al contexto nativo de 1M tokens.
- Automatizacion de flujos de trabajo de conocimiento: tareas de varias horas que requieren planificacion, uso de herramientas y verificacion, donde la eficiencia de tokens reduce el numero de turnos necesarios.
- Atencion al cliente con historial extenso: conversaciones multi-turno con memoria de todo el historial y capacidad de consultar imagenes enviadas por el usuario.
- Despliegue self-hosted en hardware moderado: al activar solo 3B parametros, es viable en una sola GPU para inferencia local con vLLM o SGLang.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numericos no estan disponibles en formato texto en la informacion proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 113,7 GB en safetensors (fp16/bf16). En cuantizacion de 8 bits rondaria los 57 GB; en 4 bits, unos 29 GB. Estas cifras son estimaciones a partir del tamano del repo, no datos publicados.
- GPU recomendadas: para pesos completos en bf16, un nodo multi-GPU (varias A100 80 GB o H100 80 GB); para cuantizacion de 4 bits, una sola A100 80 GB o H100.
- Consumer GPU: con cuantizacion agresiva de 4 bits podria caber en una RTX 4090 de 24 GB, aunque el margen es ajustado y la cache de atencion dispersa anade consumo adicional en contextos largos.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona soporte explicito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles. La model card solo afirma que la eficiencia varia significativamente entre frameworks y recomienda usar las versiones mas recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo) | 56,8B (con embeddings) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-Max (referencia en la model card) | no disponible | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Procedencia no verificada: el repositorio pertenece a un usuario individual (sakai1231) sin descargas ni likes, y la model card incluye banners publicitarios de terceros. No hay confirmacion de que los pesos correspondan a un modelo oficial de Qwen.
- Idiomas no declarados: no se especifica que lenguas soporta, lo que impide garantizar calidad en castellano u otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; la model card no documenta tasas de error ni evaluaciones de fidelidad.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigacion.
- Datos de entrenamiento opacos: no se detalla el corpus, el numero de tokens ni las tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de contaminacion o de comportamiento.
- Contexto largo: aunque se declaran 1M tokens nativos, el rendimiento real en el extremo de la ventana no esta cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero al no estar verificada la autoria conviene revisar la procedencia antes de desplegarlo en produccion.
- Cuantizaciones no documentadas: no hay variantes GGUF ni AWQ publicadas en el repo, lo que limita el despliegue en hardware modesto sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/sakai1231/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
