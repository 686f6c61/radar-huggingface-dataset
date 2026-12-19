# scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp es una cuantizacion mixta en formato MLX de un modelo de lenguaje de gran escala denominado NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario scottlowry en Hugging Face. El checkpoint combina precisiones de 3, 4, 8 y 16 bits por peso mediante la herramienta oQ (oMLX v0.8.7), con un promedio efectivo de 4,112 bits por peso y un almacenamiento total de 208,479 GiB.

El modelo subyacente tiene 435.472B parametros logicos en total, de los cuales 422.235B corresponden al modelo de lenguaje, 1.697B a un modulo de vision y 11.540B a una cabeza MTP (multi-token prediction). La nomenclatura "A24B" sugiere una arquitectura de mezcla de expertos con unos 24B parametros activos, aunque este dato no esta confirmado en la informacion disponible. La etiqueta de arquitectura `mistral_large5` apunta a una base de la familia Mistral Large.

Su relevancia radica en que permite ejecutar un modelo de cientos de miles de millones de parametros en hardware Apple Silicon mediante el ecosistema MLX, reduciendo el espacio de almacenamiento a unos 208 GiB gracias a la cuantizacion mixta. No obstante, el repositorio no incluye model card descriptiva, licencia, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (inferida de "A24B"); etiqueta de arquitectura `mistral_large5` |
| Parametros totales | 435.472B logicos (422.235B LM + 1.697B vision + 11.540B MTP) |
| Parametros activos | 24B (inferidos de la nomenclatura "A24B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (grupo 64), MXFP4 (grupo 32), affine 8-bit (grupo 64), BF16; media efectiva 4,112 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repositorio de 223,9 GB) |

## Arquitectura y entrenamiento

La informacion disponible solo describe el proceso de cuantizacion, no el entrenamiento del modelo base. El checkpoint se genero con oQ (oMLX v0.8.7), una herramienta de cuantizacion de precision mixta para MLX. La distribucion de pesos es la siguiente: 202.937B parametros (46,602 %) en affine 3-bit con grupo 64; 214.211B (49,191 %) en MXFP4 con grupo 32; 16.405B (3,767 %) en affine 8-bit con grupo 64; y 1.919B (0,441 %) en BF16. El promedio efectivo resultante es de 4,112 bits por peso.

El modelo incluye tres componentes: el modelo de lenguaje (422.235B parametros, 199.418 GiB), un modulo de vision (1.697B parametros, 3.161 GiB) y una cabeza MTP de prediccion multi-token (11.540B parametros, 5.900 GiB). La presencia de la cabeza MTP sugiere soporte para decodificacion especulativa o generacion multi-token, aunque no se detalla su funcionamiento. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades esperables de un modelo de lenguaje de 422B parametros, no verificadas en la informacion disponible.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 1.697B parametros, lo que indica soporte multimodal de imagen.
- Prediccion multi-token: la cabeza MTP de 11.540B parametros apunta a generacion acelerada mediante prediccion de varios tokens.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta de 4,112 bits/peso permiten cargar el modelo en equipos Mac con memoria unificada muy alta (a partir de unos 208 GiB), algo inviable con los pesos en BF16.
- Analisis de documentos con imagenes: el modulo de vision integrado permite procesar capturas, diagramas o documentos escaneados junto con texto en una unica pasada.
- Generacion acelerada con MTP: la cabeza de prediccion multi-token puede emplearse para reducir la latencia por token en tareas de generacion larga, como resumenes o redaccion.
- Prototipado de investigacion en MLX: util para experimentar con modelos de escala de cientos de miles de millones de parametros en el ecosistema MLX sin necesidad de infraestructura CUDA.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para estudiar el impacto de la cuantizacion mixta (3/4/8/16 bits) en la calidad de un modelo de gran escala.
- Despliegue experimental de un asistente multimodal: combinando texto e imagen en un entorno local controlado, siempre que se verifique previamente la licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 208,5 GiB para los pesos en el formato cuantizado (223,9 GB de repositorio), mas el overhead de ejecucion (KV cache y buffers), por lo que se recomienda al menos 256 GiB de memoria unificada.
- GPU recomendadas: no aplica CUDA; el formato MLX esta orientado a Apple Silicon (Mac Studio o Mac Pro con memoria unificada de 256 GiB o superior).
- Cabe en GPU de consumo: no. Ni siquiera una RTX 4090 (24 GB) ni una A100/H100 de 80 GB pueden alojar los pesos completos.
- Opciones de despliegue: MLX (libreria `mlx`), oMLX para la cuantizacion; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp | 435.472B (24B activos inferidos) | no disponible | MLX safetensors | no disponible | Hugging Face (0 descargas) |
| Modelo base NemoChonk-Flash-422B-A24B-Preview | 435.472B (24B activos inferidos) | no disponible | no disponible | no disponible | no disponible |
| Mistral Large (familia referenciada por la etiqueta `mistral_large5`) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion agresiva (46,6 % de los pesos en 3 bits) puede degradar la calidad respecto al modelo original; no hay evaluaciones publicadas que lo confirmen.
- No se especifica la licencia del modelo base ni del checkpoint, por lo que no se puede asumir uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por la comunidad.
- La model card no documenta idiomas, contexto, sesgos ni riesgos de alucinacion.
- El requisito de memoria (mas de 208 GiB) restringe el uso a equipos Apple de gama muy alta.
- El formato MLX no es portable a GPUs NVIDIA/AMD sin conversion previa.
- Los parametros activos (24B) y la arquitectura MoE son inferencias a partir del nombre, no datos confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
