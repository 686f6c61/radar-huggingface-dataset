# TinyOlive/tinyolive_cads_flow_textpilot

## Resumen

TinyOlive/tinyolive_cads_flow_textpilot es un modelo multimodal de tipo image-text-to-text distribuido en Hugging Face bajo licencia Apache-2.0, con arquitectura Qwen3.5 y un tamano nominal de 0.8B parametros segun las etiquetas del repositorio. El autor publicado es TinyOlive y la model card describe el resultado de un proceso de fusion de modelos (merge) denominado Uni-Merge, que combina 17 modelos especializados derivados de Qwen/Qwen3.5-0.8B (10 generales y 6 verticales, segun la propia model card, aunque la lista de modelos base declarados suma 17 entradas) en un unico checkpoint de tipo bfloat16 de 1.75 GB, sin reentrenamiento ni sobrecoste de inferencia.

El modelo resuelve el problema de disponer de un unico checkpoint pequeno capaz de cubrir simultaneamente tareas de texto, vision, OCR, GUI grounding, codigo, matematicas, razonamiento, dominio medico, comercio electronico, embodied AI y multilingue, en lugar de mantener un especialista por dominio. El mecanismo de fusion empleado es ModuleFit (ajuste jerarquico de activaciones en FP64), presentado en el paper arXiv:2612.38977.

Su relevancia actual radica en que, segun los datos de la model card, la fusion recupera capacidades que el modelo base Qwen3.5-0.8B no exhibe de forma aislada: MMLU pasa de 3.86 a 52.84, GSM8K de 0.00 a 48.98 y MATH-500 de 0.00 a 30.60 con protocolo de think y contexto de 16K. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, creado el 27 de diciembre de 2026, por lo que se trata de una publicacion muy reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text, segun tag `qwen3_5`); no se detallan capas ni dimensiones |
| Parametros totales | 0.8B nominales segun nombre y etiqueta `0.8b`; recuento sin verificar segun Hugging Face; tamano de repo 1.8 GB |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16K en los benchmarks de razonamiento (MATH-500 16K); no se declara una ventana maxima oficial |
| Tipos de cuantizacion | no disponible oficialmente; existen pesos en bfloat16 (repo de 1.8 GB) y es compatible con cuantizacion estandar mediante transformers/llama.cpp no confirmada |
| Idiomas soportados | en, zh, fr, th y multilingue (segun la model card); benchmarks de afriMMLU y ThaiOCRBench tras la fusion |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es el resultado de una fusion de 17 especialistas fine-tuneados sobre Qwen/Qwen3.5-0.8B, todos ellos liberados bajo Apache-2.0. Entre los modelos base declarados figuran occ-ai/Qwen3.5-0.8B-Unloop, apodex/Apodex-1.0-0.8B-SFT, qvac/BotPsy-0.8B, rahul7star/Qwen3.5-0.8B-Coder-Calude-Full, rilixai/Qwen3.5-0.8B-Beaker-math-all-fixes, qvac/VisionPsy2-850M, Hcompany/Holo-3.1-0.8B, ATH-MaaS/OvisOCR3, internlm/Sage-Decision-1.5-0.8B, OmniJev/OneJev1.6-0.8B, kurakurai/Luth-2-0.8B, qvac/TranslatePsy-AfriSLM-0.8B, OpenMed/Qwen3.5-0.8B-WSP-Clinical-Direct, typhoon-ai/typhoon-ocr2-0.8b, tencent/WeMM-Ecom-0.8B y THUSI-Lab/GameScaling-0.8B-S3. Cada especialista aporta un dominio concreto (instrucciones y razonamiento, agentes, tool use, codigo, matematicas, vision general y OCR, GUI grounding, OCR de documentos, OCR en tailandes, dominio medico, comercio electronico en chino, embodied AI, multilingue africano, etc.).

