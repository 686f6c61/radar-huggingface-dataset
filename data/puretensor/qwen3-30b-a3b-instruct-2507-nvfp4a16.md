# puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16

## Resumen

Qwen3-30B-A3B-Instruct-2507-NVFP4A16 es una cuantización de 4 bits (pesos) del modelo Qwen3-30B-A3B-Instruct-2507, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La versión cuantizada la publica PureTensor a partir de los pesos BF16 oficiales, aplicando GPTQ con el esquema NVFP4A16 de compressed-tensors: valores de 4 bits en formato E2M1 con una escala FP8 E4M3 por grupo de 16 y una escala FP32 por tensor, mientras las activaciones permanecen en 16 bits (W4A16).

El interés de esta ficha está en el ahorro de memoria y el rendimiento en servicio: el checkpoint ocupa 18,09 GB frente a los 61,08 GB del BF16 original, y según el autor sirve entre 1,4 y 2,3 veces más rápido en vLLM sobre una GPU NVIDIA Blackwell con el kernel `MarlinNvFp4LinearKernel`. La degradación medida es pequeña pero no nula: MMLU baja 0,46 puntos (80,12 a 79,66) y la perplejidad en WikiText-2 sube de 7,67 a 7,81.

Se trata de una publicación de prueba, no afiliada ni respaldada por los autores originales del modelo. El autor advierte explícitamente de que debe ejecutarse con vLLM: cargarlo de la forma habitual en Transformers produce salidas incorrectas sin emitir ningún error.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3), 48 bloques, 128 expertos por bloque, 8 activos por token |
| Parámetros totales | 30B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | NVFP4A16 (W4A16): pesos 4 bits E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; GPTQ con `block_size` 128, `dampening_frac` 0.01, `actorder` estático |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors `nvfp4-pack-quantized` (18,09 GB) |

Capas cuantizadas: proyecciones de atención y las 18.432 capas de expertos. Mantenidas en BF16: routers de expertos, embeddings de tokens, cabeza de salida, todas las normalizaciones y todas las activaciones.

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 48 bloques, 128 expertos por bloque y 8 expertos activos por token. Esta versión no reentrena el modelo: aplica cuantización GPTQ de solo pesos sobre los pesos BF16 oficiales de Qwen/Qwen3-30B-A3B-Instruct-2507. La calibración usa 512 muestras con formato de chat del dataset `mlabonne/open-perfectblend`, de hasta 2.048 tokens cada una, con llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La innovación técnica destacable está en la calibración de expertos. En un MoE, GPTQ debe decidir qué entradas usar para las estadísticas de cada experto. El autor pasa cada token de calibración por todos los expertos y asigna peso 0,1 a los tokens que el router no envió a ese experto, en lugar de usar solo los tokens enrutados. Con ello, la coincidencia de enrutamiento con BF16 (comparando los 8 expertos elegidos por token) es del 95,3 % de media: 99,1 % en el primer bloque, 96,1 % en el último y un mínimo de 93,4 % en el peor bloque. El autor también publica una variante `Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly` que mantiene la atención en 16 bits, con una divergencia KL un tercio menor a cambio de 1,3 GB más y entre un 4 y un 11 % menos de rendimiento.

## Capacidades

- Generación de texto conversacional en el modelo base Qwen3-30B-A3B-Instruct-2507; esta versión conserva las capacidades del base al ser una cuantización de pesos.
- Razonamiento y matemáticas: el autor reporta 89,46 de exact match en GSM8K servido por vLLM, dentro del ruido respecto al BF16 (88,70).
- Conocimiento general: 79,66 de precisión en MMLU (14.042 preguntas), 0,46 puntos por debajo del BF16.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada para esta ficha.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución en vLLM con kernel weight-only FP4 (`MarlinNvFp4LinearKernel`) en GPUs Blackwell.

## Casos de uso

- Servicio de chat de alto rendimiento en GPU Blackwell: el checkpoint sirve entre 1,42 veces (un stream) y 2,27 veces (8 concurrentes) el rendimiento del BF16 en vLLM, con 256 tokens generados de forma greedy, lo que permite atender más sesiones por GPU en despliegues conversacionales.
- Despliegue con restricción de memoria: 18,09 GB de pesos frente a 61,08 GB del BF16 permiten cargar el modelo en GPUs donde la versión completa no cabe, manteniendo las activaciones en 16 bits para no degradar la precisión del cómputo.
- Razonamiento matemático en producción: el rendimiento en GSM8K (89,46 exact match vía la API de completions de vLLM) es equivalente al BF16, por lo que es adecuado para resolución de problemas aritméticos de varios pasos sin pérdida apreciable.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de divergencia KL (0,028 en WikiText-2 y 0,023 en chat), perplejidad y acuerdo de enrutamiento, lo que lo convierte en un punto de referencia útil para investigar el impacto de cuantizar expertos en MoE.
- Pipelines de generación de texto con presupuesto de VRAM ajustado: al ser una cuantización W4A16 con licencia Apache 2.0, puede integrarse en servicios propietarios sin restricciones de licencia, siempre que se ejecute con vLLM.
- Investigación sobre kernels FP4: el autor compara este checkpoint con una cuantización completa W4A4 y observa que cuantizar también las activaciones no aporta velocidad extra en esta arquitectura (0,93x a 0,97x), dato relevante para diseñar esquemas de cuantización en MoE.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con BF16 como referencia:

