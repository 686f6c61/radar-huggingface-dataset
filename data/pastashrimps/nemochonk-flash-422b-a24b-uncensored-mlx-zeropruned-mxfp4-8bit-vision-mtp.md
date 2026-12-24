# pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP

## Resumen

NemoChonk Flash 422B A24B Uncensored MLX ZeroPruned MXFP4 8bit Vision MTP es un reempaquetado y pruneado del modelo Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit, publicado por el usuario pastashrimps el 20 de diciembre de 2026. Se trata de un Mixture-of-Experts de la familia Mistral Large 5 (etiqueta `mistral_large5`) con 422.000 millones de parametros totales y 24.000 millones activos, adaptado para ejecutarse con el framework MLX de Apple en hardware Apple Silicon. El paquete incluye pesos en safetensors, codificador de vision Pixtral en BF16, capa de prediccion multi-token (MTP) y embeddings y output head cuantizados a 8 bits.

Su relevancia inmediata es practica: el autor elimina canales de expertos cuya columna de pesos `W2` es exactamente cero ("ZeroPruned") y reempaqueta las escalas MXFP4 en un formato P64 accesible directamente por la GPU, reduciendo los pesos de lenguaje un 18,36 % respecto al checkpoint original de Xylolabs y dejando el repositorio completo en 199,884 GB. El modelo conserva el etiquetado "uncensored" heredado del modelo base, sin garantias de comportamiento por parte del autor del reempaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts transformer (familia Mistral Large 5) con 40 capas de atencion lineal y 12 de atencion completa, codificador de vision Pixtral y capa MTP |
| Parametros totales | 422B (segun nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | 24B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (36 bancos de 512 expertos, 10 seleccionados por token), embeddings y output head en 8 bits con grupos afines de 64, escalas P64 para expertos, vision y proyector en BF16, capa MTP en MXFP4 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `license: other`) |
| Formato de pesos | safetensors empaquetados en 77 shards (199.884 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Mistral Large 5, con 40 capas de atencion lineal y 12 de atencion completa, routers y expertos compartidos, y una cabeza de prediccion multi-token (MTP) de una capa con 512 expertos MXFP4 de ancho completo (40 tensores mas escalas, 6,093 GB). La parte de vision consta de 30 capas Pixtral con parches de 14 x 14 pixeles, 272 tensores en BF16 (3,274 GB), mas un proyector de cuatro tensores BF16 que mapea caracteristicas de imagen al espacio del modelo de lenguaje. Los expertos enrutados se organizan en 36 bancos de 512 expertos, con 10 seleccionados por token.

Sobre el entrenamiento original no hay informacion disponible en la model card; los datos descritos corresponden a la adaptacion de pastashrimps. El autor reviso los 7.168 canales ocultos de cada experto enrutado y elimino un canal solo si los 1.536 pesos salientes de su columna `W2` eran exactamente cero (ambos signos de cero MXFP4 incluidos). En total elimino 22.145.703 de 132.120.576 canales (16,76 %), lo que permitio omitir 68,03 mil millones de pesos antes del relleno; conservo los 109.974.873 canales restantes en orden con un mapa de posiciones y relleno a multiplos de ocho para alinear los pesos empaquetados a 32 bits. Las escalas se almacenan en formato P64: por cada bloque de 64 exponentes se guardan el minimo y las diferencias de dos bits si el rango es como mucho tres (98,02 % de los bloques caben en 20 bytes; el resto ocupan 68 bytes), preservando exactamente cada escala. El resultado reduce los pesos de lenguaje un 18,36 % respecto al checkpoint MLX de Xylolabs.

## Capacidades

- Generacion de texto autoregresiva con arquitectura MoE de 422B totales y 24B activos.
- Razonamiento y generacion de codigo (no hay benchmarks publicados en la informacion disponible que lo cuantifiquen).
- Vision: codificador Pixtral de 30 capas con parches 14 x 14 pixeles y proyector BF16.
- Prediccion multi-token (MTP) mediante una capa draft con 512 expertos MXFP4, que propone tokens que el modelo principal verifica.
- Ejecucion en Apple MLX (biblioteca `mlx`, etiqueta `omlx`), con escalas empaquetadas en P64 para lectura directa desde GPU.
- Perfil "uncensored" heredado del modelo base Xylolabs, sin garantia de comportamiento por parte del autor del reempaquetado.
- Soporte de tool calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac de gama alta: es un paquete MLX optimizado para Apple Silicon que minimiza el espacio en disco (199,884 GB) y permite ejecutar un MoE de 422B en memoria unificada de un equipo Apple, una vez cargadas las escalas P64 directamente por la GPU.
- Evaluacion de tecnicas de pruning en MoE: el repositorio documenta un metodo determinista de eliminacion de canales (columna `W2` totalmente nula) y de reempaquetado de escalas; sirve como referencia reproducible para investigadores que quieran medir el impacto del pruning exacto frente al pruning con calibracion.
- Investigacion sobre cuantizacion MXFP4 y formatos P64: las escalas guardadas con minimo y diferencias de dos bits permiten estudiar el compromiso entre tamano en disco (172,806 GB en los expertos enrutados frente a 215,621 GB del fuente) y accesibilidad en memoria.
- Generacion de tokens asistida por MTP: la capa draft puede utilizarse para decodificacion especulativa dentro de pipelines MLX que verifiquen los tokens propuestos con el modelo principal.
- Aplicaciones multimodales sobre imagen con el codificador Pixtral: al mantener la vision en BF16 (3,274 GB), el modelo puede procesar imagenes con parches de 14 x 14 pixeles junto con el modelo de lenguaje en escenarios de descripcion o analisis de imagen en local.
- Verificacion e integridad de pesos distribuidos: el repositorio publica SHA256SUMS para los 77 shards, util para entornos que descargan decenas de gigabytes y necesitan validar los ficheros antes de cargarlos.
- Experimentacion con modelos "uncensored": util como objeto de estudio de sesgos y alineacion en modelos abiertos, sin que el etiquetado implique garantia de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor menciona que en un M5 Ultra comparo su primera version ZeroPruned con el modelo original de Xylolabs capa por capa, usando los mismos tokens y los mismos embeddings y output head de 8 bits, pero no se incluyen cifras de evaluacion en la model card.

## Requisitos de hardware

- Tamano en disco del repositorio: 199,884 GB (199.883.883.792 bytes) en 77 shards safetensors.
- Reparto en disco: expertos enrutados 168,985 GB, escalas y mascaras de expertos 3,821 GB, resto de pesos de lenguaje 14,382 GB, embeddings 1,569 GB, output head 1,569 GB, capa MTP 6,093 GB, codificador de vision 3,274 GB, proyector 0,120 GB y cabeceras/fics auxiliares 0,071 GB.
- VRAM o memoria unificada estimada: no disponible. El tamaño del paquete y el recuento de parametros no estan verificados por Hugging Face ni el autor publica una cifra de memoria en ejecucion.
- GPU recomendadas: no disponible. El autor realizo pruebas de comparacion en un Apple M5 Ultra; no se documentan GPUs CUDA recomendadas.
- Compatibilidad con GPU de consumo: no disponible. Al ser un paquete MLX, esta orientado a Apple Silicon; no se indica soporte para otras plataformas en la informacion proporcionada.
- Opciones de despliegue: framework MLX con la libreria `omlx`; el autor ofrece un ZeroPruned oMLX Patcher (release v1.0.0 en GitHub) para cargar los expertos empaquetados con Trust Remote Code desactivado. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP | 422B totales / 24B activos (segun nombre) | no disponible | sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | Hugging Face, 37 descargas, 0 likes |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit (modelo base) | 422B / 24B segun nombre | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Hugging Face (modelo base declarado) |
| Otros modelos de la familia Mistral Large 5 | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar numeros de parametros activos o rendimiento con modelos de la misma categoria.

## Limitaciones y advertencias

- El recuento de parametros (422B totales / 24B activos) procede del nombre del modelo y no esta verificado por Hugging Face; no debe usarse para inferir el tamano de los pesos ni la memoria necesaria.
- El codigo de carga requiere normalmente confianza en codigo remoto; el autor advierte de que hay que usar su patcher para leer los expertos empaquetados con Trust Remote Code desactivado.
- El etiquetado "uncensored" corresponde a la edicion upstream (Xylolabs) y no garantiza ningun comportamiento concreto; un modelo sin alineacion estandar presenta mayor riesgo de generar contenido inapropiado o sesgado.
- Al ser un pruning exacto de canales nulos, la funcionalidad se preserva en teoria, pero no hay evaluaciones publicadas que cuantifiquen degradacion en calidad o seguridad.
- Solo se documenta ejecucion en MLX sobre Apple Silicon; no hay datos de soporte en CUDA ni en otros runtimes.
- La licencia es mistral-5-ecosystem-open-weight-license (campo `license: other`); las restricciones concretas de uso comercial deben consultarse en el fichero LICENSE.md del repositorio, no resumidas en la informacion disponible.
- Idiomas soportados, longitud de contexto y riesgos de alucinacion: no disponibles en la informacion proporcionada.
- El modelo tiene 199,884 GB de pesos; la descarga y el almacenamiento requieren recursos considerables, y el autor recomienda verificar los ficheros contra SHA256SUMS antes de volver a descargar.
- La ficha se ha redactado el 24 de diciembre de 2026; cualquier actualizacion posterior del repositorio puede cambiar los datos.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Repositorio ZeroPruned oMLX Patcher (release v1.0.0): https://github.com/pastashrimps/ZeroPruned-oMLX-Patcher/releases/tag/v1.0.0
- PR de referencia sobre oMLX: https://github.com/jundot/omlx/pull/6626
- Fichero SHA256SUMS: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-MXFP4-8bit-Vision-MTP/blob/main/SHA256SUMS
