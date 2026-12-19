# OpenDeaf/OpenDeaf1-0.8B

## Resumen

OpenDeaf1-0.8B es un modelo de lenguaje de 0,8B parámetros desarrollado por OpenDeaf, destilado sobre el backbone Qwen/Qwen3.5-0.8B (sin visión) y orientado a la planificación semántica offline dentro de la familia OpenDeaf1 de modelos fundacionales de lengua de signos en 3D. Se distribuye como el componente "Thinker" de un paquete para Apple Silicon que incluye además un modelo de movimiento (CoreML FP16, 32M) y un VAE de movimiento (CoreML FP32, 10M), con un total de 588,11 MB y ejecución 100% offline en modo avión con una latencia extremo a extremo de aproximadamente 85 ms.

El modelo está especializado en clasificación de estado gramatical en seis vías (AFFIRMED, NEGATED, NOT_YET, PROHIBITED, UNSPECIFIED, NOT_REQUIRED), extracción de eventos dirigidos y generación de texto conversacional en cantonés, chino, inglés y multilingüe. Su relevancia radica en que demuestra que un modelo de 0,8B destilado directamente de un profesor de 35B-A3B puede superar a modelos base cinco veces mayores en tareas específicas de cantonés y extracción de eventos, con una licencia Apache 2.0 permisiva.

La versión publicada es la v2, destilada directamente de OpenDeaf1-35B-A3B-Pro con SimPO contrafactual (744 pares) y logits top-32, e incluye un aviso explícito de que no ha sido validado formalmente por firmantes nativos de Hong Kong ni intérpretes certificados de HKSL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-0.8B sin visión) |
| Parámetros totales | 0,8B (tamaño nominal del backbone; recuento sin verificar) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | Cantonés (yue), chino (zh), inglés (en), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, MLX, CoreML |

## Arquitectura y entrenamiento

OpenDeaf1-0.8B parte del backbone Qwen/Qwen3.5-0.8B al que se le ha eliminado la torre de visión, compartiendo un vocabulario de 248.077 tokens con el resto de la familia OpenDeaf1. El modelo actúa como "Thinker" dentro de un pipeline de tres etapas: recibe texto o cantonés, produce una clasificación de estado gramatical en seis vías y un estado de discurso de 128 dimensiones a partir de los hidden states de la capa 24, y alimenta a un modelo de flujo de movimiento (MotionCFMStep, 4 pasos, 32M) y a un VAE de movimiento (10M) que generan 55 huesos en rot6d y 52 blendshapes ARKit.

El entrenamiento combina destilación directa desde el profesor OpenDeaf1-35B-A3B-Pro con SimPO contrafactual sobre 744 pares y destilación de logits top-32. La ablación publicada compara tres variantes: v1 (profesor 4B), v2 (profesor directo 35B, versión publicada) y v3 (destilación en dos saltos 35B→4B v2→0.8B). La destilación directa desde el profesor de 35B mejoró v2 en +20 puntos en cantonés "Both" (294→314), +9 puntos en 60 idiomas (297→306) y +1,10 F1 en eventos dirigidos (0,7383, con solo 3 flips de pares incorrectos). El paquete completo incluye un léxico cívico HKSL de 4.234 signos (63,2 MB) y verificación SHA-256 del bundle .opendeaf.

## Capacidades

- Clasificación de estado gramatical en seis vías (AFFIRMED, NEGATED, NOT_YET, PROHIBITED, UNSPECIFIED, NOT_REQUIRED) en cantonés y 60 idiomas.
- Extracción de eventos dirigidos estructurada (strict event F1 de 0,7383 sobre 833 frases).
- Generación de texto conversacional y planificación semántica.
- Capacidad de razonamiento contrafactual (SimPO) y manejo de expresiones idiomáticas de negación falsa (por ejemplo, "公司不斷進步" → AFFIRMED).
- Soporte multilingüe con foco en cantonés de Hong Kong, chino e inglés.
- Integración en pipeline de lengua de signos: produce estado de discurso de 128 dimensiones y hidden states de capa 24 que alimentan modelos de movimiento y VAE.
- Ejecución offline en Apple Silicon mediante MLX y CoreML (Metal).
- No se dispone de información sobre tool calling, function calling, modo thinking explícito ni capacidades de visión o audio (la torre de visión fue eliminada del backbone).

