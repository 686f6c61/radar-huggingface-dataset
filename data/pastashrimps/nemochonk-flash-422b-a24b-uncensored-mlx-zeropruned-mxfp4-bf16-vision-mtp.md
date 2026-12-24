# pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-BF16-Vision-MTP

## Resumen

NemoChonk Flash 422B A24B Uncensored MLX ZeroPruned MXFP4 BF16 Vision MTP es una reconstruccion/repackaging experimental de un modelo de lenguaje Mixture-of-Experts de gran escala, publicado por el usuario pastashrimps sobre el checkpoint base no censurado de Xylolabs (derivado a su vez de la familia Mistral Large 5). El paquete redistribuye los pesos en formato MLX, con expertos enrutados cuantizados en MXFP4, embeddings y cabeza de salida restaurados a BF16, encoder de vision Pixtral en BF16 y una capa de borrador de multi-token prediction (MTP).

Su relevancia practica no reside en un avance de arquitectura nuevo, sino en la tecnica de compresion "ZeroPruned": se eliminan solo las canales de experto cuyos 1.536 pesos salientes en `W2` son exactamente cero, sin calibracion ni umbrales. El autor reporta la eliminacion de 22.145.703 de 132.120.576 canales (16,76 %) y una reduccion del 17,18 % en el peso del modelo de lenguaje respecto al checkpoint MLX de Xylolabs, lo que acerca un MoE de esta escala a hardware Apple Silicon de gama alta con 128 GB o mas de memoria unificada.

El repositorio ocupa 202,652 GB repartidos en 77 shards y requiere un parche de carga externo (ZeroPruned oMLX Patcher) para leer los expertos empaquetados con Trust Remote Code desactivado. Es una build experimental con 50 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion completa y lineal (40 capas lineales y 12 de atencion completa), encoder de vision Pixtral de 30 capas y capa MTP |
| Parametros totales | 422B segun el nombre del modelo (recuento de parametros no verificado; no se infieren tamanos de pesos a partir de el) |
| Parametros activos | 24B segun el nombre del modelo (no verificado); cada capa enrutada selecciona 10 expertos de 512 por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 para los 36 bancos de expertos enrutados (512 expertos cada uno), la capa MTP y sus escalas; BF16 para embeddings, cabeza de salida, encoder de vision y proyector; escalas de experto empaquetadas en formato P64 con diferencias de 2 bits |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | MLX safetensors (77 shards, 2.700 tensores), con tokenizer, procesador de vision y capa MTP incluidos |

## Arquitectura y entrenamiento

El modelo sigue el esquema de Mistral Large 5: un MoE con 36 capas de expertos enrutados, cada una con 512 expertos y 7.168 canales ocultos por experto, de los que se activan 10 por token. El bloque de lenguaje combina 40 capas de atencion lineal con 12 capas de atencion completa. La pila visual es un encoder Pixtral de 30 capas con parches de 14 x 14 pixeles en BF16, acoplado mediante un proyector de cuatro tensores BF16 que mapea caracteristicas de imagen al espacio del modelo de lenguaje. Se incluye ademas una capa de borrador MTP con 512 expertos MXFP4 de ancho completo (40 tensores propios mas escalas) para decodificacion especulativa: el modelo base de Xylolabs verifica los tokens propuestos por la capa de borrador.

No hay informacion sobre el proceso de entrenamiento original (datos, numero de tokens, composicion del dataset, RLHF/DPO) en la documentacion disponible. La innovacion de esta build es de compresion posterior: el autor inspecciona las 7.168 canales ocultas de cada experto y elimina una canal solo si los 1.536 pesos salientes de su columna `W2` son exactamente cero, en cuyo caso elimina tambien la fila correspondiente de `W1` (3.072 pesos por canal). No usa conjunto de calibracion ni umbrales. Los 109.974.873 canales supervivientes se conservan en orden y se registra su posicion original en un mapa de bits; cada experto se rellena a un multiplo de 8 canales, con 41.375 huecos extra en todo el modelo. Las escalas se almacenan en P64: por cada bloque de 64 exponentes se guardan el minimo y diferencias de 2 bits si el rango es como maximo 3, con cabecera de 4 bytes; el 98,02 % de los bloques ocupa 20 bytes y el resto 68, sin perdida de precision. Los bancos de expertos pasan de 215,621 GB a 172,806 GB, y la restauracion de embeddings BF16 (matriz de 262.144 tokens x 5.632 caracteristicas) y cabeza de salida BF16 anade 2,768 GB.

## Capacidades

