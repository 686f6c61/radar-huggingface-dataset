# Xylolabs/Hy4.1-flash-EXL3-3.0bpw

## Resumen

Hy4.1-flash-EXL3-3.0bpw es una cuantización EXL3 a 3,0 bits por peso (bpw) del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs el 24 de diciembre de 2026. El modelo base es un MoE (Mixture of Experts) de 220.000 millones de parámetros totales, de los cuales 64.000 millones corresponden a parámetros Engram, con aproximadamente 12.000 millones de parámetros activos por token. La cuantización está diseñada para ejecutarse con ExLlamaV3 y TabbyAPI sobre GPUs NVIDIA.

El modelo base tiene arquitectura MoE con modo de razonamiento (etiquetas think), soporte multimodal de entrada image-text-to-text y conversación en inglés y chino. La versión cuantizada mantiene estas capacidades y reduce el tamaño del repositorio a 96,3 GB, comprimido frente a los ~220B de parámetros en BF16. El autor reporta una divergencia KL de 0,0421 en sus propias respuestas y un acuerdo top-1 del 95,7%, con una mejora del 16-32% en divergencia KL frente a otro archivo público de 3,0 bpw (88,0 GB) en los tres textos de prueba.

Es relevante porque permite ejecutar un modelo MoE de 220B con capacidades de razonamiento y visión en configuraciones de hardware más asequibles (a partir de 51 GB de VRAM en la variante EXL3 2.25 bpw, o 65 GB en GPU para esta versión de 3,0 bpw), manteniendo el rendimiento dentro de unos márgenes aceptables respecto al modelo BF16. La licencia es la Tencent Hy License v1.0, que no es estándar y debe revisarse antes de uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal (image-text-to-text); arquitectura exacta no disponible |
| Parámetros totales | 165B (220B incluyendo 64B Engram, según el modelo base) |
| Parámetros activos | ~12B por token |
| Longitud de contexto | No especificada en la model card; el ejemplo de despliegue usa `--max-seq-len 32768` y menciona 131.072 tokens de contexto (67 GB VRAM) |
| Tipos de cuantización | EXL3 3,0 bpw (este repositorio); existen variantes EXL3 2.25 y 4.0 bpw y GGUF IQ2_M, IQ3_XXS, IQ3_S del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Other / Tencent Hy License v1.0 (licencia personalizada, no estándar) |
| Formato de pesos | safetensors (EXL3 para ExLlamaV3) |
| Tamaño del repositorio | 96,3 GB |
| Librería de inferencia | exllamav3 |
| Requisito de versión | ExLlamaV3 v1.7.5 o superior |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un MoE que combina 220.000 millones de parámetros totales con solo unos 12.000 millones activos por token, incluyendo 64.000 millones de parámetros Engram. Esta configuración de expertos dispersos permite un coste de cómputo por token bajo a pesar del tamaño total elevado. Es multimodal: acepta texto e imágenes como entrada (pipeline image-text-to-text) y está orientado a conversación, razonamiento y desarrollo frontend y de agentes. Incluye un modo de razonamiento controlado mediante etiquetas think que puede desactivarse mediante el parámetro `reasoning_effort: "no_think"`.

La cuantización aplicada por Xylolabs es EXL3 a 3,0 bpw, un esquema de cuantización de ExLlamaV3 pensado para GPUs profesionales. El proceso de cuantización no se detalla en la información disponible (número de tokens de calibración, composición del calibrado, etc.). El autor ha publicado métricas de fidelidad: divergencia KL frente al modelo BF16 en un H200, con resultados de 0,0421 (respuestas propias), 0,0733 (WikiText-2) y 0,0655 (held-out), y un acuerdo top-1 del 95,7%. El modelo base fue entrenado por Tencent; la información disponible no describe la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Modo de razonamiento activable/desactivable (etiquetas think; se desactiva con `reasoning_effort: "no_think"`).
- Soporte multimodal de entrada image-text-to-text (visión).
- Desarrollo frontend y edición de código en el contexto de aplicaciones web y de agente.
- Computer use (uso de ordenador) según las mejoras destacadas del modelo base.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de agentes y flujos interactivos (el autor incluye un "quickstart with agents" para lanzar el modelo).
- Compatibilidad con servidor OpenAI-compatible mediante TabbyAPI (`http://127.0.0.1:5000/v1`).

## Casos de uso

- Conversación asistida y atención al cliente en inglés y chino: el modelo gestiona conversaciones multi-turno con ventana extensa (el ejemplo de despliegue configura 32.768 tokens y soporta hasta 131.072) y dispone de modo de razonamiento para respuestas complejas.
- Generación y edición de código frontend: el modelo base destaca en desarrollo frontend, por lo que puede integrarse en pipelines de asistencia a programadores para generar componentes web, corregir errores o sugerir refactorizaciones.
- Automatización de "computer use": el modelo base está orientado a tareas de uso de ordenador, útil para agentes que interpretan capturas y ejecutan acciones sobre interfaces.
- Análisis de imágenes con descripción textual: al ser image-text-to-text, sirve para clasificar, describir o extraer información de imágenes en flujos documentales.
- Razonamiento de larga duración con modelos MoE: la combinación de 12B parámetros activos y contexto amplio permite desplegar tareas de análisis complejas manteniendo coste de inferencia bajo por token.
- Despliegue local en servidores con GPU profesional: con 65 GB de VRAM y una copia de `ngram_embedding.safetensors` (33 GB en SSD o en RAM), el modelo puede servirse localmente mediante TabbyAPI expuesto como API compatible con OpenAI para integrar en aplicaciones propias.
- Pipeline de comparación y evaluación de cuantizaciones: gracias a las métricas KL y top-1 publicadas, puede usarse como referencia para evaluar el impacto de la cuantización en el resto del ecosistema.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL frente al BF16 y acuerdo top-1) para distintas variantes de cuantización, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.).

