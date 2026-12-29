# vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw

## Resumen
Cyber-Frost-35B-SAGE-REXL3-3.89bpw es una cuantización EXL3/REXL3 del modelo Blackfrost-AI/Cyber-Frost-35B, a su vez derivado de Qwen/Qwen4-35B-A3B, publicada por el usuario vcruz305 en colaboración con Blackfrost AI. El modelo base es un MoE multimodal de tipo Qwen4MoeForConditionalGeneration, con 40 capas híbridas Gated DeltaNet + QSA de atención dispersa, 256 expertos enrutados con top-8 más un experto compartido, codificador de visión y cabeza MTP especulativa. Esta variante comprime los pesos a 3,89 bits por peso mediante el método SAGE (no publicado) para caber en GPUs de 24 GB.

El interés de esta ficha está en el equilibrio entre huella de memoria y fidelidad frente al checkpoint BF16 original: ocupa 18,54 GiB (19,91 GB) en dispositivo y requiere un sidecar de 38,15 GiB (40,96 GB) en BF16 que se transmite desde NVMe o reside en RAM sin consumir VRAM discreta. El autor reporta una tasa de acuerdo top-1 del 95,11 % y una KLD media de 0,0256 frente al modelo base sin cuantizar, con velocidades medidas en una RTX 4090 de entre 167 y 426 tokens por segundo según configuración y dominio.

La relevancia inmediata es práctica: permite ejecutar un MoE de 35B con contexto de hasta 1M tokens (en configuraciones Q4/Q8) en GPUs de consumo (RTX 4090, RTX 3090, RTX 5090) o en una DGX Spark, orientado a ciberseguridad ofensiva/defensiva (red-team, purple-team), programación, razonamiento y uso de herramientas. No es un modelo entrenado desde cero, sino una receta de cuantización y despliegue con métricas de calidad y rendimiento verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas Gated DeltaNet (atención lineal) + QSA (atención completa dispersa); 256 expertos enrutados top-8 + 1 experto compartido; codificador de visión multimodal; cabeza MTP especulativa |
| Parametros totales | No disponible con verificación independiente (la denominación del modelo es 35B; el autor no publica un desglose exacto de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 262K+ tokens nativo; hasta ~339K (Q4) o ~450K (Q4 solo texto) en GPU de 24 GB; hasta 1M+ en GPUs de 32 GB o superiores según KV cache |
| Tipos de cuantizacion | Pesos EXL3/REXL3 a 3,89 bpw con método SAGE (mixed-precision propietario); KV cache en FP16, INT8 y Q4 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/REXL3), 3 shards de tronco + parche de mezclador MTP + sidecar `ngram_embedding.safetensors` en BF16 |
| Libreria de inferencia | exllamav3 |
| Tamano del repo | 60,9 GB totales en disco (19,93 GB de tronco + 40,96 GB del sidecar n-gram) |
| Huella en dispositivo | 18,54 GiB (19,91 GB): 17,71 GiB texto + 0,83 GiB visión |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B (relación: cuantizado) |

## Arquitectura y entrenamiento
La arquitectura del modelo base, conservada tras la cuantización, combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente fijo de aproximadamente 0,10 GiB por slot, independiente de la longitud de contexto) y 10 capas QSA de atención completa dispersa en el tronco, más una capa MTP con atención completa. El bloque MoE dispone de 256 expertos enrutados con top-8 y un experto compartido. El KV cache activo afecta solo a las 10 capas QSA del tronco y a la capa MTP, con `num_key_value_heads=2`, `head_dim=256` y un índice agrupado QSA de 704 B/token en plano FP16.

La cuantización emplea EXL3/REXL3 con el método SAGE (mixed-precision propietario, no publicado) a 3,89 bits por peso. El autor reporta acuerdo top-1 del 95,11 % y KLD media de 0,0256 frente al checkpoint BF16 de origen, evaluados en logits float64 y vocabulario completo con decodificación greedy. Además, el modelo incorpora una tabla de n-gramas hasheada de 38,15 GiB en BF16 sin cuantizar, almacenada en un sidecar independiente que se transmite desde disco o se mantiene en RAM sin ocupar VRAM. No hay datos publicados en la información disponible sobre el dataset de entrenamiento, número de tokens, composición o procesos de alineación (RLHF/DPO) del modelo base.

