# tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF es una cuantizacion y compactacion del modelo multimodal google/gemma-4-26B-A4B-it, publicada por tenet-lab. Se trata de una variante MoE (Mixture of Experts) en la que se ha reducido el numero de expertos enrutados de 128 a 72 en las 30 capas del transformer original, pasando de 25.810 millones de parametros a 15.810 millones (una reduccion del 38,74 %) y manteniendo top_k=8, lo que conserva el regimen de activacion A4B (aproximadamente 4.000 millones de parametros activos por token). El modelo resultante conserva el proyector de vision multimodal y fija el MLP denso compartido (GeGLU) en cuantizacion Q8_0.

El modelo se distribuye exclusivamente en formato GGUF, pensado para su uso con llama.cpp, Ollama y LM Studio. La model card declara pesos Q4_K_M (9,66 GiB) e IQ3_M (7,37 GiB), ademas de un proyector multimodal mmproj-model-f16.gguf de 1137,8 MiB. La licencia es Apache-2.0, heredada del modelo base, lo que facilita su uso comercial.

La relevancia de esta ficha radica en que combina tres tecnicas de compresion (calibracion de activaciones tipo REAP, compactacion de expertos guiada por el profesor con forward-KL top-64 y cuantizacion GGUF) para llevar un modelo multimodal de ~26B a un tamano manejable en GPU de consumo, manteniendo capacidades de generacion de codigo, matematicas y vision. No obstante, la informacion publica es escasa y proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base gemma-4) con proyector de vision multimodal; expertos enrutados reducidos de 128 a 72 por capa |
| Parametros totales | 15.236.790.926 (~15,24B) segun safetensors; la model card indica 15,81B tras la compactacion |
| Parametros activos | A4B (~4B activos por token, top_k=8) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa -c 16384, pero no se confirma el maximo oficial) |
| Tipos de cuantizacion | Q4_K_M (9,66 GiB) e IQ3_M (7,37 GiB); MLP denso compartido en Q8_0; proyector vision en f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj-model-f16.gguf |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, un transformer de tipo Mixture of Experts con 30 capas y 128 expertos enrutados, del que se conserva la estructura multimodal (image-text-to-text) mediante el proyector de vision. La compactacion aplicada por tenet-lab combina dos tecnicas: por un lado, una seleccion de expertos calibrada con activaciones (denominada REAP en la model card) y, por otro, una compactacion guiada por el modelo profesor mediante forward-KL con top-64, que reduce de 128 a 72 expertos por capa. Se mantiene top_k=8, por lo que el numero de parametros activos por token se mantiene en el regimen A4B.

El MLP denso compartido en paralelo (ffn_gate, ffn_up, ffn_down, con activacion GeGLU) se fija en cuantizacion Q8_0 para preservar su precision, mientras que el resto de pesos se cuantiza a Q4_K_M o IQ3_M. La model card menciona ademas un adaptador AppSec-Pro (Tenet-Gemma-4-14B-A4B-AppSec-Pro-v4-f16.gguf) entrenado con RLVR y un adaptador Paired-SAFE, orientado a seguridad de aplicaciones. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text, tag conversational).
- Razonamiento matematico: la model card reporta GSM8K 0-shot de 95,0 % (Q4_K_M) y 96,67 % (IQ3_M).
- Generacion de codigo: HumanEval pass@1 de 96,67 % en ambas cuantizaciones segun la model card.
- Vision multimodal: incluye proyector mmproj-model-f16.gguf para entrada de imagen y texto.
- Modo de razonamiento desactivable: el ejemplo de llama-server usa --reasoning off; la model card menciona etiquetas think en el contexto de modelos de razonamiento.
- Orientacion a AppSec: adaptador especifico para seguridad de aplicaciones (SecGym v0.3, vuln_pass@4 = 50,0 %, Paired-SAFE@4 = 100,0 %).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Generacion de codigo en produccion: con HumanEval pass@1 del 96,67 % declarado y formato GGUF, puede integrarse en pipelines locales de autocompletado o revision de codigo mediante llama.cpp u Ollama, sin depender de APIs externas.
- Analisis de seguridad de aplicaciones (AppSec): el adaptador AppSec-Pro y las metricas de SecGym v0.3 permiten usarlo como asistente de revision de vulnerabilidades en flujos de CI/CD, con validacion humana.
- Razonamiento matematico y resolucion de problemas: el 95-96,67 % en GSM8K 0-shot lo hace adecuado para tutoria automatica o generacion de explicaciones paso a paso en entornos educativos.
- Procesamiento de documentos con imagenes: al conservar el proyector de vision, puede extraer y razonar sobre texto en capturas, diagramas o formularios, util en digitalizacion de documentacion tecnica.
- Asistente conversacional local con contexto amplio: el ejemplo de llama-server con -c 16384 permite conversaciones multi-turno en estaciones de trabajo con GPU de consumo.
- Despliegue en entornos con recursos limitados: la variante IQ3_M (7,37 GiB) cabe en GPUs consumer de 8-12 GB, lo que facilita prototipado y demos en portatiles o equipos de gama media.
- Evaluacion e investigacion de tecnicas de compactacion MoE: sirve como referencia reproducible para estudiar el impacto de REAP y forward-KL en calidad, al estar los preprints disponibles en Zenodo.

