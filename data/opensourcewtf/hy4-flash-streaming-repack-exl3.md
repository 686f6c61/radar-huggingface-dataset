# OpensourceWTF/Hy4-Flash-streaming-repack-exl3

## Resumen

Hy4-flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el Tencent Hy Team, con 220B parametros totales (de los cuales 64B corresponden a tablas de lookup Engram) y aproximadamente 12B parametros activos por token. Incorpora una ventana de contexto de 1M tokens, un modelo borrador DFly2 de 0.85B parametros para decodificacion especulativa y un codificador de vision para imagenes.

Este repositorio concreto, publicado por el usuario OpensourceWTF, no contiene el modelo original sino tres repacks de las cuantizaciones EXL3 que turboderp realizo con su libreria exllamav3 para GPUs NVIDIA. Los repacks reorganizan los tensores en nuevos ficheros y decodifican tres grupos de tensores a fp16, manteniendo todos los valores de peso que usa exllamav3, para poder ejecutarse sobre mlx-serve en Apple Silicon con GPU de clase M5.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Hy4-flash y sus capacidades; por otro, advierte de que el artefacto publicado es un repack experimental de cuantizaciones de terceros, con plugins en revision y dependencias de pull requests no fusionadas, lo que lo hace inadecuado para produccion en su estado actual. El tamano del repositorio es de 167.5 GB y la licencia aplicable es la tencent-hy-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con tablas Engram, decodificacion especulativa DFly2 y codificador de vision |
| Parametros totales | 220B (64B en tablas de lookup Engram) |
| Parametros activos | Aproximadamente 12B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | EXL3 en tres variantes: sc_2.00bpw (2.14 bits), sc_2.50bpw (2.62 bits), sc_3.00bpw (3.14 bits); codebook MUL1 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hy-license (etiquetada como "other") |
| Formato de pesos | EXL3 repackado para mlx-serve (no safetensors estandar ni GGUF); fichero Engram aparte en safetensors (64.7 GB) |

## Arquitectura y entrenamiento

Hy4-flash es un transformer de mezcla de expertos con 220B parametros totales y unos 12B activos por token. Una parte sustancial de sus parametros (64B) reside en tablas de lookup Engram, un mecanismo de memoria asociativa que se materializa en un fichero separado de 64.7 GB (`ngram_embedding.safetensors`). El modelo incluye ademas DFly2, un modelo borrador de 0.85B parametros para decodificacion especulativa, y un codificador de vision que le permite procesar imagenes.

Los detalles sobre volumen de tokens de entrenamiento, composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. Las cuantizaciones EXL3 fueron producidas por turboderp con exllamav3; la serie "SC" (self-calibrated) asigna bits por peso de forma distinta segun capa y tipo de tensor: los expertos enrutados usan tasas K2, K2.5 o K3 segun la variante, mientras que atencion, pesos latentes, expertos compartidos e indexer usan K6 o K7. Los repacks de OpensourceWTF no recuantizan: reorganizan tensores y decodifican tres grupos a fp16 conservando los valores de peso de exllamav3.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think) activable.
- Procesamiento de imagenes mediante codificador de vision integrado.
- Generacion de codigo, con evaluaciones de codigo reportadas en la variante sc_2.00bpw.
- Decodificacion especulativa mediante el modelo borrador DFly2 para acelerar la inferencia.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Generacion de escenas voxel a partir de prompts fijos, segun la demostracion en video incluida en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo y responder preguntas sobre ellos sin fragmentacion.
- Analisis de imagenes combinado con texto: el codificador de vision permite describir, clasificar o extraer informacion de imagenes dentro de un flujo conversacional.
- Asistencia a la programacion: las evaluaciones de codigo de la variante sc_2.00bpw y el modo de pensamiento lo hacen util para generacion y revision de codigo en entornos de desarrollo.
- Generacion de contenido 3D o escenas voxel: la demostracion de la model card muestra su uso para producir escenas voxel a partir de prompts, aplicable a prototipado creativo.
- Experimentacion en Apple Silicon: los repacks permiten probar un MoE de 220B en Macs con GPU M5 y 128 GB de memoria unificada mediante mlx-serve, algo imposible con los pesos originales en ese hardware.
- Investigacion sobre cuantizacion extrema: las tres variantes (2.14, 2.62 y 3.14 bits por peso) permiten estudiar la degradacion de calidad frente al modelo original en un rango de compresion muy agresivo.
- Despliegue en GPUs NVIDIA: usando los pesos originales de turboderp con exllamav3, el modelo puede servir cargas de trabajo de contexto largo en infraestructura con GPU dedicada.