La tecnica de fusion es ModuleFit, un ajuste jerarquico de activaciones en FP64 aplicado modulo a modulo, sin reentrenamiento ni incremento del coste de inferencia. El resultado es un unico checkpoint de 1.75 GB en bfloat16. La model card senala que el modelo base Qwen3.5-0.8B, bajo el protocolo unificado de think por defecto, entraba en bucle y no cerraba sus etiquetas think en los benchmarks de razonamiento; tras la fusion el modelo recupera el cierre normal de las etiquetas think. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion de dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multiturno con protocolo de think activado por defecto y cierre correcto de las etiquetas think tras la fusion.
- Razonamiento matematico: mejoras notables en GSM8K y MATH-500 (16K) frente al modelo base.
- Generacion y comprension de codigo, con evaluacion en HumanEval+ y LiveCodeBench en algunos de los especialistas fusionados.
- Comprension de imagenes y documentos: pipeline image-text-to-text y evaluacion en MMMU, MMStar, HR-Bench-4K, vstar y olmOCR-Bench.
- OCR de documentos y OCR en tailandes (ThaiOCRBench), con especialista dedicado typhoon-ai/typhoon-ocr2-0.8b.
- GUI grounding y comprension espacial de capturas de pantalla (ScreenSpot-Pro, ZoomBench).
- Soporte de tool calling y function calling heredado de qvac/BotPsy-0.8B.
- Razonamiento agentico y decisiones multi-paso, evaluado en BBH y Jev-Decisions.
- Conocimiento de dominio medico (MedQA, MedMCQA) y de comercio electronico chino (Chinese-EcomQA).
- Capacidades multilingues: ingles, chino, frances, tailandes y cobertura parcial de lenguas africanas (AfriMMLU).
- Embodied AI y razonamiento espacial (EmbSpatial).
- Instrucciones en formato IFEval.

## Casos de uso

- Asistencia en atencion al cliente multilingue: el modelo fusiona capacidades conversacionales e instruccionales (IFEval, BBH) con soporte de cuatro idiomas declarados y multilingue, lo que permite gestionar conversaciones multi-turno en ingles, chino, frances y tailandes desde un unico despliegue de 0.8B.
- Procesamiento de documentos con OCR: el checkpoint integra modelos como OvisOCR3 y typhoon-ocr2, por lo que puede extraer texto e informacion de documentos digitalizados y de documentos en tailandes sin necesidad de un pipeline separado, segun las evaluaciones en olmOCR-Bench y ThaiOCRBench.
- Automatizacion de tareas de GUI y agentes de escritorio: la fusion incorpora Holo-3.1-0.8B y ScreenSpot-Pro, con lo que el modelo puede localizar elementos de interfaz y decidir acciones en flujos de automatizacion sobre pantallas.
- Generacion y revision de codigo en entornos con recursos limitados: con 0.8B parametros y evaluacion en HumanEval+ y LiveCodeBench, es apto para ejecutarse en CPU/GPU de gama baja dentro de pipelines de integracion continua y revision de fragmentos de codigo.
- Triage y apoyo a decisiones clinicas a pequena escala: los especialistas en dominio medico (MedQA 41.95 y MedMCQA 40.20) permiten construir asistentes de apoyo documental para personal sanitario; debe usarse solo con validacion humana por los riesgos de alucinacion.
- Analisis de catalogo y preguntas sobre comercio electronico en chino: la fusion incluye tencent/WeMM-Ecom-0.8B y evaluacion en Chinese-EcomQA, por lo que puede responder consultas sobre productos a partir de texto e imagen.
- Extraccion y clasificacion de informacion en entornos embodied o de robotica ligera: EmbSpatial y Jev-Decisions lo hacen util para interpretar relaciones espaciales entre objetos en imagenes capturadas por sensores.
- Razonamiento matematico en entornos educativos: las mejoras de GSM8K y MATH-500 permiten tutores y correctores con explicaciones paso a paso, con la advertencia de alucinacion tipica en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa frente al modelo base Qwen3.5-0.8B):

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| ARC-Challenge | 43.43 | 66.30 | +22.87 |
| MMBench-EN | 62.70 | 80.20 | +17.50 |
| MMMU | 22.33 | 37.78 | +15.45 |
| BBH | 31.26 | 38.37 | +7.11 |
| IFEval | 52.50 | 57.30 | +4.80 |
| C-Eval | 42.35 | 46.73 | +4.38 |
| MMStar | 50.20 | 51.93 | +1.73 |
| Common-8 Avg (7 benchmarks) | 43.54 | 54.09 | +10.55 |
| GSM8K | 0.00 | 48.98 | +48.98 |
| MMLU | 3.86 | 52.84 | +48.98 |
| AfriMMLU | 24.40 | 29.60 | +5.20 |
| MedQA | 38.65 | 41.95 | +3.30 |
| MedMCQA | 38.30 | 40.20 | +1.90 |
| Jev-Decisions | 35.00 | 37.20 | +2.20 |
| ScreenSpot-Pro | 17.58 | 18.72 | +1.14 |
| EmbSpatial | 57.90 | 65.50 | +7.60 |
| ThaiOCRBench | 24.03 | 28.90 | +4.87 |
| Chinese-EcomQA | 67.05 | 69.36 | +2.31 |
| MATH-500 (16K thinking) | 0.00 | 30.60 | +30.60 |
| LiveCodeBench (16K) | 0.00 | 6.29 | +6.29 |
| GPQA-Diamond (16K) | 0.00 | 4.04 | +4.04 |
| Specialist Avg (13 benchmarks) | 23.60 | 36.48 | +12.88 |

