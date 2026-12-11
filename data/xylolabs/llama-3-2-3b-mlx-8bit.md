# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es una cuantizacion en 8 bits del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. El modelo base es un transformer decoder-only de 3.212.749.824 parametros (3,2 mil millones) desarrollado por Meta, disenado para generacion de texto, razonamiento ligero y tareas de asistencia conversacional. Esta version preserva la licencia original Llama 3.2 Community License y anade el trabajo de conversion y cuantizacion realizado por Xylolabs.

La relevancia de esta ficha reside en que ofrece una alternativa de inferencia local en hardware Apple con una fidelidad muy alta respecto al modelo de referencia en BF16. Segun los datos del autor, la cuantizacion 8-bit afin con grupo de 64 y normas/escalas/sesgos en BF16 alcanza una divergencia KL media de 0,001035 en WikiText-2 y un 97,68% de acuerdo top-1, lo que la situa muy cerca del original sin cuantizar. Frente a la variante 4-bit del mismo autor, la perdida de calidad es aproximadamente 35 veces menor en KL, a costa de duplicar el tamano en disco (3,41 GB frente a 1,85 GB).

El modelo esta pensado para desarrolladores que quieran ejecutar Llama 3.2 3B en Macs con memoria unificada de 16 GB o superior, con una ventana de contexto de 32K tokens segun la tabla de hardware del autor. Al estar basado en Llama 3.2, hereda las capacidades del modelo original, aunque esta ficha no dispone de informacion adicional sobre el entrenamiento o los idiomas mas alla de lo que declara la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit afin, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint meta-llama/Llama-3.2-3B (revision `13afe512`). La arquitectura subyacente es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA) y las innovaciones habituales de la familia Llama 3, aunque la model card de esta version no detalla la configuracion exacta de capas, cabezas ni dimensiones ocultas. El proceso de cuantizacion emplea cuantizacion afin de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16 para preservar la precision numerica en los elementos mas sensibles.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO, ya que la model card de esta cuantizacion no los reproduce. La innovacion tecnica destacable de esta publicacion es el procedimiento de calibracion y evaluacion: el autor reporta divergencia KL media y acuerdo top-1 frente a la referencia BF16 tanto en WikiText-2 como en prosa reservada, y menciona el uso de calibracion Hessian OBS para la variante 4-bit, aunque la variante 8-bit no especifica el metodo de calibracion mas alla de la cuantizacion afin. El checkpoint se distribuye en formato MLX, lo que permite ejecutarlo con `mlx_lm` en chips Apple Silicon.

## Capacidades

- Generacion de texto autoregresiva en ingles principalmente, aunque la model card no declara la lista de idiomas soportados.
- Razonamiento basico y respuesta a preguntas, heredado del modelo base Llama 3.2 3B.
- Generacion de codigo y asistencia en tareas de programacion, segun las capacidades del modelo original.
- Soporte de conversaciones multi-turno con contexto de hasta 32K tokens.
- Capacidad de ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No se dispone de informacion en la model card sobre tool calling, function calling, modo thinking, vision o audio para esta version cuantizada; estas capacidades dependerian del modelo base y no estan documentadas aqui.

## Casos de uso