| Métrica | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| MMLU, precisión (14.042 preguntas) | 80,12 | 79,66 | -0,46 | 263 perdidas, 199 ganadas, p = 0,003 |
| GSM8K vía API de completions de vLLM (1.319 problemas, flexible-extract) | 88,70 | 89,46 | +0,76 | no testeado; dentro del ruido |
| Perplejidad WikiText-2 (130.944 tokens) | 7,67 | 7,81 | +0,14 | |

Divergencia KL respecto a BF16 (distribución completa del siguiente token, teacher-forced, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | KL percentil 99 | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test | 130.944 | 0,028 | 0,29 | 93,1 % |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones) | 224.043 | 0,023 | 0,28 | 94,6 % |

Rendimiento en vLLM 0.34.0 sobre una GPU NVIDIA Blackwell (compute capability 12.0), generaciones greedy de 256 tokens:

| Métrica | BF16 | Este checkpoint |
|---|---:|---:|
| GSM8K vía API de completions | 88,70 | 89,46 |
| Throughput, un stream | 1,00x | 1,42x |
| Throughput, 8 concurrentes | 1,00x | 2,27x |
| Throughput, 32 concurrentes | 1,00x | 1,86x |

Notas del autor: MMLU se midió con la configuración `mmlu` por defecto de lm-evaluation-harness 0.4.13, sin plantilla de chat, en Transformers offline. El conjunto de chat procede de la misma familia de datos que parte de la calibración (filas distintas), por lo que esa fila resulta favorable. El autor advierte de que las puntuaciones de benchmarks varían uno o dos puntos entre calibraciones distintas de la misma receta, y que estos resultados corresponden a una sola calibración.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,09 GB; con activaciones en 16 bits y caché KV, el consumo real será superior, pero no se proporciona una cifra de VRAM total en la información disponible.
- GPU recomendadas: el autor midió sobre una GPU NVIDIA Blackwell (compute capability 12.0) de estación de trabajo con el kernel `MarlinNvFp4LinearKernel` de vLLM. No se indican modelos concretos (A100, H100, RTX 4090).
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM es la opción soportada y recomendada; el autor advierte de que cargarlo de la forma habitual en Transformers produce salidas incorrectas sin error. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 1,42x (un stream), 2,27x (8 concurrentes) y 1,86x (32 concurrentes) respecto a BF16 en vLLM sobre Blackwell, con generaciones greedy de 256 tokens; el autor advierte de que variará en otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B totales, 3B activos | no disponible | 80,12 | 88,70 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16 (este) | 30B totales, 3B activos (cuantizado 4 bits) | no disponible | 79,66 | 89,46 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly | 30B totales, 3B activos (atención en 16 bits) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Cuantización 4-bit pública de Qwen3-30B-A3B (versión anterior, W4A4 round-to-nearest) | 30B totales, 3B activos | no disponible | no disponible | no comparable | no disponible | no disponible |

El autor indica que la variante ExpertsOnly tiene una divergencia KL un tercio menor que este checkpoint, a cambio de 1,3 GB más de tamaño y entre un 4 y un 11 % menos de rendimiento; en puntuaciones de benchmark ambas construcciones no son distinguibles de forma fiable. La cuantización W4A4 de la versión anterior de Qwen3-30B-A3B corrió a la misma velocidad que este checkpoint (0,93x a 0,97x). El autor retiró una comparación previa de GSM8K con esa build por no ser válida, al tratarse de un checkpoint distinto.

## Limitaciones y advertencias

- Publicación de prueba: el autor declara que no está afiliada ni respaldada por los autores del modelo original.
- Riesgo de ejecución incorrecta: cargar el checkpoint de la forma habitual en Transformers produce salidas erróneas sin emitir ningún error; debe usarse vLLM.
- Degradación medible en conocimiento general: MMLU baja 0,46 puntos con significación estadística (p = 0,003), y la perplejidad en WikiText-2 empeora de 7,67 a 7,81.
- Variabilidad de la calibración: las puntuaciones de benchmarks pueden moverse uno o dos puntos entre calibraciones de la misma receta; los resultados publicados son de una sola calibración.
- Divergencia de distribución: el 6,9 % de los tokens en WikiText-2 y el 5,4 % en chat no coinciden con el token top del BF16; el percentil 99 de KL es 0,29 y 0,28 respectivamente.
- Enrutamiento de expertos: la coincidencia media con BF16 es del 95,3 %, con un mínimo de 93,4 % en el peor bloque, lo que implica que un 4,7 % de las selecciones de expertos difieren.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la model card no declara cobertura lingüística.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial según la licencia declarada.
- Rendimiento dependiente del hardware: las cifras de throughput se midieron en una GPU Blackwell concreta y el autor advierte de que variarán en otro hardware.
- Compatibilidad de kernels: depende del kernel weight-only FP4 de vLLM (`MarlinNvFp4LinearKernel`); no se documentan alternativas para GPUs no Blackwell.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/puretensor/Qwen3-30B-A3B-Instruct-2507-NVFP4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Variante ExpertsOnly: https://huggingface.co/PureTensorAI/Qwen3-30B-A3B-Instruct-2507-NVFP4A16-ExpertsOnly
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluación de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Referencias citadas en los tags (arXiv): arxiv:2310.16795, arxiv:2505.03804, arxiv:2508.01625, arxiv:2606.05688
