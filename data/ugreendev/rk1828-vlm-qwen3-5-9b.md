# UGREENDEV/RK1828-VLM-Qwen3.5-9B

## Resumen

UGREENDEV/RK1828-VLM-Qwen3.5-9B es una distribucion cuantizada y empaquetada para el runtime RKNN del modelo vision-lenguaje Qwen/Qwen3.5-9B, orientada especificamente al acelerador NPU RK1828. El repositorio no contiene un modelo entrenado desde cero, sino los artefactos de despliegue (pesos cuantizados, configuracion y manifiestos de integridad) necesarios para ejecutar el VLM base sobre hardware Rockchip RK1828 con la version de runtime RKNN v1.1.0.

La relevancia de esta ficha radica en que muestra el patron habitual de despliegue en el borde (edge): un VLM de aproximadamente 9.000 millones de parametros, cuantizado en pesos a 4 bits con activaciones de 16 bits (w4a16) para el bloque del lenguaje y fp16 para la torre de vision, con una ventana de contexto declarada de 57.344 tokens por segmento y KVCache en int4. El modelo resuelve tareas de dialogo multimodal imagen-texto en dispositivos con NPU dedicada, donde no es viable ejecutar el modelo en fp16 completo.

El repositorio ocupa 8,0 GB y esta publicado bajo licencia Apache 2.0, heredada del modelo base de Qwen. La configuracion incluida declara resolucion de vision de 384x384, 8 nucleos NPU por segmento y una distribucion en dos tarjetas (2cards) con dos segmentos de LLM (`llm_seg0` y `llm_seg1`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en Qwen/Qwen3.5-9B; el detalle interno de la arquitectura del modelo base no se especifica en la informacion disponible |
| Parametros totales | Aproximadamente 9.000 millones (derivado del nombre del modelo base Qwen3.5-9B; no se detalla desglose) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 57.344 tokens por segmento (`llm_seg0` y `llm_seg1`), segun la configuracion `normal-kv-int4-2cards` |
| Tipos de cuantizacion | Vision: fp16; LLM: w4a16 (pesos int4, activaciones fp16) en ambos segmentos; KVCache: int4 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos RKNN (runtime v1.1.0) para NPU RK1828; el repositorio tambien incluye la etiqueta `gguf` en metadatos de Hugging Face |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del VLM Qwen/Qwen3.5-9B para el runtime RKNN v1.1.0 sobre el chip RK1828. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismos de atencion, ni si incorpora innovaciones como atencion lineal o decodificacion especulativa). Lo que si se especifica es la organizacion del despliegue: la torre de vision se ejecuta en fp16 a una resolucion de 384x384, mientras que el bloque de lenguaje se divide en dos segmentos (`llm_seg0` y `llm_seg1`) cuantizados en w4a16, cada uno con 8 nucleos NPU asignados y una ventana de 57.344 tokens con KVCache en int4.

No se proporcionan datos sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y el particionado en dos tarjetas, que permite repartir la carga entre dos aceleradores RK1828.

## Capacidades

- Comprension de imagenes y generacion de texto en un pipeline `image-text-to-text` (dialogo multimodal).
- Generacion de texto conversacional en formato de dialogo multi-turno (etiqueta `conversational`).
- Procesamiento de imagenes a resolucion de 384x384 en la torre de vision.
- Soporte de contexto largo de hasta 57.344 tokens por segmento, con KVCache cuantizada en int4.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- Capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matematicas, codigo o thinking mode: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio incluye documentacion en ingles y chino, pero no se declara el conjunto de idiomas soportados por el modelo.

## Casos de uso

- Inspeccion visual en dispositivos de borde: el modelo permite describir y responder preguntas sobre imagenes capturadas por camaras en equipos con NPU RK1828, aprovechando la torre de vision en fp16 a 384x384 y la cuantizacion w4a16 para caber en memoria reducida.
- Asistentes de dialogo multimodal en electrodomesticos o terminales inteligentes: la ventana de 57.344 tokens y el formato conversacional permiten mantener sesiones multi-turno con contexto de imagenes y texto en dispositivos de consumo.
- Analisis de documentos escaneados o etiquetas: el pipeline `image-text-to-text` sirve para extraer informacion de fotografias de documentos, tickets o etiquetas en un flujo local sin depender de la nube.
- Control de calidad visual en linea de produccion: integrado en un dispositivo con RK1828, el modelo puede clasificar y describir defectos en imagenes capturadas por camaras industriales, con latencia local y sin salida de datos.
- Accesibilidad en dispositivos empotrados: descripcion de escenas para usuarios con discapacidad visual en hardware de bajo consumo, usando el modelo cuantizado sobre dos tarjetas RK1828.
- Prototipado de aplicaciones VLM en entornos Rockchip: el repositorio sirve como referencia de despliegue reproducible (con verificacion SHA-256 y runtime fijado en v1.1.0) para equipos que desarrollan sobre RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: Rockchip RK1828, con runtime RKNN v1.1.0 y driver correspondiente (verificable con `rknn-smi -v`).
- La configuracion incluida esta disenada para dos tarjetas (`2cards`), con 8 nucleos NPU por segmento (`Vision: 8`, `llm_seg0: 8`, `llm_seg1: 8`).
- VRAM o memoria estimada: no disponible en la informacion proporcionada; el repositorio ocupa 8,0 GB.
- GPU consumer (RTX 4090, etc.): no aplica a esta distribucion, que esta empaquetada para NPU RK1828 y no para GPUs NVIDIA.
- Opciones de despliegue: runtime RKNN v1.1.0 sobre RK1828; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para estos artefactos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UGREENDEV/RK1828-VLM-Qwen3.5-9B | ~9B | 57.344 tokens por segmento | RKNN v1.1.0 para NPU RK1828 (w4a16, KVCache int4) | Apache 2.0 | Hugging Face, 276 descargas |
| Qwen/Qwen3.5-9B (modelo base) | ~9B | No disponible en esta ficha | Pesos originales del modelo base | Apache 2.0 | Hugging Face |
| Otras distribuciones cuantizadas de Qwen3.5-9B (GGUF, AWQ, etc.) | ~9B | Depende de la configuracion | GGUF / safetensors cuantizados para CPU o GPU | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a estas referencias porque la informacion proporcionada no incluye detalles tecnicos de alternativas concretas. La diferencia clave de esta distribucion frente al modelo base y a otras cuantizaciones es su empaquetado especifico para el NPU RK1828 con runtime RKNN v1.1.0, incluyendo verificacion SHA-256 y una configuracion de dos tarjetas.

## Limitaciones y advertencias

- Dependencia estricta de hardware: solo funciona en chips RK1828 con el runtime RKNN v1.1.0 y el driver correspondiente; no es portable a GPU o CPU sin reconvertir el modelo.
- La resolucion de vision esta fijada en 384x384 en la configuracion disponible, lo que limita el detalle en imagenes de alta resolucion.
- La cuantizacion w4a16 en pesos y KVCache int4 puede degradar la precision respecto al modelo base en tareas de razonamiento o generacion larga; no se han publicado evaluaciones que cuantifiquen esta perdida.
- No se declaran los idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje y vision-lenguaje; no se documentan medidas de mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y la licencia del modelo base Qwen/Qwen3.5-9B.
- Debe verificarse la integridad de los archivos con `sha256sum -c SHA256SUMS` antes del despliegue y usar conjuntamente todos los archivos del directorio de configuracion seleccionado.
- El repositorio tiene 276 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UGREENDEV/RK1828-VLM-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentacion de la configuracion incluida: directorio `Qwen3.5-9B-384x384-fp16-w4a16-8-57344-normal-kv-int4-2cards/` dentro del repositorio (README.md, README_CN.md, config.json, SHA256SUMS)
- Licencia: archivo `LICENSE` en el repositorio (Apache 2.0)