## Benchmarks y rendimiento

Datos declarados en la model card (llama.cpp CUDA, temp=0, non-thinking):

| Artefacto | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro |
|---|---|---|---|---|
| Q4_K_M.gguf | 9,66 GiB | 95,0 % | 96,67 % | 95,83 % |
| IQ3_M.gguf | 7,37 GiB | 96,67 % | 96,67 % | 96,67 % |
| mmproj-model-f16.gguf | 1137,8 MiB | — | — | — |

No se han publicado en la informacion disponible resultados de MMLU, MT-Bench ni comparativas directas con el modelo base sin compactar. Los datos proceden unicamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: ~10 GB para Q4_K_M (9,66 GiB de pesos) y ~7,5-8 GB para IQ3_M (7,37 GiB), mas overhead de contexto y del proyector de vision (~1,1 GiB adicionales si se usa vision).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para Q4_K_M con contexto amplio; RTX 3060/4060 Ti (8-12 GB) para IQ3_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas segun cuantizacion; el comando tenet fit del autor apunta a un objetivo de 12 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/...), LM Studio; compatible con endpoints segun el tag endpoints_compatible.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Gemma-4-14B-A4B (este) | ~15,24B totales / ~4B activos | No disponible | Apache-2.0 | GGUF | Compactado de gemma-4-26B-A4B; vision; GSM8K 95-96,67 %, HumanEval 96,67 % |
| google/gemma-4-26B-A4B-it (base) | ~25,81B totales / ~4B activos | No disponible | Apache-2.0 | safetensors (original) | Modelo de referencia sin compactar; no se dispone de benchmarks comparables en la informacion |
| Alternativas MoE de ~14-16B (p. ej. familia Qwen MoE) | No disponible | No disponible | Variable | GGUF / safetensors | No se dispone de datos verificados para una comparacion rigurosa |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa fiable con alternativas de la misma categoria; los datos del modelo base y de terceros no estan incluidos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- La compactacion de expertos (128 a 72) puede degradar capacidades no medidas en GSM8K/HumanEval, como razonamiento complejo, multilingue o vision.
- No se especifican los idiomas soportados; el comportamiento fuera del ingles es incierto.
- No se confirma soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agenticos.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de evaluaciones de factualidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26B-A4B-it y de los adaptadores AppSec-Pro.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- Los resultados de busqueda web no contienen informacion tecnica sobre este modelo (solo referencias a la pelicula Tenet), por lo que no aportan datos adicionales.
- El tag doi:10.5281/zenodo.24945467 apunta a preprints del autor; su contenido no se ha podido verificar en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Preprint Zenodo 1: https://doi.org/10.5281/zenodo.24945467 (HAL hal-05898766)
- Preprint Zenodo 2: https://doi.org/10.5281/zenodo.24845085 (HAL hal-05889094)
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
