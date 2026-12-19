# Tamarillo/ai-image-forensics-guard-base

## Resumen

Tamarillo/ai-image-forensics-guard-base (v3) es un clasificador de imágenes diseñado para detectar imágenes generadas por IA y deepfakes. Lo desarrolla Tamarillo y se apoya en el backbone google/siglip2-large-patch16-384, con 316.285.954 parámetros y una entrada de 384×384 píxeles en RGB. El modelo se publica bajo licencia Apache-2.0 y se distribuye en formatos safetensors y ONNX.

El problema que resuelve es la verificación forense de autenticidad de imágenes en entornos donde circulan contenidos sintéticos: redes sociales, medios de comunicación, plataformas de moderación y pipelines de seguridad. Su relevancia actual radica en que aplica la técnica Effort de descomposición ortogonal por SVD (ICML 2025) sobre las proyecciones de atención del encoder SigLIP2, congelando el 85 % superior de componentes semánticos y fusionando el subespacio residual de falsificación en capas nn.Linear estándar, sin sobrecoste en inferencia.

La salida es una clasificación binaria con etiquetas id2label={0: "artificial", 1: "human"}, compatible con SiglipForImageClassification y sin necesidad de trust_remote_code. El repositorio ocupa 4,7 GB e incluye un ONNX FP16 de 607,9 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiglipForImageClassification (backbone google/siglip2-large-patch16-384) |
| Parametros totales | 316.285.954 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, entrada 384×384 RGB) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX FP16 de 607,9 MB) |
| Idiomas soportados | no disponible (tarea de clasificación de imagen, sin etiquetas de idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-large-patch16-384, un encoder de visión-lenguaje SigLIP2 con parches de 16×16 y resolución de 384 píxeles, adaptado como clasificador de imágenes. Sobre esa base se aplica el método Effort-SVD (descomposición ortogonal de subespacios, ICML 2025): se congela el 85 % superior de los componentes singulares semánticos de cada proyección de atención del encoder (keep_ratio=0.85) y se modela el subespacio ortogonal residual asociado a artefactos de falsificación. Ese residuo se fusiona de vuelta en capas nn.Linear estándar, de modo que la inferencia no añade coste computacional ni requiere código personalizado.

El autor declara entrenamiento sobre dos conjuntos propios: Tamarillo/ai-image-forensics-bfree-2026 y Tamarillo/dit-image-forensics-2026. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a una tarea de clasificación). La evaluación se realiza sobre suites deduplicadas por SHA256 en bytes exactos, aunque el propio autor advierte que no se puede descartar por completo la presencia de duplicados perceptivos o recomprimidos procedentes de datasets web de fotos reales.

## Capacidades

- Clasificación binaria de imágenes en dos clases: artificial (generada por IA) y human (fotografía real).
- Detección de imágenes sintéticas y deepfakes en resolución 384×384 RGB.
- Evaluación zero-shot fuera de dominio (OOD) sobre generadores no vistos durante el entrenamiento.
- Robustez declarada frente a recomprimidos sociales y suites científicas (Synthbuster, Social-Recompressed).
- Compatibilidad directa con la clase SiglipForImageClassification de transformers, sin trust_remote_code.
- Exportación ONNX FP16 verificada con paridad sobre 64 muestras frente a FP32.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Moderación de contenido en plataformas: el modelo puede integrarse como filtro previo en pipelines de subida de imágenes para marcar contenido potencialmente sintético antes de la revisión humana, aprovechando su salida binaria y su compatibilidad con ONNX para despliegue en servidores.
- Verificación periodística y fact-checking: un redactor o sistema de verificación puede pasar una imagen sospechosa por el clasificador para obtener una señal cuantitativa de autenticidad antes de publicarla o descartarla, especialmente en contextos de noticias virales.
- Detección de deepfakes en redes sociales: gracias a su rendimiento declarado en OpenFake Reddit (EER 21,56 %) y en la suite Social-Recompressed (EER 20,73 %), es adecuado para analizar imágenes que han sufrido recompresión tras su difusión en plataformas.
- Forense digital y peritaje: en investigaciones donde se requiere una primera criba automática de grandes volúmenes de imágenes, el modelo puede priorizar los casos a examinar manualmente, con la salvedad de que su EER no es cero y requiere confirmación humana.
- Seguridad de marca y fraude: detección de imágenes generadas por IA empleadas en suplantación de identidad, anuncios falsos o productos inexistentes, usando el modelo como componente de un pipeline de confianza.
- Investigación académica en detección de imágenes sintéticas: el modelo sirve como baseline reproducible (Apache-2.0, safetensors y ONNX) para comparar técnicas de detección sobre las suites OpenFake, Synthbuster y CommFor-Eval.
- Filtrado en bases de datos de imágenes: limpieza de corpus de entrenamiento o de catálogos para separar imágenes reales de sintéticas antes de usarlas en otros sistemas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea / suite | Metrica | Valor |
|---|---|---|
| 4-Suite External OOD [4Z] | Mean EER (menor es mejor) | 0,18185 |
| 4-Suite External OOD [4Z] | Mean ROC-AUC | 0,88991 |
| OOD OpenFake Core | EER | 0,224 |
| OOD OpenFake Reddit | EER | 0,21562 |
| OOD Synthbuster | EER | 0,0805 |
| OOD Social-Recompressed | EER | 0,20729 |
| Held-Out CommFor-Eval (86+ generadores) | EER | 0,1165 |

