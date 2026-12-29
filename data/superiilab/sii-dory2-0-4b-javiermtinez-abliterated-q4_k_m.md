# superiilab/Sii-Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M

## Resumen

Sii-Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M es una "Sii Capsule" publicada por superiilab: un paquete de parcheo diferencial firmado que permite reconstruir un archivo GGUF concreto de 2,69 GB en lugar de descargarlo entero. El modelo subyacente es la variante cuantizada Q4_K_M del NVIDIA Nemotron Labs Dory2.0-4B en su version "abliterated" de javiermtinez, un modelo de 4.000 millones de parametros con arquitectura de la familia Nemotron y pesos en formato GGUF.

El problema que resuelve es el coste de distribucion: si el usuario ya dispone del GGUF base de niruai (Q4_K_M, 2.693.927.648 bytes), el Capsule de 81,01 MB restaura el archivo exacto publicado por javiermtinez, con una reduccion del 96,99 % en la descarga. La verificacion es criptografica: firma Ed25519 del Capsule y comprobacion del SHA-256 del GGUF restaurado contra el publicado por el autor original.

Es relevante porque permite publicar y compartir variantes derivadas (aqui, una version abliterated) con coste de ancho de banda casi nulo y sin perder garantias de integridad byte a byte. El repositorio pesa 0,1 GB y declara 0 descargas y 0 likes en el momento de la consulta. La licencia del paquete es openmdw-1.1 ("other"), heredada del modelo base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia NVIDIA Nemotron Labs Dory2.0) |
| Parametros totales | 4B (segun nombre y model card: Dory2.0-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (el paquete incluye tambien referencias a variantes Q8_0 con base separada) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (campo `license: other`) |
| Formato de pesos | GGUF (cuantizacion Q4_K_M); paquete distribuible en `.siic` con recibo `.siit` |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible datos de arquitectura interna, composicion del dataset de entrenamiento, numero de tokens ni fases de alineacion (RLHF, DPO, etc.) para el modelo subyacente NVIDIA Nemotron Labs Dory2.0-4B. Lo unico documentado en la model card es el nombre de la familia (Dory2, Nemotron Labs de NVIDIA), el tamano de 4B y el hecho de que la variante ha sido sometida a un proceso de "abliteration" por javiermtinez, tecnica que habitualmente consiste en editar los pesos de las capas de proyeccion de atencion para eliminar direcciones de rechazo y reducir la censura del modelo.

Tampoco se documentan innovaciones de inferencia especificas del modelo original. En el plano del empaquetado, la aportacion tecnica destacable es el propio formato Capsule: un parche diferencial firmado con Ed25519 que, aplicado sobre un archivo base verificado, produce un GGUF identico byte a byte al publicado por el autor upstream. La model card menciona un "loop count" configurable en tiempo de ejecucion, sin especificar a que mecanismo de decodificacion corresponde.

## Capacidades

- Generacion de texto autoregresiva en el modelo base de 4B (sin detalle documentado de tareas especializadas).
- Inferencia local en Apple Silicon mediante Sii Unfold y runtimes compatibles con Dory2 (se cita una revision concreta de llama.cpp).
- Distribucion y restauracion verificada de pesos GGUF mediante Capsules firmadas (SHA-256 y Ed25519).
- Verificacion de integridad del GGUF restaurado frente al archivo publicado por el autor original.
- Ejecucion con configuracion de bucle ("loop count") ajustable en runtime, segun la model card.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Distribucion de variantes comunitarias de un modelo: un autor publica una version modificada (aqui, abliterated) de un GGUF de 2,69 GB como Capsule de 81 MB; los usuarios que ya tienen la base ahorran el 96,99 % de la descarga manteniendo verificacion byte a byte.
- Auditoria de procedencia de pesos: equipos de seguridad pueden verificar la firma Ed25519 del Capsule, el SHA-256 del GGUF restaurado y el recibo `.siit` firmado antes de desplegar el modelo, lo que permite trazar el origen exacto del artefacto.
- Inferencia local en Mac con Apple Silicon: la restauracion medida es de 7,31 segundos en un M1 Pro con la base presente, lo que hace viable mantener un catalogo de variantes ligeras en disco y materializarlas bajo demanda.
- Catalogos y espejos de modelos con ancho de banda limitado: un mirror puede almacenar una base de 2,69 GB y servir seis variantes Q4_K_M de ~81 MB cada una, pasando de 16,16 GB a 3,81 GB de almacenamiento total.
- Pruebas de evaluacion comparativa de cuantizaciones: el catalogo incluye releases Q4_K_M y Q8_0 con bases separadas, lo que permite contrastar calidad y rendimiento entre cuantizaciones partiendo de artefactos identicos verificados.
- Experimentacion con modelos "abliterated" en investigacion sobre alineacion y sesgos: la variante de javiermtinez elimina direcciones de rechazo, util para estudiar el efecto del abliteration frente al modelo original de NVIDIA con los mismos pesos de referencia.
- Pipeline de CI para artefactos de modelos: integrar la comprobacion de SHA-256 y la firma del Capsule en un job de validacion que bloquee el despliegue si el GGUF restaurado no coincide con el hash esperado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento documentado es operativo, no de calidad del modelo: 7,31 segundos para una restauracion del Capsule en un M1 Pro con la base disponible, excluyendo el tiempo de descarga, con Sii Unfold v0.5.1 para macOS en Apple Silicon.

## Requisitos de hardware

- VRAM/RAM para inferencia: el GGUF Q4_K_M ocupa 2,69 GB (2.693.928.128 bytes restaurados), por lo que se necesita memoria libre suficiente para cargar el modelo completo mas la cache de contexto y el runtime; la model card indica que la aplicacion necesita memoria suficiente para ejecutar el modelo completo.
- Almacenamiento: hay que reservar espacio para la base (2,69 GB), el GGUF restaurado (2,69 GB) y archivos temporales; el Capsule suma 81 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card esta orientada explicitamente a Apple Silicon (macOS), con una restauracion medida en M1 Pro.
- Encaje en GPU de consumo: no documentado. Por tamano (2,69 GB en Q4_K_M), el archivo es compatible con GPUs de consumo de 8 GB o mas en terminos de pesos, si bien la informacion disponible no confirma rendimiento ni compatibilidad concreta.
- Despliegue: Sii Unfold v0.5.1 (macOS Apple Silicon) para la restauracion; runtime compatible con Dory2 para la inferencia, con referencia a una revision probada de llama.cpp (`shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput de inferencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | Distribucion | Licencia |
|---|---|---|---|---|---|
| Sii-Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M (este) | 4B | Q4_K_M | Capsule 81,01 MB + base 2,69 GB | Parche diferencial firmado (Sii Unfold) | openmdw-1.1 |
| NVIDIA-Nemotron-Labs-Dory2.0-4B (base niruai, Q4_K_M) | 4B | Q4_K_M | 2,69 GB | GGUF completo | no disponible en esta ficha |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated (javiermtinez, Q4_K_M) | 4B | Q4_K_M | 2,69 GB | GGUF completo | openmdw-1.1 (heredada) |
| Variantes Q8_0 del catalogo Sii Capsules | 4B | Q8_0 | Base separada (tamano no disponible) | Parche diferencial firmado | openmdw-1.1 |

## Limitaciones y advertencias

- El paquete no es un modelo autonomo: requiere el GGUF base exacto de niruai (`Dory2.0-4B-Q4_K_M.gguf`, SHA-256 `33983d7e...`) para restaurar el archivo. Para una primera descarga de un solo modelo, el GGUF independiente (2,69 GB) es mas pequeno que base mas Capsule (2,77 GB).
- La variante es "abliterated": la eliminacion de direcciones de rechazo reduce los filtros de seguridad del modelo original y puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; debe revisarse antes de cualquier uso en produccion orientado a usuarios finales.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones de calidad publicadas para esta variante.
- La restauracion depende de Sii Unfold v0.5.1 y de un runtime compatible con Dory2 (revision concreta de llama.cpp); no se documenta soporte para otros backends.
- La licencia openmdw-1.1 (`license: other`) remite a un archivo LICENSE en el repositorio; las condiciones exactas de uso comercial no estan detalladas en la informacion proporcionada.
- El modelo solo se ha probado/documented en macOS Apple Silicon; el comportamiento en Linux/Windows o en GPUs discretas no esta documentado.
- El ajuste de "loop count" en runtime puede alterar el comportamiento de salida; la model card no detalla sus efectos ni valores recomendados.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingue concreto.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta; es un artefacto recien publicado sin validacion de la comunidad.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/superiilab/Sii-Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M
- Descarga directa del Capsule: https://huggingface.co/superiilab/Sii-Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M/resolve/main/Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M.siic?download=true
- Licencia: https://huggingface.co/superiilab/Sii-Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M/blob/main/LICENSE
- Modelo base GGUF (niruai): https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Base Q4_K_M concreta: https://huggingface.co/niruai/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/resolve/6f16393cbbf5ad26a29b52dbc61e57852aaeac87/Dory2.0-4B-Q4_K_M.gguf
- Modelo abliterated de javiermtinez: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- GGUF independiente de javiermtinez: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF/resolve/24c6f01b06c3fc799bdc31aabe0cc6e4f4065df1/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-Q4_K_M.gguf
- Pagina del release en Super ii: https://superii.site/models/releases/sii/Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M
- Instalador de Sii Unfold: https://superii.site/install-unfold.sh
- Explorador de Capsules (Space): https://huggingface.co/spaces/superiilab/Sii-Capsule-Explorer#Dory2.0-4B-niruai-Q4_K_M
- Coleccion de Capsules Dory2.0: https://huggingface.co/collections/superiilab/sii-capsules-dory20-4b-6b337873953674de8f5d79f0
- Revision probada de llama.cpp: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Recibo firmado original: https://superii.site/torrents/Dory2.0-4B-Q4_K_M/Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M.siit
- Clave publica Ed25519: https://superii.site/keys/superii_ed25519.pk
- Recibos verificados: https://huggingface.co/datasets/superiilab/Sii-Verified-Receipts
- Catalogo de torrents: https://superii.site/torrent#Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M
- Descarga directa via Super ii: https://superii.site/receive?item=Dory2.0-4B-javiermtinez-Abliterated-Q4_K_M
