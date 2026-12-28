# WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all

## Resumen

Muse Glimmer 1.5 30B OrbitQuant STQ 4 bits es una cuantizacion de un solo archivo (formato propietario `.ninfer`, 17,1 GB) del modelo multimodal Muse Glimmer 1.5 30B de Meta, publicada por el usuario WaveCut. El modelo base procesa texto, imagenes y video, y esta version incluye en el mismo archivo el modelo de texto cuantizado, el vision tower y un modelo borrador DFlash2 para decodificacion especulativa.

La cuantizacion se ha realizado directamente desde los pesos BF16 originales de Meta, no desde otra cuantizacion previa, con el cuantizador OrbitQuant y el formato de pesos con codificacion trellis STQ del proyecto sushi. El modelo de texto ocupa 14,3 GB y el conjunto completo requiere unos 18,6 GiB de VRAM con imagenes y borrador a 65.536 tokens de contexto, lo que lo situa en el rango de una GPU de 24 GB.

Su relevancia es practica: ofrece una alternativa de 4 bits orientada a maxima fidelidad respecto al original (KL 0,029, frente a 0,043 de Unsloth UD-Q4_K_XL y 0,011 de la version 4 bits de Meta, ambas mas pesadas) con soporte de decodificacion especulativa integrado. Su principal restriccion es que solo funciona con el runtime NInfer-all.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible para el modelo base; el paquete integra modelo de texto, vision tower y borrador DFlash2 para decodificacion especulativa |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible para el modelo base |
| Longitud de contexto | 65.536 tokens (configuracion documentada de ejecucion) |
| Tipos de cuantizacion | 4 bits de media por peso (OrbitQuant + STQ, trellis-coded); precision mixta; el modelo de texto ocupa 14,3 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (un unico archivo de 15,92 GiB; el repo ocupa 17,1 GB) |

Datos adicionales del paquete: modelo base `meta-models/Muse-Glimmer-1.5-30B`, pipeline `image-text-to-text`, libreria `ninfer`, tags `ninfer-all`, `orbitquant`, `stq`, `speculative-decoding`, `mixed-precision`, `dflash2`, `cuda`. Descargas y likes registrados: 0.

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo base Muse Glimmer 1.5 30B (tipo de transformer, numero de capas, atencion, datos de entrenamiento, tokens vistos, composicion del dataset o si hubo RLHF/DPO). La model card del paquete cuantizado no detalla nada de esto.

Lo que si documenta la model card es la arquitectura de la distribucion cuantizada:

- Cuantizacion mixta a 4 bits de media por peso aplicada a tres componentes: el modelo de texto, el vision tower y el borrador DFlash2 (modelo draft de la release original para decodificacion especulativa).
- Todos los componentes se generaron a partir de los pesos BF16 de Meta, no a partir de otra cuantizacion, lo que evita la acumulacion de error de cuantizaciones encadenadas.
- Formato de pesos STQ, con codificacion trellis, del proyecto sushi; el cuantizador empleado es OrbitQuant.
- Metricas declaradas: KL 0,029 frente al modelo original, medida sobre respuestas generadas por el propio modelo. Segun el autor, es la cuantizacion mas fiel de las que comparo frente a la version 4 bits oficial de Meta (KL 0,011, 2,1 GB mas) y frente a Unsloth UD-Q4_K_XL (KL 0,043, 1,4 GB mas).
- Variante complementaria de 3,3 bits para GPU de 16 GB: 2,6 GB menos, con el triple de error de cuantizacion.
- El servidor expone el parametro `reasoning_effort`, lo que sugiere soporte de control de esfuerzo de razonamiento, aunque el modelo base no describe formato de etiquetas think en la informacion disponible.

## Capacidades

- Procesamiento multimodal: lectura de texto, imagenes y video (pipeline `image-text-to-text` y flag `--vision` en el servidor).
- Generacion de texto y respuestas conversacionales mediante API compatible con `/v1/chat/completions`.
- Decodificacion especulativa activable mediante el borrador DFlash2 incluido en el mismo archivo, sin descargar un modelo draft aparte.
- Ajuste del esfuerzo de razonamiento mediante el campo `reasoning_effort` (valores documentados: al menos `low`); no se documenta un modo thinking explicito ni etiquetas think.
- Contexto de hasta 65.536 tokens.
- Servidor HTTP local en el puerto 8080 con interfaz web incluida en NInfer-all.
- Soporte de tool calling / function calling: no disponible en la documentacion del paquete (la API es de chat completions, pero no se detalla el soporte de herramientas).
- Capacidades de agentes, multi-step reasoning o audio: no disponibles en la informacion del paquete.

## Casos de uso

- Analisis de imagenes en un portatil o torre con GPU de 24 GB: el paquete completo con vision y borrador cabe en ~18,6 GiB a 65.536 tokens, por lo que permite documentar capturas, diagramas o fotografias sin cloud.
- Preguntas y respuestas sobre video en un servidor modesto: el modelo acepta video y el contexto de 65.536 tokens cubre secuencias largas de frames con transcripcion asociada.
- Extraccion de informacion de documentos escaneados: combinacion de vision tower y contexto amplio para leer formularios o facturas y devolver campos estructurados via API local.
- Asistente de soporte con imagen adjunta: servidor OpenAI-compatible embebido en infraestructura propia para conversaciones multi-turno con capturas del usuario.
- Evaluacion y prototipado en investigacion: cuantizacion de 4 bits mas fiel que otras alternativas (KL 0,029) para comparar comportamiento del 30B original antes de desplegar en produccion.
- Generacion acelerada de respuestas con decodificacion especulativa: el borrador DFlash2 incluido reduce el coste por token en aplicaciones interactivas donde la latencia importa.
- Despliegue en contenedor con CUDA 13.4 (o 12.9 para Pascal y Volta): imagen Docker oficial para integrar el modelo en pipelines internos con NVIDIA Container Toolkit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Unico dato cuantitativo publicado por el autor: divergencia KL frente al modelo original de 0,029 para esta cuantizacion de 4 bits, medida sobre respuestas del propio modelo.