## Capacidades
- Generación de texto conversacional en inglés y multilingüe.
- Razonamiento de varios pasos y uso de herramientas (tool calling / function calling).
- Generación y asistencia de código, con especialización declarada en ciberseguridad.
- Flujos de red-team y purple-team: análisis de vulnerabilidades, elaboración de payloads de prueba, documentación de hallazgos.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) con codificador de visión integrado.
- Contexto largo: hasta 262K tokens nativos y hasta 1M en configuraciones de 32 GB o superiores; prueba NIAH de 38,6K tokens superada según el autor en configuración Q4 a 262K.
- Decodificación especulativa mediante cabeza MTP integrada (MTP-1207) o borrador externo Blackfrost-AI/Cyber-Frost-35B-DFlash2.
- Memoria de contexto adicional mediante tabla n-gram hasheada de respaldo, sin coste en VRAM.

## Casos de uso
- Auditorías de seguridad automatizadas: el modelo gestiona ventanas de contexto amplias (hasta 262K y más) para analizar repositorios, logs o artefactos completos y detectar patrones de vulnerabilidad sin trocear el material.
- Asistentes de red-team en entornos controlados: generación de pruebas de penetración, borradores de informes y clasificación de hallazgos en flujos de varias etapas con tool calling.
- Generación de código en pipelines de CI/CD: integración en revisión automática de pull requests y explicación de vulnerabilidades en dependencias, aprovechando el soporte multimodal para capturas de error o diagramas.
- Atención al cliente técnica multilingüe: conversaciones multi-turno con memoria prolongada y bajo coste de KV gracias a las capas Gated DeltaNet, cuyas 30 capas no crecen con el contexto.
- Análisis de documentos e imágenes técnicos: capturas de terminales, diagramas de red o trazas de error como entrada de imagen para diagnóstico asistido.
- Despliegue en puesto de trabajo con GPU de consumo: investigadores y desarrolladores que quieran probar el modelo en una RTX 4090 o 3090 con contexto extendido y decodificación especulativa.
- Evaluación comparativa de agentes: ejecución de tareas multi-paso con herramientas sobre un modelo MoE cuantizado, midiendo latencia y throughput con la receta de despliegue publicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas publicadas son de fidelidad de cuantización y velocidad de inferencia medidas por el autor en una RTX 4090 de 24 GB:

| Metrica | Valor |
|---|---:|
| Acuerdo top-1 frente a BF16 | 95,11 % |
| KLD media frente a BF16 | 0,0256 |
| Velocidad con DFlash2, 16K BF16 KV, código (t=0) | 426,1 tok/s |
| Velocidad con DFlash2, 16K BF16 KV, matemáticas | 409,9 tok/s |
| Velocidad con DFlash2, 16K BF16 KV, ciberseguridad | 281,1 tok/s |
| Velocidad con DFlash2, 16K BF16 KV, prosa | 246,3 tok/s |
| Velocidad sin borrador (16K BF16 KV) | 167,8 tok/s |
| Velocidad con DFlash2, 262K Q4 KV, código (t=0) | 306,8 tok/s |
| Velocidad con DFlash2, 262K Q4 KV, matemáticas (t=0 / t=0.6) | 231,2 / 296,3 tok/s |
| Velocidad con DFlash2, 131K INT8 KV, código (t=0) | 296,3 tok/s |
| Velocidad con MTP-1207 integrado, 16K BF16 KV, código | 320,7 tok/s |
| Velocidad con MTP-1207 integrado, 16K BF16 KV, matemáticas | 393,8 tok/s |
| Velocidad con MTP-1207 integrado, 16K BF16 KV, prosa | 258,3 tok/s |

