# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, desarrollado por Qwen y publicado en Hugging Face. Este repositorio concreto, `WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3`, es un artefacto del autor WaveCut dirigido al motor de inferencia NInfer-all (un fork de NInfer), construido a partir de la cuantizacion dinamica UD-IQ1_S de Unsloth. Incorpora el tower de vision y el bloque MTP (multi-token prediction) para decodificacion especulativa.

El modelo esta pensado para ejecutarse en GPU de gama alta de consumo y profesional, como RTX 3090 o RTX A6000, gracias a su reducido numero de parametros activos (unos 3B) y a cuantizaciones agresivas de 1-2 bits por peso en los expertos enrutados. Es relevante ahora porque demuestra que modelos MoE de 35B con vision integrada pueden desplegarse en memoria de 24-48 GB mediante cuantizacion mixta, aunque con la contrapartida de depender de un motor de inferencia muy especifico.

Es importante subrayar que este artefacto **solo funciona en NInfer-all**, el fork `iamwavecut/ninfer-all` en rama `master`. Las versiones estandar de NInfer rechazan el archivo porque la familia de modelos Qwen4 y los formatos `gguf_*` solo existen en el fork. El repo ocupa 10,9 GB e incluye pesos del tower de vision, el bloque MTP y su cabeza de propuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 Gated DeltaNet y 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 expertos activos + 1 compartido; tower de vision; bloque MTP |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16 y FP32 (segun componente); hyper-connection matrices Q4_K re-cuantizadas a Q8_0 |
| Idiomas soportados | no disponible (el ranking corpus incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer (basado en GGUF) + `mmproj-BF16.gguf` para vision |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 40 capas: 30 capas Gated DeltaNet (atencion lineal recurrente) y 10 capas de atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido. La arquitectura incluye un embedding de n-gramas con hashing, una torre de vision y un bloque MTP (multi-token prediction) con su cabeza de propuesta, que se usa para decodificacion especulativa. Los routers se almacenan en BF16 y las proyecciones de hiper-conexion en Q8_0.

El artefacto preserva los bloques de cuantizacion GGML del GGUF de Unsloth byte a byte, con la excepcion de las matrices de hiper-conexion que el GGUF almacena como Q4_K y que aqui se re-cuantizan a Q8_0. La cabeza de propuesta incluye 131.072 filas de la cabeza de salida en sus bloques Q4_K, que representan los tokens mas frecuentes en el corpus de ranking del repositorio. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento sobre arquitectura MoE con ~3B de parametros activos.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`): el repo incluye el tower de vision en BF16 (0,9 GB) con preprocesadores de imagen y video.
- Decodificacion especulativa mediante bloque MTP y cabeza de propuesta.
- Generacion de codigo y matematicas: no se detalla por parte del autor, pero es esperable en un modelo de la familia Qwen4; no disponible como capacidad verificada.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el corpus de ranking menciona tokens rusos frecuentes.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- **Inferencia local en GPU de consumo de gama alta:** el modelo esta disenado para RTX 3090 (24 GB) y RTX A6000 (48 GB); con cuantizacion IQ1_S/IQ2 en los expertos cabe en 24-48 GB, permitiendo ejecutar un MoE de 35B en hardware de escritorio o workstation.
- **Procesamiento de imagen y texto en local:** al incluir el tower de vision en BF16 (0,9 GB) y el pipeline `image-text-to-text`, puede usarse para tareas de descripcion de imagenes, analisis de capturas o extraccion de informacion de documentos con un unico modelo en local.
- **Decodificacion especulativa con MTP:** el bloque MTP con su cabeza de propuesta permite acelerar la generacion mediante borradores de varios tokens, util en tareas de generacion de codigo o texto largo donde el throughput importa.
- **Despliegue en servidores con contenedores Docker:** el autor publica imagenes `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta), lo que facilita desplegar el modelo en entornos gestionados con GPU.
- **Investigacion de cuantizacion mixta de MoE:** el repo documenta la asignacion de tipos GGML por tensor y proyeccion, util para estudiar el impacto de cuantizaciones de 1-2 bits en expertos enrutados frente a componentes en Q8_0/BF16.
- **Evaluacion de modelos con vision en hardware limitado:** combina un MoE de 35B y vision en un tamano de repo de 10,9 GB, escenario aplicable para pruebas de concepto con presupuesto de VRAM restringido.
- **Generacion asistida con cache de contexto en disco:** el artefacto menciona un cache de contexto en disco y un perfil de expertos del motor, asi que puede emplearse en sesiones de inferencia repetidas aprovechando esas optimizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada:** el repo pesa 10,9 GB en disco, pero la inferencia requiere cargar tambien activaciones, cache de contexto, routers en BF16, head y tower de vision en BF16 (0,9 GB). El autor menciona explicitamente RTX 3090 y RTX A6000 como hardware objetivo; no se publica una cifra exacta de VRAM necesaria.
- **GPU recomendadas:** RTX 3090 (24 GB) y RTX A6000 (48 GB), segun los tags del repositorio.
- **Compatibilidad con GPU de consumo:** si, cabe en RTX 3090 (24 GB) segun el autor; para Pascal y Volta hay una imagen `cuda12.9`.
- **Opciones de despliegue:** exclusivamente NInfer-all (rama `master` del fork `iamwavecut/ninfer-all`), desde binarios de sus releases o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9`). Stock NInfer rechaza el archivo. No disponible para vLLM, llama.cpp, Ollama o TGI.
- **Version minima del motor:** commit `e626020593` de NInfer-all o posterior.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Motor soportado |
|---|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 | 35B | ~3B | no disponible | Si (tower BF16) | Apache 2.0 | Solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | ~3B | no disponible | Si (mmproj-BF16.gguf) | Apache 2.0 | llama.cpp y otros motores GGUF |
| Qwen/Qwen4-35B-A3B | 35B | ~3B | no disponible | Si | Apache 2.0 | vLLM, SGLang y otros segun el modelo base |
| Modelos MoE comparables de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal del artefacto frente a `unsloth/Qwen4-35B-A3B-GGUF` y `Qwen/Qwen4-35B-A3B` es el motor: este repo esta pensado unica y exclusivamente para NInfer-all, mientras que las variantes base pueden ejecutarse en stacks mas estandar.

## Limitaciones y advertencias

- **Dependencia total de NInfer-all:** stock NInfer rechaza el archivo; si el fork no se mantiene (el autor pide patrocinadores para sufragar las GPU), el artefacto puede quedar inutilizable.
- **Cuantizacion muy agresiva:** los expertos enrutados estan en IQ1_S/IQ1_M/IQ2_XXS/IQ2_XS, por debajo de 2 bits por peso en muchas capas, lo que implica perdida de calidad verificable frente a la version BF16 original.
- **Riesgo de alucinacion:** inherente a un MoE de 35B con ~3B activos en representaciones de baja precision; no hay evaluaciones publicadas que lo cuantifiquen.
- **Idiomas no declarados:** la ficha no especifica cobertura multilingue; el corpus de ranking menciona tokens rusos, pero no hay garantia de rendimiento en castellano.
- **Re-descarga obligatoria:** el bloque MTP se actualizo el 7 de diciembre de 2026; las descargas anteriores tienen la version antigua y ademas invalidan caches de contexto y perfiles de expertos guardados con el artefacto previo.
- **Contexto no documentado:** no se publica la longitud de contexto, dato critico para planificar el uso en produccion.
- **Licencia Apache 2.0:** permite uso comercial, pero el modelo base hereda las condiciones de Qwen4-35B-A3B; conviene revisar la model card original por si existen terminos adicionales.
- **No soportado en ecosistema GGUF estandar:** aunque la representacion interna son bloques GGML, no es directamente cargable por llama.cpp u Ollama, lo que limita las opciones de portabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit minimo del motor: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP actualizado de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto para patrocinio: https://selit.ski/#contact
