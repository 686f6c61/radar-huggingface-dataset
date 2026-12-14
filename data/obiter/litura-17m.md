# Obiter/litura-17m

## Resumen

Litura-17m es un modelo encoder de tipo ModernBERT para etiquetado de tokens (token classification), especializado en la deteccion y redaccion de informacion personal identificable (PII) en documentos legales del Reino Unido. Lo desarrolla Obiter, un proyecto centrado en el procesamiento de documentos juridicos en el navegador, y forma parte de la familia Litura, que incluye tambien una variante de 32M de parametros. El modelo se presenta como una destilacion del litura-32m sobre las 35 etiquetas BIO de su taxonomia de entidades.

Su rasgo diferencial es la ejecucion 100% local: se distribuye en formato ONNX con variantes cuantizadas (INT8 dinamica y FP16) para correr en navegador mediante WebGPU o WASM SIMD, y en CPU local a traves de `@huggingface/transformers`. Con 16,8M de parametros y un artefacto INT8 de tan solo 18,51 MB, el modelo evita cualquier salida de datos del cliente, lo que resulta relevante para despachos de abogados y flujos de trabajo con obligaciones de confidencialidad.

El modelo es relevante ahora porque demuestra que una tarea de deteccion de PII en un dominio especializado (legal britanico) puede resolverse con un encoder diminuto que supera en recall a modelos mucho mayores desplegados en GPU, manteniendo una tasa de sobrerredaccion muy baja. Su licencia MIT facilita la integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), 6 capas x 256 dimensiones ocultas |
| Parametros totales | 16,8M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana deslizante de 480 tokens con solapamiento de 64 tokens (contrato de inferencia) |
| Tipos de cuantizacion | INT8 dinamica (`q8`), FP16, FP32 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_q8.onnx`, `model_fp16.onnx`, `model.onnx`) |
| Modelo base | jhu-clsp/ettin-encoder-17m (destilado de Obiter/litura-32m) |
| Tamano del repositorio | 0,3 GB |
| Etiquetas de salida | 35 etiquetas BIO |
| Libreria | transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 6 capas y 256 dimensiones ocultas (16,8M de parametros), derivado de `jhu-clsp/ettin-encoder-17m` y destilado desde `Obiter/litura-32m` sobre las 35 etiquetas BIO de la taxonomia `litura-bio-v1`. La tarea es token classification con esquema BIO, orientada a extraer y marcar entidades PII en texto legal.

El contrato de inferencia emplea ventanas deslizantes de 480 tokens con 64 tokens de solapamiento y una normalizacion de guiones a espacios. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La innovacion principal es la destilacion hacia un encoder muy pequeno con paridad de argmax superior al 99,7% respecto a FP32 en las variantes cuantizadas, lo que permite ejecucion en navegador sin perdida practica de calidad.

## Capacidades

- Deteccion de nombres de persona: nombres de pila (`GIVEN_NAME`) y apellidos (`SURNAME`).
- Deteccion de contacto y direccion: numeros de edificio, nombres de calle, direcciones secundarias, ciudades, condados y regiones del Reino Unido, codigos postales, telefonos, correos electronicos y URLs.
- Deteccion de datos financieros e identificadores: cuentas bancarias e IBAN del Reino Unido, sort codes, referencias fiscales UTR/PAYE, numeros de la Seguridad Social (NI), numeros NHS/CHI, codigos de casos y solicitudes judiciales, pasaportes y permisos de conducir.
- Etiquetado de tokens con 35 etiquetas BIO en un unico paso de inferencia.
- Ejecucion 100% local en navegador (WebGPU con FP16, WASM SIMD con INT8) y en CPU local.
- Capacidades multilingues: solo ingles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision; el modelo es exclusivamente un clasificador de tokens.

## Casos de uso

- Redaccion de PII en despachos de abogados: el modelo procesa documentos legales britanicos en el propio navegador del profesional, eliminando la necesidad de enviar textos confidenciales a un servidor externo y cumpliendo con requisitos de confidencialidad cliente-abogado.
- Anonimizacion previa a la publicacion de resoluciones judiciales: permite marcar nombres, direcciones y numeros de caso antes de publicar sentencias o autos en portales de acceso abierto.
- Preprocesamiento de datasets juridicos para investigacion: limpia corpus de sentencias del TEDH (split TAB) antes de usarlos en entrenamiento o evaluacion, con una tasa de sobrerredaccion del 0,06% en ese conjunto.
- Extension de navegador para cumplimiento de RGPD/UK GDPR: detecta correos, telefonos e identificadores en formularios y documentos web en tiempo real mediante WebGPU o WASM, sin latencia de red.
- Triaje de documentacion en bufetes: clasifica y marca automaticamente expedientes escaneados o convertidos a texto para su revision manual posterior, con 28,5 ms por documento en CPU.
- Integracion en pipelines de gestion documental: al ser ONNX de 18,5 MB, puede incrustarse en aplicaciones de escritorio o moviles para redactar contratos y escrituras antes de compartirlos con terceros.
- Filtrado de datos en herramientas de soporte legal: redaccion de conversaciones y tickets antes de almacenarlos o analizarlos, reduciendo el riesgo de exposicion de datos personales.

## Benchmarks y rendimiento

Evaluado sobre 240 documentos legales britanicos reservados y el split de test completo de TAB (555 sentencias del TEDH no vistas).

| Modelo | Parametros | Tamano | Runtime | Recall legal UK (240) | Sobrerredaccion UK | Recall directo TAB (555) | Sobrerredaccion TAB |
|---|---|---|---|---|---|---|---|
| Obiter/litura-17m (q8, MIT) | 16,8M | 18,5 MB | CPU ONNX | 93,75% | 0,91% | 77,23% | 0,06% |
| Obiter/litura-32m (q8, MIT) | 31,9M | 37,8 MB | CPU ONNX | 93,55% | 1,09% | 81,39% | 0,06% |
| nvidia/gliner-PII | 570M | 1,1 GB | L40S GPU | 89,80% | 1,75% | 64,21% | 1,81% |
| iiiorg/piiranha-v1 | 280M | 1,1 GB | L40S GPU | 82,15% | 1,12% | 48,45% | 0,34% |
| divergentlabs/masker v2 | 278M | 381 MB | L40S GPU | 80,81% | 1,88% | 86,79% | 0,95% |
| openai/privacy-filter | 1,5B | 3,0 GB | L40S GPU | 80,61% | 1,07% | 53,16% | 0,47% |
| LiquidAI/LFM2.5-Encoder-350M-PII | 350M | 700 MB | L40S GPU | 73,66% | 1,49% | 62,97% | 0,85% |
| Microsoft Presidio | ~12M+ | CPU | CPU | 57,37% | 3,12% | 62,47% | 2,92% |
| gretelai/gretel-gliner-bi-large | 350M | 700 MB | L40S GPU | 46,66% | 0,45% | 40,76% | 0,10% |

Latencia en CPU ONNX: 28,5 ms por documento en UK Legal y 33,9 ms por documento en TAB, con una sobrerredaccion del 0,83% en UK y del 0,05% en TAB con `min_score=0.55`.

Paridad de argmax por token frente a FP32: 99,71% para `q8` y 99,98% para `fp16`.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo corre en CPU o en el navegador. El artefacto INT8 ocupa 18,51 MB y el FP16 32,42 MB en memoria.
- GPU recomendadas: no requiere GPU dedicada; para WebGPU basta con un navegador compatible con WebGPU en GPU integrada o dedicada. En servidor puede ejecutarse en cualquier CPU x86 o ARM.
- Cabe en cualquier GPU de consumo: el modelo es tan pequeno que no necesita GPU dedicada; en WebGPU se usa FP16 y en WASM se usa INT8.
- Opciones de despliegue: ONNX Runtime (CPU), `@huggingface/transformers` (transformers.js) en navegador con WebGPU o WASM SIMD, y cualquier runtime compatible con ONNX. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 28,5 ms por documento en UK Legal y 33,9 ms por documento en TAB en CPU ONNX. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall legal UK | Licencia | Despliegue |
|---|---|---|---|---|---|
| Obiter/litura-17m | 16,8M | ventana de 480 tokens | 93,75% | MIT | ONNX, navegador, CPU |
| Obiter/litura-32m | 31,9M | ventana de 480 tokens | 93,55% | MIT | ONNX, navegador, CPU |
| nvidia/gliner-PII | 570M | no disponible | 89,80% | no disponible | GPU (L40S) |
| openai/privacy-filter | 1,5B | no disponible | 80,61% | no disponible | GPU (L40S) |
| Microsoft Presidio | ~12M+ | no disponible | 57,37% | no disponible | CPU |

Litura-17m ofrece el mejor recall en el dominio legal britanico de la comparativa con un tamano dos ordenes de magnitud menor que gliner-PII o privacy-filter, y una sobrerredaccion inferior a la mayoria de alternativas. En el conjunto TAB, divergentlabs/masker v2 obtiene mejor recall directo (86,79% frente a 77,23%), pero con una sobrerredaccion muy superior (0,95% frente a 0,06%) y un tamano 16 veces mayor.

## Limitaciones y advertencias

- Solo soporta ingles; no cubre documentos en otras lenguas, lo que limita su uso en jurisdicciones no angloparlantes.
- La taxonomia esta disenada para el Reino Unido (codigos postales, sort codes, UTR/PAYE, NI, NHS/CHI); identificadores de otros paises pueden no detectarse correctamente.
- El contexto efectivo es una ventana deslizante de 480 tokens con solapamiento de 64; entidades que crucen los limites de ventana pueden fragmentarse o perderse.
- El recall en el conjunto TAB (77,23%) es notablemente inferior al del dominio legal britanico (93,75%), lo que sugiere menor robustez fuera del dominio de entrenamiento.
- Riesgo de alucinacion de entidades: como clasificador de tokens puede marcar falsos positivos, aunque la sobrerredaccion medida es baja (0,91% en UK y 0,06% en TAB).
- No se documentan sesgos especificos ni evaluaciones de equidad; la model card no ofrece informacion al respecto.
- Licencia MIT: permite uso comercial y modificacion, pero no se detallan garantias ni responsabilidades del autor.
- La model card no detalla el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar la cobertura y los sesgos del modelo.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Obiter/litura-17m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-17m
- Modelo hermano: https://huggingface.co/Obiter/litura-32m
- Repositorio con harness de evaluacion: https://github.com/ObiterDictum/litura
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
