# tensorwire/Qwen3.8-27B-int5k32

## Resumen
Qwen3.8-27B-int5k32 es una version cuantizada a 5 bits de Qwen3.8-27B, un modelo multimodal de tipo chat (image-text-to-text) desarrollado por Qwen (Alibaba Cloud) y reinterpretado como archivos para el motor propietario de Tensorwire. El repositorio no contiene un modelo nuevo: contiene los pesos del modelo original transformados a un formato denominado int5k32, con un empaquetado distinto fichero por capa y un subdirectorio para la cabeza de borrador MTP que emplea el motor para proponer tokens.

El peso total del repositorio es de 25,38 GB. El modelo base declara 27B de parametros en su nombre y estructura 64 capas, aunque el recuento de parametros figura como no verificado en la metadata. La relevancia de esta publicacion es practica: reduce el modelo a una representacion de 5,5 bits por peso aproximados para ejecutarlo en el motor Tensorwire, pero a cambio rompe la compatibilidad con transformers, vLLM y llama.cpp. Quien necesite esos frameworks debe acudir al repositorio original.

La licencia es Apache-2.0, la misma que la del modelo base, y el contenido multimodal (torre de vision y preprocesado) se mantiene en FP16, lo que conserva el soporte de imagen y texto, aunque sin los ficheros de preprocesado originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con 64 capas; incluye atencion lineal en algunas capas y cabeza MTP de borrador |
| Parametros totales | 27B nominales segun el nombre del modelo base; recuento no verificado, no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso; grupos de 256 pesos en 8 bloques de 32, escala y minimo de 6 bits por bloque, dos factores FP16 por grupo); FP16 para embeddings, normas y torre de vision; FP32 para cuatro tensores pequenos por capa de atencion lineal |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (mas archivo LICENSE de Alibaba Cloud) |
| Formato de pesos | safetensors con layout Tensorwire: L00000.safetensors a L00063.safetensors, skeleton.safetensors, vision.safetensors, mtp-draft-head/ |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura transformer de 64 capas con componentes multimodales: una torre de vision separada (almacenada en `vision.safetensors` en FP16) y un modelo de texto con capas de atencion estandar y capas de atencion lineal, estas ultimas con cuatro tensores pequenos en FP32 que el cuantizador no ha comprimido. El repositorio incluye ademas una cabeza de borrador MTP (`mtp-draft-head/`) con su propia copia del embedding y de la cabeza de salida, que el motor Tensorwire utiliza para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si el modelo base recibio RLHF o DPO; estos datos no aparecen en la informacion disponible. La transformacion aplicada por Tensorwire consiste en cuantizar las capas lineales y la cabeza de salida del modelo de texto a int5k32, recortar los valores BF16 de los tensores FP16 a FP16 (con perdida en valores muy pequenos) y reorganizar los pesos en un fichero por capa. Los ficheros de preprocesado de imagen y video del autor original no se incluyen, ya que el motor Tensorwire aplica su propia configuracion.

## Capacidades
- Generacion de texto conversacional multirrunda.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision en FP16.
- Decodificacion especulativa mediante la cabeza MTP incluida, orientada a reducir la latencia de generacion en el motor Tensorwire.
- Procesamiento de video declarado en el modelo base, aunque los ficheros de preprocesado de video no se distribuyen en este repositorio.
- Capacidades de razonamiento, codigo y matematicas del modelo base: no confirmadas en la informacion disponible.
- Tool calling, function calling, uso de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso
- Despliegue privado con Tensorwire: el modelo se carga con el motor Tensorwire en version posterior a la 1.0.3, que es la unica que puede abrir el layout int5k32 y aprovechar la cabeza MTP para decodificacion especulativa.
- Inferencia multimodal de imagen y texto en entornos con VRAM limitada: la cuantizacion a 5,5 bits por peso reduce la huella frente al modelo base, manteniendo la torre de vision en FP16 para no degradar la codificacion de imagen.
- Experimentacion con formatos de cuantizacion: util como caso de estudio para medir la fidelidad de int5k32 (estructura tipo Q5_K con orden de bytes propio) frente a los pesos originales y frente a GGUF.
- Evaluacion de decodificacion especulativa: la carpeta `mtp-draft-head/` permite comparar el rendimiento del motor con y sin la cabeza de borrador en la misma carga de modelo.
- Flujos de investigacion sobre atencion lineal: las cuatro matrices pequenas en FP32 por capa de atencion lineal permiten inspeccionar el comportamiento de estos mecanismos sin la perdida de la cuantizacion de 5 bits.
- Verificacion de integridad de artefactos: el manifiesto `MANIFEST.md5`, presente en la raiz y en `mtp-draft-head/`, sirve como referencia para pipelines de descarga y distribucion de pesos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte expresamente que las puntuaciones del modelo base corresponden a los pesos originales en el software del autor y no a esta version cuantizada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 25,38 GB (18,78 GB int5k32, 6,01 GB FP16, 0,01 GB FP32), por lo que la carga completa de pesos exige al menos ese espacio mas la memoria de activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor no publica pruebas de hardware ni latencias.
- Encaje en GPU de consumo: no confirmado; depende de la memoria disponible para activaciones y de si el motor Tensorwire admite descarga por capas.
- Opciones de despliegue: exclusivamente el motor Tensorwire en version posterior a 1.0.3. No es compatible con transformers, vLLM ni llama.cpp; los `.safetensors` pueden leerse con cualquier lector de safetensors, pero no cargarse como modelo en esos frameworks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen3.8-27B-int5k32 | 27B nominales (no verificado) | no disponible | no disponible (sin benchmarks propios) | Apache-2.0 | Solo motor Tensorwire > 1.0.3 |
| Qwen/Qwen3.8-27B | 27B nominales | no disponible | Puntuaciones publicadas en su model card (no replicadas en esta version) | Apache-2.0 | transformers, vLLM y demas frameworks estandar |
| Otras cuantizaciones GGUF de la misma familia | no disponible | no disponible | no disponible | Apache-2.0 | llama.cpp, Ollama y otros motores compatibles con GGUF |

## Limitaciones y advertencias
- Los pesos de 5 bits son cercanos a los originales pero no identicos: las respuestas pueden diferir de las del modelo base.
- El recorte de BF16 a FP16 en los tensores FP16 provoca perdida de bits en valores muy pequenos.
- No es un fichero GGUF y no esta pensado para llama.cpp; transformers y vLLM no pueden cargar este layout como modelo.
- Tensorwire 1.0.3 y versiones anteriores no cargan el conjunto; se necesita una version posterior.
- No se incluyen `preprocessor_config.json` ni `video_preprocessor_config.json` del autor original: el motor Tensorwire aplica su propia configuracion de imagen, de modo que el comportamiento de preprocesado puede no coincidir con el del modelo original.
- Las puntuaciones de benchmark del modelo base no son aplicables a esta version.
- Las limitaciones, riesgos y recomendaciones de uso de la model card original siguen aplicando.
- No hay informacion sobre sesgos, idiomas soportados ni rendimiento real; el repositorio registra 0 descargas y 0 likes, sin validacion comunitaria.
- La transformacion no ha sido revisada por Qwen: es trabajo de Tensorwire bajo licencia Apache-2.0 con copyright de Alibaba Cloud en el archivo LICENSE.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tensorwire/Qwen3.8-27B-int5k32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
