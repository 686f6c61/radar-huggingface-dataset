# Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd

## Resumen

VELTN-Qwen4-35B-A3B-W2Lloyd es una cuantizacion agresiva a 2 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen. La ficha la publica el usuario Veltn bajo el metodo propietario "W2-Lloyd ULTRA", que combina cuantizacion de 2 bits refinada por MSE, un 0,5 % de pesos salientes en mayor precision, LoRA de rango 8 e INT4 N-Gram. El resultado es un checkpoint de 26,46 GB (24,64 GiB), aproximadamente 4,30 veces menor que el modelo original en BF16 (unos 114 GB).

El modelo conserva las capacidades multimodales del original: el pipeline declarado es image-text-to-text, por lo que acepta imagenes y texto como entrada. Qwen4 pertenece a la familia Qwen4 de Qwen, y este checkpoint mantiene la licencia Apache 2.0 del modelo base, lo que permite uso comercial sin restricciones adicionales conocidas.

Su relevancia radica en que permite desplegar un MoE de 35 000 millones de parametros totales con un footprint de aproximadamente 26 GB, lo que lo acerca al rango de GPUs de consumo de gama alta (24 GB de VRAM) y reduce drasticamente los costes de memoria frente al BF16. La contrapartida es la perdida de precision inherente a los 2 bits y un ecosistema de carga poco comun (libreria `veltN_loader`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35 000 millones (35B, segun el nombre del modelo) |
| Parametros activos | 3 000 millones (3B, segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (W2-Lloyd ULTRA: base 2-bit + 0,5 % salientes + LoRA rango 8 + INT4 N-Gram) |
| Idiomas soportados | en, zh, fa |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards), cargados mediante `veltN_loader` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts de 35 000 millones de parametros totales y 3 000 millones activos por token. Esta ficha no describe la arquitectura interna del modelo base ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta ficha es el esquema de cuantizacion "W2-Lloyd ULTRA (2D + 3D Fused MoE)". Segun la model card, combina una base de 2 bits refinada por error cuadratico medio (MSE-Refined), un 0,5 % de pesos salientes conservados en mayor precision, adaptadores LoRA de rango 8 e INT4 N-Gram. El autor reporta una similitud coseno media global de 0,9652 frente al BF16 de origen y una mejora de la coseno del bloque W2 tras el "healing" de 0,9461 a 0,9471. Tambien publica una atestacion SHA3-256 del checkpoint. No se detalla si el proceso de cuantizacion incluyo calibracion con datos ni que conjunto de evaluacion se uso para calcular las metricas de coseno.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Capacidad multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Soporte multilingue limitado a ingles, chino y persa (en, zh, fa), segun los metadatos.
- Arquitectura MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de audio ni de generacion de imagenes.

## Casos de uso

- Despliegue en GPU de consumo de gama alta: con un footprint de 24,64 GiB, el checkpoint puede cargarse en tarjetas de 24 GB de VRAM (por ejemplo, RTX 4090) si se gestiona con cuidado la memoria de activaciones y el contexto, algo inviable con el BF16 de 114 GB.
- Inferencia multimodal en entornos con presupuesto de memoria ajustado: al mantener el pipeline image-text-to-text, puede usarse para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados en servidores con menos de 32 GB de VRAM.
- Procesamiento de texto en ingles y chino: el modelo cubre los dos idiomas mayoritarios de Qwen, por lo que es adecuado para tareas de generacion, resumen y clasificacion en esos idiomas.
- Investigacion sobre cuantizacion extrema: el checkpoint sirve como referencia empirica para estudiar el impacto de 2 bits + LoRA rango 8 + 0,5 % de salientes en un MoE de 35B, dado que el autor publica metricas de coseno y atestacion criptografica.
- Evaluacion comparativa de metodos de compresion: permite contrastar el esquema W2-Lloyd ULTRA frente a cuantizaciones GGUF Q2/Q3 o AWQ/GPTQ en el mismo modelo base.
- Prototipado de asistentes con contexto multimodal en persa: es uno de los pocos checkpoints de la familia que declara soporte de persa junto a ingles y chino, util para pruebas de aplicaciones en ese idioma.
- Servido en pipelines de investigacion con `veltN_loader`: la API de carga por shards permite integrar el modelo en scripts de evaluacion propios sin depender de los formatos estandar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion respecto al BF16 de origen:

| Metrica | BF16 (HF) | VELTN W2-Lloyd ULTRA |
|---|---|---|
| Tamano total | ~114 GB | 26,46 GB (24,64 GiB) |
| Ratio frente a FP16 | 1,00x | 4,30x |
| Coseno W2 base -> tras healing | 1,0000 | 0,9461 -> 0,9471 |
| Coseno medio global | 1,0000 | 0,9652 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 24,64 GiB solo para pesos; hay que sumar la memoria de activaciones, cache KV y buffers de la libreria de carga, por lo que en la practica se recomienda al menos 32 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para un despliegue holgado; RTX 4090 24 GB solo con contexto corto y gestion cuidadosa de memoria.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, con margen muy reducido; no cabe en tarjetas de 16 GB o menos.
- Opciones de despliegue: la model card solo documenta la libreria `veltN_loader` (`VeltnShardLoader`) para cargar los shards en PyTorch. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VELTN-Qwen4-35B-A3B-W2Lloyd | 35B totales / 3B activos | no disponible | 2 bits (W2-Lloyd ULTRA) | apache-2.0 | Hugging Face, libreria `veltN_loader` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | apache-2.0 | Hugging Face, ecosistema estandar |
| Cuantizaciones GGUF Q2/Q3 de Qwen4 | 35B totales / 3B activos | no disponible | 2-3 bits | apache-2.0 | Hugging Face, llama.cpp |
| Cuantizaciones AWQ/GPTQ de Qwen4 | 35B totales / 3B activos | no disponible | 4 bits | apache-2.0 | Hugging Face, vLLM/TGI |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La cuantizacion a 2 bits introduce degradacion de calidad: el autor reporta una coseno media de 0,9652 frente al BF16, lo que implica divergencia acumulada en tareas sensibles a precision.
- El metodo W2-Lloyd ULTRA es propietario y no se detalla la calibracion ni el conjunto de evaluacion usado para las metricas de coseno.
- El ecosistema de carga es poco comun: requiere la libreria `veltN_loader` y no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en produccion.
- Cobertura idiomatica limitada a ingles, chino y persa; no se declara soporte de castellano.
- No hay benchmarks publicados de tareas (MMLU, HumanEval, GSM8K, evaluaciones multimodales), por lo que el rendimiento real en tareas no esta verificado.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la ficha.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El tamano del repo (57,1 GB) es mayor que el footprint declarado (26,46 GB), probablemente por incluir versiones o ficheros adicionales; hay que revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Veltn/VELTN-Qwen4-35B-A3B-W2Lloyd
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