- Generacion de texto en modo autoregresivo, con decodificacion especulativa acelerada por la capa MTP incluida en el repositorio.
- Comprension de imagenes mediante el encoder Pixtral y el proyector BF16 (entrada de vision de parches 14 x 14).
- Razonamiento multi-paso y conversacion multi-turno; el contexto maximo no esta documentado.
- Capacidades multilingues: no documentadas en la model card, por lo que no pueden confirmarse.
- Variante "uncensored": el autor aclara que el adjetivo describe la edicion upstream y no garantiza ningun comportamiento concreto de respuesta.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre compresion de MoE: el repositorio y los mapas de posicion permiten estudiar cuantas canales son exactamente nulas en un modelo de 36 bancos x 512 expertos y como cambia la distribucion entre capas (layer 9 con 75,65 % de canales eliminadas frente a layer 42 con 0,032 %).
- Prototipado local en Apple Silicon: la build MLX reduce el peso del modelo de lenguaje a 193,094 GB, encajando en estaciones con M5 Ultra y 128 GB o mas de memoria unificada donde el checkpoint original de 233,140 GB no cabria.
- Decodificacion especulativa experimental: la capa MTP de un solo estrato con 512 expertos permite medir ganancias de throughput cuando el modelo verificador coincide con la familia base.
- Integracion multimodal en pipelines internos: el encoder Pixtral BF16 con parches de 14 x 14 permite procesar documentos escaneados o capturas junto con texto en el mismo grafo.
- Reproduccion y auditoria de cuantizacion: las comprobaciones SHA256SUMS y la verificacion capa a capa frente al checkpoint de Xylolabs en un M5 Ultra sirven como caso de estudio metodologico para validar conversiones de precision.
- Desarrollo de parches de carga: el ZeroPruned oMLX Patcher necesario para leer los expertos empaquetados es un ejemplo practico de adaptacion de cargadores MLX con Trust Remote Code desactivado.
- Evaluacion de riesgo de modelos "uncensored": el checkpoint derivado de Xylolabs permite a equipos de seguridad medir comportamientos no filtrados en un MoE de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe una verificacion capa a capa en un M5 Ultra comparando la primera build ZeroPruned con el modelo original de Xylolabs usando los mismos tokens, pero no se incluido cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio completo ocupa 202,652 GB en disco. El autor indica que los pesos de lenguaje suman 193,094 GB y que vision, MTP, cabeceras y archivos auxiliares anaden 9,558 GB.
- Backend: exclusivamente MLX (etiqueta `mlx` y libreria `mlx` en Hugging Face), orientado a hardware Apple Silicon; en la model card se cita una comprobacion en M5 Ultra.
- GPUs recomendas: no disponible para backend CUDA/NVIDIA; las builds MLX no se ejecutan en A100, H100 ni RTX 4090 sin reconversion previa.
- Encaje en GPU de consumo: no cabe en GPU convencionales de 24 GB (RTX 4090) ni en 48 GB; requiere Apple Silicon de gama alta con al menos 256 GB de memoria unificada para cargar el paquete completo, o tan solo el bloque de lenguaje si se omite vision y MTP.
- Opciones de despliegue: oMLX con el ZeroPruned oMLX Patcher v1.0.0 obligatorio para leer los expertos empaquetados. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Backend / disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B A24B ZeroPruned (este) | 422B / 24B activos (no verificado) | No disponible | MXFP4 expertos, BF16 resto | mistral-5-ecosystem-open-weight-license | MLX, 202,652 GB, requere patcher externo |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422B / 24B activos en nombre | No disponible | 4-bit | No disponible | MLX, checkpoint base de este build |
| Mistral Large 5 (familia original) | No disponible en la informacion | No disponible | No disponible | Licencia de la familia Mistral | No disponible |

Los datos de contexto, rendimiento y disponibilidad de las alternativas no aparecen en la informacion proporcionada, por lo que la comparativa se limita a identidad y formato. La diferencia cuantificable mas relevante es que esta build reduce el peso de lenguaje un 17,18 % respecto al checkpoint MLX de Xylolabs, a costa de incrementar 2,768 GB en embeddings y cabeza de salida al volver a BF16.

## Limitaciones y advertencias

- La cuantizacion MXFP4 aplica solo a los expertos enrutados; embeddings, cabeza de salida, vision y proyector quedan en BF16, con el coste de memoria que implica (casi 6 GB solo entre embeddings y output head).
- La build requiere el ZeroPruned oMLX Patcher externo y no funciona con cargadores MLX estandar ni con Trust Remote Code activado sin adaptaciones.
- El recuento de parametros del nombre (422B totales, 24B activos) no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- La etiqueta "uncensored" no garantiza ningun comportamiento: el propio autor indica que describe la edicion upstream. Existe riesgo de respuestas inapropiadas en produccion.
- No hay datos de benchmarks, longitud de contexto, idiomas soportados ni proceso de entrenamiento, lo que impide evaluar calidad y seguridad de forma objetiva.
- La licencia mistral-5-ecosystem-open-weight-license y la etiqueta `license: other` imponen condiciones que deben revisarse en LICENSE.md antes de cualquier uso comercial; no se detallan en la informacion disponible.
- El modelo esta orientado exclusivamente a MLX y Apple Silicon; no hay ruta documentada para CUDA ni para servidores de inferencia habituales.
- Las dimensiones del repositorio (202,652 GB) y la presencia de 77 shards hacen que la descarga y la integridad de archivos requieran verificacion con SHA256SUMS.
- Riesgo de alucinacion no cuantificado: no se ha publicado ninguna evaluacion al respecto.
- La capa MTP solo es valida si el verificador pertenece a la misma familia de modelos; su uso con otros modelos invalidaria la decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-BF16-Vision-MTP
- Comprobacion de integridad SHA256SUMS: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-BF16-Vision-MTP/blob/main/SHA256SUMS
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- ZeroPruned oMLX Patcher v1.0.0: https://github.com/pastashrimps/ZeroPruned-oMLX-Patcher/releases/tag/v1.0.0
- PR de oMLX #6626 (referencia tecnica citada por el autor): https://github.com/jundot/omlx/pull/6626
