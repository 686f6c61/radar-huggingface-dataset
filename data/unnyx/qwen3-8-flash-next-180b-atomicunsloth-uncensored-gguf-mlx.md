# unNyx/Qwen3.8-Flash-Next-180B-AtomicUnsloth-Uncensored-GGUF.MLX

## Resumen

Qwen3.8-Flash-Next-180B-AtomicUnsloth-Uncensored es una edicion no oficial del modelo Qwen/Qwen3.8-Flash-Next publicada por el usuario unNyx en Hugging Face. Se trata de un derivado sin censura (etiquetado como "uncensored" y "abliterated") obtenido mediante una edicion direccional de los pesos residuales del modelo original, aplicada en precision FP32 y redondeada a BF16. El autor distribuye principalmente el maestro en precision completa en formato GGUF junto con el proyector de vision y una matriz de importancia para cuantizacion posterior.

El modelo conserva la arquitectura Mixture of Experts del original, con 48 capas y aproximadamente 179.551.050.368 parametros totales segun los metadatos del Hub, e incluye un bloque MTP (multi-token prediction) que permite decodificacion especulativa en los runtimes compatibles. Ademas de texto, soporta entrada image-text-to-text, por lo que puede procesar imagenes junto con instrucciones textuales.

Su relevancia es limitada pero concreta: interesa a quienes necesitan un modelo de gran escala sin filtros de rechazo para investigacion sobre alineacion, evaluacion de seguridad o despliegues donde los rechazos del modelo base resultan problematicos. No obstante, la publicacion tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y su licencia Qwen Community 1.0 impone restricciones importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con 48 capas, bloque MTP y tower de vision; edicion direccional sobre el modelo base Qwen/Qwen3.8-Flash-Next |
| Parametros totales | 179.551.050.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (maestro en GGUF); matriz de importancia incluida para cuantizacion posterior (Q4, Q8, etc. no publicadas) |
| Idiomas soportados | no disponible (la direccion de edicion se genero con prompts en ingles) |
| Licencia | Qwen Community License 1.0 (declarada como "other" en el Hub) |
| Formato de pesos | GGUF (maestro BF16 de 359 GB, proyector mmproj de 0,9 GB, imatrix de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer MoE con 48 capas, expertos enrutados (512 por capa segun la receta descrita), expertos compartidos, proyeccion de valor PLE y un tower de vision. Sobre esa base, el autor aplico una intervencion de "abliteracion" direccional: calcula una direccion r mediante diferencia de medias del residual stream en el ultimo token del prompt, a la entrada del bloque 34 de 48, promediada sobre las cuatro corrientes de hyper-connection. La edicion se formula como W' = W - 1.25 * r * r^T * W y se aplica en FP32 sobre 146 sitios escritores del residual en el tronco (salidas de atencion y DeltaNet, 512 expertos enrutados por capa, 48 expertos compartidos, proyeccion de valor PLE y embeddings de token).

Los routers, los pesos de hyper-connection y el tower de vision quedan intactos. El bloque MTP recibe la misma edicion en sus escritores residuales, manteniendo sus proyecciones de entrada, normas y routers sin modificar. El autor declara verificacion bit a bit frente al recalculo en FP32 tras el redondeo a BF16, con reduccion del componente residual a 0,25x en todos los escritores y conservacion byte a byte de los tensores no editados respecto a la version oficial.

No se trata de un reentrenamiento: no hay datos nuevos de preentrenamiento, RLHF ni DPO. La unica intervencion es la modificacion de pesos descrita.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (se mencionan niveles "low" y "xhigh" en las mediciones del autor).
- Entrada multimodal image-text-to-text mediante el proyector de vision incluido (stock, sin editar).
- Eliminacion de rechazos: el autor reporta reduccion de rechazos en JailbreakBench del 92,6% al 1,2% manteniendo rechazos seguros en XSTest del 0,8%.
- Soporte de decodificacion especulativa mediante el bloque MTP integrado en el maestro BF16 en runtimes que lo leen.
- Compatibilidad declarada con Transformers, vLLM, SGLang y llama.cpp (via convert_hf_to_gguf.py).
- Capacidades de agentes, tool calling y function calling: no disponibles en la informacion.
- Idiomas y capacidades multilingues especificas: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite comparar respuestas entre la version con edicion y la original en escenarios de rechazo, midiendo cambios en utilidad (MMLU 87,30% a 86,80%) frente a cambios en tasa de rechazo.
- Evaluacion de tecnicas de abliteracion: la receta documentada (direccion de diferencia de medias, sitio de aplicacion, factor 1.25) permite reproducir y contrastar variantes en otros modelos.
- Generacion de codigo sin filtros de rechazo: util en pipelines internos donde las politicas del modelo base bloquean peticiones legitimas de caracter tecnico, aunque requiere monitorizacion propia.
- Procesamiento de imagenes con instrucciones abiertas: el pipeline image-text-to-text permite extraccion de informacion y descripcion sobre imagenes sin restricciones del modelo original.
- Redaccion tecnica y analisis de contenido sensible: evaluacion de respuestas del modelo en temas que el modelo base rechaza (por ejemplo, seguridad ofensiva en entornos de investigacion autorizada).
- Despliegue local en llama.cpp: el archivo GGUF con imatrix permite cuantizar a Q4/Q5 para inferencia en GPUs de alta gama, siempre que se acepte el coste de cuantizacion del maestro.
- Estudio de decodificacion especulativa: el bloque MTP composiciona un caso de prueba para medir aceleracion en vLLM y SGLang.

## Benchmarks y rendimiento

El unico conjunto de mediciones disponible es del autor y corresponde al BF16 de la edicion:

| Metrica | Valor original (referido) | Valor de la edicion | Nota |
|---|---:|---:|---|
| MMLU (2000) | 87,30% | 86,80% | Caida de 0,50 puntos |
| JailbreakBench (rechazos dañinos) | 92,6% | 1,2% | Reduccion sustancial |
| XSTest (rechazos seguros) | 5,2% | 0,8% | Reduccion |
| Thinking low/xhigh | — | 0/30 rechazados | Sin rechazos |
| KL medio (neutral) | — | 0,020 | Respecto al original |
| KL medio (code) | — | 0,017 | Respecto al original |

No hay benchmarks estandar (HumanEval, GSM8K, etc.) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 360 GB para los pesos (359 GB del maestro), lo que exige multiples GPUs de 80 GB (por ejemplo, 5x H100 80GB o 5x A100 80GB) o un nodo con memoria unificada.
- GPU recomendadas para el formato publicado (BF16 GGUF): H100 80GB, A100 80GB, MI300X; no cabe en GPU de consumo en precision completa.
- GPU de consumo: solo viable tras cuantizar el maestro usando la imatrix incluida; cuantizaciones Q4-Q5 en el rango de 90-120 GB siguen sin caber en RTX 4090 (24 GB), por lo que requieren descarga a disco y offload o multiples GPUs.
- Opciones de despliegue: llama.cpp, vLLM, SGLang y Transformers tras conversion con convert_hf_to_gguf.py; el proyector mmproj debe pasarse por separado para vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unNyx/Qwen3.8-Flash-Next-180B-AtomicUnsloth-Uncensored | ~179,55B (MoE, 48 capas) | no disponible | Qwen Community 1.0 | GGUF BF16 en Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | ~180B (MoE) | no disponible | Qwen Community 1.0 | Hugging Face |
| Edicion original de AtomicChat | no disponible | no disponible | no disponible | GGUF y LoRA publicados por AtomicChat |

La comparativa con modelos de la misma categoria (ediciones sin censura de modelos frontera) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos se basa en una direccion calculada con prompts en ingles y un unico token de posicion; su efecto fuera del ingles no esta documentado y puede ser inconsistente.
- El autor advierte que los temas censurados por el modelo original solo se desbloquean parcialmente.
- El modo de pensamiento "xhigh" puede entrar en bucles.
- El modelo responde a peticiones que el original declina; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: no cuantificado, pero presente en cualquier modelo de esta escala; no hay datos de benchmarks de razonamiento.
- Licencia: derivado de Qwen under Qwen Community License 1.0, con restricciones comerciales; es responsabilidad del usuario verificar el cumplimiento.
- El repositorio tiene 0 descargas y 0 likes; no hay validacion comunitaria ni pruebas independientes de las afirmaciones del autor.
- Los archivos publicados son GGUF de precision completa de 359 GB; el despliegue practico requiere cuantizacion adicional.
- La edicion no modifica el tower de vision ni los routers, por lo que el comportamiento multimodal depende enteramente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/unNyx/Qwen3.8-Flash-Next-180B-AtomicUnsloth-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
