# pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1

## Resumen

Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1 es una edicion empaquetada para Apple Silicon de los pesos DERISKED de Blackfrost Research, derivados de Tencent Hunyuan Hy4.1 Flash. La publica el usuario pastashrimps y combina los pesos modificados de Blackfrost con los expertos enrutados cuantizados en Q8 por Hygaard, todo en formato MLX con safetensors. El checkpoint integra en un unico repositorio el modelo de lenguaje, el codificador de vision SigLIP2, las tablas Engram y un drafter DFly2.1 para decodificacion especulativa.

Arquitectonicamente es un transformer Mixture-of-Experts de Tencent Hunyuan con aproximadamente 220.000 millones de parametros totales y 11,3B activos en texto: una capa densa y 41 capas dispersas, cada una con un experto compartido y 512 expertos enrutados (16 seleccionados por token). El modelo acepta texto e imagenes y produce texto, con soporte declarado de razonamiento, generacion de codigo y tool calling. Solo cubre ingles y chino.

Su relevancia es practica: permite ejecutar en local un MoE de gran tamano en un Mac de 256 GB de memoria unificada, mediante descarga de las tablas Engram a SSD y decodificacion especulativa. El autor advierte explicitamente de que la inferencia extremo a extremo y la velocidad de esta edicion Q8 no se han probado todavia, por lo que debe tratarse como un artefacto experimental y no como un despliegue validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Tencent Hunyuan): 1 capa densa + 41 capas dispersas, 1 experto compartido y 512 expertos enrutados por capa, 16 activos por token |
| Parametros totales | Aproximadamente 220.000 millones (segun la model card; el recuento del Hub aparece como no verificado) |
| Parametros activos | 11.300 millones (texto) |
| Longitud de contexto | Limite configurado de 1.048.576 posiciones; el autor indica que este limite no garantiza esa longitud en el hardware objetivo |
| Tipos de cuantizacion | MLX affine Q8 en expertos enrutados (grupo de 64, escalas y sesgos BF16); resto de proyecciones en precision nativa DERISKED (BF16/FP32/INT32) |
| Idiomas soportados | Ingles y chino |
| Licencia | tencent-hy-license (declarada como "other" en el Hub) |
| Formato de pesos | safetensors (MLX); 132 archivos, 2.255 tensores indexados, 301,24 GB (280,55 GiB) |

## Arquitectura y entrenamiento

El modelo es un MoE de Tencent Hunyuan con una capa densa y 41 capas dispersas. Cada capa dispersa dispone de un experto compartido y 512 expertos enrutados, de los que se activan 16 por token. En esta edicion, los expertos enrutados (20.992 en total) estan cuantizados en MLX affine Q8 con grupo de 64 y escalas y sesgos en BF16; las proyecciones que no son de expertos conservan la precision nativa del checkpoint DERISKED. Integra ademas un codificador de vision SigLIP2 (441 tensores BF16), un drafter DFly2.1 de cinco capas (91 tensores BF16 con cabeza de salida compartida) y cuatro tablas Engram de lookups de bigramas y trigramas en las capas 1, 11, 21 y 31 (indexacion desde cero), en BF16 original byte a byte respecto a los archivos de Tencent, con un peso de 118,02 GiB.

El empaquetado combina 82 shards cuantizados Q8 de Hygaard (expertos enrutados), 4 shards de tablas Engram originales, 1 shard con los pesos DFly2.1 integrados, 29 shards sin cambios y 16 shards nativos de Blackfrost Research que contienen la edicion DERISKED. Segun el autor, los archivos de expertos enrutados de Blackfrost y de Tencent son identicos, y los 16 archivos modificados por Blackfrost quedan fuera de los 82 archivos cuantizados por Hygaard, con claves, dimensiones y tipos de datos coincidentes. No se publican en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO; se desconoce tambien el detalle de la modificacion DERISKED mas alla de su nombre.

## Capacidades

- Generacion de texto multimodal: entrada de texto e imagen, salida de texto (pipeline image-text-to-text).
- Razonamiento: el template de chat admite el modo `high` para razonamiento y `no_think` para respuestas directas; la model card menciona etiquetas think.
- Generacion de codigo, segun las etiquetas declaradas por el autor.
- Tool calling y function calling, segun las etiquetas declaradas.
- Conversacion multi-turno con plantilla de chat propia.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa integrada mediante el drafter DFly2.1 (five draft layers) y cabeza de salida compartida.
- Memoria de tablas Engram (bigramas y trigramas) en capas 1, 11, 21 y 31, con opcion de offload a SSD.
- Perfil de generacion por defecto para chat: temperatura 0,9 y top-p 1,0.

## Casos de uso

