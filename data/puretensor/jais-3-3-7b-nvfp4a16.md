# puretensor/Jais-3-3.7B-NVFP4A16

## Resumen

Jais-3-3.7B-NVFP4A16 es una cuantización de 4 bits del modelo Jais-3-3.7B de Inception42, un modelo de lenguaje de arquitectura transformer con 5.058 millones de parámetros totales (según safetensors) orientado a generación de texto conversacional en árabe e inglés. Lo desarrolla PureTensor, un tercero no afiliado a los autores originales, y se publica como release de prueba bajo licencia Apache 2.0.

La relevancia de este checkpoint es que reduce el peso en disco de 10,12 GB (BF16) a 4,69 GB manteniendo las activaciones en 16 bits (esquema W4A16), lo que permite servir el modelo en GPU de consumo con requisitos de VRAM mucho menores y con una mejora de throughput de aproximadamente 1,8x en vLLM frente a BF16, según las mediciones del autor.

La cuantización se ha calibrado con un 50% de texto árabe y un 50% de inglés, priorizando el rendimiento en árabe por ser Jais un modelo Arabic-first. Los resultados reportados muestran degradación estadísticamente indistinguible en ArabicMMLU y GSM8K, pero una caída de 4 puntos en MMLU en inglés, un compromiso relevante que conviene tener en cuenta antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Jais-3-3.7B base), 36 bloques |
| Parametros totales | 5.058.255.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4A16 (pesos 4-bit E2M1, activaciones 16-bit), GPTQ con block_size 128, dampening_frac 0.01, actorder static |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors `nvfp4-pack-quantized`; compatible con vLLM y transformers |

## Arquitectura y entrenamiento

El modelo base Jais-3-3.7B es un transformer decoder-only de 36 bloques con 5.058 millones de parámetros. La cuantización aplica GPTQ sobre las capas `Linear` de los 36 bloques, manteniendo en BF16 los embeddings de tokens, la cabeza de salida (aproximadamente un cuarto de los parámetros), todas las normalizaciones y todas las activaciones. Esa es la razón de que el fichero sea 2,2 veces más pequeño que BF16 y no 3,5 veces.

El esquema NVFP4A16 usa valores de 4 bits en formato E2M1, una escala FP8 E4M3 por grupo de 16 elementos y una escala FP32 por tensor. La calibración se hizo con 2.048 muestras en formato chat de hasta 2.048 tokens cada una: 1.024 pares instrucción-respuesta en árabe del dataset `arbml/CIDAR` y 1.024 de `mlabonne/open-perfectblend`. Se usaron llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos del asistente; para calibración y evaluación se pasó un `reasoning_content` vacío.

## Capacidades

- Generación de texto conversacional multi-turno en árabe e inglés.
- Razonamiento y respuesta a instrucciones en formato chat (la plantilla del modelo base incluye campo de razonamiento, con etiquetas think).
- Razonamiento matemático (evaluado en GSM8K con 79,23 de exact match).
- Conocimiento general y académico (evaluado en MMLU y ArabicMMLU).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües limitadas a árabe e inglés.

## Casos de uso

- Asistencia conversacional en árabe: el modelo está calibrado específicamente con texto árabe y mantiene ArabicMMLU prácticamente idéntico a BF16 (61,81 frente a 61,56), por lo que es adecuado para chatbots de atención al cliente en árabe desplegados en GPU de consumo.
- Generación de contenido bilingüe árabe-inglés: la calibración mixta permite alternar idiomas en la misma sesión sin degradación significativa en árabe, útil para plataformas de documentación o soporte regional.
- Despliegue en hardware limitado: con 4,69 GB de pesos y esquema W4A16, cabe en GPU de consumo con 8-12 GB de VRAM, lo que permite servir el modelo en estaciones de trabajo sin GPU de datacenter.
- Inferencia de alto throughput en vLLM: el autor reporta 1,78x de throughput en stream único y 1,58x con 32 peticiones concurrentes frente a BF16, adecuado para servicios con muchas peticiones cortas.
- Evaluación y prototipado de modelos árabes: al ser un release de prueba con métricas detalladas de KL y benchmarks, sirve para comparar recetas de cuantización antes de comprometerse con un despliegue.
- Investigación en cuantización NVFP4: el checkpoint documenta el proceso completo (GPTQ, calibración, comparación con calibración solo en inglés) y es un caso de referencia para estudiar el impacto del idioma de calibración en modelos multilingües.
- Generación de resúmenes y respuestas en árabe: la plantilla de chat y el soporte de transformers permiten integrarlo en pipelines de procesamiento de documentos en árabe con `max_new_tokens` controlado.

## Benchmarks y rendimiento

