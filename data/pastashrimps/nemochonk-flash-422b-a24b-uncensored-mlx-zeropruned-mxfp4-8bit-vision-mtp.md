# pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP

## Resumen

NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP es un archivo de reconstruccion publicado por el usuario pastashrimps en Hugging Face, derivado del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit. Se trata de una variante de tipo Mixture-of-Experts (MoE) de la familia mistral-large-5, con 422.000 millones de parametros totales y 24.000 millones activos por token, orientada a inferencia en Apple Silicon mediante la libreria MLX. El modelo combina pesos de expertos en formato MXFP4, embeddings y cabeza de salida en 8 bits, un codificador visual BF16 basado en Pixtral y una capa de prediccion multi-token (MTP) adaptativa.

La aportacion principal de esta publicacion no es un reentrenamiento, sino una reconstruccion reproducible con poda exacta de canales nulos ("ZeroPruned") y un esquema de empaquetado de escalas denominado P64. Segun la model card, el proceso reduce los pesos del lenguaje un 18,36% respecto al checkpoint original de Xylolabs, pasando de 233,140 GB a 198,144 GB, y la carpeta restaurada completa ocupa 199,884 GB. El autor documenta verificacion bit a bit frente al modelo original en un Apple M5 Ultra, con cero diferencias en 73.800 evaluaciones individuales de expertos.

El interes actual del modelo radica en que demuestra tecnicas de compresion sin perdida (poda de canales con todos sus pesos salientes exactamente cero y empaquetado de escalas con preservacion exacta) aplicables a modelos MoE de gran tamano, ademas de incluir vision, prediccion multi-token y un ajuste "uncensored" en el modelo base. No obstante, al ser un archivo de reconstruccion que requiere descargar pesos fijados y recompilar localmente, su adopcion practica es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia mistral-large-5) con vision encoder Pixtral y capa MTP |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B (24.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y capa MTP), 8 bits afines con grupos de 64 (embeddings y cabeza de salida), BF16 (vision encoder y proyector) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (libreria MLX), 77 shards, 2.704 tensores |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 36 bancos de expertos enrutados, cada uno con 512 expertos, de los cuales se seleccionan 10 por token. El cuerpo del lenguaje incluye 40 capas de atencion lineal y 12 capas de atencion completa, junto con routers, expertos compartidos, capas densas y normalizaciones. El vocabulario tiene 262.144 tokens con 5.632 caracteristicas por token. La parte visual consta de 30 capas Pixtral con parches de 14 x 14 pixeles y un proyector de cuatro tensores BF16 que mapea caracteristicas de imagen al espacio del lenguaje. Adicionalmente hay una capa de prediccion multi-token (MTP) con 512 expertos MXFP4 de ancho completo, que verifica los tokens propuestos por la capa draft del modelo original de la familia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La innovacion tecnica documentada en esta publicacion es el proceso ZeroPruned: se elimina un canal de un experto solo cuando los 1.536 pesos salientes de su columna W2 son exactamente cero (ambos signos de cero MXFP4 cuentan), eliminando tambien la fila de entrada correspondiente en W1. Se comprobaron 7.168 canales ocultos por experto y se eliminaron 22.145.703 de 132.120.576 canales (16,76%), lo que permitio omitir 68.030 millones de entradas de peso antes del relleno. Las posiciones originales se conservan en un mapa de bits y cada experto se rellena a un multiplo de ocho canales. Las escalas se empaquetan con el esquema P64: por cada bloque de 64 exponentes se almacena el minimo y dos bits de diferencias si el rango es como maximo tres, con un 98,02% de bloques en 20 bytes y el resto en 68 bytes, preservando cada escala de forma exacta.

## Capacidades

