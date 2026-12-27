# Xylolabs/Hy4.1-flash-EXL3-3.0bpw

## Resumen

Hy4.1-flash-EXL3-3.0bpw es una cuantización en formato EXL3 a 3.0 bits por peso (bpw) del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs el 24 de diciembre de 2026. El modelo base es un transformer de mezcla de expertos (MoE) con 220.000 millones de parámetros totales, de los cuales 64.000 millones corresponden a parámetros Engram, y unos 12.000 millones activos por token, orientado a razonamiento, uso de herramientas y comprensión de imagen y texto.

La relevancia de esta versión concreta es de despliegue: reduce el peso del modelo base a un repositorio de 96,3 GB (96,2 GB según la model card) para que pueda ejecutarse en GPUs de una sola máquina con ExLlamaV3 y TabbyAPI. El autor reporta una divergencia KL de 0,0421 frente al modelo BF16 en sus propias respuestas y un 95,7% de coincidencia top-1, valores que igualan aproximadamente a su GGUF IQ3_XXS de 100,5 GB y que mejoran entre un 16% y un 32% la divergencia KL del archivo de 3,0 bpw de Honkware (88,0 GB).

La ficha cubre únicamente los datos disponibles en la información proporcionada: no hay resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) ni detalles completos de la arquitectura interna o del dataset de entrenamiento del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hy_v4_flash), con parámetros Engram; detalles internos no disponibles |
| Parámetros totales | 220.000 millones (incluye 64.000 millones de parámetros Engram); 31.565.945.933 parámetros en los pesos del repositorio cuantizado |
| Parámetros activos | 12.000 millones (aproximado, según la model card del modelo base) |
| Longitud de contexto | Hasta 131.072 tokens en la configuración de ejemplo de TabbyAPI (32.768 por defecto en el quickstart) |
| Tipos de cuantización | EXL3 a 3,0 bpw (este repositorio); el autor publica además GGUF, NVFP4, INT4, MLX, Sushi, Basalt y Strata |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (licencia "other", heredada del modelo base) |
| Formato de pesos | Safetensors en formato EXL3 para ExLlamaV3 (incluye `ngram_embedding.safetensors` de 33 GB) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer de mezcla de expertos (MoE) multimodal de Tencent con 220.000 millones de parámetros totales, 64.000 millones de ellos parámetros Engram, y aproximadamente 12.000 millones activos por token. Está diseñado para tareas de razonamiento, uso de ordenador (computer use) y desarrollo frontend, con soporte de entrada de imagen y texto (pipeline `image-text-to-text`). La model card del modelo base menciona mejoras en conocimiento cotidiano, desarrollo frontend y computer use, pero no detalla la composición del dataset de entrenamiento, el número de tokens, ni si se empleó RLHF o DPO.

La versión de Xylolabs es una cuantización post-entrenamiento a 3,0 bpw en formato EXL3, ejecutable con ExLlamaV3 v1.7.5 o posterior y TabbyAPI. El autor publica métricas de fidelidad frente al modelo BF16 medidas en una H200: divergencia KL de 0,0421 en respuestas propias, 0,0733 en WikiText-2 y 0,0655 en un conjunto held-out, con un 95,7% de coincidencia top-1. Los pesos se reemplazaron el 25 de diciembre de 2026 manteniendo el tamaño, mejorando la KL en respuestas propias de 0,0458 a 0,0421. El modelo base dispone de decodificación especulativa mediante DFly2.1, según la documentación de Tencent.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento configurable: se puede desactivar enviando `"chat_template_kwargs": {"reasoning_effort": "no_think"}` en la petición.
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`), con soporte de visión activable en TabbyAPI mediante `--vision true`.
- Razonamiento multiturno y en varios pasos, orientado a agentes.
- Soporte de uso de herramientas (tool calling) y ejecución de agentes, según las etiquetas del modelo base y la integración documentada con agentes de programación.
- Capacidades destacadas del modelo base en conocimiento cotidiano, desarrollo frontend y computer use.
- Compatibilidad con API compatible con OpenAI a través de TabbyAPI (servidor en `http://127.0.0.1:5000/v1`).

## Casos de uso

- Asistente de programación frontend: el modelo base declara mejoras específicas en desarrollo frontend y soporta tool calling, por lo que puede integrarse en flujos de generación de componentes y revisión de código con contexto de hasta 131.072 tokens.
- Agentes de computer use: la model card del modelo base destaca capacidades de control de ordenador, adecuadas para automatizar tareas de escritorio o navegador en varios pasos.
- Atención al cliente multilingüe en inglés y chino: conversaciones multiturno con ventana de contexto larga (32.768 tokens por defecto, hasta 131.072) y modo sin razonamiento para reducir latencia.
- Análisis de documentos con imágenes: al aceptar imagen y texto, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos.
- Despliegue en una sola GPU de gama alta: con 65 GB de VRAM en GPU y 33 GB en SSD o RAM para el archivo de n-gramas, es viable en una H200 o en configuraciones con memoria unificada, para servicio de inferencia local con TabbyAPI.
- Asistente de razonamiento para investigación: el modo de pensamiento activable permite resolver problemas complejos, y su desactivación ofrece respuestas directas cuando no se necesita cadena de razonamiento.
- Integración en pipelines con API compatible con OpenAI: permite sustituir endpoints externos por un servidor local en `http://127.0.0.1:5000/v1` con clave de API propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en una H200 (KL más baja es mejor):

