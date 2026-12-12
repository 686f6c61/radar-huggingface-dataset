# Younicorn/nomic-embed-text-v2-moe-ONNX

## Resumen

Younicorn/nomic-embed-text-v2-moe-ONNX es una conversión a formato ONNX del modelo de embeddings de texto nomic-ai/nomic-embed-text-v2-moe, desarrollado originalmente por Nomic AI. El repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: empaqueta los grafos ONNX del modelo base en múltiples precisiones (fp16, int16, q4, q8 y variantes propietarias "Youni Dynamic") dentro de un único repositorio, con pesos externos en ficheros `.onnx_data`.

El modelo subyacente es un encoder de embeddings basado en arquitectura nomic_bert con mezcla de expertos (MoE), diseñado para generar representaciones vectoriales densas de texto para tareas de recuperación, búsqueda semántica y clustering. La conversión a ONNX permite cargar los grafos directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js), sin depender de PyTorch.

La relevancia de esta ficha radica en que ofrece un abanico de precisiones con distinto equilibrio entre tamaño, fidelidad numérica respecto a float32 y plataforma de ejecución (GPU, CPU, NPU, WebGPU, wasm), lo que facilita el despliegue de un modelo de embeddings MoE en entornos con restricciones de memoria o sin aceleración por GPU. El repositorio ocupa 6,7 GB e incluye todas las precisiones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nomic_bert con mezcla de expertos (MoE), exportada a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base nomic-ai/nomic-embed-text-v2-moe emplea una arquitectura nomic_bert con capas de mezcla de expertos, orientada a la generación de embeddings de texto. Esta ficha corresponde exclusivamente a la exportación ONNX: no se aporta información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original, por lo que esos datos deben consultarse en la model card del modelo base.

La innovación técnica de este repositorio es el proceso de conversión y cuantización a ONNX. Se publican once precisiones distintas, cada una con su fidelidad medida respecto al grafo float32 de referencia mediante similitud coseno sobre entradas reales: fp16 alcanza 1.000, int16 0.999, yd-q8mf16 y yd-q8xf16 1.000, yd-q4xf16 0.995, yd-q4mf16 0.994, yd-q4sf16 0.988, q4f16 0.955, q4 0.932 y q8 0.915. Las variantes "Youni Dynamic" aplican un esquema de cuantización mixta con un número medio de bits por peso variable (4,5 a 9,0 bits). Los grafos float32 de referencia no se publican. Los pesos externos se almacenan junto a cada grafo en ficheros `.onnx_data`.

## Capacidades

- Generación de embeddings de texto densos para búsqueda semántica, recuperación de información y similitud entre frases.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y wasm.
- Soporte de ejecución en GPU, CPU, NPU y WebGPU según la precisión elegida.
- Precisiones de muy bajo peso (desde 298 MB en yd-q4sf16) aptas para entornos con memoria limitada.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en producción: los grafos ONNX se cargan directamente en un servicio de ONNX Runtime para indexar y consultar vectores de documentos, eligiendo la precisión según el presupuesto de VRAM del servidor.
- Recuperación aumentada (RAG): el modelo genera embeddings de fragmentos de documentos y de consultas de usuario para alimentar un almacén vectorial; la variante fp16 (952 MB, fidelidad 1.000) es adecuada cuando se dispone de GPU.
- Despliegue en el navegador: las variantes q4f16 y q8f16 están pensadas para WebGPU y wasm, lo que permite calcular embeddings en el cliente sin enviar texto a un servidor.
- Ejecución en CPU sin GPU: las variantes q4, q8 y las "Youni Dynamic" (298-561 MB) permiten servir embeddings en máquinas sin acelerador, con fidelidades entre 0.915 y 1.000.
- Deduplicación y clustering de textos: el modelo produce representaciones vectoriales comparables mediante similitud coseno para agrupar documentos o detectar duplicados en pipelines de datos.
- Inferencia en NPU: la variante int16 (A16W8, 1.055 MB) está orientada a aceleradores NPU, útil en dispositivos de borde.
- Integración en aplicaciones .NET o C++: al ser ONNX, se puede invocar desde runtimes nativos sin dependencia de Python ni de PyTorch.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad de embeddings (MMLU, MTEB, etc.) para el modelo base. Sí incluye medidas de fidelidad respecto a float32 y de tamaño por precisión:

| Precision | Tamano | Plataforma | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 952 MB | GPU, WebGPU | 1.000 |
| int16 | 1.055 MB | NPU | 0.999 |
| q4 | 920 MB | CPU | 0.932 |
| q4f16 | 545 MB | GPU, WebGPU | 0.955 |
| q8 | 478 MB | CPU | 0.915 |
| q8f16 | 687 MB | GPU, wasm | 1.000 |
| yd-q4mf16 | 319 MB | GPU, CPU, wasm | 0.994 |
| yd-q4sf16 | 298 MB | GPU, CPU, wasm | 0.988 |
| yd-q4xf16 | 346 MB | GPU, CPU, wasm | 0.995 |
| yd-q8mf16 | 529 MB | GPU, CPU, wasm | 1.000 |
| yd-q8xf16 | 561 MB | GPU, CPU, wasm | 1.000 |

Las columnas de velocidad y VRAM de la model card están vacías: no se han publicado cifras de latencia ni de consumo de memoria medidos. Las mediciones de fidelidad se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

## Requisitos de hardware

- VRAM estimada: no disponible; la model card no publica cifras de VRAM medidas.
- GPU de referencia para las mediciones: NVIDIA RTX 4070 Ti con 12 GB.
- GPU recomendadas: no disponibles de forma explícita; las variantes fp16, q4f16 y q8f16 están marcadas para GPU y WebGPU.
- Cabe en GPU de consumo: sí, dado que el grafo más grande (int16, 1.055 MB) ocupa alrededor de 1 GB y el resto está por debajo de 1 GB.
- Despliegue: cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Younicorn/nomic-embed-text-v2-moe-ONNX | no disponible | no disponible | ONNX (11 precisiones) | apache-2.0 |
| nomic-ai/nomic-embed-text-v2-moe | no disponible | no disponible | safetensors (modelo original) | apache-2.0 |
| Otras conversiones ONNX del mismo modelo base | no disponible | no disponible | ONNX | apache-2.0 |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de embeddings, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una conversión de terceros (usuario Younicorn), no una publicación oficial de Nomic AI; la calidad depende del proceso de exportación.
- Las cuantizaciones q4 (fidelidad 0.932) y q8 (0.915) degradan apreciablemente la similitud respecto a float32; para producción sensible a la calidad conviene usar fp16, int16 o las variantes yd-q8.
- No se publican datos de sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base en esta ficha.
- No hay cifras de latencia ni de VRAM medidas, lo que dificulta planificar el dimensionamiento de producción.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad desde cero.
- Licencia apache-2.0 heredada del modelo base: permite uso comercial, pero debe verificarse en la model card original cualquier restricción adicional.
- Al ser un modelo de embeddings y no generativo, no debe emplearse para tareas de generación de texto, agentes o tool calling.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/nomic-embed-text-v2-moe-ONNX
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe
