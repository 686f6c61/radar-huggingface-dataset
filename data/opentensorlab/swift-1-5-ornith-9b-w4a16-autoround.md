# OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound

## Resumen

Swift-1.5-Ornith-9B-W4A16-AutoRound es la versión cuantizada en W4A16 (pesos en INT4, activaciones en BF16) del modelo multimodal de razonamiento Swift-1.5-Ornith-9B, desarrollado por UkisAI como derivado de Ornith-1.5-9B de Ornith AI. El modelo base destaca por reducir el consumo de tokens de razonamiento un 33,1 % respecto al original manteniendo —e incluso mejorando— la precisión, con un incremento de +1,52 puntos porcentuales en GPQA-Diamond. Esta cuantización ha sido realizada por OpenTensorLab con Intel AutoRound (SignRound) sobre una GPU NVIDIA H200, formando parte de una colección unificada que publica los mismos pesos en tres formatos de serialización distintos.

El modelo emplea una arquitectura híbrida basada en Qwen3.5 (`Qwen3_5ForConditionalGeneration`) que combina 24 bloques de atención lineal `GatedDeltaNet` con 8 bloques de atención completa, además de un codificador de visión y una cabecera de predicción multi-token (MTP) para decodificación especulativa. Es multimodal (imagen-texto a texto), soporta contextos de hasta 200K tokens y está optimizado para servir con vLLM mediante kernels Marlin. Su relevancia reside en que ofrece razonamiento eficiente (uso reducido de tokens de "thinking"), capacidades agénticas y multimodales en un tamaño de 9B con una huella de memoria reducida gracias a la cuantización de precisión mixta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 24 bloques GatedDeltaNet (atención lineal) + 8 bloques de atención completa, con codificador de visión y cabecera MTP |
| Parametros totales | 4.108.213.488 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no se indica estructura MoE) |
| Longitud de contexto | 200K tokens (configuración de servicio recomendada); seqlen de calibración 4096 |
| Tipos de cuantizacion | W4A16 (INT4 pesos, BF16 activaciones), group_size=32, simétrica, 128/359 capas lineales en INT4 y 231 módulos sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (serialización `auto_round` / `auto-round:auto-gptq`); variantes GPTQ y compressed-tensors disponibles en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base, Swift-1.5-Ornith-9B, es un derivado de Ornith-1.5-9B orientado al razonamiento eficiente: su objetivo declarado es reducir el número de tokens de razonamiento (~33,1 % menos) sin sacrificar precisión, logrando incluso una mejora de +1,52 pp en GPQA-Diamond. La arquitectura es un `Qwen3_5ForConditionalGeneration` híbrido: 24 bloques de atención lineal GatedDeltaNet (que actualizan estado recurrente de forma eficiente para contextos largos) intercalados con 8 bloques de atención completa, un codificador de visión (ViT de 27 bloques con patch merger) para entrada multimodal, y una cabecera MTP de una capa que habilita decodificación especulativa nativa.

La cuantización W4A16 se realizó con Intel AutoRound (SignRoundConfig) en una NVIDIA H200: 1200 iteraciones por bloque, batch_size=2 con 4 pasos de acumulación de gradiente (batch efectivo de 8), seqlen de 4096 y 512 muestras de calibración. El dataset de calibración mezcla razonamiento STEM, código y trayectorias agénticas: OpenThoughts3-1.2M (180 muestras, 35,16 %), OpenCodeReasoning de NVIDIA (110, 21,48 %), UltraData-SFT-Agent-2609 (102, 19,92 %), OpenCodeInstruct (70, 13,67 %) y ultrachat_200k (50, 9,77 %), todas verificadas por encima de 4096 tokens (mínimo 4103, máximo 51.063) y con plantillas de chat y trazas de razonamiento intactas. Se aplicó una estrategia de precisión mixta: las proyecciones de atención completa y MLP se cuantizan a INT4, mientras que GatedDeltaNet, el codificador de visión, la cabecera MTP y `lm_head` permanecen en BF16 para preservar la precisión de las actualizaciones recurrentes, los embeddings visuales y el borrador especulativo.

