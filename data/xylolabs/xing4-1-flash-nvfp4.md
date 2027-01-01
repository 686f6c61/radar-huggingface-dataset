# Xylolabs/Xing4.1-Flash-NVFP4

## Resumen

Xing4.1-Flash-NVFP4 es una version cuantizada en formato NVFP4 del modelo Xing4.1-Flash, un Mixture-of-Experts (MoE) de 285.000 millones de parametros totales y 17.000 millones de parametros activos por token desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd. (TeleAI). El modelo original esta disenado para tareas agenticas de horizonte largo y generacion de codigo, con una ventana de contexto nativa de 1.048.576 tokens. Esta variante NVFP4, publicada por Xylolabs, reduce el peso del checkpoint a 174,1 GB, lo que permite servirlo en dos GPU NVIDIA H200 con vLLM.

El modelo resuelve problemas de despliegue en produccion: el checkpoint original en BF16 requiere considerablemente mas memoria, mientras que la cuantizacion NVFP4 (grupo 16) mantiene una divergencia KL de 0,0398 y un 93,3% de coincidencia Top-1 frente al modelo BF16 en texto reservado, segun los datos del autor. La arquitectura combina Multi-head Latent Attention (MLA), DeepSeek Sparse Attention (DSA) e IndexShare, y la carga del modelo se realiza como un DeepSeek-V3.2 en vLLM estandar sin plugins adicionales.

La relevancia actual radica en que demuestra un flujo de cuantizacion FP4 listo para produccion sobre un MoE de gran escala con contexto de 1M, con soporte directo en vLLM y licencia Apache 2.0, lo que facilita su adopcion en pipelines de agentes y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (MoE) con Multi-head Latent Attention (MLA), DeepSeek Sparse Attention (DSA) e IndexShare |
| Parametros totales | 285.000 millones |
| Parametros activos | 17.000 millones por token |
| Longitud de contexto | 1.048.576 tokens nativos (1M); la configuracion de ejemplo en vLLM usa 4.096 |
| Tipos de cuantizacion | NVFP4 (grupo 16) en pesos de expertos; LM head, embeddings, atencion, normas, expertos compartidos y MLP de capas 0 a 2 en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PyTorch / Hugging Face Transformers); el original nativo es MindSpore |

## Arquitectura y entrenamiento

Xing4.1-Flash adopta una arquitectura de mezcla dispersa de expertos (MoE) con 285.000 millones de parametros totales y 17.000 millones activos por token. Combina Multi-head Latent Attention (MLA), que comprime las claves y valores mediante proyecciones de bajo rango, DeepSeek Sparse Attention (DSA), que aplica atencion dispersa dinamica, e IndexShare, una tecnica de comparticion de indices entre capas que reduce el coste de indexado. El objetivo de este diseno es disminuir el almacenamiento de KV, el computo de atencion y el coste de la atencion en contextos largos, habilitando de forma nativa una ventana de 1M de tokens.

El entrenamiento se realizo sobre 8.192 chips Ascend 910C con el framework MindSpore, con un diseno de co-optimizacion hardware-software orientado a las caracteristicas de dichos aceleradores (mayor capacidad de computo matricial frente a computo vectorial). Los pesos nativos estan en formato MindSpore; este repositorio proporciona la conversion a PyTorch y safetensors. La variante publicada por Xylolabs aplica cuantizacion NVFP4 a los pesos de los expertos, manteniendo en BF16 el resto de componentes (cabezal de salida, embeddings, atencion, normas, expertos compartidos y MLP de las capas 0 a 2). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en escenarios de agente y codigo.
- Tareas de codigo: generacion de codigo, compatibilidad con frameworks de agentes como Codex, OpenCode, Pi, Claude Code y WorkBuddy.
- Tareas agenticas de horizonte largo y ejecucion multi-paso.
- Generacion de contenido 3D y para Blender.
- Ciberseguridad.
- Analisis de datos y generacion de frontend web.
- Comprension de documentos largos gracias a la ventana nativa de 1M tokens.
- Capacidad multilingue limitada a ingles y chino.
- No se documenta soporte explicito de tool calling, vision, audio ni modo de pensamiento en la informacion proporcionada.