Resultados reportados por el autor, con BF16 como referencia y lm-evaluation-harness 0.4.13:

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 61,56 | 61,81 | +0,25 | 675 perdidas, 712 ganadas, p = 0,33 |
| GSM8K, exact match (1.319 problemas) | 79,45 | 79,23 | -0,22 | 79 perdidas, 76 ganadas, p = 0,87 |
| MMLU, accuracy (14.042 preguntas) | 68,28 | 64,28 | -4,00 | 1.024 perdidas, 462 ganadas, p = 4e-49 |
| WikiText-2 perplexity (131.072 tokens) | 11,67 | 12,21 | +0,54 | |

Divergencia KL frente a BF16:

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,047 | 0,37 | 88,9% |
| Chat (`HuggingFaceH4/ultrachat_200k`, test_sft, 256 conversaciones, ingles) | 238.748 | 0,061 | 0,85 | 90,9% |
| Arabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 64.040 | 0,048 | 0,81 | 91,4% |

Comparación de recetas de calibración:

| Calibracion | MMLU (ingles) | ArabicMMLU | GSM8K | KL wiki ingles | KL arabe |
|---|---:|---:|---:|---:|---:|
| BF16 referencia | 68,28 | 61,56 | 79,45 | 0 | 0 |
| Mitad arabe, mitad ingles (este checkpoint) | 64,28 | 61,81 | 79,23 | 0,047 | 0,048 |
| Solo ingles (no publicado) | 66,16 | 59,32 | 78,92 | 0,046 | 0,059 |

Una repetición de la receta mixta con filas de calibración distintas dio 66,44 en MMLU, 60,83 en ArabicMMLU y 78,24 en GSM8K, con KL de 0,046 en wiki inglés y 0,040 en árabe, lo que indica que la diferencia de MMLU entre recetas está dentro del ruido entre builds.

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0) con el kernel `MarlinNvFp4LinearKernel`:

| Metrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K via completions API (flexible-extract) | 79,38 | 78,77 |
| Throughput, stream unico | 1,00x | 1,78x |
| Throughput, 8 concurrentes | 1,00x | 1,75x |
| Throughput, 32 concurrentes | 1,00x | 1,58x |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para los pesos (4,69 GB en disco) más overhead de activaciones y KV cache; con contexto largo puede requerir 8-12 GB según la longitud de secuencia.
- GPU recomendadas: NVIDIA Blackwell (compute capability 12.0) es la plataforma validada por el autor con el kernel `MarlinNvFp4LinearKernel` de vLLM; en arquitecturas anteriores el soporte NVFP4 puede no estar disponible o no ser óptimo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM, siempre que el runtime soporte NVFP4 (vLLM con kernel Marlin NVFP4).
- Opciones de despliegue: vLLM (`vllm serve PureTensorAI/Jais-3-3.7B-NVFP4A16 --trust-remote-code`) y transformers con `compressed-tensors` instalado. llama.cpp, Ollama y TGI no están confirmados en la información proporcionada.
- Latencia y throughput: 1,78x en stream único, 1,75x con 8 concurrentes y 1,58x con 32 concurrentes frente a BF16, medido con generaciones greedy de 256 tokens en una GPU Blackwell. El rendimiento variará en otro hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jais-3-3.7B-NVFP4A16 (este) | 5.058 M | no disponible | NVFP4A16 (4-bit pesos) | Apache 2.0 | Hugging Face, vLLM, transformers |
| Jais-3-3.7B (BF16) | 5.058 M | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Build solo-ingles (no publicado) | 5.058 M | no disponible | NVFP4A16 | Apache 2.0 | No publicado |
| Build 4-bit completo W4A4 (no publicado) | 5.058 M | no disponible | 4-bit pesos y activaciones | Apache 2.0 | No publicado |

El autor no proporciona comparación con modelos de otros fabricantes de tamaño similar; esa información no está disponible.

## Limitaciones y advertencias

- Caída de 4 puntos en MMLU en inglés (68,28 a 64,28, p = 4e-49), estadísticamente significativa: no es ruido y afecta al rendimiento en conocimiento general en inglés.
- El propio autor advierte que es un release de prueba y no está afiliado ni respaldado por los autores del modelo base.
- Las métricas de KL en árabe y en chat están medidas sobre datasets de la misma familia que los datos de calibración, por lo que son favorables; ArabicMMLU y WikiText sí son independientes.
- El modelo solo soporta árabe e inglés; no hay evidencia de rendimiento en otros idiomas.
- La plantilla de chat requiere un campo de razonamiento en los turnos del asistente; un uso incorrecto de la plantilla puede degradar la calidad de las respuestas.
- El soporte NVFP4 depende del runtime y del hardware: el kernel validado es `MarlinNvFp4LinearKernel` en vLLM sobre GPU Blackwell; en otras plataformas el rendimiento puede ser inferior o no funcionar.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo derivado conviene verificar los términos del modelo base `inception42/Jais-3-3.7B`.
- No se dispone de información sobre tool calling, agentes ni contexto máximo, lo que limita su uso en pipelines agénticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/puretensor/Jais-3-3.7B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-3.7B
- Dataset de calibración árabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibración inglés: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
