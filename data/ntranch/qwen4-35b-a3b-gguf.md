# NTRanch/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, publicado bajo licencia Apache 2.0. Con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, esta disenado para ofrecer un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada imagen y texto.

El repositorio NTRanch/Qwen4-35B-A3B-GGUF no es un modelo original, sino un espejo (mirror) de cuantizaciones GGUF producidas por Unsloth a partir de Qwen/Qwen4-35B-A3B. Su relevancia practica es limitada: el conjunto UD-Q4_K_M esta incompleto (falta el segundo shard) y el otro fichero disponible es una cuantizacion Q8_0 con extension de fichero no estandar (`.gguf_file`), lo que complica su carga directa en runtimes habituales.

La ficha siguiente describe el modelo base Qwen4-35B-A3B a partir de los datos disponibles, senalando explicitamente los campos no confirmados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (fichero `engram`) y UD-Q4_K_M (incompleto en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base, presumiblemente; no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamano equivalente. El tag `qwen4_moe` y el pipeline `image-text-to-text` confirman la familia y el caracter multimodal de entrada, aunque no se dispone de detalles sobre numero de capas, numero de expertos, mecanismo de atencion ni estrategia de enrutamiento.

No se ha proporcionado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO u otras tecnicas de alineacion. Tampoco hay datos sobre innovaciones especificas como decodificacion especulativa o atencion lineal. Las cuantizaciones GGUF de este repositorio fueron generadas por Unsloth a partir del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, segun la familia Qwen4.
- Procesamiento multimodal de entrada imagen y texto (pipeline `image-text-to-text`).
- Capacidad de codigo y matematicas: esperable en la familia, pero no confirmada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de gran capacidad: la cuantizacion Q8_0 (21,7 GB) permite ejecutar el modelo en una unica GPU de 24-32 GB, util para prototipado y evaluacion interna.
- Evaluacion comparativa de cuantizaciones: sirve para medir la perdida de calidad de Q8_0 frente a UD-Q4_K_M en tareas de generacion y razonamiento, siempre que se complete el conjunto de shards.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios combinados con instrucciones textuales.
- Asistencia en tareas de codigo en local: un MoE con 3B activos reduce el coste por token y facilita iteraciones rapidas en entornos sin conexion.
- Investigacion sobre eficiencia de MoE: permite estudiar el comportamiento de un modelo con alta relacion parametros totales/activos en tareas de distinta complejidad.
- Base para fine-tuning o destilacion: al estar en Apache 2.0, puede servir como punto de partida para adaptaciones internas, aunque el formato GGUF no es el ideal para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere aproximadamente 22 GB solo para pesos, mas overhead de contexto y cache KV; UD-Q4_K_M completo rondaria los 35 GB en total (23,7 GB el primer shard y 11,5 GB el segundo).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para Q8_0 con contexto amplio; RTX 4090 (24 GB) es ajustada para Q8_0 y holgada para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q8_0 a contexto corto, y con mas margen usando Q4_K_M completo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runtimes GGUF; vLLM y TGI requieren formato safetensors, no disponible en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B | 3B | no disponible | Apache 2.0 | MoE multimodal de entrada |
| Qwen3-30B-A3B | 30B | 3B | 128K (segun familia Qwen3) | Apache 2.0 | Generacion anterior, referencia de eficiencia MoE |
| Mixtral 8x7B | 46,7B | 12,9B | 32K | Apache 2.0 | MoE denso en activacion, mas costoso por token |
| Llama 3.1 8B | 8B | 8B | 128K | Llama Community License | Denso, menor capacidad pero mas simple de desplegar |

Los datos de contexto de Qwen3-30B-A3B y Mixtral se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento verificadas para Qwen4-35B-A3B.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial: los pesos fueron descargados de Unsloth y verificados por hash, pero no proceden directamente del autor original.
- El conjunto UD-Q4_K_M esta incompleto: falta el segundo shard, por lo que no puede cargarse como modelo funcional.
- El fichero Q8_0 usa la extension `.gguf_file`, no estandar; puede requerir renombrado a `.gguf` para cargarse en llama.cpp u Ollama.
- El modelo nunca se ha cargado en el entorno del espejo, segun la propia model card; no hay validacion funcional publicada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas y contexto no confirmados; no se debe asumir soporte multilingue amplio ni ventanas largas sin verificacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen/Qwen4-35B-A3B por si impone condiciones adicionales.
- Para produccion se recomienda usar los pesos oficiales en safetensors y cuantizaciones completas de repositorios verificados.

## Enlaces

- Repositorio del espejo: https://huggingface.co/NTRanch/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones upstream de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Commit de referencia upstream: `252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c`