## Casos de uso

- Agente de programacion automatizado: el modelo puede operar dentro de frameworks como Codex o Claude Code para resolver tareas de codigo multi-paso, apoyandose en su ventana de 1M tokens para mantener el contexto de repositorios completos.
- Comprension de documentos extensos: con 1M de tokens nativos, se puede procesar documentacion tecnica extensa o expedientes completos en una sola pasada sin fragmentacion agresiva.
- Generacion de interfaces frontend: el modelo esta orientado a aplicaciones de generacion web frontal, integrable en herramientas de prototipado rapido.
- Analisis de datos: puede emplearse para interpretar y resumir conjuntos de datos y resultados analiticos dentro de flujos de agentes.
- Ciberseguridad: segun el autor, muestra rendimiento estable en tareas de seguridad, util para analisis automatizado de registros o deteccion de anomalias asistida.
- Generacion de contenido 3D y Blender: automatizacion de escenas y objetos para flujos de modelado y animacion.
- Despliegue en produccion sobre H200: con 174,1 GB y dos H200 en tensor-parallel 2 se obtiene una reserva de KV de 151.040 tokens en vLLM 0.34.0, adecuada para servicios de inferencia con requisitos de memoria contenidos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 174,1 GB |
| Divergencia KL frente a BF16 (texto reservado, 16.384 posiciones) | 0,0398 |
| Coincidencia Top-1 frente a BF16 | 93,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 174,1 GB de pesos en total; 80,3 GiB por GPU con tensor-parallel 2.
- GPU recomendadas: dos NVIDIA H200 para servido con vLLM 0.34.0 y los ajustes documentados (contexto 4.096, gpu-memory-utilization 0,76, enforce-eager, max-num-seqs 8), con una reserva de KV de 151.040 tokens.
- No cabe en GPU de consumo por el tamano del checkpoint.
- Opciones de despliegue: vLLM (carga como modelo estilo DeepSeek-V3.2 sin plugin ni trust-remote-code; no se especifica la opcion de cuantizacion, se lee de hf_quant_config.json). No se documentan SGLang, llama.cpp, Ollama ni TGI para esta variante NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.1-Flash-NVFP4 (este) | 285B totales / 17B activos | 1.048.576 | Apache 2.0 | vLLM; peso 174,1 GB |
| Xing4.1-Flash (base BF16) | 285B totales / 17B activos | 1.048.576 | Apache 2.0 | Transformers, SGLang, vLLM |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos generativos de gran escala; no se documenta evaluacion especifica.
- Limitacion de idiomas: solo ingles y chino; no se garantiza comportamiento en castellano.
- La configuracion documentada de vLLM usa 4.096 tokens de contexto pese a que el modelo admite 1M; ampliar el contexto exige ajustar la reserva de KV.
- La cuantizacion NVFP4 implica una perdida medible frente a BF16 (KL 0,0398, Top-1 93,3%); conviene validar en cargas sensibles.
- El checkpoint depende de vLLM 0.34.0 para los ajustes documentados; versiones distintas pueden requerir configuracion adicional.
- La licencia Apache 2.0 permite uso comercial, en linea con el modelo base.
- No se documentan soportes de tool calling ni de modo de pensamiento, por lo que su uso en agentes debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Xing4.1-Flash-NVFP4
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Flash
- Revision base: https://huggingface.co/XingChen-AGI/Xing4.1-Flash/tree/d5f86369ce16c35f55f7146534e6685fb4e56616
- Informe tecnico: https://huggingface.co/papers/2611.22115
- Paper IndexShare: https://arxiv.org/abs/2603.12201
- Plataforma TeleAI: https://www.teleai.com.cn/
- Repositorio de referencia: https://github.com/XylolabsInc/tensix-bfp-gptq