Según la model card, el modelo ocupa el primer puesto global entre 10 modelos comparados en la media 4Z (18,19 % EER, AUC 0,890), por delante de base v2 (19,34 %), haywoodsloan-195m (20,06 %) y Ateeqq (23,23 %). También declara el mejor resultado en Synthbuster (8,05 %) y en Shuttle-3 2026 (0,00 %), y empata en el primer puesto en OpenFake Reddit. Como contrapartida, el autor reconoce que queda por detrás de haywoodsloan (13,15 %) y Ateeqq (17,05 %) en OpenFake Core limpio (22,40 %) y que tiene dificultades con flux.2-klein-9b (0,570).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en FP32 (316,3 M de parámetros) y unos 0,63 GB en FP16; el ONNX FP16 ocupa 607,9 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 2 GB o más de VRAM (por ejemplo, gama RTX). También funciona en CPU: el autor reporta 1151 ms por inferencia en CPU para esta variante base v3.
- Opciones de despliegue: transformers (clase SiglipForImageClassification), ONNX Runtime (FP32 y FP16 con paridad verificada), y los scripts y SDK del repositorio duoi-bt/tamarillo-guardrails. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: 1151 ms en CPU para la variante base v3. Para presupuestos de CPU ajustados, el autor recomienda las variantes small v3 (92,9 M, 97,3 ms en CPU) o tiny v2.1 (21,8 M, 43,9 MB FP16 para WASM en navegador). No se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | 4Z Mean EER | OpenFake Core EER | OpenFake Reddit EER | Licencia |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base v3 | 316,3 M | 18,19 % | 22,40 % | 21,56 % | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-small v3 | 92,9 M | 18,69 % | no disponible | no disponible | Apache-2.0 |
| Tamarillo/ai-image-forensics-guard-base v2 | 93,2 M | 19,34 % | no disponible | no disponible | Apache-2.0 |
| haywoodsloan-195m | 195 M (según nombre) | 20,06 % | 13,15 % | 21,56 % (empate) | no disponible |
| Ateeqq | no disponible | 23,23 % | 17,05 % | 21,88 % | no disponible |

Los datos de los modelos comparados provienen de la propia model card del autor; no se dispone de verificación independiente ni de fichas detalladas de los competidores en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de error no despreciable: el EER medio en OOD es del 18,19 %, lo que implica una tasa de error considerable; no debe usarse como única fuente de decisión en contextos críticos.
- Peor rendimiento en OpenFake Core limpio (EER 22,40 %) que haywoodsloan (13,15 %) y Ateeqq (17,05 %).
- Dificultades declaradas con el generador flux.2-klein-9b (0,570).
- La deduplicación por SHA256 en bytes exactos no elimina necesariamente duplicados perceptivos o recomprimidos procedentes de datasets web de fotos reales, según admite el autor.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (verified: false).
- Coste computacional elevado en CPU (1151 ms por imagen) para la variante base v3; el autor recomienda variantes más pequeñas si el presupuesto es ajustado.
- El modelo solo clasifica imágenes en dos clases; no ofrece explicabilidad, mapas de calor ni localización de la región manipulada.
- No se dispone de información sobre sesgos demográficos, geográficos o de otro tipo, ni sobre el idioma de los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las obligaciones de atribución y aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Dataset bfree: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset dit: https://huggingface.co/datasets/Tamarillo/dit-image-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Suite multimodal de demos: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelos hermanos mencionados en la model card: Tamarillo/ai-image-forensics-guard-tiny y Tamarillo/ai-image-forensics-guard-small
