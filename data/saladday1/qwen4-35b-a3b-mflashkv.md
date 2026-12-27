# saladday1/Qwen4-35B-A3B-MFlashKV

## Resumen

Qwen4-35B-A3B-MFlashKV es un adaptador de indice (checkpoint de 65 MiB) publicado por el usuario saladday1 sobre el modelo base RadixArk/Qwen4-35B-A3B-NVFP4, una variante cuantizada en NVFP4 del Qwen4-35B-A3B. El adaptador modifica unicamente los diez indexadores de atencion dispersa del modelo base para habilitar MFlashKV, un mecanismo de prefetch de paginas KV desde NVMe tres capas por delante, con la seleccion final de paginas realizada en memoria de GPU.

El modelo esta disenado para escenarios de contexto largo servidos con SGLang y almacenamiento NVMe como extension de la memoria KV: las consultas tempranas precargan paginas que faltan desde disco mientras la consulta actual selecciona paginas ya residentes en GPU, reduciendo la penalizacion de latencia asociada al acceso a disco. El repositorio incluye un instalador de entorno, un runtime Qwen4 para despliegue y guiones de comprobacion de requisitos, con perfiles separados para inferencia con MFlashKV, solo GPU y entrenamiento.

La relevancia actual radica en que propone una via practica para servir contexto muy largo con hardware de memoria limitada, aprovechando la estructura de atencion dispersa del modelo base en lugar de requerir GPU con VRAM masiva. El modelo se distribuye bajo licencia Apache 2.0. No se dispone de informacion sobre longitud de contexto concretada, idiomas soportados ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa (diez indexadores de atencion dispersa modificados por el adaptador); detalles completos de la arquitectura base no disponibles |
| Parametros totales | 35B en el modelo base (Qwen4-35B-A3B); adaptador MFlashKV de 65 MiB |
| Parametros activos | 3B (segun la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 en el modelo base (RadixArk/Qwen4-35B-A3B-NVFP4); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador qwen4-index.safetensors); el modelo base en NVFP4 |

## Arquitectura y entrenamiento

El adaptador MFlashKV se aplica sobre Qwen4-35B-A3B-NVFP4, un modelo con 35B parametros totales y 3B activos (nomenclatura MoE del base). La modificacion se limita a los diez indexadores de atencion dispersa: durante la inferencia, MFlashKV lanza el prefetch de paginas KV desde NVMe tres capas antes de que sean necesarias, y la seleccion final de paginas se realiza en memoria de GPU. Este esquema convierte el disco NVMe en una extension de la memoria KV sin que la consulta en curso espere por accesos sincronos a disco.

El repositorio incluye un runtime de Qwen4 (engine/scripts/serve.py) y un instalador (setup/install.py) que comprueba los requisitos del sistema, compila MFlashKV y descarga el modelo base fijado a un commit concreto. Los perfiles de instalacion son MFlashKV, solo GPU y entrenamiento. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de ajuste del adaptador en la informacion disponible. El codigo de MFlashKV es publico en el repositorio GitHub de MiniMax-AI.

## Capacidades

- Generacion de texto en el modelo base (pipeline text-generation).
- Atencion dispersa con seleccion de paginas KV y prefetch desde NVMe, orientada a contexto largo.
- Inferencia con SGLang, segun las etiquetas del repositorio.
- Entrenamiento y ajuste del adaptador mediante el perfil --train del instalador.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de contexto largo con VRAM limitada: el prefetch de paginas KV desde NVMe permite atender secuencias que no caben en la memoria GPU, con la seleccion final en GPU para evitar bloqueos sincronos de disco.
- Documentos extensos y analisis de contratos: el mecanismo de atencion dispersa con prefetch hace viable procesar documentos de gran longitud sin depender exclusivamente de la VRAM disponible.
- Despliegue con SGLang: integracion directa en servidores compatibles con SGLang y almacenamiento NVMe local para cargas de inferencia con contexto masivo.
- Investigacion en atencion dispersa: los diez indexadores son el unico componente modificado, lo que facilita el estudio aislado del comportamiento de seleccion de paginas KV.
- Evaluacion de extensiones de memoria por disco: el repositorio incluye running de referencia y perfiles de comprobacion para medir el rendimiento de MFlashKV frente a inferencia solo en GPU.
- Ajuste del adaptador: el perfil de entrenamiento permite recompilar y ajustar los indexadores sobre el modelo base fijado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU con soporte NVFP4 para el modelo base (no se especifican modelos concretos en la informacion disponible).
- Almacenamiento NVMe scratch dedicado: la activacion de MFlashKV sobrescribe datos en la particion seleccionada; el instalador deja el driver descargado hasta la activacion.
- VRAM estimada: no disponible. El modelo base tiene 35B parametros totales y 3B activos, lo que reduce el peso de pesos por token generado, pero no se han publicado cifras de VRAM.
- Opciones de despliegue: runtime Qwen4 incluido en el repositorio con SGLang; el instalador soporta perfiles MFlashKV, solo GPU y entrenamiento.
- Latencia y throughput: no disponible.
- Cabida en GPU consumer: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MFlashKV | 35B / 3B (base); adaptador 65 MiB | No disponible | Apache 2.0 | Hugging Face (saladday1) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B | No disponible | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento para comparar estos modelos en la informacion disponible.

## Limitaciones y advertencias

- El repositorio contiene exclusivamente el adaptador de 65 MiB y utilidades; no es un modelo completo y require el modelo base RadixArk/Qwen4-35B-A3B-NVFP4 fijado a un commit concreto.
- La inferencia depende de un runtime y un instalador especificos; no es un checkpoint generico compatible con pipelines estandar.
- La activacion de MFlashKV con NVMe sobrescribe datos de la particion scratch; es necesario verificar la particion antes de activar el driver.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, limite de contexto efectivo ni idiomas soportados.
- El repositorio tiene 0 descargas en el momento de la consulta y un tamano de 0.1 GB; la madurez y el soporte comunitario no estan avalados por metricas de uso.
- La licencia Apache 2.0 aplica al repositorio del adaptador; las condiciones de licencia del modelo base no estan disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/saladday1/Qwen4-35B-A3B-MFlashKV
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GitHub de MFlashKV: https://github.com/MiniMax-AI/MFlashKV
- Blog del adaptador: https://saladday1-qwen4-mflashkv.static.hf.space/
