# tamperproofai/all-MiniLM-L6-v2-seal

## Resumen

`tamperproofai/all-MiniLM-L6-v2-seal` es un paquete de embeddings para RAG publicado por Tamper Proof AI sobre el checkpoint `sentence-transformers/all-MiniLM-L6-v2`. No aporta un modelo nuevo: es el mismo encoder BERT de 6 capas y 384 dimensiones de salida de MiniLM-L6, pero redistribuido en el formato propietario `SEALPKG1` (`model.sealpkg`, 37 tensores, 90 MB) con los pesos cifrados mediante ChaCha8 en esquema de particiones compartidas (split-share).

El objetivo es la proteccion de artefactos de modelos: la integridad se verifica de forma fail-closed (cualquier modificacion de 1 bit en `model.sealpkg` aborta la carga con codigo de salida 3, error `SEAL-E203`) y la evaluacion se realiza dentro de `libseal_plugin` con kernels nativos C++17/Metal/SIMD, sin materializar los pesos en claro en disco ni en RAM de forma masiva. El paquete se publica como demo publica bajo licencia `tamperproof-public-demo`.

Su relevancia es acotada: sirve como referencia de como se distribuye un modelo con proteccion criptografica de pesos, pero exige el runtime Seal 0.4.0 (rueda disponible solo para macOS Apple Silicon, `cp310-abi3-macosx_15_0_arm64`) y no es un sustituto directo del checkpoint original en entornos Linux o CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L6, encoder transformer de 6 capas, modelo base `sentence-transformers/all-MiniLM-L6-v2`) |
| Parametros totales | no disponible en la informacion proporcionada (el checkpoint base MiniLM-L6 tiene ~22,7 M, dato no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el checkpoint base admite 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible; el paquete se distribuye con pesos cifrados en `SEALPKG1`, no en formatos de cuantizacion estandar |
| Idiomas soportados | no disponibles |
| Licencia | `tamperproof-public-demo` (campo `license: other`) |
| Formato de pesos | `SEALPKG1` (`model.sealpkg`, 37 tensores, 90 MB, SHA-256 `fbec958cb09a90885f073b5cee803cf4dcfd5a3dfc983d902a7a2cbeca86afcd`) |

Datos adicionales del paquete: alias corto `minilm-l6` (`hf://tamperproofai/all-MiniLM-L6-v2-seal`), pipeline `feature-extraction`, libreria declarada `mlx`, tamano del repo 0,1 GB, version del formato `0.4.0`.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del checkpoint base `sentence-transformers/all-MiniLM-L6-v2`, un encoder BERT destilado de 6 capas orientado a generar embeddings de frases. Esta ficha no aporta informacion sobre el entrenamiento original (tokens, composicion del dataset, destilacion, objetivos de similitud contrastiva) ni sobre ajuste posterior por parte de Tamper Proof AI: el autor declara `base_model: sentence-transformers/all-MiniLM-L6-v2` con `base_model:finetune`, pero no detalla que tipo de ajuste se aplico ni con que datos.

La innovacion tecnica esta en el empaquetado y la ejecucion, no en el modelo: los 37 tensores se almacenan cifrados con ChaCha8 en split-share con una entropia declarada de `>= 7,99 b/B`, se verifican con AEAD fail-closed antes de ejecutar y se evaluan mediante `libseal_plugin` en kernels nativos C++17, Metal y SIMD, con evaluacion en registros y sin checkpoints en claro en disco. El flujo de uso es `seal.verify("minilm-l6")` para descargar y verificar, y `seal.load(artifact)` para cargar en el plugin.

## Capacidades

- Extraccion de features y generacion de embeddings de frases para busqueda semantica y recuperacion (pipeline `feature-extraction`).
- Uso como modelo de embeddings en pipelines RAG, segun la propia descripcion del paquete ("RAG Embeddings").
- Verificacion criptografica de integridad del artefacto antes de la carga (AEAD fail-closed, error `SEAL-E203`).
- Ejecucion de la inferencia con pesos cifrados en memoria mediante `libseal_plugin`.
- Soporte de tool calling / function calling: no disponible (el modelo es un encoder de embeddings, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declara lista de idiomas).
- Capacidades especiales: proteccion de pesos con cifrado ChaCha8 split-share y evaluacion en registros; no se declaran modos de thinking, vision ni audio.

## Casos de uso

- Recuperacion semantica en RAG: el paquete genera embeddings de consultas y documentos para un indice vectorial; es adecuado porque el checkpoint base MiniLM-L6 esta pensado para similitud semantica de frases y el paquete anade verificacion de integridad del artefacto en cada despliegue.
- Distribucion de modelos a terceros con control de integridad: un equipo entrega `model.sealpkg` a un socio y este ejecuta `seal verify minilm-l6` antes de cargar; cualquier alteracion de 1 bit aborta la carga con `exit_code = 3`, lo que evita ejecutar pesos manipulados.
- Despliegue en estaciones de trabajo macOS Apple Silicon: el runtime publico 0.4.0 se distribuye como rueda `cp310-abi3-macosx_15_0_arm64` y usa kernels Metal/SIMD, por lo que encaja en flujos locales de prototipado de busqueda semantica en ese hardware.
- Evaluacion de proteccion de propiedad intelectual de checkpoints: sirve como demo publica del formato `SEALPKG1` para valorar si conviene compilar checkpoints propios con el Tamper Proof Publisher SDK.
- Duplicado de indexado en pipelines de datos: al no exponer checkpoints en claro en disco, el paquete reduce el riesgo de fuga de pesos durante procesos de indexado masivo en entornos compartidos.
- Pruebas de cumplimiento y cadena de custodia de artefactos: el SHA-256 publicado del artefacto permite registrar y auditar que version exacta del paquete se cargo en produccion.
- Busqueda semantica interna sobre documentacion tecnica: el modelo base esta orientado a embeddings de frases cortas y parrafos, y el paquete mantiene ese pipeline con una capa adicional de verificacion en el arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del autor solo declara propiedades de seguridad (entropia `>= 7,99 b/B`, 37 tensores protegidos, tamano de 90 MB) y no incluye metricas de calidad de recuperacion (MTEB, nDCG, recall) ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto ocupa 90 MB en disco y la evaluacion se hace en registros con pesos cifrados en memoria, sin cifra publicada de consumo.
- GPU recomendadas: no se declaran GPU CUDA; el runtime publico 0.4.0 esta empaquetado para macOS Apple Silicon (`macosx_15_0_arm64`) y usa kernels Metal, por lo que el hardware objetivo son chips Apple de la serie M.
- Cabe en GPU consumer: no hay confirmacion para GPU consumer NVIDIA; para Apple Silicon la rueda publicada apunta a equipos con macOS 15 en arm64.
- Opciones de despliegue: el runtime propietario Seal 0.4.0 (`seal verify`, `seal.load`) con `libseal_plugin`; el paquete declara la libreria `mlx`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `SEALPKG1` no es un formato estandar de pesos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tamperproofai/all-MiniLM-L6-v2-seal` | no disponible (base MiniLM-L6) | no disponible | `SEALPKG1` cifrado | `tamperproof-public-demo` | HF + runtime Seal 0.4.0 (macOS arm64) |
| `sentence-transformers/all-MiniLM-L6-v2` | no disponible en esta ficha | no disponible en esta ficha | safetensors / PyTorch | Apache-2.0 segun el checkpoint original (no verificado en esta ficha) | HF, ampliamente soportado |
| Otros modelos de embeddings de 384 dimensiones | no disponible | no disponible | safetensors, GGUF, ONNX | variable | no disponible |

La comparativa relevante es contra el checkpoint base: misma arquitectura y mismas dimensiones de salida, pero el paquete SEAL anade cifrado y verificacion de integridad a cambio de depender de un runtime propietario y de una plataforma concreta. No se dispone de datos de rendimiento para comparar calidad de embeddings.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: la carga requiere `libseal_plugin` y la rueda Seal 0.4.0 publicada solo para macOS Apple Silicon; en Linux o CUDA no hay instrucciones de despliegue en la informacion disponible.
- Restricciones de licencia: la licencia es `tamperproof-public-demo` (`license: other`), por lo que no se garantiza uso comercial; hay que revisar los terminos con el autor antes de produccion.
- Compilar checkpoints propios en `.sealpkg` requiere el Tamper Proof Publisher SDK y contacto con Tamper Proof AI, segun la propia ficha.
- Riesgo de alucinacion: no aplica de forma directa porque es un modelo de embeddings y no genera texto; el riesgo se traslada a los sistemas RAG que consumen sus vectores.
- Idiomas: no se declara lista de idiomas soportados, por lo que la cobertura multilingue no esta garantizada.
- Integridad fail-closed: cualquier modificacion del artefacto impide la carga (error `SEAL-E203`, `exit_code = 3`); hay que prever manejo de errores en pipelines automatizados.
- Sin benchmarks publicados: no hay evidencia en la ficha de que el reempaquetado preserve exactamente la calidad de recuperacion del checkpoint original.
- Popularidad y soporte: 0 descargas y 1 like en el momento de la consulta, lo que indica un artefacto de demostracion con poca validacion externa.
- El contenido de la model card son datos del autor; las afirmaciones de seguridad (`>= 7,99 b/B`, evaluacion en registros) no estan verificadas de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamperproofai/all-MiniLM-L6-v2-seal
- Checkpoint base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Sitio del autor: https://tamperproof.io
- Contacto del autor: https://tamperproof.io/contact/
- Rueda del runtime Seal 0.4.0 (macOS Apple Silicon): https://tamperproof.io/downloads/tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl
