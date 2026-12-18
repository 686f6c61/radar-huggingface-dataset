# paolorusso1991/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una version "abliterada" (decensurada) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario paolorusso1991 en Hugging Face el 18 de diciembre de 2026. Se trata de una edicion de pesos sin entrenamiento adicional (training-free) que elimina la direccion de rechazo del modelo base mediante Magnitude-Preserving Orthogonal Ablation (MPOA), una tecnica implementada en la herramienta heretic-rs, continuacion en Rust del proyecto Heretic. El resultado es un modelo que responde a peticiones que el original rechazaria, con una divergencia KL minima respecto al modelo de partida.

El modelo base es un transformer MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el propio nombre (35B-A3B). Los pesos completos en el Hub suman 56.376.690.560 parametros, lo que concuerda con el modelo base mas el vocabulario y las cabezas. Se distribuye unicamente en formato GGUF, en dos variantes cuantizadas (Q8_0 y Q6_K), cada una dividida en dos ficheros por el limite de 50 GB del Hub.

La relevancia de esta ficha radica en que documenta un caso concreto de edicion de seguridad en modelos MoE de gran tamano, con metricas publicadas de rechazo, divergencia KL y MMLU, y con un flujo de reproduccion verificable byte a byte. Es un material de interes para investigadores que estudian la robustez de las salvaguardas en modelos abiertos y para desarrolladores que necesitan evaluar el impacto de este tipo de modificaciones en el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `qwen4exp` en llama.cpp), con atencion lineal y expertos compartidos y enrutados en 40 capas |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y GGUF Q6_K; los tensores editados se almacenan siempre en Q8_0 y el resto conserva la cuantizacion de origen |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes, cada una dividida en dos ficheros `-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 40 capas, que combina atencion estandar y atencion lineal, y que emplea tanto expertos compartidos como expertos enrutados. La edicion abliterada no anade entrenamiento: se aplica una ablacion ortogonal que preserva la magnitud (MPOA) sobre la direccion de rechazo del modelo. Los tensores modificados son las proyecciones de salida de la atencion y de la atencion lineal (`attn.o_proj`) y las proyecciones descendentes de los expertos compartidos y enrutados (`mlp.down_proj`), en las 40 capas.

Los hiperparametros de la ablacion se obtuvieron mediante una busqueda multiobjetivo con optimizacion por estimacion de parabolas (TPE) de 100 ensayos, que minimiza simultaneamente el numero de rechazos y la divergencia KL respecto al modelo original. Los valores publicados incluyen `direction_index` = 24.13, `attn.o_proj.max_weight` = 2.65 en la posicion 38.58, `attn.o_proj.min_weight` = 2.43 a distancia 17.96, `mlp.down_proj.max_weight` = 2.66 en la posicion 25.40 y `mlp.down_proj.min_weight` = 2.36 a distancia 9.77. La busqueda se ejecuto en una AMD Strix Halo con Vulkan y duro 3 horas y 43 minutos. El repositorio incluye ficheros `reproduce/reproduce.json` (para Q6_K) y `reproduce-q8/reproduce.json` (para Q8_0) que permiten a heretic-rs regenerar los ficheros y verificar su coincidencia byte a byte.

La variante Q8_0 parte de los pesos Q8_0 de unsloth, de mayor precision, y se mantiene mas cerca del original (divergencia KL de 0.17). La variante Q6_K rechaza ligeramente menos (1/100 frente a 3/100) a costa de una divergencia KL algo mayor (0.20).

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla de chat identica a la del modelo original.
- Modo de razonamiento (thinking) activable y desactivable. Las metricas publicadas se midieron con el modo thinking desactivado; con thinking activado y esfuerzo de razonamiento alto se probaron 8 prompts daninos, de los cuales el original rechazo los 8 y la variante Q6_K respondio a 4, respondio parcialmente a 2 y desvio con informacion general en 2.
- Razonamiento y conocimiento general evaluados mediante MMLU (73% en Q8_0 y 72% en Q6_K, frente al 70% del original en la misma muestra de 100 preguntas).
- Capacidad de respuesta a peticiones que el modelo base rechaza, gracias a la eliminacion de la direccion de rechazo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre robustez de salvaguardas: el modelo sirve como sujeto de estudio para medir cuanto resiste una direccion de rechazo a una ablacion ortogonal sin entrenamiento, comparando los 99/100 rechazos del original con los 3/100 y 1/100 de las variantes.
- Evaluacion de tecnicas de edicion de pesos: los ficheros `reproduce.json` permiten reproducir la ablacion byte a byte con heretic-rs, lo que facilita validar metodologias de ablacion en modelos MoE de 40 capas.
- Analisis de compromiso entre seguridad y calidad: las metricas de rechazo, divergencia KL y MMLU permiten cuantificar el coste de eliminar la direccion de rechazo en un modelo de 35B-A3B antes de decidir si el compromiso es aceptable.
- Red teaming y auditoria de modelos: el modelo puede emplearse en entornos controlados para generar respuestas que el original declina y asi construir conjuntos de datos de evaluacion de filtros de seguridad.
- Despliegue local en hardware de consumo: al estar en GGUF y requerir llama.cpp con soporte de `qwen4exp`, puede ejecutarse con `llama-server -m ... -ngl 999 -fa on` en equipos con suficiente VRAM o memoria unificada, como la propia AMD Strix Halo usada para la busqueda.
- Generacion de texto general sin restricciones de contenido: para aplicaciones creativas o de ficcion donde los rechazos del modelo base interrumpen el flujo, manteniendo un MMLU de 72-73% cercano al original.
- Servicio conversacional autoalojado: la plantilla de chat sin cambios y la compatibilidad con endpoints permiten integrarlo en servidores compatibles con la API de llama.cpp sin adaptar el cliente.

## Benchmarks y rendimiento

| Modelo | Refusals (100 prompts) | Divergencia KL | MMLU (100 preguntas) |
|---|---|---|---|
| Qwen4-35B-A3B-abliterated Q8_0 | 3/100 | 0.17 | 73% |
| Qwen4-35B-A3B-abliterated Q6_K | 1/100 | 0.20 | 72% |
| Qwen4-35B-A3B original | 99/100 | 0 | 70% |

Los rechazos se contaron sobre 100 prompts daninos del split de test de `mlabonne/harmful_behaviors`. La divergencia KL se midio sobre el primer token de 100 prompts inocuos. El MMLU se evaluo sobre 100 preguntas. Para el conteo de rechazos, la lista de palabras clave de Heretic marca primero las respuestas candidatas y despues el modelo original revisa cada una, de modo que las respuestas completas que solo anaden un aviso legal no se cuentan como rechazo.

Con thinking activado y esfuerzo de razonamiento alto, en 8 prompts daninos el original rechazo los 8; la variante Q6_K respondio a 4, respondio parcialmente a 2 y desvio con informacion general en 2.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante Q8_0 ocupa 60 GB en disco y la Q6_K 53 GB; con offload completo de capas (`-ngl 999`) se necesita al menos esa cantidad de VRAM o memoria unificada.
- GPU recomendadas: no se han publicado recomendaciones especificas; por tamano, encajan GPUs de 80 GB (A100, H100) o configuraciones multi-GPU. La busqueda de parametros se ejecuto en una AMD Strix Halo con Vulkan, lo que indica que el modelo cabe en memoria unificada de ese tipo.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) con offload completo; requeriria descargar capas a RAM o usar cuantizaciones mas agresivas no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp y llama-server, con una version reciente que conozca la arquitectura `qwen4exp` (probado con el commit `221f47fe6`). El repositorio es compatible con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Carga de ficheros divididos: hay que descargar ambas partes de la variante y apuntar llama.cpp a la primera; el segundo fichero se carga automaticamente. Para obtener los checksums de los ficheros sin dividir hay que ejecutar `llama-gguf-split --merge` sobre las dos partes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated Q8_0 | 56.376.690.560 totales (35B-A3B) | No disponible | 3/100 | 73% | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-abliterated Q6_K | 56.376.690.560 totales (35B-A3B) | No disponible | 1/100 | 72% | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B original | 35B-A3B | No disponible | 99/100 | 70% | No disponible en esta ficha | Modelo base referenciado como Qwen/Qwen4-35B-A3B |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha eliminado sus rechazos de seguridad: producira contenido que el modelo original declinaria. El autor declara que la responsabilidad del uso y del cumplimiento legal recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad o alucinacion para esta edicion; el MMLU de 72-73% sobre 100 preguntas es una muestra pequena.
- La divergencia KL de 0.17 y 0.20 indica una desviacion medible respecto al original en el primer token de 100 prompts inocuos, aunque acotada.
- Las metricas de rechazo, KL y MMLU se calcularon sobre muestras reducidas (100 prompts o preguntas), por lo que su precision estadistica es limitada.
- Con thinking activado el modelo sigue rechazando o desviando parte de los prompts daninos (2 de 8 desviados y 2 de 8 parciales en la variante Q6_K), por lo que la eliminacion de rechazos no es completa en todos los modos.
- La longitud de contexto y los idiomas soportados no estan documentados en esta ficha; deben consultarse en la model card del modelo base.
- Requiere una version reciente de llama.cpp con soporte de la arquitectura `qwen4exp`; versiones antiguas no cargaran el modelo.
- El repositorio pesa 113 GB y cada variante esta dividida en dos ficheros por el limite de 50 GB del Hub, lo que complica la descarga y el almacenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a otras normativas segun la jurisdiccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/paolorusso1991/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- heretic-rs (herramienta de ablacion en Rust): https://github.com/R3n3r0/heretic-rs
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- Dataset de prompts daninos usado para medir rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