## Requisitos de hardware
- VRAM estimada de pesos: 18,54 GiB (19,91 GB) con visión; 17,71 GiB en solo texto. Añadir ~1,75 GiB fijos de estado GDN/conv y scratch de runtime por slot activo, y ~0,42 GiB adicionales si se usa DFlash2.
- Sidecar n-gram en BF16: 38,15 GiB (40,96 GB) que puede residir en RAM (64 GB o más) o transmitirse desde NVMe; consume 0 bytes de VRAM.
- KV cache por longitud de contexto (10 capas QSA + 1 MTP + índice QSA): Q4 a 7.744 B/tok (0,95 GiB a 131K; 1,89 GiB a 262K; 3,78 GiB a 524K; 7,56 GiB a 1M); INT8 a 12.012 B/tok (1,47 / 2,93 / 5,87 / 11,73 GiB); FP16/BF16 a 23.232 B/tok (2,84 / 5,67 / 11,34 / 22,69 GiB).
- GPU de 24 GB (RTX 4090, RTX 3090; ~22,8 GiB útiles): máximo ~339K con Q4 o ~219K con Q8; ~450K en Q4 solo texto. A 262K Q4 el total ronda 22,2 GiB (21,4 GiB sin visión).
- GPU de 32 GB (RTX 5090; ~30,8 GiB útiles): 1M+ en Q4, ~917K en Q8 y ~470K en FP16; a 1M Q4 ocupa ~27,9 GiB.
- GPU de 48 GB (RTX 6000 Ada, L40S; ~46,5 GiB útiles): 1M+ en FP16/Q8/Q4; 1M FP16 ocupa ~43 GiB.
- 96 GB o 1x DGX Spark (~92-121 GiB): 1M+ en cualquier formato de KV, con RAM para n-gram y DFlash2.
- Opciones de despliegue: exllamav3 (librería oficial del formato EXL3/REXL3), con receta de servicio publicada en el repositorio del autor. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido en RTX 4090: entre 167,8 tok/s sin borrador y 426,1 tok/s en código con DFlash2 y 16K de contexto BF16.

## Comparativa con modelos similares
No hay datos suficientes en la información disponible para una comparativa cuantitativa con otros modelos. A título estructural, los puntos de referencia serían el checkpoint BF16 original Blackfrost-AI/Cyber-Frost-35B (sin cuantizar, no cabe en 24 GB) y el modelo de referencia Qwen/Qwen4-35B-A3B (base arquitectónica). No se dispone de resultados de benchmarks de ninguno de ellos en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Huella en 24 GB |
|---|---|---|---|---|
| Cyber-Frost-35B-SAGE-REXL3-3.89bpw | 35B nominales, MoE (no verificado) | 262K nativo; hasta 1M+ según GPU | Apache 2.0 | Si, ~339K en Q4 |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | Igual que el anterior | Igual | Apache 2.0 | No |
| Qwen/Qwen4-35B-A3B | 35B nominales, MoE | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- La cuantización a 3,89 bpw introduce degradación medible: aunque el acuerdo top-1 es del 95,11 % y la KLD de 0,0256, no equivale al modelo BF16, especialmente en tareas sensibles a precisión como razonamiento matemático o seguridad.
- El método SAGE no está publicado; la reproducibilidad de la cuantización depende del autor y no de documentación técnica disponible.
- El sidecar `ngram_embedding.safetensors` de 38,15 GiB es obligatorio para el comportamiento completo del modelo y exige RAM suficiente o almacenamiento NVMe rápido; no hay versión cuantizada del mismo.
- Riesgo de alucinación habitual en modelos de lenguaje: las salidas de ciberseguridad (payloads, vulnerabilidades, comandos) deben validarse siempre y usarse solo en entornos autorizados.
- Licencia Apache 2.0: permite uso comercial, pero no exime de responsabilidad sobre el uso ofensivo ni sobre las políticas de uso del modelo base en Hugging Face.
- Idiomas: el modelo declara inglés y multilingüe sin detalle; no hay garantía de calidad en castellano.
- La cabecera de los tags declara `base_model: Blackfrost-AI/Cyber-Frost-35B` y `Qwen/Qwen4-35B-A3B`, pero el autor solo confirma cuantizar sobre Blackfrost; la relación directa con Qwen4 no está documentada más allá de la arquitectura compartida.
- El recuento de parámetros no está verificado (el propio autor lo advierte en los metadatos): no debe inferirse tamaño de pesos o VRAM a partir de la cifra nominal 35B.
- No hay resultados de benchmarks estándar publicados; las comparativas con otros modelos son solo estructurales.

## Enlaces
- Hugging Face: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Borrador especulativo DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo de referencia Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de despliegue: https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-recipe
