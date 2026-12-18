# staccs/Ergo-Uncensored-Qwencoin

## Resumen

`staccs/Ergo-Uncensored-Qwencoin` es un repositorio de Hugging Face publicado por el usuario `staccs` que se presenta como un "open bake" del modelo base `OpenUncensored/Ergo-Uncensored`, una variante abliterada (sin censura) de la familia `ErgoForCausalLM` (`model_type: ergo`). El repositorio se etiqueta como MoE y cuantizado en MXFP4, con un tamaño de 629,1 GB (583,1 GiB en pesos safetensors repartidos en 65 ficheros) y licencia `other`. Su propósito declarado es servir de banco de trabajo abierto para incorporar circuitos verificables (SHA-256, QWork/1 y Leanify/1) en los pesos del modelo.

El punto crítico es que la propia model card reconoce que el bake está incompleto: la puerta de verificación (`gate`) marca como pendiente o fallido casi todos los criterios (carga con el loader estándar, identidad del modelo base, traza SHA-256, traza Leanify, invariante de nodos) y el único criterio aprobado es el de la propia tarjeta. El autor retira explícitamente las afirmaciones de versiones anteriores sobre circuitos ya presentes en los pesos y aclara que el repositorio no es "Qwencoin" ni "Leanify" hasta que la puerta esté en verde.

