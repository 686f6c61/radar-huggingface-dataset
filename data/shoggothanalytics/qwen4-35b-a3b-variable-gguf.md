# ShoggothAnalytics/Qwen4-35B-A3B-variable-GGUF

## Resumen

Qwen4-35B-A3B-variable-GGUF es una cuantizacion en precision mixta del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por ShoggothAnalytics bajo licencia Apache 2.0. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.896 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para generacion de texto conversacional. La publicacion es una "early release" (version temprana) del 4 de diciembre de 2026.

La aportacion principal de esta ficha no es el modelo en si, sino la estrategia de cuantizacion variable: el autor combina un "esqueleto" (skeleton) de alta precision con los expertos comprimidos a precisiones muy agresivas, de modo que el archivo resultante ocupa 13,7 GB (Q6 + Q2_K) o incluso 10,8 GB (Q6 + IQ1), manteniendo segun el autor un 80-88% de coincidencia con el modelo original en Q8_0. Esto permite ejecutar un MoE de 35B en una GPU consumer de 16 GB.

El repositorio incluye ademas un escaneo de seguridad byte a byte de los cinco archivos GGUF, con verificacion de SHA-256, plantilla de chat identica a la de Qwen y comprobacion de ausencia de codigo ejecutable embebido, un aspecto relevante dado el riesgo creciente de manipulacion de archivos de pesos en el ecosistema open model.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K skeleton + Q2_K experts; Q8_0 skeleton + Q4_K experts; Q6_K skeleton + IQ1 experts; Q8_0 (tabla PLE); IQ4_NL (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 80,3 GB (5 archivos GGUF + imatrix) |
| Modelo base | Qwen/Qwen4-35B-A3B (commit 849378c8db0d4537b7c6731738147378729d8920) |
| Imatrix | imatrix-qwen4-35b-a3b.gguf (0,39 GB, solo estadisticas) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capa de mezcla de expertos: 35,9B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad representacional de un modelo grande. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen, no incluida en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en la cuantizacion variable: el autor separa el "esqueleto" del modelo (capas de atencion, embeddings, normalizaciones y router) de los expertos, y aplica precisiones distintas a cada parte. El esqueleto se mantiene en Q6_K o Q8_0 (alta precision) mientras los expertos bajan a Q2_K, Q4_K o IQ1. El autor publica un archivo imatrix (matriz de importancia) generado con llama.cpp para guiar la cuantizacion de los expertos, y verifica cada bloque de pesos "muerto" (escala cero) para confirmar que contiene unicamente la huella del cuantizador. Incluye ademas dos variantes "table only" (PLE, Q8_0 e IQ4_NL) de 21,76 y 11,52 GB respectivamente, que contienen solo la tabla de embeddings posicionales u otra componente tabular.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline_tag: text-generation).
- Razonamiento y respuesta a instrucciones en formato chat, con plantilla identica a la de Qwen.
- Generacion de codigo: el autor reporta pruebas de codigo propias (81 de 100 tests superados en la variante recomendada, frente a 86 del original Q8_0).
- Capacidad MoE con 3B parametros activos, lo que permite inferencia mas rapida que un denso de 35B.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer de 16 GB: la variante Q6+Q2_K (13,7 GB) cabe integramente en una Quadro RTX 5000 de 2019, con 44-46 tokens/s de escritura y 808-946 tokens/s de lectura, segun el autor. Adecuado para prototipado local de un MoE de 35B sin infraestructura de datacenter.
- Asistente conversacional local con requisitos de privacidad: al ejecutarse en llama.cpp sobre hardware propio, los datos no salen del equipo; util para entornos con datos sensibles donde no se puede usar una API en la nube.
- Generacion de codigo en estaciones de trabajo: la variante Q8+Q4_K (22,1 GB) alcanza 88 de 100 tests de codigo, igual que el original Q8_0, y puede integrarse en editores o pipelines locales via llama.cpp.
- Experimentacion con cuantizacion variable: el repositorio sirve como referencia metodologica para investigadores que quieran reproducir la receta esqueleto-alta-precision + expertos-baja-precision con imatrix.
- Evaluacion de seguridad de artefactos GGUF: el escaneo byte a byte y las herramientas publicadas (`check_gguf.py`, `precheck_hub.py`) permiten auditar otros modelos antes de descargarlos, un caso de uso en si mismo para equipos de seguridad.
- Servicio de inferencia en Mac Apple Silicon: en un M1 Max de 64 GB la variante de 4 bits rinde 45-46 tokens/s de escritura, adecuada para demos y desarrollo en portatiles.
- Validacion de calidad de cuantizaciones: el autor publica tasas de coincidencia de token (80-95%) que permiten a otros equipos decidir que variante usar segun su tolerancia a la deriva.

