# SWE-Critix/SWE-Critix-Qwen3-30B-A3B-SFT-Epoch3

## Resumen

SWE-Critix-Qwen3-30B-A3B-SFT-Epoch3 es un ajuste fino supervisado (SFT) del modelo Qwen3-30B-A3B-Thinking-2507, desarrollado por el usuario SWE-Critix. El modelo hereda la arquitectura MoE de Qwen3 con 30.532 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, y ha sido especializado mediante SFT para tareas de evaluacion de correctitud de parches de codigo (patch correctness judge) en el contexto de ingenieria de software.

El entrenamiento se realizo sobre dos conjuntos de datos: un dataset propio de estilo Alpaca (SWE-Critix/alpaca_style_sft_dataset) y CoderForge-Preview de Together Computer. La infraestructura utilizada fue de 16 nodos Atlas A2 con 8 NPUs Ascend 910B1/B2 de 64 GB cada uno, empleando el framework MindSpeed-LLM. Se trata de la tercera epoca de entrenamiento, de ahi el sufijo Epoch3.

La relevancia de este modelo radica en su especializacion: no es un modelo generalista, sino una herramienta de evaluacion automatizada de parches de codigo, con una longitud de contexto de 80K tokens que permite procesar diffs extensos junto con el codigo base. Su licencia Apache 2.0 facilita la integracion en pipelines de CI/CD y en sistemas de revision automatica de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer con mezcla de expertos) |
| Parametros totales | 30.532.122.624 |
| Parametros activos | no disponible (MoE, estimado ~3B por token segun el nombre A3B) |
| Longitud de contexto | 80K tokens (81920) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 61,1 GB |
| Modelo base | Qwen/Qwen3-30B-A3B-Thinking-2507 |
| Etapa de entrenamiento | SFT (supervised fine-tuning) |
| Framework de entrenamiento | MindSpeed-LLM |
| Infraestructura | 16 nodos Atlas A2 x 8 NPUs Ascend 910B1/B2-64GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-30B-A3B-Thinking-2507, un transformer con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parametros por token de los 30.532 millones totales. Esta configuracion permite un throughput elevado en inferencia manteniendo una capacidad de representacion propia de un modelo de 30B. El modelo base incorpora un modo de razonamiento extendido (thinking mode) mediante etiquetas think, que el ajuste fino hereda.

El entrenamiento consistio en un SFT sobre el dataset alpaca_style_sft_dataset del autor y CoderForge-Preview de Together Computer. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas posteriores de RLHF o DPO. La plantilla de prompt utilizada es codeforge_preview_patch_correctness_judge.txt, y la plantilla de respuesta es sft_response_template.txt, ambas publicadas en el repositorio. El entrenamiento se ejecuto sobre 128 NPUs Ascend 910B distribuidas en 16 nodos Atlas A2, lo que indica un ajuste fino a escala media con infraestructura no-NVIDIA.

## Capacidades

- Evaluacion de correctitud de parches de codigo: el modelo esta especializado en juzgar si un parche (diff) resuelve correctamente el problema planteado, usando la plantilla de prompt especifica.
- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-30B-A3B-Thinking-2507, incluyendo razonamiento multi-paso con etiquetas think.
- Codigo: comprension y generacion de codigo en multiples lenguajes, con enfasis en analisis de diffs y parches.
- Contexto largo: ventana de 80K tokens, adecuada para procesar repositorios, diffs extensos y discusiones de issues.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen3 lo soporta.
- Capacidades de agente: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible; el modelo base Qwen3 soporta multiples idiomas, pero no se detalla en la ficha del ajuste.
- Modo thinking: si, heredado del modelo base Thinking-2507.

## Casos de uso

