# SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE

## Resumen

Muse-Glimmer-30B-ExecuTorch-PTE es un repositorio de checkpoints exportados con ExecuTorch del modelo base Muse-Glimmer-30B, publicado por el usuario SocialLocalMobile. No se trata de un modelo entrenado desde cero, sino de una coleccion de exportaciones en formato PTE (y ficheros auxiliares PTD y POS) preparadas para ejecucion local en Apple Silicon (MLX/Metal) y NVIDIA (CUDA 13.2), con soporte de entrada de texto o texto mas imagen.

El repositorio organiza los checkpoints en funcion del backend, el tipo de entrada, el modo de decodificacion (Solo, DFlash o DFlash2) y el perfil de cuantizacion (17G, equivalente a Q4_K_M, o Dynamic, equivalente a Q4_K_XL). Todos los checkpoints declaran una longitud maxima de contexto de 131.072 tokens (131.056 en las variantes CUDA con DFlash2, que reservan un bloque de borrador de 16 tokens).

Su relevancia actual radica en que ofrece una via practica de despliegue de un modelo de 30.000 millones de parametros en hardware de consumo y estaciones de trabajo, con decodificacion especulativa integrada y cache KV fuera del grafo, lo que permite reducir el contexto de sesion sin reexportar el checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base Muse-Glimmer-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (131.056 en variantes CUDA con DFlash2) |
| Tipos de cuantizacion | KQuant-17GB-Q4_K_M (perfil "17G") y KQuant-Dynamic-Q4_K_XL (perfil "Dynamic") |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch PTE, con ficheros auxiliares PTD (blob CUDA AOTI) y POS (pos_embed.bin, necesario para imagenes) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-30B (no se especifica si es un transformer denso, MoE o hibrido). Lo que si se documenta es la capa de exportacion: los checkpoints se generan con ExecuTorch y emplean cache KV fuera del grafo, de modo que el runtime gestiona la cache y un contexto de sesion menor no exige reexportar el modelo.

En cuanto al entrenamiento, no hay datos sobre numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable del repositorio es la decodificacion especulativa: las variantes DFlash incorporan un borrador original y las DFlash2 incorporan un borrador Q4_K_M procedente del repositorio DFlash2 GGUF. En CUDA, las variantes DFlash2 reservan 16 tokens del contexto de 131.072 para el bloque de borrador, quedando 131.056 tokens por sesion. Las exportaciones Metal usan activaciones FP16 y las de CUDA usan BF16.

## Capacidades