## Benchmarks y rendimiento

La model card indica que la variante sc_2.00bpw incluye resultados de velocidad, memoria, evaluaciones de codigo y calidad, pero los valores numericos concretos no se recogen en la informacion proporcionada. Para sc_2.50bpw y sc_3.00bpw, la velocidad y las evaluaciones estan marcadas como "in progress".

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 111.0 GB para sc_2.00bpw, 120.3 GB para sc_2.50bpw y 130.3 GB para sc_3.00bpw, en todos los casos incluyendo el fichero Engram de 64.7 GB.
- Hardware de referencia del repack: Apple M5 Max con 128 GB de memoria unificada. Los packs solo se ejecutan en Macs con GPU de clase M5.
- Para GPUs NVIDIA: los pesos EXL3 originales de turboderp se ejecutan con exllamav3; las mediciones del autor se realizaron en una GPU NVIDIA no especificada.
- GPU consumer: el modelo completo no cabe en GPUs consumer convencionales; solo es viable en configuraciones de memoria unificada de 128 GB o superior en Apple Silicon, o en GPUs profesionales con memoria suficiente para la variante elegida.
- Opciones de despliegue: mlx-serve con los plugins `hy4f` (modelo) y `turboexl3_hy4f` (pesos EXL3 sobre kernels Metal de turboexl3) para Apple Silicon; exllamav3 para NVIDIA. vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Perfiles de ejecucion: perfil por defecto y perfil "fast prefill" (con perdida, opcional, que altera la salida).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash (Tencent) | 220B | ~12B | 1M | tencent-hy-license | Pesos originales y cuantizaciones EXL3 de turboderp |
| Este repack (OpensourceWTF) | 220B | ~12B | 1M | tencent-hy-license | Solo Apple Silicon M5, plugins en revision |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El repositorio contiene repacks experimentales, no el modelo original: los plugins `hy4f` y `turboexl3_hy4f` estan en revision en CommunityServe/plugins y dependen de dos pull requests abiertos en mlx-serve (#1332 y #1344) que aun no se han fusionado.
- Hasta que se fusionen esos cambios, es necesario compilar mlx-serve desde un commit concreto; no hay garantia de estabilidad ni de soporte.
- Los packs solo funcionan en Macs con GPU de clase M5; no son portables a otra arquitectura.
- El perfil "fast prefill" es con perdida y altera la salida del modelo; debe activarse de forma consciente.
- El fichero Engram (`ngram_embedding.safetensors`, 64.7 GB) no esta incluido en ninguna rama y debe descargarse por separado del repositorio de turboderp.
- Solo la variante sc_2.00bpw tiene resultados completos de velocidad y calidad; las otras dos estan pendientes.
- La cuantizacion a 2-3 bits por peso puede degradar la calidad frente al modelo original; no se han publicado metricas comparativas completas.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- La licencia tencent-hy-license impone condiciones especificas para uso comercial; es necesario revisar el fichero LICENSE antes de cualquier despliegue productivo.
- El modelo base incluye vision y modo de pensamiento, pero el repack no documenta si todas las capacidades se conservan intactas tras la conversion.

## Enlaces

- Repositorio del repack: https://huggingface.co/OpensourceWTF/Hy4-Flash-streaming-repack-exl3
- Modelo base original: https://huggingface.co/tencent/Hy4-flash
- Cuantizaciones EXL3 de turboderp: https://huggingface.co/turboderp/Hy4-flash-exl3
- Libreria exllamav3: https://github.com/turboderp-org/exllamav3
- Servidor mlx-serve: https://github.com/ddalcu/mlx-serve
- Kernels turboexl3: https://github.com/davidtai/turboexl3
- Repositorio de plugins: https://github.com/CommunityServe/plugins
- Pull request del plugin turboexl3_hy4f: https://github.com/CommunityServe/plugins/pull/58
- Pull request del plugin hy4f: https://github.com/CommunityServe/plugins/pull/59
- Pull request mlx-serve #1332: https://github.com/ddalcu/mlx-serve/pull/1332
- Pull request mlx-serve #1344: https://github.com/ddalcu/mlx-serve/pull/1344