| Cuantización | Tamaño | KL, respuestas propias | KL, WikiText-2 | KL, held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4.0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4% |
| Xylolabs GGUF IQ3_S | 107,9 GB | 0,0268 | 0,0460 | 0,0473 | 96,7% |
| Xylolabs GGUF IQ3_XXS | 100,5 GB | 0,0437 | 0,0730 | 0,0701 | 95,6% |
| Xylolabs EXL3 3.0 bpw (este modelo) | 96,2 GB | 0,0421 | 0,0733 | 0,0655 | 95,7% |
| Xylolabs GGUF IQ2_M | 91,9 GB | 0,1084 | 0,1554 | 0,1379 | 93,6% |
| Xylolabs EXL3 2.25 bpw | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5% |

Según el autor, esta versión tiene entre un 16% y un 32% menos de divergencia KL que el archivo de 3,0 bpw de Honkware (88,0 GB) en los tres textos de prueba, y equivale a su GGUF IQ3_XXS de 100,5 GB. Los textos, el método y la velocidad de inferencia están en el archivo BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada: 65 GB en GPU para el modelo; 67 GB si se configura un contexto de 131.072 tokens. El archivo `ngram_embedding.safetensors` (33 GB) puede residir en SSD o cargarse en RAM con `--ngram-ram true`.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones del autor); en general, GPUs con al menos 67-80 GB de VRAM, como A100 80 GB o H100 80 GB. No hay datos sobre GPUs de consumo.
- GPU de consumo: no cabe en GPUs de consumo típicas (24 GB) dada la necesidad de 65 GB o más; no disponible información sobre configuraciones multi-GPU.
- Opciones de despliegue: ExLlamaV3 v1.7.5 o posterior y TabbyAPI (servidor compatible con OpenAI en `http://127.0.0.1:5000/v1`). El autor publica también versiones GGUF para llama.cpp y otros formatos (NVFP4, INT4, MLX, Sushi, Basalt, Strata). El modelo base documenta despliegue con vLLM y SGLang.
- Latencia y throughput: no disponibles; la model card remite a BENCHMARKS.md para los datos de velocidad.
- Software necesario: git, Python 3.10 a 3.14 y GPU NVIDIA.

## Comparativa con modelos similares

La comparativa disponible se limita a otras cuantizaciones del mismo modelo base Hy4.1-flash, ya que no hay datos de modelos comparables de otros fabricantes en la información proporcionada.

| Modelo | Tamaño | KL (respuestas propias) | Top-1 | Formato | Licencia |
|---|---:|---:|---:|---|---|
| Xylolabs EXL3 3.0 bpw (este) | 96,2 GB | 0,0421 | 95,7% | EXL3 (ExLlamaV3) | Tencent Hy License 1.0 |
| Honkware 3.0 bpw | 88,0 GB | 16-32% peor (según autor) | no disponible | no disponible | no disponible |
| Xylolabs GGUF IQ3_XXS | 100,5 GB | 0,0437 | 95,6% | GGUF | Tencent Hy License 1.0 |
| Xylolabs EXL3 4.0 bpw | 114,7 GB | 0,0150 | 97,4% | EXL3 (ExLlamaV3) | Tencent Hy License 1.0 |
| Xylolabs EXL3 2.25 bpw | 74,4 GB | 0,0975 | 93,5% | EXL3 (ExLlamaV3) | Tencent Hy License 1.0 |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado de castellano.
- La cuantización a 3,0 bpw introduce pérdida de calidad: divergencia KL de 0,0421 y 95,7% de coincidencia top-1 frente al BF16. El autor la clasifica como "por debajo de 4,5 bpw; pensada para configuraciones con memoria limitada".
- Riesgo de alucinación propio de modelos de razonamiento y agentes; no hay datos de evaluación de tareas que permitan cuantificarlo.
- Licencia Tencent Hy License, Version 1.0: es una licencia "other" con condiciones propias; es necesario revisar el archivo LICENSE y NOTICE antes de cualquier uso comercial.
- Dependencia de software: requiere ExLlamaV3 v1.7.5 o posterior; versiones anteriores no son compatibles.
- Los pesos fueron reemplazados el 25 de diciembre de 2026; las descargas anteriores deben repetirse.
- Contexto máximo verificado en ejemplo: 131.072 tokens con 67 GB de VRAM; el quickstart usa 32.768.
- No se han publicado sesgos conocidos ni benchmarks de seguridad en la información disponible.
- No disponible información sobre rendimiento en GPUs de consumo ni sobre latencia en producción.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Lista de formatos de Xylolabs: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- Xylolabs EXL3 4.0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Xylolabs EXL3 2.25 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw
- Xylolabs GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw/blob/main/BENCHMARKS.md