- Asistente conversacional local en Mac: con el perfil de chat del repositorio (temperatura 0,9 y top-p 1,0) y el modo `no_think` para respuestas directas, sirve para prototipar un asistente privado sin salida de datos a la nube, siempre que se acepte el rendimiento no validado de esta edicion.
- Analisis de imagenes con preguntas en lenguaje natural: el codificador SigLIP2 permite pasar capturas, diagramas o documentos escaneados junto a una pregunta y obtener descripciones, extracciones o resumenes en ingles o chino.
- Asistencia de programacion en el IDE: las etiquetas declaran soporte de codigo y tool calling, de modo que puede usarse como modelo de autocompletado o de generacion de parches mediante el drafter DFly2.1 en modo especulativo.
- Agentes con llamadas a herramientas: el soporte de tool calling y el modo `high` de razonamiento permiten encadenar varios pasos con invocaciones a funciones en flujos de automatizacion locales.
- Flujos de investigacion con contexto muy largo: el limite configurado de 1.048.576 posiciones hace viable procesar corpus extensos, aunque el autor advierte que en un Mac de 256 GB no se garantiza esa longitud efectiva.
- Experimentacion con cuantizacion Q8 en Apple Silicon: el repositorio sirve para medir calidad y velocidad de expertos enrutados en Q8 frente al checkpoint BF16 DERISKED, verificando hashes con SHA256SUMS (141 comprobaciones esperadas).
- Evaluacion de decodificacion especulativa: el drafter integrado permite comparar Lightning MTP a profundidad fija 4 con generacion autoregresiva estandar en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema objetivo declarado: Mac Apple Silicon con 256 GB de memoria unificada y SSD rapido.
- Espacio en disco: mas de 301,25 GB libres para el snapshot completo, mas margen para caches de inferencia.
- Con las cuatro tablas Engram (118,02 GiB) en SSD mediante offload, los archivos de pesos restantes suman 162,53 GiB en memoria unificada.
- No cabe en GPUs de consumo: el checkpoint pesa 301,24 GB y el hardware previsto es un Mac de 256 GB; no se contemplan A100, H100 ni RTX 4090 en la informacion disponible.
- Motor de inferencia: oMLX, con una build que incluya soporte integrado de Hy4.1 Flash DFly2.1. Segun Hygaard, oMLX 0.8.9 estandar rechaza nueve parametros del drafter incluso con MTP desactivado.
- Perfil de arranque sugerido por el autor: activar Engram SSD offload antes de cargar, mantener los expertos enrutados en memoria unificada, una peticion, un modelo, Lightning MTP a profundidad fija 4, codificador de vision activado y cache KV sin comprimir, empezando con un prompt corto.
- Latencia y throughput: no disponibles; el autor indica que la inferencia extremo a extremo y la velocidad de esta edicion Q8 no se han probado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Estado |
|---|---|---|---|---|---|
| Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1 | ~220B totales, 11,3B activos | 1.048.576 posiciones configuradas (no garantizado) | MLX safetensors Q8, Mac Apple Silicon 256 GB | tencent-hy-license | Experimental, sin inferencia validada |
| Blackfrost-Research/Hy4.1-flash-DERISKED | ~220B totales (derivado de Hy4.1 Flash) | no disponible | BF16 nativo; hardware no indicado | no disponible | Modelo base de esta edicion |
| Hygaard/Hy4.1-flash-Q8-MLX | ~220B totales (derivado de Hy4.1 Flash) | no disponible | MLX Q8, 82 shards de expertos enrutados | no disponible | Base de la cuantizacion de expertos |
| Tencent Hunyuan Hy4.1 Flash original | ~220B totales, 11,3B activos | no disponible | Pesos originales BF16 | tencent-hy-license | Modelo de referencia |

No hay datos de benchmarks que permitan comparar rendimiento entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Estado experimental: el propio autor declara que la inferencia extremo a extremo y la velocidad de esta edicion Q8 no se han probado; las verificaciones se limitan a hashes y disposicion de tensores.
- Licencia tencent-hy-license: es restrictiva y declarada como "other"; conviene revisar el archivo LICENSE antes de cualquier uso comercial.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Contexto: el limite configurado de 1.048.576 posiciones no implica que esa ventana sea usable en un Mac de 256 GB, segun el aviso del autor.
- Compatibilidad de runtime: las builds estandar de oMLX 0.8.9 pueden rechazar parametros del drafter; es imprescindible una version con soporte Hy4.1 Flash DFly2.1.
- Memoria: sin offload de Engram a SSD no cabe en el hardware objetivo; las tablas ocupan 118,02 GiB adicionales.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de sesgo, toxicidad o tasas de alucinacion.
- Trazabilidad de la edicion DERISKED: la model card no detalla que cambio Blackfrost respecto a los pesos originales de Tencent; solo indica que los archivos de expertos enrutados son identicos.
- Repositorio muy reciente (creado y actualizado el 27 de diciembre de 2026) con 0 descargas y 0 likes: no existe evidencia comunitaria de funcionamiento.
- El recuento de parametros del Hub aparece sin verificar; las cifras de tamano proceden de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1
- Guia de ejecucion (RUNNING.md): https://huggingface.co/pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0/RUNNING.md
- Registro de construccion (build.json): https://huggingface.co/pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0/provenance/build.json
- Ajustes de oMLX: https://huggingface.co/pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0/provenance/omlx-settings.json
- Manifiesto de hashes (SHA256SUMS): https://huggingface.co/pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0/SHA256SUMS
- Licencia: https://huggingface.co/pastashrimps/Hy4.1-flash-DERISKED-MLX-Q8-ENGRAM-DFly2.1/blob/v1.0/LICENSE
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Revision concreta de Blackfrost: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED/tree/7b551c3bd6fea8db2df37846b3c4be3c26a1dd17
- Expertos enrutados MLX Q8 de Hygaard: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX
- Revision concreta de Hygaard: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX/tree/43f3a933b712a9912284d11b734fa497670718b2
- README de Hygaard: https://huggingface.co/Hygaard/Hy4.1-flash-Q8-MLX/blob/43f3a933b712a9912284d11b734fa497670718b2/README.md
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