| Cuantización | Tamaño | KL respuestas propias | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|
| EXL3 4.0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4% |
| GGUF IQ3_S | 107,9 GB | 0,0268 | 0,0460 | 0,0473 | 96,7% |
| GGUF IQ3_XXS | 100,5 GB | 0,0437 | 0,0730 | 0,0701 | 95,6% |
| EXL3 3.0 bpw (este repo) | 96,2 GB | 0,0421 | 0,0733 | 0,0655 | 95,7% |
| GGUF IQ2_M | 91,9 GB | 0,1084 | 0,1554 | 0,1379 | 93,6% |
| EXL3 2.25 bpw | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5% |

No se han publicado resultados de benchmarks de tareas estándar en la información disponible. Las métricas anteriores son de fidelidad de la cuantización, no de rendimiento en capacidades.

## Requisitos de hardware

- VRAM estimada para esta versión (EXL3 3.0 bpw): 65 GB en GPU a contexto por defecto; 67 GB con contexto de 131.072 tokens.
- Fichero auxiliar `ngram_embedding.safetensors`: 33 GB en SSD (o en RAM con `--ngram-ram true`).
- GPUs recomendadas: tarjetas de 80 GB (A100, H100) para ejecutar la versión de 3.0 bpw íntegramente en GPU; el autor reporta mediciones en H200.
- Tarjetas consumer: la versión de 3.0 bpw no cabe en una GPU consumer de 24 GB. Para una tarjeta de 24 GB con 64 GB de RAM se recomienda GGUF IQ3_XXS; para 32 GB, GGUF IQ3_S (calculado, no ejecutado). La variante EXL3 2.25 bpw necesita 51 GB de GPU.
- Opciones de despliegue: ExLlamaV3 (v1.7.5 o superior) y TabbyAPI (servidor compatible con OpenAI en el puerto 5000). También existen variantes GGUF para llama.cpp y potencialmente Ollama, aunque la información disponible solo detalla el flujo con TabbyAPI.
- Latencia y throughput: no se han publicado valores concretos en la información disponible. El autor remite a BENCHMARKS.md del repositorio para más detalles.

## Comparativa con modelos similares

| Modelo | Parámetros | Consulta activa | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs EXL3 3.0 bpw (este) | 220B incl. 64B Engram | ~12B | 131.072 (según model card) | Tencent Hy License v1.0 | EXL3 safetensors |
| Xylolabs EXL3 4.0 bpw | 220B incl. 64B Engram | ~12B | no disponible | Tencent Hy License v1.0 | EXL3 safetensors |
| Xylolabs EXL3 2.25 bpw | 220B incl. 64B Engram | ~12B | no disponible | Tencent Hy License v1.0 | EXL3 safetensors |
| Xylolabs GGUF IQ3_S | 220B incl. 64B Engram | ~12B | no disponible | Tencent Hy License v1.0 | GGUF |
| Otro archivo público 3.0 bpw (mencionado, sin nombre) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos externos comparables en la información proporcionada. La comparativa se limita a las variantes de cuantización del mismo modelo publicadas por Xylolabs.

## Limitaciones y advertencias

- Licencia no estándar: Tencent Hy License v1.0; es obligatorio revisar el fichero LICENSE y el NOTICE antes de cualquier uso comercial o de redistribución.
- Idiomas limitados a inglés y chino; el rendimiento en otros idiomas (incluido el español) no está verificado.
- Cuantización a 3,0 bpw: introducción de pérdida de fidelidad (KL de 0,0421 en respuestas propias y 0,0733 en WikiText-2), aceptable pero no despreciable; el autor la recomienda para configuraciones con memoria limitada.
- Riesgo de alucinación inherente a modelos generativos de gran tamaño; no hay datos específicos de mitigación.
- Requisito de versión estricto de ExLlamaV3 (>= v1.7.5) y dependencia de TabbyAPI para el servidor; no funciona con todas las librerías de inferencia.
- Los pesos fueron reemplazados el 25 de diciembre de 2026 manteniendo el tamaño; las descargas anteriores a esa fecha deben repetirse.
- La ventana de contexto de 131.072 tokens requiere 67 GB de VRAM; no se ha verificado en todas las configuraciones.
- El modelo base es MoE de 220B parámetros totales, por lo que el almacenamiento (96,3 GB) y la memoria total necesaria son elevados incluso tras cuantizar.
- No se publican benchmarks de tareas estándar (MMLU, HumanEval, GSM8K), solo métricas de fidelidad de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/hy4.1-flash-exl3-3.0bpw/
- Otros formatos del autor: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Variante EXL3 4.0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Variante EXL3 2.25 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw
- Variantes GGUF: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw/LICENSE
- Web oficial del modelo: https://hy.tencent.ai/research/hy4-flash
- Repositorio GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