- Generacion de texto y procesamiento de imagen: el pipeline declarado es image-text-to-text; las exportaciones "text + image" aceptan un PNG o JPEG por conversacion.
- Decodificacion especulativa: modos Solo (sin borrador), DFlash y DFlash2 con distintos numeros de propuestas (se probaron 3, 7 y 15).
- Tool calling: validado en las exportaciones CUDA text-only, que cubrieron llamadas a herramientas.
- Concurrencia: validacion con ocho peticiones cortas concurrentes en CUDA y cuatro sesiones concurrentes en Metal.
- Cache de prefijo entre sesiones: probada en las exportaciones de imagen en Metal.
- Anchos de lote: validados en CUDA para anchos estaticos de 1 a 64 (potencias de dos) y anchos dinamicos de 65 y 512.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Asistente multimodal local en estaciones de trabajo: las exportaciones text + image permiten procesar una imagen y una pregunta en la misma conversacion, con contexto de hasta 131.056 tokens, adecuado para analisis de documentos escaneados o capturas.
- Despliegue en Apple Silicon: las variantes Metal con DFlash2 y 4 sesiones concurrentes validas en M2 Ultra sirven para prototipos y aplicaciones de escritorio con inferencia local sin GPU dedicada.
- Servicio de inferencia en GPU de clase A100: las exportaciones CUDA text-only, validadas en una GPU SM80 de 80 GiB con BF16, permiten servir peticiones concurrentes con tool calling en un entorno Linux con CUDA 13.2.
- Pipelines de agentes con llamadas a herramientas: el soporte validado de tool calling y la decodificacion especulativa reducen la latencia en flujos multi-paso donde el modelo alterna razonamiento y ejecucion de funciones.
- Generacion de codigo asistida con contexto largo: con 131.072 tokens de contexto se pueden incluir repositorios o ficheros extensos en el prompt, y la decodificacion especulativa acelera la generacion de secuencias largas.
- Procesamiento por lotes de alta concurrencia: los anchos de lote validados (hasta 512 dinamico) y las ocho peticiones concurrentes permiten clasificacion o extraccion de informacion sobre volumenes moderados de texto.
- Evaluacion comparativa de decodificacion especulativa: los tres modos de decodificacion (Solo, DFlash, DFlash2) permiten medir el compromiso entre tamano de descarga y velocidad de generacion en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta validaciones de compatibilidad (concurrencia, tool calling, anchos de lote, propuestas de borrador), sin cifras de rendimiento como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no se proporcionan estimaciones de RAM ni VRAM; los tamanos indicados (17,93 GB a 23,94 GB) son el total de descarga de los ficheros de runtime, no requisitos de memoria.
- GPU recomendadas: GPU SM80 de clase A100 con 80 GiB para las exportaciones CUDA (validadas en ese hardware); Apple Silicon M2 Ultra para las exportaciones Metal.
- Compatibilidad con consumer GPU: no verificada para RTX 5090 segun la model card; no hay datos de otras GPU de consumo.
- Opciones de despliegue: runtime de ExecuTorch con el paquete muse-glimmer (repositorio GitHub mergennachin/muse-glimmer); las exportaciones CUDA requieren CUDA 13.2 y un worker compatible para DFlash2; las exportaciones Metal usan MLX/Metal.
- Ficheros por variante: PTE en todos los casos; PTD adicional en CUDA; POS (pos_embed.bin) adicional cuando hay entrada de imagen. El tokenizer se descarga por separado si se usa un worker independiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-ExecuTorch-PTE | 30B | 131.072 | PTE (ExecuTorch) | Apache 2.0 | Exportaciones para Metal y CUDA con decodificacion especulativa |
| Muse-Glimmer-30B (base) | 30B | no disponible | no disponible | Apache 2.0 | Modelo original de meta-models |
| Muse-Glimmer-30B-GGUF | 30B | no disponible | GGUF | Apache 2.0 | GGUF de destino usado por estas exportaciones |
| Muse-Glimmer-30B-DFlash2-GGUF | 30B | no disponible | GGUF | no disponible | Borrador Q4_K_M para DFlash2 |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otros desarrolladores.

## Limitaciones y advertencias

- No es un modelo entrenado, sino un repositorio de exportaciones: la calidad depende del modelo base Muse-Glimmer-30B y de la cuantizacion Q4_K_M o Q4_K_XL aplicada.
- Las exportaciones CUDA text + image de 17G DFlash2 solo tienen comprobaciones de ensamblado de sidecars, no inferencia de imagen de extremo a extremo; los resultados text-only no garantizan el funcionamiento de esa variante.
- Las pruebas en Metal se hicieron con contexto de sesion de 4.096 tokens, no con el contexto completo de 131.072.
- La compatibilidad con RTX 5090 no esta verificada.
- DFlash2 requiere un worker compatible y reserva 16 tokens de contexto en CUDA.
- Cada exportacion acepta como maximo una imagen PNG o JPEG por conversacion.
- El repositorio ocupa 287,7 GB en total; hay que descargar solo el directorio de la variante elegida.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE
- Licencia: https://huggingface.co/SocialLocalMobile/Muse-Glimmer-30B-ExecuTorch-PTE/blob/main/LICENSE
- Paquete muse-glimmer (GitHub): https://github.com/mergennachin/muse-glimmer#readme
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- GGUF de destino: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Repositorio DFlash2 GGUF: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2-GGUF