- Generacion de texto en modelos de lenguaje de gran escala con 24B parametros activos por token.
- Razonamiento y matematicas (capacidad inferida por la arquitectura, sin benchmarks publicados en la informacion disponible).
- Generacion de codigo (capacidad inferida, sin datos de evaluacion disponibles).
- Vision: codificador Pixtral de 30 capas con parches de 14 x 14 pixeles y proyector BF16 hacia el modelo de lenguaje.
- Prediccion multi-token (MTP): capa draft con 512 expertos MXFP4 para decodificacion especulativa.
- Modo "uncensored": el modelo base de Xylolabs ha sido editado para reducir rechazos; la model card aclara que esto no garantiza ninguna respuesta concreta.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo esta empaquetado en formato MLX y disenado para ejecutarse en hardware de Apple (el autor verifico en un M5 Ultra). Es adecuado para desarrolladores que quieran ejecutar un MoE de 422B con 24B activos en estaciones de trabajo Mac de gama alta, siempre que dispongan de suficiente memoria unificada.
- Investigacion en compresion de modelos MoE: la publicacion incluye receta, checksums, metadatos y un parche de lector, lo que permite reproducir el proceso ZeroPruned y el empaquetado P64 sobre otros checkpoints MoE y comparar tamanos y fidelidad bit a bit.
- Decodificacion especulativa con MTP: la capa de prediccion multi-token permite acelerar la generacion verificando tokens propuestos por la capa draft, util en escenarios de baja latencia donde el cuello de botella es la generacion autoregresiva.
- Procesamiento de imagenes y texto combinados: el codificador Pixtral de 30 capas y el proyector BF16 habilitan tareas de vision-lenguaje (descripcion de imagenes, respuesta a preguntas visuales) en el mismo pipeline MLX.
- Evaluacion de modelos "uncensored": investigadores que estudien el comportamiento de modelos con edicion de rechazos pueden usar esta variante como referencia, teniendo en cuenta que la model card no garantiza respuestas concretas.
- Archivado reproducible de pesos: al ser un archivo de reconstruccion con pesos fijados y checksums, sirve como mecanismo de preservacion a largo plazo de un checkpoint de 199,884 GB sin necesidad de almacenar todos los tensores en un unico repositorio.
- Prototipado de pipelines de vision y lenguaje en entornos de desarrollo Mac: la combinacion de MLX, vision y MTP permite iterar localmente antes de desplegar en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones de fidelidad frente al modelo original de Xylolabs: 73.800 evaluaciones individuales de expertos con 0 diferencias, y cinco casos de modelo completo (texto corto, codigo, prompts de 204 y 205 tokens y un prompt de 512 tokens) comparados bit a bit en un Apple M5 Ultra. No se reportan metricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada: la carpeta restaurada ocupa 199,884 GB en disco (199.883.883.792 bytes). Los pesos del lenguaje suman 190,326 GB y vision, MTP, cabeceras y archivos de soporte anaden 9,558 GB. En memoria, el autor menciona que una version previa con escalas comprimidas con Zstandard expandia 2,011 GB a 11,623 GB en RAM; con P64 las escalas se leen directamente en GPU.
- GPU recomendadas: el autor verifico en un Apple M5 Ultra. No se proporcionan recomendaciones para GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible. Por el volumen de pesos (cerca de 200 GB) no es viable en GPUs consumer de 24 GB como la RTX 4090 sin tecnicas adicionales no documentadas.
- Opciones de despliegue: libreria MLX (formato nativo del repositorio). El autor menciona un parche de lector y el proyecto oMLX (PR #6626 de jundot/omlx). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que la verificacion se realizo en un M5 Ultra sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (archivo de reconstruccion, 0 descargas) |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit (modelo base) | 422B totales / 24B activos | no disponible | no disponible | Hugging Face |
| Mistral Large (familia referenciada por el tag mistral-large-5) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto o licencia de alternativas concretas. La unica comparacion documentada es frente al checkpoint de Xylolabs, del que este modelo deriva: el autor reporta una reduccion del 18,36% en pesos del lenguaje (de 233,140 GB a 198,144 GB) y una reduccion de 42,815 GB en los bancos de expertos enrutados (de 215,621 GB a 172,806 GB), con fidelidad bit a bit verificada.

## Limitaciones y advertencias

- Es un archivo de reconstruccion, no un checkpoint listo para usar: requiere ejecutar el comando de restauracion que descarga pesos publicos fijados y recompila el modelo localmente.
- Tamano muy elevado: 199,884 GB en disco, lo que exige almacenamiento y memoria unificada considerables; no es viable en GPUs consumer convencionales.
- La licencia es "other" (mistral-5-ecosystem-open-weight-license); deben revisarse las restricciones de uso comercial en el archivo LICENSE.md antes de desplegar en produccion.
- El ajuste "uncensored" del modelo base puede producir respuestas no filtradas; la model card aclara que no garantiza ninguna respuesta concreta y que el termino describe la edicion upstream.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni benchmarks en la informacion disponible.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo.
- Soporte de tool calling, agentes y razonamiento multi-paso no documentado.
- La publicacion tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- El proceso de poda depende de que los canales nulos sean exactamente cero en el checkpoint fuente; cambios en el modelo base invalidarian la receta.
- La verificacion bit a bit se realizo en un Apple M5 Ultra con casos limitados (cinco casos de modelo completo); no se documentan pruebas en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- PR de oMLX referenciado: https://github.com/jundot/omlx/pull/6626
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