## Capacidades

- Generación de texto conversacional con modo de razonamiento configurable (`enable_thinking`, parser de razonamiento `qwen3` en vLLM)
- Razonamiento eficiente: uso reducido de tokens de "thinking" (~33,1 % menos que el modelo base Ornith-1.5-9B)
- Comprensión multimodal imagen-texto a texto (pipeline `image-text-to-text` con codificador de visión completo en BF16)
- Razonamiento en matemáticas, STEM y código (calibrado con OpenThoughts3 y OpenCodeReasoning)
- Generación de código e instrucciones de ejecución de código (calibrado con OpenCodeInstruct)
- Tool calling nativo con parser `qwen3_xml` y definiciones de herramientas XML (calibrado con trayectorias agénticas multi-turno)
- Agentic multi-step reasoning (calibrado con UltraData-SFT-Agent)
- Contexto largo de hasta 200K tokens con prefills por chunks y caché de prefijos
- Decodificación especulativa nativa mediante cabecera MTP preservada en BF16

## Casos de uso

- **Atención al cliente multimodal:** el modelo puede procesar capturas de pantalla o imágenes enviadas por el usuario junto con texto, gestionando conversaciones multi-turno con contexto largo (200K tokens) gracias a la atención lineal GatedDeltaNet y al prefix caching.
- **Agentes de código con herramientas:** su calibración con trayectorias agénticas y el parser `qwen3_xml` lo hacen adecuado para pipelines de CI/CD y asistentes que ejecutan herramientas (lectura de repositorios, ejecución de tests, edición de ficheros) en varios pasos.
- **Razonamiento científico y matemático con coste controlado:** la reducción del 33,1 % en tokens de razonamiento abarata el coste por consulta en tareas tipo GPQA-Diamond, útil para servicios de tutoring técnico o verificación de razonamiento STEM.
- **Despliegue en GPU de consumo:** con 4,1 GB de pesos cuantizados en W4A16 (11,8 GB el repo completo con módulos BF16), el modelo cabe en GPUs como la RTX 4090 o RTX 5090, facilitando inferencia local de un modelo multimodal de razonamiento.
- **Servicio de alto rendimiento en producción:** la compatibilidad con vLLM (kernels Marlin GPTQ, KV cache FP8, offloading de KV a CPU, async scheduling y CUDA graphs) permite servir múltiples solicitudes concurrentes con buen throughput en una sola GPU de datacenter.
- **Asistentes de programación con razonamiento visible:** el modo "thinking" con parser `qwen3` permite mostrar u ocultar la cadena de razonamiento en IDEs y herramientas de revisión de código.
- **Procesamiento de documentos largos con imágenes:** la ventana de 200K tokens y la calibración con secuencias de hasta 51.063 tokens lo hacen idóneo para resumir o responder preguntas sobre documentos extensos que combinan texto e imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta versión cuantizada. La model card menciona únicamente que el modelo base Swift-1.5-Ornith-9B mejora GPQA-Diamond en +1,52 pp respecto a Ornith-1.5-9B sin indicar el valor absoluto, y que reduce el uso de tokens de razonamiento un 33,1 %. No se han publicado mediciones de la degradación tras la cuantización W4A16.

## Requisitos de hardware

- **VRAM estimada:** los pesos cuantizados ocupan ~4,1 GB; el repo completo pesa 11,8 GB (incluye módulos BF16 como el codificador de visión, GatedDeltaNet, MTP y lm_head). Para inferencia con contexto de 200K tokens y KV cache, se recomiendan en torno a 24 GB o más; el ejemplo de la model card contempla además 24 GB de RAM de CPU para offloading de KV (25,77 GB en bytes).
- **GPU recomendadas:** NVIDIA H200 fue la GPU usada para la cuantización; para servir con vLLM a contexto completo, GPUs de datacenter como A100/H100/H200 son adecuadas. Para uso local, una RTX 4090 (24 GB) es viable con contextos moderados.
- **Consumer GPU:** cabe en una RTX 4090 de 24 GB con contextos reducidos y `gpu-memory-utilization` ajustado; para los 200K tokens de contexto completos se recomienda una GPU con más memoria o el offloading de KV a CPU que documenta la model card.
- **Opciones de despliegue:** vLLM ≥ 0.19.1 (kernels GPTQ/Marlin, con las tres variantes de serialización: AutoRound, GPTQ y compressed-tensors), Hugging Face `transformers` ≥ 5.8.1 con backend `auto-round`, y motores compatibles con AutoGPTQ y TGI (mediante la variante GPTQ).
- **Latencia y throughput:** no disponibles como cifras publicadas; la configuración recomendada incluye prefills por chunks (8K tokens por lote), hasta 16 secuencias programadas (8 activas), KV cache FP8 y CUDA graphs de hasta 256 entradas para maximizar throughput.