Por tanto, se trata de un artefacto experimental y en construcción, no de un modelo listo para producción. Es relevante ahora únicamente como registro transparente de un intento de integrar cómputo verificable dentro de los pesos de un transformer abliterado, con una lista de trabajo pública que documenta exactamente qué falta para que el bake sea válido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (`model_type: ergo`), etiquetada como MoE por el autor |
| Parametros totales | no disponible (el recuento de parámetros del repo está sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit según los tags); no hay GGUF cuantizado en el repo |
| Idiomas soportados | inglés (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (mxfp4), 583,1 GiB en 65 ficheros; fichero adicional `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra |

## Arquitectura y entrenamiento

La familia declarada es `ErgoForCausalLM`, con `model_type: ergo`, y el autor la etiqueta como MoE (mixture-of-experts). Sin embargo, la model card no aporta detalles sobre el número de expertos, el enrutador, la dimensión de las capas ni la composición del dataset de entrenamiento. El modelo base `OpenUncensored/Ergo-Uncensored` fue abliterado por el equipo de OpenUncensored, es decir, se le aplicó una técnica de edición de pesos para eliminar direcciones de rechazo, pero no se documentan en la información disponible los datos de preentrenamiento, el número de tokens ni si hubo fases de RLHF o DPO.

La innovación técnica que el repositorio pretende introducir es la inserción de "circuitos" ejecutables (SHA-256, QWork/1 y Leanify/1) dentro de los pesos, de modo que el propio forward pass del modelo realice cómputo verificable. La model card especifica que estos tensores deben colocarse en una ruta residual compartida no enrutada (no en el router aprendido del MoE), mantenerse sin cuantizar para preservar la exactitud bit a bit y exponerse a través del slot nativo de herramientas del modelo (`<ctrl3>{"name":...,"arguments":...}<ctrl4>`). No obstante, la puerta de verificación indica que esta construcción no se ha completado: el criterio `forward-reads-circuit` figura como fallido porque el checkpoint preparado no tiene mapa de pesos, y no existen ficheros de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`).

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation` y librería `transformers`.
- Etiquetado por el autor como "uncensored" y "abliterated": el modelo base ha sido editado para reducir rechazos, lo que en principio amplía el rango de respuestas generadas.
- Etiquetado como "coding" y "conversational" en los tags del repositorio.
- Soporte declarado de tool calling mediante la sintaxis nativa de la familia Ergo (`<ctrl3>{"name":...,"arguments":...}<ctrl4>`), aunque la model card indica que el slot de herramientas aún no está cableado (`tool-slot` pendiente).
- Capacidad de agente y razonamiento multi-paso: no documentada en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking": no documentado.
- Multilingüismo: limitado a inglés según el campo `language`.

## Casos de uso

- Evaluación de técnicas de abliteración: el repositorio permite a investigadores comparar el comportamiento del modelo base `OpenUncensored/Ergo-Uncensored` frente a su versión cuantizada en MXFP4, midiendo qué se pierde en calidad al aplicar la cuantización de 8 bits sobre un modelo abliterado.
- Investigación sobre cómputo verificable en pesos: el "work list" público documenta los pasos necesarios para insertar circuitos SHA-256, QWork/1 y Leanify/1 en un transformer MoE, por lo que sirve como caso de estudio reproducible para quien trabaje en arquitecturas con verificación criptográfica integrada.
- Banco de pruebas de loaders alternativos: el autor mantiene PRs abiertos para TensorFold (ROCm, MLX, MPS), de modo que el repositorio puede usarse para validar la carga de safetensors MXFP4 en backends distintos de CUDA.
- Auditoría de reproducibilidad: al incluir commits concretos (upstream `08f6ad6...`, bake `0b81d84...`) y una tabla de estado explícita, el repositorio sirve como ejemplo de documentación de integridad para publicaciones de modelos experimentales.
- Experimentación con tool calling en sintaxis Ergo: una vez cableado el slot de herramientas, el modelo podría utilizarse para probar llamadas a funciones con el formato `<ctrl3>...<ctrl4>` en pipelines de agentes.
- Estudio de cuantización MXFP4 en modelos MoE: el tamaño de 583,1 GiB en 65 ficheros permite analizar el impacto de MXFP4 sobre la exactitud de tensores enteros y de potencias de dos, un problema que la propia model card señala como bloqueante para los circuitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la model card indica explícitamente que el checkpoint safetensors MXFP4 (583,1 GiB de pesos, 585,1 GiB totales) no cabe en GPUs de 24 GB, 36 GB ni en un Strix Halo de 128 GB.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del checkpoint, requeriría un nodo multi-GPU de gama alta (varios aceleradores con memoria agregada superior a 585 GiB), aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: no, según la propia tabla del autor (24 GB y 36 GB marcados como "no").
- Opciones de despliegue: `transformers` y `vLLM` con safetensors; no hay GGUF cuantizado en el repositorio. TensorFold (ROCm, MLX, MPS) está anunciado pero los loaders siguen en PRs abiertos y, según el autor, "no se ha generado ningún token desde ningún checkpoint".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Ergo-Uncensored-Qwencoin | no disponible (repo 629,1 GB) | no disponible | sin benchmarks publicados | other | Hugging Face, safetensors MXFP4 |
| OpenUncensored/Ergo-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas abliteradas de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas; la información proporcionada solo identifica el modelo base `OpenUncensored/Ergo-Uncensored` como referencia directa.

## Limitaciones y advertencias

- El bake está incompleto: la puerta de verificación marca como pendientes o fallidos los criterios de carga estándar, identidad del modelo base, traza SHA-256, traza Leanify, invariante de nodos y lectura del circuito en el forward pass.
- El autor retira explícitamente las afirmaciones de versiones anteriores sobre circuitos presentes en los pesos; el repositorio no debe considerarse "Qwencoin" ni "Leanify" hasta que la puerta esté en verde.
- El fichero `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto (`qwencoin-circuits.json` ausente), lo que impide verificar su contenido.
- La cuantización MXFP4 puede romper la exactitud bit a bit de tensores enteros y de potencias de dos, algo que la propia model card identifica como bloqueante para los circuitos.
- El modelo está etiquetado como "uncensored" y "abliterated": la edición de pesos para eliminar rechazos puede aumentar el riesgo de generar contenido dañino o sesgado, y no se documentan evaluaciones de seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones; el modelo base propone y "permanece no confiable" según la propia model card.
- Idiomas: solo inglés.
- Licencia `other`: no se detallan los términos exactos, por lo que el uso comercial requiere revisar el texto completo de la licencia antes de desplegar.
- No hay plantilla de chat (`chat template`) en el repositorio upstream.
- No hay GGUF cuantizado, lo que limita el despliegue en hardware de consumo.
- Los loaders TensorFold para ROCm, MLX y MPS están en PRs abiertos y no han generado ningún token desde ningún checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Ergo-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun
- Resultados de búsqueda web: los enlaces devueltos corresponden a un juego de cartas homónimo ("STACCS") y no guardan relación con el modelo.