| Cuantizacion | KL frente al original | Peso del modelo de texto |
|---|---|---|
| Meta 4 bits (oficial) | 0,011 | 14,3 + 2,1 GB (mas pesada) |
| Este paquete OrbitQuant STQ 4 bits | 0,029 | 14,3 GB |
| Unsloth UD-Q4_K_XL | 0,043 | 14,3 + 1,4 GB (mas pesada) |
| Variante OrbitQuant STQ 3,3 bits | ~0,087 (triple de error) | 11,7 GB (2,6 GB menos) |

Nota: la comparativa de KL con Meta oficial y Unsloth la ofrece el autor; el detalle de como se calculo cada KL y los nueve modelos comparados no aparecen completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,6 GiB con vision y borrador DFlash2 a 65.536 tokens de contexto (aproximadamente 20 GB con buffers y overhead del servidor), segun el autor. El archivo completo ocupa 15,92 GiB en disco (17,1 GB el repo).
- GPU recomendada: tarjeta de 24 GB. Compatible con CUDA 13.4 (imagen Docker oficial) y CUDA 12.9 para GPUs Pascal y Volta.
- Alternativa para GPU de 16 GB: la version 3,3 bits del mismo autor (2,6 GB menos, triple de error de cuantizacion).
- GPU de 40/48/80 GB (A100, H100): funcionaria con holgura, pero no hay datos publicados de rendimiento a mayor precision.
- Consumidor: apto para RTX 4090 (24 GB) y equivalentes de 24 GB; no cabe comodamente en tarjetas de 16 GB en esta variante.
- Despliegue: exclusivamente NInfer-all (Linux y Windows, binarios `ninfer-serve` / `ninfer-serve.exe`), release posterior a 2026-12-27.17 o rama master; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal/Volta). No se documenta soporte para llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash2 esta pensada para mejorar el throughput, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Fidelidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este paquete (WaveCut, OrbitQuant STQ 4 bits) | 30B | 65.536 tokens | 4 bits, `.ninfer` (solo NInfer-all) | 0,029 | Apache 2.0 | Hugging Face |
| Muse Glimmer 1.5 30B 4 bits oficial (Meta) | 30B | no disponible | 4 bits, 2,1 GB mas pesado | 0,011 | no disponible | Hugging Face |
| Muse Glimmer 1.5 30B UD-Q4_K_XL (Unsloth) | 30B | no disponible | 4 bits, 1,4 GB mas pesado | 0,043 | no disponible | Hugging Face |
| Muse Glimmer 1.5 30B OrbitQuant STQ 3,3 bits (WaveCut) | 30B | 65.536 tokens | 3,3 bits, 2,6 GB menos | triple de error | Apache 2.0 | Hugging Face |

Los tres primeros son cuantizaciones del mismo modelo base; la diferencia clave es la fidelidad frente al original, el peso en disco y el runtime requerido. Para modelos comparables de otras familias no hay informacion en la documentacion disponible.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: el archivo `.ninfer` no es compatible con llama.cpp, vLLM, Ollama, TGI ni transformers. Es obligatoria una release posterior a 2026-12-27.17 (o compilar la rama master).
- Cuantizacion de 4 bits: introduce un error medible (KL 0,029) que puede afectar tareas sensibles a matices de baja probabilidad.
- El KL publicado por el autor es mayor que el de la version oficial de Meta (0,011), aunque con menos peso; el consenso de evaluacion independiente es inexistente.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de redactar; el proyecto NInfer-all depende de patrocinio del propio autor (financiacion incierta a largo plazo).
- Ausencia total de benchmarks publicados de calidad (MMLU, HumanEval, etc.) en el paquete.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- No se documenta tool calling ni modo thinking explicito; el unico control es `reasoning_effort`.
- Licencia Apache 2.0 declarada en el cuantizado; la licencia y condiciones del modelo base Meta Muse Glimmer deben consultarse antes de uso comercial.
- Requiere GPU de 24 GB para esta variante en configuracion completa con vision y borrador; con 16 GB hay que recurrir a la version 3,3 bits con mayor error.
- Riesgo de alucinacion habitual en modelos generativos; no se publican evaluaciones de robustez ni de sesgos.

## Enlaces

- [Paquete en Hugging Face](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all)
- [Archivo de pesos .ninfer](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-ninferall-v4.ninfer)
- [Modelo base Muse Glimmer 1.5 30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Variante de 3,3 bits](https://huggingface.co/WaveCut/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-3.3bit-NInfer-all)
- [Repositorio NInfer-all en GitHub](https://github.com/iamwavecut/ninfer-all)
- [Releases de NInfer-all](https://github.com/iamwavecut/ninfer-all/releases/latest)
- [Guia de Muse Glimmer en NInfer-all](https://iamwavecut.github.io/ninfer-all/docs/muse-glimmer.html#orbitquant-stq)
- [Repositorio OrbitQuant](https://github.com/iamwavecut/OrbitQuant)
- [Proyecto sushi (formato STQ)](https://github.com/beamivalice/sushi)
- [Contacto del autor (patrocinio)](https://selit.ski/#contact)