- Asistente de escritorio en Mac: el modelo se ejecuta con `mlx_lm` en Macs con 16 GB o mas de memoria unificada, lo que permite tener un asistente conversacional local sin conexion a internet. La ventana de 32K tokens facilita mantener contexto de conversaciones largas.
- Prototipado rapido de aplicaciones de generacion de texto: al ser una cuantizacion 8-bit con alta fidelidad (97,68% de acuerdo top-1 frente a BF16), sirve para validar pipelines de NLP en local antes de desplegar en servidores con GPU.
- Generacion de codigo en entornos de desarrollo: integrable en editores o scripts de automatizacion en macOS, aprovechando la inferencia nativa en Apple Silicon y el bajo consumo energetico de los chips M-series.
- Resumen y extraccion de informacion de documentos: con 32K tokens de contexto se pueden procesar articulos, informes o transcripciones de tamano medio en una sola pasada.
- Educacion y experimentacion: util para investigadores que quieran estudiar el efecto de la cuantizacion 8-bit frente a 4-bit y BF16, dado que el autor publica metricas de divergencia KL y acuerdo top-1.
- Chatbot de soporte en prototipos: permite desplegar un bot multi-turno en un Mac mini o MacBook Pro para demos internas, sin infraestructura cloud.
- Evaluacion comparativa de cuantizaciones: el par 8-bit/4-bit del mismo autor facilita analisis de trade-off entre calidad y huella de memoria en pipelines de investigacion.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1) frente a la referencia BF16, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | MLX 8-bit | MLX 4-bit (OBS) |
|---|---:|---:|
| Tamano | 3,41 GB | 1,85 GB |
| WikiText-2 KL | 0,001035 | 0,035929 |
| WikiText-2 top-1 | 97,68% | 90,18% |
| Held-out KL | 0,001092 | 0,036630 |
| Held-out top-1 | 97,64% | 88,92% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 16 GB en MacBook Air o Mac mini, segun la tabla del autor.
- Configuraciones recomendadas: MacBook Pro o Mac mini con 24 GB, 36 GB o 48 GB; MacBook Pro o Mac Studio con 64 GB; Mac Studio con 128 GB o 256 GB.
- Contexto soportado en todas las configuraciones listadas: 32K tokens.
- Tamano en disco: 3,4 GB para el repositorio completo; el checkpoint cuantizado ocupa 3,41 GB.
- No cabe en GPU consumer con VRAM dedicada mediante MLX; esta pensado para Apple Silicon con memoria unificada. Para GPUs NVIDIA seria necesario reconvertir a otro formato (por ejemplo, GGUF o safetensors estandar), lo cual no se documenta en esta ficha.
- Opciones de despliegue: `mlx_lm.generate` (libreria MLX). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3,21B | 32K | MLX safetensors 8-bit | Llama 3.2 Community | 97,68% top-1 vs BF16 en WikiText-2 |
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3,21B | 32K | MLX safetensors 4-bit | Llama 3.2 Community | 90,18% top-1, 1,85 GB |
| meta-llama/Llama-3.2-3B (BF16) | 3,21B | 128K (modelo base) | safetensors BF16 | Llama 3.2 Community | Referencia sin cuantizar |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que la informacion proporcionada no incluye otros modelos de la misma categoria con los que contrastar. No se dispone de datos de rendimiento en tareas para comparar con alternativas como Qwen2.5-3B o Gemma-2-2B.

## Limitaciones y advertencias

- La model card no declara la lista de idiomas soportados; el modelo base Llama 3.2 esta optimizado para ingles y su rendimiento en castellano puede ser inferior.
- Riesgo de alucinacion inherente a los modelos de 3B parametros, especialmente en tareas de razonamiento complejo o datos factuales.
- La cuantizacion 8-bit introduce una divergencia minima pero no nula respecto a BF16 (KL de 0,001035 en WikiText-2); en aplicaciones sensibles a la precision conviene validar contra el modelo original.
- El checkpoint esta en formato MLX y depende de la libreria `mlx`; no es directamente usable en ecosistemas CUDA, vLLM o llama.cpp sin conversion adicional.
- Licencia Llama 3.2 Community License: el uso comercial esta permitido bajo condiciones, incluyendo la politica de uso aceptable en `USE_POLICY.md` y obligaciones de atribucion ("Built with Llama"). Es necesario revisar los terminos completos antes de desplegar en produccion.
- El repositorio tiene muy pocas descargas (92) y cero likes en el momento de la consulta, lo que sugiere poca validacion comunitaria independiente.
- No se documentan capacidades de tool calling, agentes o vision para esta version; no deben asumirse sin verificar contra el modelo base.
- El modelo base tiene una ventana nativa de 128K tokens, pero la tabla de hardware del autor limita el contexto a 32K en todas las configuraciones listadas; no se explica la razon de esta restriccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
- Licencia: LICENSE.txt dentro del repositorio de Hugging Face
- Politica de uso aceptable: USE_POLICY.md dentro del repositorio de Hugging Face
