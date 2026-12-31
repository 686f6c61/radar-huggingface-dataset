# WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all

## Resumen

Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all es una cuantización mixta de precisión del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario WaveCut. Se distribuye como un único archivo de 21,5 GB (20,02 GiB) en el formato propietario `.ninfer` del runtime NInfer-all, e incluye la torre de visión, el módulo MTP (multi-token prediction) y el modelo borrador DFlash2 para decodificación especulativa.

El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos (A3B), y esta versión mantiene la modalidad image-text-to-text: lee texto, imágenes y vídeo. La cuantización aplica 4,5 bits por peso de media en los expertos enrutados (rango de 2,5 a 5 bits según importancia) y 5 bits en el resto de matrices, con calibración sobre la versión BF16 de Qwen.

Su relevancia práctica es que comprime un MoE multimodal de 35B en un archivo que cabe en una RTX 4090 de 24 GB con 131.072 tokens de contexto, imágenes y borrador especulativo, a cambio de una pérdida de calidad muy cercana a la de cuantizaciones de referencia como UD-Q4_K_M de Unsloth.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con torre de visión y módulo MTP; cuantización trellis-coded STQ (OrbitQuant) |
| Parámetros totales | 35B (según el nombre del modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 131.072 tokens en RTX 4090 de 24 GB con imágenes y borrador; 262.144 tokens sin imágenes con `--kv-dtype int8` |
| Tipos de cuantización | Mixta de precisión: 4,5 bits de media en expertos enrutados (2,5 a 5 bits según importancia), 5 bits en el resto de matrices; formato STQ trellis-coded |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); archivo principal de 20,02 GiB más tabla n-gram de 38,15 GiB en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B de parámetros totales y 3B activos por token, orientado a tareas multimodales (texto, imagen y vídeo). Esta versión cuantizada conserva la torre de visión, el módulo MTP y añade un modelo borrador DFlash2 para decodificación especulativa, además de una tabla n-gram que el servidor NInfer-all lee a razón de 4 KiB por token para acelerar la generación.

La cuantización emplea el formato STQ del proyecto sushi, un esquema trellis-coded, aplicado con el cuantizador propio del autor, OrbitQuant, y calibrado sobre la versión BF16 publicada por Qwen. Según las mediciones del autor, el modelo de texto ocupa 20,2 GB sin la tabla n-gram y su fidelidad respecto al original es comparable a la de UD-Q4_K_M de Unsloth (23,1 GB): KL de 0,0331 frente a 0,0334, coincidencia de primera elección del 94,96 % frente al 95,04 % y aumento de pérdida de 0,0105 nats frente a 0,0096. No se detallan en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de texto, imagen y vídeo (pipeline image-text-to-text).
- Decodificación especulativa con modelo borrador DFlash2 y módulo MTP, orientada a reducir latencia en inferencia.
- Contexto largo: hasta 131.072 tokens en una GPU de 24 GB con imágenes, y hasta 262.144 tokens sin imágenes usando KV cache en int8.
- Cuantización mixta de precisión con asignación de bits por importancia del experto.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el autor no declara idiomas soportados.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Inferencia multimodal en una sola GPU de consumo: con 20,02 GiB de archivo principal, el modelo cabe en una RTX 4090 de 24 GB manteniendo la torre de visión en RAM y 131.072 tokens de contexto, lo que permite desplegar un MoE multimodal de 35B en hardware de escritorio.
- Análisis de documentos con imágenes y contexto largo: la combinación de ventana de 131.072 tokens y entrada de imagen permite procesar lotes de páginas escaneadas o capturas con texto asociado en una sola petición.
- Procesamiento de vídeo: el pipeline image-text-to-text y la torre de visión habilitan tareas de descripción, resumen o extracción de información sobre secuencias de vídeo.
- Servicio local de chat multimodal: NInfer-all expone `ninfer-serve` en el puerto 8080 con soporte de Docker (`ghcr.io/iamwavecut/ninfer-all:cuda13.4`), adecuado para un asistente privado con datos que no salen de la máquina.
- Aceleración de generación con decodificación especulativa: el borrador DFlash2 y la tabla n-gram (leída a 4 KiB por token desde disco, o residente en RAM con `--ngram-residency ram` si hay 41 GB libres) están pensados para reducir la latencia por token en producción.
- Despliegue en GPU con poca VRAM: con `--expert-residency host` los expertos se mantienen en RAM y la GPU conserva los más usados, lo que permite ejecutar el modelo en tarjetas con menos de 24 GB a costa de latencia.
- Evaluación de cuantizaciones: útil como referencia para comparar fidelidad (KL, coincidencia de primera elección, delta de pérdida) frente a cuantizaciones de 3 bits o a UD-Q4_K_M en pipelines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización frente al modelo BF16 original:

| Métrica | OrbitQuant STQ 4,5 bits (20,2 GB) | Unsloth UD-Q4_K_M (23,1 GB) |
|---|---|---|
| KL | 0,0331 | 0,0334 |
| Coincidencia de primera elección | 94,96 % | 95,04 % |
| Aumento de pérdida | 0,0105 nats | 0,0096 nats |

La versión de 3 bits del mismo autor ocupa 6 GB menos y duplica el error, según la model card.

## Requisitos de hardware

- VRAM estimada: 20,02 GiB para el archivo principal (texto, visión, MTP y borrador) más la caché KV; en RTX 4090 de 24 GB quedan unos 0,15 GiB libres con 131.072 tokens de contexto, imágenes y borrador.
- GPU recomendadas: RTX 4090 de 24 GB como objetivo declarado; el runtime ofrece imágenes Docker con CUDA 13.4 y CUDA 12.9 para Pascal y Volta.
- GPU de consumo: sí, cabe en una RTX 4090 de 24 GB; con tarjetas de menos memoria se recomienda `--expert-residency host` para mantener los expertos en RAM.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-27.18 o posterior (binarios Linux y Windows, o Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.
- Almacenamiento: el archivo principal (20,02 GiB) más la tabla n-gram (38,15 GiB) suman unos 58 GiB en disco; la tabla puede residir en RAM si se disponen de 41 GB libres.
- Nota sobre pantalla: si la GPU también gestiona un monitor, hay que reducir la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all | 35B totales, 3B activos | 131.072 (24 GB, con imágenes); 262.144 sin imágenes con KV int8 | Apache 2.0 | `.ninfer` / NInfer-all | Hugging Face, 206 descargas |
| Qwen4-35B-A3B (BF16, original) | 35B totales, 3B activos | No disponible | Apache 2.0 | Safetensors / ecosistema estándar | Hugging Face |
| Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all | 35B totales, 3B activos | No disponible | Apache 2.0 | `.ninfer` / NInfer-all | Hugging Face; 6 GB menos y el doble de error |
| UD-Q4_K_M de Unsloth (referencia de cuantización) | 35B totales, 3B activos | No disponible | Apache 2.0 | GGUF / llama.cpp y derivados | Hugging Face; 23,1 GB |

La ventaja de esta versión frente a UD-Q4_K_M es el tamaño (20,2 GB frente a 23,1 GB) con fidelidad prácticamente idéntica, a cambio de depender de un runtime propietario y de una tabla n-gram adicional de 38,15 GiB.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer-all: el formato `.ninfer` no es compatible con vLLM, llama.cpp, Ollama ni TGI, y requiere la versión 2026-12-27.18 o posterior.
- La tabla n-gram es obligatoria para ejecutar el modelo y añade 38,15 GiB de almacenamiento; sin suficientes recursos de RAM se lee desde disco a 4 KiB por token.
- En una RTX 4090 de 24 GB el margen de VRAM es de unos 0,15 GiB, por lo que cualquier aplicación que use la GPU para pantalla obliga a reducir el contexto.
- Riesgo de alucinación y sesgos: no hay evaluación publicada del modelo base ni de la cuantización en la información disponible.
- Idiomas soportados no declarados, lo que impide garantizar cobertura multilingüe.
- La cuantización introduce degradación medible (KL 0,0331, coincidencia de primera elección del 94,96 %, aumento de pérdida de 0,0105 nats); la variante de 3 bits duplica el error.
- Soporte de tool calling, agentes y modo de razonamiento no documentado.
- Licencia Apache 2.0 permite uso comercial, pero la disponibilidad y el mantenimiento del runtime dependen de un único autor que declara buscar patrocinadores para costear las GPU de desarrollo.
- Repositorio con 206 descargas y 0 likes en el momento de la consulta: proyecto de nicho con comunidad reducida y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo principal (20,02 GiB): https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-NInfer-all/blob/main/Qwen4-35B-A3B-OrbitQuant-STQ-4.5bit-ninferall-v4.ninfer
- Tabla n-gram (38,15 GiB): https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Versión de 3 bits: https://huggingface.co/WaveCut/Qwen4-35B-A3B-OrbitQuant-STQ-3bit-NInfer-all
- Runtime NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-27.18: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-27.18
- Guía de Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/qwen4-35b-a3b.html
- Mediciones de validación: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#orbitquant-stq
- Cuantizador OrbitQuant: https://github.com/iamwavecut/OrbitQuant
- Proyecto sushi (formato STQ): https://github.com/beamivalice/sushi
- Contacto del autor: https://selit.ski/#contact
