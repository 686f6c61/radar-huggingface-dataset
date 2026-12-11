# UraionLabs/MiniCPM5-2B-oQ8e

## Resumen

MiniCPM5-2B-oQ8e es una cuantización de precisión mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. El modelo base, desarrollado por OpenBMB, es un transformer de tipo `LlamaForCausalLM` con 2.516.756.480 parámetros totales (1.981.982.720 no pertenecientes a embeddings), 42 capas y atención con Grouped-Query Attention (16 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128). Su ventana de contexto nativa alcanza los 131.072 tokens.

Esta variante concreta aplica una cuantización uniforme de 8 bits con grupo de tamaño 64 y modo afín sobre todas las capas de proyección, incluida la cabeza de salida (`lm_head`). El checkpoint resultante ocupa 2,49 GB y está pensado para inferencia local en Macs con Apple Silicon mediante los runtimes oMLX y mlx-lm. Los tensores no cuantizados (pesos de LayerNorm, escalas y sesgos de embeddings) se mantienen en BF16, lo que da una media efectiva de aproximadamente 8,1 bits por peso.

La relevancia de esta ficha radica en que permite ejecutar un modelo de clase 2B con contexto de 131k tokens, capacidades de tool calling y orientación agéntica en hardware de consumo Apple, sin depender de GPUs dedicadas ni de servicios en la nube. La licencia Apache-2.0 del modelo base facilita su uso comercial, aunque con las cautelas habituales sobre sesgos y alucinaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.516.756.480 (~2,52B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Parametros no-embedding | 1.981.982.720 (~1,98B) |
| Capas | 42 |
| Configuracion de atencion | GQA: 16 cabezas Q / 2 cabezas KV, dim de cabeza 128 |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ8e (8 bits uniforme, grupo 64, modo afín); familia completa oQ2e a oQ8e |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |
| Tamano del checkpoint | 2,49 GB (2.550,44 MB) |
| Precision efectiva | ~8,1 bits por peso |
| Precision de tensores no cuantizados | BF16 |
| Runtime objetivo | Apple Silicon macOS (oMLX, mlx-lm) |
| Dataset de calibracion | oqe_code_multilingual (294 muestras) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer decoder-only estándar de tipo LLaMA, con 42 capas y atención GQA que reduce el coste de memoria de la caché KV al compartir 2 cabezas de clave/valor entre 16 cabezas de consulta. Esta configuración, junto con la ventana de 131.072 tokens, permite manejar documentos largos y conversaciones extensas sin recurrir a técnicas de atención lineal o arquitecturas híbridas SSM. El modelo es denso, no utiliza mezcla de expertos y activa todos sus parámetros en cada paso de inferencia.

El entrenamiento del modelo original, según la información del autor, se apoya en el currículo de datos UltraData de OpenBMB, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de conjuntos SFT y RL específicos para agentes y razonamiento sugiere fases de ajuste supervisado y optimización por refuerzo orientadas a tool calling y flujos agénticos. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset.

La innovación principal de esta variante es el flujo de cuantización oMLX oQe, que asigna precisión guiada por una matriz de importancia. En el caso oQ8e la asignación es uniforme de 8 bits, sin overrides por capa, lo que simplifica el despliegue y maximiza la fidelidad respecto al modelo original a cambio de un mayor tamaño de archivo. La calibración se realizó con 294 muestras del dataset `oqe_code_multilingual`, orientado a código multilingüe.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y resolución de problemas, reforzado mediante datos de RL del currículo UltraData.
- Generación y comprensión de código, con calibración específica sobre un dataset de código multilingüe.
- Matemáticas, apoyado por el conjunto UltraData-Math del entrenamiento original.
- Tool calling y function calling para integración con APIs externas.
- Generación de salida estructurada (JSON y formatos afines) para pipelines automatizados.
- Capacidades agénticas y razonamiento multi-paso, según los conjuntos SFT-Agent y RL del modelo base.
- Soporte multilingüe limitado a inglés y chino.
- Ejecución local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o terminales de macOS para autocompletar, explicar y refactorizar código, aprovechando sus 131k tokens de contexto para razonar sobre repositorios completos sin enviar código a la nube.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial largo gracias a la ventana de 131.072 tokens, adecuada para soporte técnico con documentación extensa adjunta.
- Agente de automatización de tareas: uso de tool calling y salida estructurada para orquestar llamadas a APIs, consultas a bases de datos y ejecución de scripts en flujos multi-paso.
- Análisis de documentos largos: resumen, extracción de entidades y preguntas sobre informes, contratos o artículos que superan la ventana de modelos 2B convencionales.
- Prototipado rápido en investigación: evaluación de técnicas de prompting, agentes y razonamiento en un modelo pequeño y ligero que cabe en un MacBook, sin coste de infraestructura.
- Procesamiento por lotes en el dispositivo: clasificación, etiquetado y generación de texto sobre grandes volúmenes de documentos en local, con la privacidad que implica no salir del equipo.
- Asistente personal offline: chatbot con memoria de conversación prolongada para uso en entornos sin conectividad o con requisitos estrictos de confidencialidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente menciona que el modelo base alcanza una media de 53,9 en el conjunto de evaluación propio de OpenBMB, sin desglose por tarea ni comparación numérica con otros modelos.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el checkpoint oQ8e ocupa 2,49 GB; para inferencia con contexto largo hay que sumar la caché KV, que crece con el número de tokens. Con 131k tokens de contexto la caché KV puede requerir varios GB adicionales, por lo que se recomienda al menos 8-16 GB de memoria unificada para contextos extensos.
- GPU recomendadas: Apple Silicon exclusivamente (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No es compatible con CUDA ni con GPUs NVIDIA o AMD.
- Cabe en consumer hardware: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada para contextos moderados; 16 GB o más para aprovechar la ventana completa.
- Opciones de despliegue: oMLX (`pip install omlx`) y mlx-lm. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser una cuantización de 8 bits, el rendimiento será inferior al de las variantes oQ4e u oQ6e en términos de velocidad y uso de memoria, pero superior en fidelidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ8e (esta ficha) | ~2,52B | 131.072 | Apache-2.0 | MLX safetensors | Hugging Face, Apple Silicon |
| MiniCPM5-2B-oQ4e (misma familia) | ~2,52B | 131.072 | Apache-2.0 | MLX safetensors | Hugging Face, Apple Silicon |
| OpenBMB/MiniCPM5-2B (base) | ~2,52B | 131.072 | Apache-2.0 | Safetensors (BF16) | Hugging Face, multiplataforma |
| Qwen2.5-1.5B | ~1,5B | 32.768 | Apache-2.0 | Safetensors, GGUF | Hugging Face, amplia compatibilidad |

La comparación con Qwen2.5-1.5B se ofrece como referencia de categoría por tamaño, pero no se dispone de datos de rendimiento comparativos en la información proporcionada. Las variantes oQ4e y oQ6e de la misma familia ofrecen menor tamaño (1,38 GB y 1,95 GB respectivamente) a costa de una precisión mixta inferior.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse con datos web, es probable que herede sesgos de esos corpus.
- Alucinación: como todo modelo generativo de 2B parámetros, puede producir información falsa con aparente seguridad, especialmente en tareas de conocimiento factual.
- Contexto: aunque soporta 131k tokens, la calidad de recuperación en posiciones intermedias del contexto no está verificada; el uso de contextos muy largos incrementa la memoria necesaria.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento originales si se redistribuye el modelo.
- Compatibilidad: exclusivo de Apple Silicon y del ecosistema MLX; no puede desplegarse en servidores con GPU NVIDIA ni en entornos Linux con CUDA.
- Cuantización: la precisión de 8 bits introduce una degradación menor pero no nula respecto al modelo BF16 original; para tareas sensibles a la fidelidad numérica conviene validar contra el modelo base.
- Producción: no se han publicado métricas de latencia, throughput ni evaluaciones de robustez, por lo que se recomienda una validación propia antes de desplegar en entornos críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Paper de referencia (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper de referencia (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