- Revision automatica de pull requests: el modelo puede evaluar si un parche propuesto resuelve correctamente el issue asociado, actuando como juez en pipelines de CI/CD. Su contexto de 80K permite incluir el diff completo, el codigo circundante y la descripcion del problema.
- Filtrado de datos para entrenamiento de modelos de codigo: usar el modelo como juez de correctitud para seleccionar pares (problema, parche) de alta calidad en la construccion de datasets de SFT o RL.
- Evaluacion de agentes de codigo: integrar el modelo como componente de evaluacion en benchmarks de agentes SWE (tipo SWE-bench), sustituyendo o complementando la ejecucion de tests cuando estos no estan disponibles.
- Triaje de issues en repositorios: dado un issue y un parche candidato, el modelo determina si el parche aborda la causa raiz o solo sintomas, ayudando a priorizar revisiones humanas.
- Generacion de explicaciones de revision: el modelo puede producir justificaciones detalladas sobre por que un parche es correcto o incorrecto, utiles para formar a desarrolladores junior o para documentar decisiones de merge.
- Deteccion de parches superficiales o tramposos: en entornos donde los agentes generan parches que pasan tests sin resolver el problema real, el modelo puede identificar soluciones que solo satisfacen los casos de prueba visibles.
- Analisis de regresiones: dado un parche y un conjunto de tests, el modelo puede razonar sobre posibles efectos secundarios no cubiertos por la suite de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 61 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 80 GB por instancia para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 31 GB para pesos, viable en una GPU de 48 GB o en dos de 24 GB.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 16 GB para pesos, viable en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto reducido.
- GPUs recomendadas: A100 80GB, H100 80GB, o multiples RTX 4090/3090 para cuantizaciones bajas. El autor documenta despliegue en NPUs Ascend 910B1/B2-64GB con vLLM Ascend.
- Cabe en GPU consumer: si, en cuantizacion de 4 bits con contexto limitado; en BF16 no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: vLLM (con soporte Ascend via vllm-ascend, documentado por el autor), llama.cpp y Ollama para cuantizaciones GGUF (no documentado por el autor pero tecnicamente posible al ser safetensors convertibles), TGI (no confirmado).
- Latencia y throughput: no disponible. El autor recomienda max_num_seqs de 24 a 48 en un nodo A2/A3 y max_model_len de 81920 con GPU memory utilization de 0,90.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWE-Critix-Qwen3-30B-A3B-SFT-Epoch3 | 30,5B totales / ~3B activos | 80K | Juez de correctitud de parches | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Thinking-2507 | 30,5B totales / ~3B activos | no disponible en esta ficha | Generalista con thinking | Apache 2.0 | Hugging Face |
| Modelos juez de codigo tipo CodeJudge / Critic | no disponible | no disponible | Evaluacion de codigo | variable | variable |

La comparativa con alternativas especificas de jueces de correctitud de parches no esta disponible en la informacion proporcionada. El modelo base Qwen3-30B-A3B-Thinking-2507 es la referencia directa, y este ajuste anade la especializacion en evaluacion de parches a costa de potencial perdida de capacidades generalistas.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino sobre un unico tipo de tarea (juez de correctitud de parches) puede degradar capacidades generalistas del modelo base; no se recomienda su uso como modelo generalista sin evaluacion previa.
- Riesgo de alucinacion: como todo LLM, puede emitir juicios de correctitud erroneos, especialmente en parches que explotan casos limite o dependen de contexto no incluido en el prompt.
- Sesgo de formato: el modelo espera la plantilla codeforge_preview_patch_correctness_judge.txt; usarlo con otros formatos puede degradar significativamente el rendimiento.
- Idiomas: no se especifican los idiomas soportados; se desconoce si el ajuste conserva el multilingusimo del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la exactitud de los juicios.
- Datos de entrenamiento limitados: solo dos datasets, uno de ellos de estilo Alpaca; el sesgo hacia el estilo de esos datos puede afectar la generalizacion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en la tarea objetivo.
- Dependencia de infraestructura Ascend: la receta de despliegue documentada usa vLLM Ascend; el despliegue en GPUs NVIDIA no esta documentado por el autor, aunque es tecnicamente posible.
- Modelo con pocas descargas (17) y sin likes: comunidad practicamente inexistente, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SWE-Critix/SWE-Critix-Qwen3-30B-A3B-SFT-Epoch3
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/SWE-Critix/alpaca_style_sft_dataset
- Dataset CoderForge-Preview: https://huggingface.co/datasets/togethercomputer/CoderForge-Preview
- Plantilla de prompt: https://huggingface.co/SWE-Critix/SWE-Critix-Qwen3-30B-A3B-SFT-Epoch3/blob/main/codeforge_preview_patch_correctness_judge.txt
- Plantilla de respuesta: https://huggingface.co/datasets/SWE-Critix/alpaca_style_sft_dataset/blob/main/sft_response_template.txt
- Framework de entrenamiento MindSpeed-LLM: https://gitcode.com/Ascend/MindSpeed-LLM
- vLLM Ascend: https://github.com/vllm-project/vllm-ascend