Nota de la model card: bajo el protocolo unificado de think por defecto, el base Qwen3.5-0.8B entraba en bucle sin cerrar sus etiquetas think; la fusion restaura el cierre normal. No se dispone de comparativas publicadas frente a modelos externos al ecosistema (Llama, Gemma, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos bfloat16 de 1.75 GB (repo de 1.8 GB) mas la cache KV; con cuantizacion a 8 bits el peso baja a ~0.9 GB y a 4 bits a ~0.5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para bfloat16, p. ej. RTX 3050, RTX 3060, RTX 4060; para mayor throughput, A10, L4, A100 o H100 con batch amplio.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier tarjeta moderna y en Apple Silicon via Metal.
- Opciones de despliegue: Hugging Face `transformers` (libreria declarada), endpoints compatibles (`endpoints_compatible` en las etiquetas); no se confirm an despliegues con vLLM, SGLang, llama.cpp, Ollama o TGI en la informacion disponible, aunque al ser un transformer safetensors estandar deberia ser convertible.
- Latencia y throughput estimados: no disponibles, no se han publicado mediciones.
- En CPU: el modelo es lo bastante pequeno para inferencia en CPU, pero no hay datos oficiales de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| TinyOlive/tinyolive_cads_flow_textpilot | 0.8B nominales | 16K (benchmarks thinking) | Apache-2.0 | HF, 0 descargas | Fusion de 17 especialistas via ModuleFit |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 0.8B | 16K | Apache-2.0 | HF | Checkpoint original de la familia Uni-Merge con los mismos benchmarks |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0.8B | no disponible | Apache-2.0 | HF | Variante general de 10 especialistas |
| Qwen/Qwen3.5-0.8B | 0.8B | no disponible | Apache-2.0 | HF | Modelo base de todos los especialistas |
| inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | 2B | no disponible | Apache-2.0 | HF | Version superior de la familia |

En la informacion disponible no se detallan comparativas frente a modelos de 0.8B de otros ecosistemas (Llama, Gemma, Phi); solo se comparan las variantes de la propia familia Uni-Merge frente al base Qwen3.5-0.8B.

## Limitaciones y advertencias

- Es una fusion de modelos, no un fine-tuning supervisado propio: las capacidades se limitan a las de los 17 especialistas integrados y pueden solaparse entre dominios.
- El modelo es de 0.8B parametros: incluso tras la fusion, los benchmarks absolutos siguen siendo bajos en tareas dificiles (GPQA-Diamond 4.04, LiveCodeBench 6.29, MATH-500 30.60), por lo que el riesgo de alucinacion es elevado en dominios profundos.
- La model card no incluye evaluacion de sesgos ni de seguridad (toxicity, jailbreaks, contenido sensible); no hay datos disponibles.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener atribuciones y aviso de cambios en el checkpoint; los modelos base deben verificar que preservan Apache-2.0 (indicado en la model card).
- En aplicaciones clinicas (MedQA 41.95) el rendimiento es insuficiente para uso sin supervision humana; no usarlo como herramienta diagnostica.
- La cobertura de idiomas se limita a los declarados (en, zh, fr, th y multilingue); no hay evaluacion especifica de espanol ni de otras lenguas europeas.
- El repositorio tiene 0 descargas y 0 likes y se creo el 27 de diciembre de 2026, por lo que no hay evidencia comunitaria de estabilidad ni reproduccion de los resultados.
- El proceso de fusion puede introducir interferencias entre dominios (medico vs código vs vision) que las medias agregadas de benchmarks no reflejan; no hay analisis por dominio ni matriz de conflicto publicados.
- El uso de `endpoints_compatible` indica compatibilidad con la API de Hugging Face endpoints, pero no se confirma compatibilidad con frameworks de cuantizacion ni con vLLM/TGI en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TinyOlive/tinyolive_cads_flow_textpilot
- Pagina del proyecto Uni-Merge: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub Uni-Merge: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Hugging Face Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Version 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Version 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Contacto: mailto:yanhong.sjtu@gmail.com