## Benchmarks y rendimiento

Datos publicados por el autor (no son benchmarks estandar tipo MMLU o HumanEval, sino pruebas propias de coincidencia de token y bateria de codigo):

| Archivo | Tamano | Chat: misma palabra que el original | Codigo: mismo token | Tests de codigo superados |
|---|---|---|---|---|
| Q6 skeleton + Q2_K experts (recomendado) | 13,7 GB | 80% | 88% | 81 de 100 (94% del original, que logra 86) |
| Q8 skeleton + Q4_K experts (seguro) | 22,1 GB | 91% | 95% | 88 de 100 (igual que el original) |
| Q6 skeleton + IQ1 experts (experimento) | 10,8 GB | 70% | 82% | 7 de 10 en una sola ejecucion (original: 9) |

Rendimiento en tokens por segundo (segun el autor):

| Hardware | Archivo | Lectura | Escritura |
|---|---|---|---|
| Quadro RTX 5000 16 GB (2019) | 2 bits, todo en GPU | 808-946 | 44-46 |
| Quadro RTX 5000 16 GB (2019) | 4 bits, parte en CPU | 420-478 | 32-33 |
| Mac M1 Max 64 GB | 4 bits | 480-632 | 45-46 |
| Mac M1 Max 64 GB | 2 bits | no medido limpiamente | 47-48 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,7 GB para la variante Q6+Q2_K; 22,1 GB para Q8+Q4_K; 10,8 GB para Q6+IQ1. Las variantes "table only" requieren 21,76 GB (Q8_0) y 11,52 GB (IQ4_NL).
- GPU recomendadas: Quadro RTX 5000 de 16 GB (probada por el autor, 44-46 tok/s en la variante de 2 bits); cualquier GPU con 16 GB o mas (RTX 4080, RTX 4090, A100, H100) puede ejecutar la variante recomendada.
- Cabe en GPU consumer: si, la variante Q6+Q2_K en 16 GB; la variante Q8+Q4_K requiere 24 GB (RTX 3090/4090) o repartir entre GPU y CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face; Ollama y vLLM no confirmados en la informacion disponible.
- Latencia y throughput: 44-46 tok/s de escritura en Quadro RTX 5000 con la variante de 2 bits; 32-33 tok/s con la de 4 bits parcial en CPU; 45-48 tok/s en M1 Max de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35,9B | 3B | no disponible | Apache 2.0 | safetensors | Hugging Face (Qwen) |
| Qwen4-35B-A3B-variable-GGUF (esta ficha) | 35,9B | 3B | no disponible | Apache 2.0 | GGUF | Hugging Face (ShoggothAnalytics) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de 35B MoE con cuantizacion variable en la informacion proporcionada.

## Limitaciones y advertencias

- Version "early release": el autor advierte que son sus primeros tests, ejecutados el mismo dia que recibio Qwen 4; la receta y los resultados pueden cambiar.
- Deriva de cuantizacion: la variante recomendada solo coincide con el original en el 80% de las palabras en chat y el 88% de tokens en codigo; la variante IQ1 baja al 70% y 82%, con solo 7 de 10 tests de codigo superados.
- La variante IQ1 es experimental y no recomendada para produccion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no declarados; no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible; limita el diseno de aplicaciones con contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado (la model card de esta cuantizacion no detalla obligaciones adicionales).
- Seguridad: aunque el autor verifica los archivos byte a byte, la plantilla de chat debe cargarse desde el archivo original de Qwen (`--chat-template-file chat_template.jinja`) y no confiar en plantillas embebidas.
- El escaneo detecto 411 bloques "muertos" con bytes no cero en cada esqueleto Q6_K y 23 en el Q8_0; el autor los atribuye a la huella del cuantizador, pero son una anomalia a tener en cuenta.
- No hay datos de benchmarks estandar ni de tool calling verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShoggothAnalytics/Qwen4-35B-A3B-variable-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Write-up completo del autor: https://shoggothanalytics.com/ml/qwen4-variable-quants/
- Guia de verificacion de modelos: https://shoggothanalytics.com/check-your-models/
- Commit del modelo base: 849378c8db0d4537b7c6731738147378729d8920
- Herramientas de escaneo: `tools/check_gguf.py` y `tools/precheck_hub.py` (incluidas en el repositorio)