## Casos de uso

- Planificación semántica offline en dispositivos Apple: el modelo actúa como "Thinker" en un pipeline de generación de lengua de signos en 3D, recibiendo texto y produciendo el estado de discurso que alimenta el modelo de movimiento y el VAE, con una latencia de ~77 ms en el planificador y ~85 ms extremo a extremo, lo que permite aplicaciones en tiempo real sin conexión.
- Clasificación de estado gramatical en cantonés: útil en sistemas de asistencia para personas sordas que necesitan interpretar enunciados con negación, prohibición o afirmación en cantonés de Hong Kong, aprovechando el 90% de precisión en el conjunto de prueba original.
- Extracción de eventos dirigidos para subtitulado o resumen: el modelo identifica eventos estructurados en frases (F1 estricto de 0,7383), lo que permite generar anotaciones semánticas para vídeos o transcripciones en lengua de signos.
- Aplicaciones de accesibilidad en modo avión: al ejecutarse 100% offline en Apple Silicon con un bundle de 588 MB, es adecuado para dispositivos sin conectividad en entornos sanitarios, legales o de emergencia donde no se puede depender de servicios en la nube.
- Investigación en destilación de modelos pequeños: el modelo sirve como caso de estudio reproducible de destilación directa desde un profesor MoE de 35B a un modelo denso de 0,8B, con ablaciones publicadas (v1, v2, v3) y conjuntos de evaluación con solapamiento cero.
- Prototipado de asistentes conversacionales multilingües en cantonés y chino: el modelo mantiene capacidades conversacionales del backbone Qwen3.5-0.8B y añade especialización en estado gramatical, útil para chatbots de atención ciudadana en Hong Kong.
- Evaluación de sesgos y consistencia lingüística: los conjuntos de evaluación congelados (360×2 en cantonés, 360 en 60 idiomas) permiten medir la consistencia del modelo ante variantes de redacción, lo que es útil para auditorías de modelos en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos congelados con 0% de solapamiento:

| Modelo | Cant. Status Orig /360 | Cant. Status Cant /360 | Cant. Status Both /360 | 60-Lang Status /360 (NOT_YET) | Natural /178 | Spoken F1 (107) | Directed-Event F1 (833) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B (base) | 137 | 133 | 118 | 127 (11) | 123 | 0,0000 | 0,0000 |
| OpenDeaf1-0.8B v1 (profesor 4B) | 316 | 306 | 294 | 297 (50) | 136 | 0,6575 | 0,7273 |
| OpenDeaf1-0.8B v2 (profesor directo 35B, publicada) | 324 | 322 | 314 | 306 (54) | 139 | 0,5833 | 0,7383 |
| OpenDeaf1-0.8B v3 (2-hop 35B→4B v2→0.8B, ablación) | 317 | 306 | 291 | 304 (49) | 140 | 0,6176 (0 falsos asserts) | 0,6768 |
| Qwen3.5-4B (base, 5× mayor) | 323 | 327 | 291 | 275 (15) | 161 | 0,0000 | — |

Métricas del model-index oficial (accuracy y F1):

| Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|
| Clasificación de estado en cantonés (6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360×2) | Accuracy Orig /360 | 0,9000 |
| Clasificación de estado en cantonés (6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360×2) | Accuracy Cant /360 | 0,8944 |
| Clasificación de estado en cantonés (6 vías) | OpenDeaf Frozen Zero-Overlap Cantonese Status (360×2) | Accuracy Both /360 | 0,8722 |
| Clasificación de estado en 60 idiomas | OpenDeaf 60-Language Status Probe (360) | Accuracy /360 | 0,8500 |
| Extracción de eventos dirigidos | OpenDeaf Directed-Event Benchmark (833) | Strict Event F1 | 0,7383 |

