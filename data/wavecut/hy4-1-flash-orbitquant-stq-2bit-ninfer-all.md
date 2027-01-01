# WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all

## Resumen

Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all es una version cuantizada del modelo multimodal Hy4.1-flash de Tencent, distribuida por el usuario WaveCut en Hugging Face. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de vision, empaquetado en el formato propietario `.ninfer` para su uso exclusivo con el motor de inferencia NInfer-all. Combina pesos cuantizados en 2 bits (STQ con entradas rotadas a INT8) en los expertos enrutados con pesos en IQ4_NL para el resto de componentes, e integra el codificador de imagenes BF16, el proyector y un modelo borrador DFly2.1 para decodificacion especulativa.

El modelo resuelve el problema de ejecutar un modelo multimodal de gran tamano en GPU de consumo (24 GB de VRAM) y memoria anfitriona, reduciendo los expertos enrutados a una media de 2 bits por peso. La cuantizacion se realizo mediante OrbitQuant sobre 26 imagenes de calibracion, con una tabla Engram IQ4_NL obligatoria almacenada en SSD. El repositorio ocupa 127,2 GB y requiere dos ficheros: el modelo con vision y DFly2.1 (43,07 GiB) y la tabla Engram (33,19 GiB), para una descarga total de 81,9 GB.

Es relevante ahora porque demuestra la viabilidad de inferencia multimodal de un MoE de gran escala en hardware modesto mediante tecnicas combinadas de cuantizacion extrema y decodificacion especulativa, aunque atado a un runtime especifico y a una licencia restrictiva de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision, transformer multimodal; modelo base Hy4.1-flash |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | configurable; 4096 tokens en el ejemplo de ejecucion (maximo real no disponible) |
| Tipos de cuantizacion | 2 bits en expertos enrutados (OrbitQuant STQ con entradas INT8 rotadas), resto IQ4_NL, vision BF16 en origen con pesos STQ 4 bits |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all) |

## Arquitectura y entrenamiento

Hy4.1-flash es un modelo MoE multimodal de Tencent que acepta imagenes y texto. Esta version cuantizada preserva esa arquitectura: los expertos enrutados promedian 2 bits por peso mediante OrbitQuant STQ, mientras que los pesos de texto restantes y la tabla Engram IQ4_NL provienen del GGUF IQ2_M de Xylolabs. El componente de vision incluye codificador y proyector BF16 (289 MiB adicionales) cuantizados a 4 bits STQ con entradas INT8 rotadas, calibrados con 26 imagenes.

La inferencia incorpora decodificacion especulativa mediante DFly2.1, un modelo borrador incluido en el mismo fichero `.ninfer`. El motor NInfer-all admite colocacion hibrida de expertos (residencia en host) y vision superpuesta (overlay) o residente en GPU. La verificacion del borrador puede alterar el redondeo y las palabras generadas. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto e imagen-texto (pipeline `image-text-to-text`).
- Entrada de imagenes mediante data URL PNG en item `image_url` de la API de chat completions.
- Decodificacion especulativa con DFly2.1 integrada (desactivable con `--spec none`).
- Uso de tabla Engram para n-gramas (obligatoria, en SSD).
- Soporte de vision opcional (activar o desactivar con `--vision`).
- Capacidades de razonamiento y agentes: no detalladas en la informacion disponible.
- Tool calling / function calling: no detallado en la informacion disponible.
- Multilenguaje: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto en la API de chat completions, permitiendo gestionar consultas con capturas de pantalla o fotografias de producto con contexto configurable.
- Analisis de documentos y graficos: el componente de vision (calibrado con imagenes de numeros y graficos) permite extraer informacion de tablas, diagramas y figuras enviadas como data URL PNG.
- Inferencia en estaciones de trabajo con GPU de consumo: gracias a la residencia de expertos en memoria anfitriona, se puede ejecutar en GPUs de 24 GB como la RTX 4090.
- Despliegue en contenedor reproducible: la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) facilita pipelines de despliegue estandarizados con NInfer-all.
- Servicio local de chat multimodal: el servidor integrado en `http://127.0.0.1:8080/` expone una interfaz web y API de chat completions, adecuada para prototipos y entornos aislados.
- Evaluacion de tecnicas de cuantizacion extrema: el modelo sirve como referencia para medir la calidad de OrbitQuant STQ a 2 bits frente a la version de 2,4 bits, con metricas de error cuadratico relativo publicadas por el autor.
- Aplicaciones con presupuesto de memoria ajustado: el uso de decodificacion especulativa (DFly2.1) reduce la latencia en generacion autoregresiva sin aumentar los pesos residentes.

