# WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer-all

## Resumen

Qwen3.8-27B-MXFP8-CRACK-NInfer-all es un artefacto cuantizado del fine-tune comunitario dealignai/Qwen3.8-27B-MXFP8-CRACK, publicado por el usuario WaveCut el 18 de agosto de 2026 y actualizado el 24 de diciembre de 2026. Se distribuye como un unico fichero `.ninfer` de 18.210.749.936 bytes (18,2 GB) que empaqueta los componentes de texto, vision y MTP (multi-token prediction), junto con una cabeza de propuesta de 131.072 filas para decodificacion especulativa con la opcion `--lm-head-draft`.

El modelo resuelve un problema muy concreto de despliegue: ejecutar un modelo multimodal de aproximadamente 27.000 millones de parametros en GPUs NVIDIA de consumo y gama profesional (las etiquetas del repositorio mencionan RTX 3090, RTX 4090 y RTX 5090) sin depender de frameworks de inferencia genericos. Para ello se apoya en NInfer, un runtime propio, y en la bifurcacion NInfer-all mantenida por el autor, que amplia la compatibilidad desde Pascal hasta Blackwell. El artefacto no funciona con NInfer upstream.

Su relevancia ahora es de nicho pero clara: demuestra una via de cuantizacion agresiva (grupos de 32 elementos con escalas compartidas de 8 bits) combinada con especulacion MTP integrada en el propio fichero de pesos, algo poco habitual en artefactos publicados en Hugging Face. La licencia declarada es Apache 2.0 y el pipeline es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con capa de borrador MTP; no se detalla el numero de capas ni cabezas |
| Parametros totales | 27B segun la denominacion del modelo (no se publica el recuento exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 196.608 tokens en tarjetas de 24 GB con la configuracion recomendada; los ejemplos de uso emplean 16.384 y 32.768 tokens |
| Tipos de cuantizacion | Grupos de 32 elementos en FP8-E4M3 con escala UE8M0 (formato MXFP8) para texto y vision; int8 afino estilo MLX para la capa MTP; KV cache en `rk8v4` y estado GDN en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Fichero propietario `.ninfer` (contenedor v3), 1124 objetos (1118 tensores y 6 recursos de frontend) y 1422 enlaces |
| Tamano del repositorio | 18,2 GB |
| Hash SHA-256 del fichero | 3d1f5c434946696a004634a12276a0b48bebc92ba637408fdb4b372d255b4659 |
| Libreria de inferencia | NInfer (obligatoriamente la bifurcacion NInfer-all) |

## Arquitectura y entrenamiento

El checkpoint original almacena los pesos en dos esquemas empaquetados de 8 bits. El proceso de conversion descrito en la model card consistio en despaquetarlos primero a BF16 y renombrarlos al diseno oficial de tensores de Qwen3.8-27B; despues se aplico el conversor de NInfer sin modificaciones. El primer esquema, correspondiente a texto y vision (582 tensores), es MXFP8: cuatro valores FP8-E4M3 empaquetados en una palabra `U32`, con una escala `U8` UE8M0 calculada como `2^(b-127)` por cada grupo de 32 elementos. El segundo, correspondiente a la capa de borrador MTP (8 tensores), es un int8 afino al estilo de MLX: codigos `uint8` con escala y sesgo `F16` por grupo de 128, segun `w = q*scale + bias`.

No se documentan en la ficha disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable no esta en el entrenamiento, sino en el empaquetado: el artefacto incluye la cabeza de propuesta de 131.072 filas que habilita la decodificacion especulativa MTP con 3 borradores (`--spec mtp --draft-tokens 3 --lm-head-draft`), y prescinde del adaptador DFlash2. El artefacto v3 se verifico con una prueba de humo codiciosa en NInfer-all `master` sobre una RTX 5090: respuestas coherentes sin especulacion y con MTP de 3 borradores, y descripcion correcta de una imagen con grafico mediante `--vision`.

## Capacidades

- Generacion de texto y razonamiento conversacional en un modelo base de 27B.
- Procesamiento de imagen junto con texto (pipeline `image-text-to-text`), con soporte de la bandera `--vision`, verificado sobre una imagen con grafico.
- Decodificacion especulativa integrada mediante capa MTP y cabeza de propuesta de 131.072 filas, con 3 borradores.
- Servidor compatible con las APIs de OpenAI y Anthropic para despliegue sobre HTTP en el puerto 8080.
- Gestion automatica de la capacidad de KV cache (`--kv-capacity auto`) y tipos de KV cache reducidos (`--kv-dtype rk8v4`).
- Ventana de contexto ampliable hasta 196.608 tokens en tarjetas de 24 GB.
- Soporte de tool calling, agentes o multi-turno avanzado: no disponible en la informacion proporcionada.
- Capacidades multilingues concretas y modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con una sola RTX 4090 o RTX 5090: el fichero de 18,2 GB cabe en tarjetas de 24 GB y la configuracion recomendada permite una ventana de 196.608 tokens con KV cache cuantizada, lo que lo hace adecuado para prototipado sin GPU de centro de datos.
- Analisis de documentos tecnicos con imagenes: gracias al soporte de vision mediante `--vision`, permite describir graficos, diagramas y tablas extraidos de informes, como demuestra la prueba de humo con una imagen de grafico.
- Servidor interno de chat con API compatible OpenAI: el comando `ninfer-serve` expone `/v1` en el puerto 8080, de modo que aplicaciones existentes pueden apuntar a un endpoint local sin cambiar clientes.
- Generacion acelerada con especulacion: activando `--spec mtp --draft-tokens 3 --lm-head-draft` se aprovecha la cabeza MTP incluida en el fichero para reducir el coste por token en cargas de generacion larga.
- Experimentacion en investigacion sobre cuantizacion groupwise de 8 bits: el artefacto es una implementacion funcional de MXFP8 con grupos de 32 sobre un modelo de 27B, util como referencia para replicar el esquema en otros checkpoints.
- Evaluacion comparativa en GPUs de gama antigua (Pascal y Volta): la imagen `cuda12.9` de NInfer-all permite ejecutar el modelo en hardware que el NInfer upstream no soporta.
- Resumen de textos extensos: la ventana de 196.608 tokens posibilita procesar libros, informes o transcripciones largas en una sola peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es cualitativa: una prueba de humo codiciosa en NInfer-all `master` sobre una RTX 5090 con respuestas coherentes sin especulacion y con MTP de 3 borradores, ademas de la descripcion correcta de una imagen con grafico mediante `--vision`.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 18,2 GB; en una tarjeta de 24 GB funcionan modelos de contexto de 196.608 tokens con `--kv-capacity 196608 --kv-dtype rk8v4 --gdn-state-fp16`, segun la configuracion de lanzamiento publicada. El margen para KV cache en 24 GB es, por tanto, inferior a 6 GB.
- GPUs recomendadas: NVIDIA con arquitectura desde Pascal hasta Blackwell. Las etiquetas del repositorio citan RTX 3090, RTX 4090 y RTX 5090. No se mencionan A100 ni H100, aunque cumplen los requisitos de driver CUDA 13 o 12.9.
- Cabe en GPU de consumo: si, en las RTX 3090, 4090 y 5090 de 24 GB. Para contextos cortos de 16.384 o 32.768 tokens el margen de memoria es sensiblemente mayor.
- Requisitos de driver: la imagen Docker necesita driver de la rama CUDA 13 (580 o superior) y el NVIDIA Container Toolkit; las releases nativas para Linux y Windows solo requieren el driver. Para Pascal y Volta debe usarse la imagen `cuda12.9`.
- Opciones de despliegue: exclusivamente NInfer-all. Docker con `ghcr.io/iamwavecut/ninfer-all:cuda13.4`, CLI `ninfer` y servidor `ninfer-serve` compatibles OpenAI/Anthropic. No hay soporte en vLLM, llama.cpp, Ollama ni TGI, y NInfer upstream no lo soporta.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de tokens por segundo; la mejora de velocidad se deriva solo del uso de especulacion MTP con 3 borradores, sin numeros medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y runtime | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.8-27B-MXFP8-CRACK-NInfer-all | 27B (denominacion) | Hasta 196.608 tokens en 24 GB | `.ninfer` v3, solo NInfer-all | Apache 2.0 | Artefacto cuantizado con MXFP8 y MTP integrado |
| dealignai/Qwen3.8-27B-MXFP8-CRACK (base) | 27B | No disponible en la informacion | Checkpoint original en dos esquemas empacados de 8 bits | No disponible en la informacion | Origen de este artefacto; el autor indica que se despaqueto a BF16 para convertirlo |
| NInfer-all v2 del mismo modelo | 27B | No disponible | Dirigido a NInfer stock, solo compila para RTX 5090 | Apache 2.0 | Version anterior, sin la verificacion en NInfer-all |
| Otros modelos de 27B de la familia Qwen | 27B | No disponible | safetensors y cuantizaciones GGUF en la libreria original | No disponible en la informacion | No hay datos de benchmarks en la informacion proporcionada para comparar rendimiento |

No se han facilitado resultados de benchmarks que permitan comparar el rendimiento numerico con alternativas del mismo tamano. La comparativa disponible es, por tanto, estructural y de licencia.

## Limitaciones y advertencias

- Compatibilidad muy restringida: el artefacto solo funciona en NInfer-all, bifurcacion mantenida por el autor (iamwavecut). NInfer upstream no lo soporta y el release v2 solo compilaba para la RTX 5090.
- Requisitos de entorno estrictos: la imagen Docker exige driver CUDA 13 (580 o superior) y el NVIDIA Container Toolkit; en Pascal y Volta hay que recurrir a la imagen `cuda12.9`.
- El artefacto no incluye adaptador DFlash2, por lo que cualquier flujo que lo espere no funcionara.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; al ser un fine-tune comunitario sin evaluacion publicada, no hay estimacion de fiabilidad.
- Sesgos conocidos: no disponibles. El nombre del modelo base incluye el termino "CRACK", que sugiere una modificacion de restricciones de alineamiento; no se documenta el alcance de dichos cambios ni se ofrecen garantias de comportamiento seguro, por lo que se recomienda evaluacion propia antes de un uso en produccion.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera del idioma de entrenamiento del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y copia de la licencia, pero la licencia del modelo base no se aclara en la informacion disponible.
- Sostenibilidad del proyecto: el autor solicita patrocinio para costear el alquiler de GPUs, lo que introduce riesgo de continuidad en el mantenimiento de NInfer-all y de las releases.
- Adopcion marginal: el repositorio registra 146 descargas y 1 me gusta, sin comunidad amplia que haya validado la cuantizacion en otras configuraciones.
- Aspectos de la cuantizacion: los pesos se pasaron por BF16 antes de convertirlos al formato final, y no se documentan perdidas de calidad cuantitativas respecto al checkpoint original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer-all
- Modelo base: https://huggingface.co/dealignai/Qwen3.8-27B-MXFP8-CRACK
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker de NInfer-all: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (y `cuda12.9` para Pascal y Volta)
- NInfer upstream: https://github.com/Neroued/ninfer
- Fichero de lanzamiento para 24 GB con 196.608 tokens: https://github.com/iamwavecut/ninfer-all/blob/master/configs/qwen3.8-27b-crack.ini
- Contacto del autor para patrocinio: https://selit.ski/#contact
