# tensorwire/NVIDIA-Nemotron-3-Nano-4B-int8b64

## Resumen

Repositorio de cuantizacion del modelo NVIDIA Nemotron-3-Nano-4B en formato int8b64, publicado por el usuario tensorwire y derivado del checkpoint oficial nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revision dfaf35de). No es un modelo nuevo ni un ajuste fino: el autor ha convertido las capas lineales y la cabeza de salida a enteros de 8 bits con escalas FP16 por bloque de 64 pesos, y ha reorganizado los tensores en un fichero safetensors por capa (42 ficheros `L00000` a `L00041`, mas un `skeleton.safetensors` con embeddings y cabeza). El conjunto ocupa 4,88 GB, con 93 tensores en int8b64 (3,68 GB), 44 en FP16 (0,82 GB) y 126 en FP32 (menos de 0,01 GB).

Su relevancia es acotada: el modelo base pertenece a la familia Nemotron 3 Nano de NVIDIA, de arquitectura hibrida Mamba-transformer y etiqueta `nemotron_h`, con licencia abierta de NVIDIA. Sin embargo, esta copia concreta esta atada a un motor propio llamado Tensorwire y no puede cargarse con transformers, vLLM ni llama.cpp; solo un lector de safetensors generico puede abrir los ficheros, sin poder interpretar el layout como modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida tipo `nemotron_h` (capas lineales del bloque Mamba y capas de atencion; modelo base NVIDIA Nemotron-3-Nano-4B) |
| Parametros totales | No disponible de forma verificable; el nombre del modelo base indica 4B y el recuento de parametros del repo esta sin verificar |
| Parametros activos | No aplica (no consta que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (enteros con signo de 8 bits, bloques de 64 pesos con una escala FP16 por bloque) para capas lineales y cabeza de salida; embeddings y normalizaciones previas a cada capa en FP16; seis tensores pequenos de cada capa Mamba en FP32 |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Nemotron Open Model License (etiqueta `other` en el repo; se incluye `nvidia-open-model-license.md` y `NOTICE`) |
| Formato de pesos | safetensors por capas (`L00000.safetensors`–`L00041.safetensors` y `skeleton.safetensors`), mas `model.safetensors.index.json`, `chain-freeze.json`, `MANIFEST.md5` y ficheros de tokenizador y configuracion del autor original (50 tensores con fecha de actualizacion; repo actualizado el 2026-12-28, creado el 2026-12-30) |

Alcance adicional del repositorio: 4,88 GB en total; recuento de descargas y likes igual a 0; libreria declarada `tensorwire`; pipeline `text-generation`.

## Arquitectura y entrenamiento

El autor de esta copia no ha entrenado nada: la model card indica explicitamente que NVIDIA fabrico el modelo y que Tensorwire solo cambio el formato numerico y la disposicion de los ficheros. La arquitectura heredada es la del checkpoint `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`, identificada en los tags como `nemotron_h`, un diseno hibrido en el que coexisten capas de estado (tipo Mamba) y capas de atencion; los ficheros incluidos confirman esa mezcla por la presencia de tensores propios de capas Mamba (seis tensores FP32 por capa) junto con embeddings, normalizaciones por capa y una cabeza de salida.

Las transformaciones aplicadas son tres: cuantizacion de las capas lineales y de la cabeza de salida a int8b64 (cada fila de la matriz se corta en bloques de 64 pesos, cada peso es un entero con signo de 8 bits y cada bloque lleva una escala FP16; en cada fila van primero los enteros y despues las escalas); truncado de BF16 a FP16 en los tensores que ya eran FP16 del original, con perdida de bits en valores muy pequenos; y particionado del modelo en un fichero por capa mas el esqueleto. Los ficheros de configuracion, tokenizador y plantilla de chat se copian sin modificar del repositorio de NVIDIA. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones de decodificacion del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es `text-generation` y el checkpoint incluye `chat_template.jinja`, `generation_config.json` y `special_tokens_map.json` sin cambios, por lo que conserva la interfaz conversacional del modelo base (a traves del motor Tensorwire).
- Razonamiento y matematicas: capacidad heredada del modelo base, no verificada en esta copia cuantizada; la model card advierte de que las puntuaciones de benchmark del original no son aplicables a estos pesos.
- Generacion de codigo y soporte de tool calling / function calling: no disponible en la informacion proporcionada para el modelo base ni para la cuantizacion.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara lista de idiomas.
- Capacidad especial: cuantizacion int8b64 con bloques de 64 pesos y escalas FP16, disenada para el motor Tensorwire; los ficheros safetensors son legibles por cualquier lector safetensors, pero no ejecutables como modelo en transformers ni vLLM.
- Verificacion de integridad: manifiesto MD5 (`md5sum -c MANIFEST.md5`) y fichero `chain-freeze.json` con formato, origen y forma de cada tensor.

## Casos de uso

- Ejecucion en el motor Tensorwire: unico escenario de despliegue efectivo de esta copia; el operador instala el motor propietario y carga los 43 safetensors por capas junto con el index para servir generacion de texto.
- Evaluacion de cuantizacion int8b64: comparar las salidas de esta version con el checkpoint BF16 original para medir la degradacion introducida por la cuantizacion y el truncado a FP16 en un flujo de conversacion real.
- Investigacion de formatos de cuantizacion por bloques: el layout (enteros por fila seguidos de escalas FP16 en bloques de 64) sirve como referencia para disenar o auditar esquemas de cuantizacion con granularidad de grupo.
- Auditoria de trazabilidad de artefactos: el manifiesto MD5, `chain-freeze.json` y la atribucion en `NOTICE` permiten validar cada tensor frente al repositorio de NVIDIA y documentar la cadena de custodia en entornos regulados.
- Analisis de peso en disco y memoria en reposo: 4,88 GB por copia (3,68 GB en int8b64) permite estimar el ahorro frente a BF16 en almacenes de modelos antes de decidir la migracion de un pipeline.
- Desarrollo de cargadores safetensors personalizados: el reparto por capas y la mezcla de int8b64, FP16 y FP32 dejan un conjunto de pruebas realista para validar un loader propio.
- No es adecuado, tal cual, para: integracion en vLLM, TGI, llama.cpp, Ollama o transformers, porque esos sistemas no pueden interpretar este layout y la propia model card remite al repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La model card aclara que las puntuaciones del modelo original pertenecen a los pesos originales en el software de NVIDIA y no a este formato cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no da cifras y el tamano del recuento de parametros esta sin verificar. El unico dato solido es el peso en disco: 4,88 GB totales, de los cuales 3,68 GB son tensores int8b64, 0,82 GB FP16 y menos de 0,01 GB FP32. A ello habria que sumar el KV cache y buffers de activacion, dependientes de la longitud de contexto y del batching, que no se detallan.
- GPU recomendadas: no disponible; la model card no indica GPU probadas.
- Encaje en GPU de consumo: no confirmable con la informacion disponible; al tratarse de un modelo del orden de 4B en int8b64, el peso cabe en tarjetas de consumo con 8 GB o mas, pero se trata de una inferencia y no de un dato publicado.
- Opciones de despliegue: exclusivamente el motor Tensorwire. La model card afirma explicitamente que los `.safetensors` se abren en cualquier lector safetensors, pero que transformers y vLLM no pueden cargar este layout como modelo; para esos programas recomienda usar el repositorio original. No es un fichero GGUF y no funciona en llama.cpp.
- Latencia y throughput: no disponibles.
- Requisito adicional: los dos ficheros Python que nombra `config.json` pertenecen al repositorio original y no estan incluidos; el motor Tensorwire no los utiliza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecutable en vLLM / llama.cpp |
|---|---|---|---|---|---|
| tensorwire/NVIDIA-Nemotron-3-Nano-4B-int8b64 | No disponible (base de ~4B) | No disponible | safetensors por capas con int8b64, FP16 y FP32 | NVIDIA Nemotron Open Model License | No (solo motor Tensorwire) |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | No disponible (base de ~4B) | No disponible | safetensors BF16, layout estandar | NVIDIA Nemotron Open Model License | Si, segun la model card original |
| nvidia/NVIDIA-Nemotron-Nano-9B-v2 | 9B (por nombre) | No disponible | No disponible | NVIDIA Open Model License | No disponible en la informacion |
| Otras cuantizaciones int8/GGUF del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos comparativos de rendimiento (benchmarks, latencia, throughput) de ninguno de los modelos citados en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos de 8 bits son cercanos a los originales pero no identicos; las respuestas pueden diferir de las del checkpoint BF16.
- El truncado de BF16 a FP16 en los tensores FP16 hace perder bits en valores muy pequenos.
- Los benchmarks publicados en la tarjeta original corresponden a los pesos originales y al software de NVIDIA, no a esta copia.
- Dependencia total del motor Tensorwire: transformers, vLLM y llama.cpp no pueden cargar el layout; el formato no es GGUF.
- `config.json` referencia dos ficheros Python del repositorio original que no estan en este conjunto; el motor Tensorwire no los usa, pero cualquier intento de carga por otra via fallara.
- Las limitaciones, riesgos y recomendaciones de uso de la model card original siguen aplicandose integramente a esta copia.
- Licencia: NVIDIA Nemotron Open Model License, con atribuciones obligatorias recogidas en `NOTICE`; el fichero `LICENSE` del autor original esta vacio y el texto incluido procede de la pagina de licencia enlazada. Requiere revision legal antes de uso comercial.
- La licencia del repositorio base figura como NVIDIA Open Model License (heredada de Nemotron-Nano-9B-v2), lo que introduce dos marcos de licencia en la misma familia; conviene validar cual aplica a cada derivado.
- El trabajo de cuantizacion es de Tensorwire y NVIDIA no lo ha revisado, por lo que no hay respaldo del fabricante sobre la calidad de esta version.
- No hay datos de idiomas, sesgos, tasas de alucinacion ni longitudes de contexto en la informacion disponible.
- Repositorio sin descargas ni likes en el momento de la consulta: no existe evidencia de comunidad que haya validado la copia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/NVIDIA-Nemotron-3-Nano-4B-int8b64
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