## Benchmarks y rendimiento

El autor publica una tabla de error de calibracion de las matrices de vision cuantizadas (error cuadratico medio por imagen dividido por la norma al cuadrado de las filas de referencia, sobre 11 imagenes):

| Bits STQ por peso | Tamano de matriz (MB) | Error cuadratico relativo |
|---|---:|---:|
| 3 | 168,0 | 0,008927 |
| 3,5 | 195,9 | 0,004788 |
| 3,5 con proyector de 4 bits | 198,1 | 0,004622 |
| 4 sin calibracion | 22 (dato truncado) | no disponible |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: entorno a 24 GB en GPU NVIDIA, segun las instrucciones del autor; se recomienda una GPU de 24 GB con espacio adicional en memoria anfitriona para los expertos enrutados.
- GPU recomendadas: NVIDIA con CUDA (la imagen Docker `cuda13.4`; `cuda12.9` para Pascal y Volta).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, con residencia de expertos en host (`--expert-residency host`).
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-30.7 o superior (binarios Linux/Windows o Docker). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: descarga total de 81,9 GB (43,07 GiB modelo + 33,19 GiB tabla Engram); la tabla Engram debe residir en SSD.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all | no disponible | 4096 en ejemplo | si (BF16/STQ 4 bit) | tencent-hy-license | `.ninfer` / NInfer-all |
| Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all | no disponible | no disponible | si | tencent-hy-license | `.ninfer` / NInfer-all |
| Xylolabs/Hy4.1-flash-GGUF (IQ2_M) | no disponible | no disponible | parcial (vision BF16 GGUF) | no disponible | GGUF |

La version de 2,4 bits del mismo autor tiene una tabla Engram mas pequena y una descarga total menor, pero cada modelo requiere su propia tabla. El GGUF de Xylolabs es la fuente de los pesos de texto y de la tabla de vision, y es utilizable con runtimes compatibles con GGUF, a diferencia de la version `.ninfer`.

## Limitaciones y advertencias

- Bloqueo de runtime: solo funciona con NInfer-all 2026-12-30.7 o posterior; no es portable a vLLM, llama.cpp, Ollama o TGI.
- Requiere descargar y mantener la tabla Engram en SSD; cada variante del modelo necesita una tabla distinta.
- La licencia `tencent-hy-license` impone restricciones de uso comercial; debe revisarse el enlace LICENSE antes de produccion.
- La verificacion de la decodificacion especulativa (DFly2.1) puede modificar el redondeo y las palabras generadas; para reproducibilidad estricta, desactivar con `--spec none`.
- La cuantizacion a 2 bits en expertos enrutados puede degradar la calidad respecto al modelo original; los errores de calibracion de vision son entre 0,0046 y 0,0089 en error cuadratico relativo.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos e idiomas soportados no documentados.
- La configuracion de ejemplo limita el contexto a 4096 tokens y la concurrencia a 1.
- Dependencia de memoria anfitriona para los expertos: el rendimiento dependera del ancho de banda de la memoria del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all
- Modelo base Tencent: https://huggingface.co/tencent/Hy4.1-flash
- GGUF base Xylolabs: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF
- Vision GGUF BF16: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/mmproj-Hy4.1-flash-BF16.gguf
- Version 2,4 bits: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-30.7: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-30.7
- Guia Hy4-Flash: https://iamwavecut.github.io/ninfer-all/docs/hy4-flash.html#images
- Fichero de modelo: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all/blob/main/Hy4.1-flash-OrbitQuant-STQ-2bit-ninferall-v4.ninfer
- Tabla Engram: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2bit-NInfer-all/blob/main/Hy4.1-flash-Engram-IQ4_NL-ninferall-v4.ninfer
- Contacto del autor: https://selit.ski/#contact