Observaciones del autor: el modelo v2 supera a Qwen3.5-4B (5× mayor) en cantonés "Both" (314 vs 291) y en 60 idiomas (306 vs 275); la destilación directa desde el profesor de 35B mejora sobre la destilación en dos saltos en eventos dirigidos y en consistencia de cantonés, aunque la variante v3 recupera algo de F1 en habla (0,6176 frente a 0,5833) con cero falsos asserts. La verificación offline en Apple Silicon reporta carga en 0,81 s, latencia del planificador ~77 ms, 17,25 ms para CFM y 6,17 ms para decodificación VAE (0 NaN, blendshapes exactos de (1, 90, 52)), con 23,4 ms (21,5-26,5 ms) extremo a extremo en Swift CoreML para 3,0 segundos de firma 3D a 30 FPS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete completo offline en Apple Silicon ocupa 588,11 MB (incluyendo modelo de 0,8B en 4-bit de 423,5 MB, CFM de 59,0 MB, VAE de 20,5 MB y léxico de 63,2 MB).
- GPU recomendadas: Apple Silicon (Metal + CoreML) para la ejecución offline verificada; no se proporcionan recomendaciones para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Apple Silicon; no se especifican modelos concretos de GPU de consumo (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: MLX (librería declarada), CoreML (MotionCFMStep.mlpackage, MotionVAEDecode.mlpackage), bundle .opendeaf con verificación SHA-256; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en 0,81 s; planificador ~77 ms; CFM 17,25 ms; VAE 6,17 ms; extremo a extremo ~85 ms (rango 23,4 ms en Swift CoreML para 3,0 s de firma a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDeaf1-0.8B v2 | 0,8B | No disponible | Cant. Both 314/360; 60-Lang 306/360; Event F1 0,7383 | Apache 2.0 | Hugging Face (MLX/CoreML) |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Cant. Both 118/360; 60-Lang 127/360; Event F1 0,0000 | No disponible en la información | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | Cant. Both 291/360; 60-Lang 275/360; Spoken F1 0,0000 | No disponible en la información | Hugging Face |
| OpenDeaf1-0.8B v1 | 0,8B | No disponible | Cant. Both 294/360; 60-Lang 297/360; Event F1 0,7273 | Apache 2.0 | Variante interna del autor |

El modelo v2 supera al backbone base de 0,8B en todas las métricas publicadas y supera a Qwen3.5-4B en consistencia de cantonés y en estado de 60 idiomas pese a ser cinco veces menor, aunque Qwen3.5-4B obtiene mejor puntuación en "Natural /178" (161 frente a 139).

## Limitaciones y advertencias

- Aviso explícito del autor: `"human_or_deaf_validation": false`; no ha habido validación formal por firmantes nativos de Hong Kong ni intérpretes certificados de HKSL. La validación está abierta en https://opendeaf.ai/eval/.
- Es una vista previa de investigación y asistencia; nunca debe sustituir a intérpretes humanos cualificados en contextos médicos, legales o de emergencia.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; el modelo es un destilado de 0,8B con capacidades conversacionales heredadas de Qwen3.5-0.8B, por lo que puede generar contenido incorrecto en dominios no cubiertos por el entrenamiento especializado.
- Sesgos conocidos: no disponibles en la información proporcionada; el enfoque en cantonés de Hong Kong y HKSL implica una cobertura limitada fuera de ese contexto lingüístico y cultural.
- Limitaciones de idioma: aunque declara multilingüe (yue, zh, en), la especialización principal es cantonés y HKSL; el rendimiento en otros idiomas no está detallado más allá del conjunto de 60 idiomas.
- Longitud de contexto: no disponible; no se especifica la ventana máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso de validación humana y la naturaleza de vista previa de investigación deben tenerse en cuenta en producción.
- Dependencia de hardware: la ejecución verificada es en Apple Silicon con MLX y CoreML; no se documentan rutas de despliegue para GPU NVIDIA u otras plataformas.
- El bundle completo requiere el modelo de movimiento y el VAE para generar lengua de signos; el modelo de 0,8B por sí solo no produce movimiento, solo planificación semántica y estado de discurso.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`"verified": false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-0.8B
- Evaluación abierta de validación humana: https://opendeaf.ai/eval/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorios relacionados mencionados en la model card: OpenDeaf1-Motion-32M-Fast (CoreML FP16) y OpenDeaf1-VAE-10M (CoreML FP32), dentro de la organización OpenDeaf en Hugging Face.