## Comparativa con modelos similares

| Caracteristica | Swift-1.5-Ornith-9B (W4A16) | Ornith-1.5-9B (base) | Qwen3.5 (arquitectura común) |
|---|---|---|---|
| Parametros | ~4,1 B (cuantizado) / 9B (base declarado) | 9B | no disponible |
| Longitud de contexto | 200K | no disponible | no disponible |
| Multimodal | Sí (imagen-texto) | no disponible | no disponible |
| Razonamiento eficiente | Sí (~33,1 % menos tokens de thinking) | No (referencia) | no disponible |
| Decodificación especulativa | Sí (MTP nativo) | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Formato | safetensors W4A16 (AutoRound/GPTQ/compressed-tensors) | safetensors | no disponible |

Nota: no hay datos comparativos publicados de rendimiento entre estos modelos en la informacion disponible, más allá del delta de +1,52 pp en GPQA-Diamond y la reducción del 33,1 % en tokens de razonamiento.

## Limitaciones y advertencias

- **Riesgo de alucinación:** no evaluado específicamente para esta versión cuantizada; como modelo de razonamiento generativo, puede producir respuestas incorrectas con apariencia rigurosa, especialmente en dominios STEM.
- **Degradación por cuantización:** aunque se preservaron en BF16 los módulos sensibles (GatedDeltaNet, visión, MTP, lm_head), no se han publicado mediciones de la pérdida de precisión de la variante W4A16 frente al modelo BF16 completo.
- **Idiomas:** los idiomas soportados no están documentados; la calibración se realizó íntegramente con datasets en inglés, por lo que el rendimiento en castellano no está verificado.
- **Contexto:** los 200K tokens corresponden a la configuración de servicio recomendada con vLLM; la calibración usó secuencias de 4096 tokens como mínimo, por lo que el comportamiento en contextos extremos no está caracterizado públicamente.
- **Licencia:** Apache 2.0 permite uso comercial, redistribución y modificación sin restricciones relevantes; se debe igualmente revisar la licencia del modelo base enlazada en la model card.
- **Requisitos de software:** exige vLLM ≥ 0.19.1 y Transformers ≥ 5.8.1, versiones recientes que pueden no estar disponibles en entornos de producción consolidados.
- **Adopción temprana:** con 95 descargas y 1 "like" en el momento de la ficha, el repositorio tiene muy poca tracción comunitaria; conviene validar en un entorno de prueba antes de producción.
- **Etiquetas think:** la model card indica que las trazas de razonamiento se mantienen en las plantillas de chat; en producción debe configurarse el parser de razonamiento (`qwen3`) y el parámetro `enable_thinking` para gestionar correctamente estos fragmentos en la salida.

## Enlaces

- Repositorio cuantizado (esta ficha): https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-AutoRound
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante GPTQ: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-GPTQ
- Variante LLM-Compressor: https://huggingface.co/OpenTensorLab/Swift-1.5-Ornith-9B-W4A16-LLM-Compressor
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-1.5-Ornith-9B/blob/main/LICENSE
- Dataset de calibración (razonamiento): https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Dataset de calibración (código): https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset de calibración (agéntico): https://huggingface.co/datasets/openbmb/UltraData-SFT-Agent-2609
- Dataset de calibración (instrucciones de código): https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset de calibración (conversacional): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
