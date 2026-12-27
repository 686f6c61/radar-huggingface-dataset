# Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF es una coleccion de cuantizaciones GGUF de 2 y 1 bit, generadas por Numaro sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (perteneciente al ecosistema Mistral 5). El modelo base es un Mixture of Experts (MoE) de 95.192.439.439 parametros totales, de los cuales aproximadamente 7.000 millones estan activos por token (denominacion A7B), pensado para generacion de texto conversacional y de codigo.

La relevancia de esta ficha radica en que Numaro publica versiones GGUF 100 % estandar para llama.cpp, sin kernels personalizados ni forks del motor, con cuantizaciones de 26,71 GB (IQ2_XXS, recomendada) y 23,94 GB (IQ1_M, compacta). Esto permite ejecutar un MoE de 95B en GPU de consumo de 24-32 GB o mediante offload hibrido GPU+RAM, frente a los 51,37 GB de la referencia MXFP4 oficial de 4 bits.

El repo tiene 6.693 descargas y 1 like en el momento de la consulta, actualizado el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (deducido de la denominacion A7B y del tag moe) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | aproximadamente 7.000 millones (según la denominacion A7B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ2_XXS (26,71 GB), GGUF IQ1_M (23,94 GB); referencia MXFP4 de 4 bits (51,37 GB) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95.192.439.439 parametros con aproximadamente 7.000 millones de parametros activos por token. La model card y los metadatos del Hub no detallan el numero de capas, dimensiones de atencion, numero de expertos por capa, tipo de atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO), por lo que esa informacion queda como no disponible.

La innovacion destacada en esta publicacion es puramente de cuantizacion: Numaro-Q aplica cuantizacion de 2 y 1 bit con importancia matricial (imatrix) sobre el modelo base y produce GGUF 100 % compatibles con llama.cpp upstream, LM Studio y Ollama, sin kernels ni forks. La model card compara sus cuantizaciones con las de Unsloth (UD-IQ2_XXS) mediante perplejidad de WikiText-2, perplejidad sobre codigo fuente real en regimen out-of-distribution (OOD Code PPL) y la metrica "4-bit Code Gap Closed", medida con llama-perplexity sin modificar.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational).
- Generacion de codigo (tag coding); la evaluacion de perplejidad se realiza sobre codigo fuente real retenido.
- Razonamiento y matematicas: no documentado en la informacion disponible.
- Tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no disponible (los idiomas no aparecen en los metadatos).
- Modo vision o audio: no disponible.
- Compatibilidad con LM Studio, Ollama y cualquier runner GGUF compatible con llama.cpp; ejecucion con offload hibrido GPU + RAM.
- Cuantizacion con imatrix orientada a preservar el rendimiento en codigo con solo 2 bits por peso.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con una GPU de 24-32 GB: la cuantizacion IQ2_XXS (26,71 GB) cabe integra en tarjetas de 32 GB y mantiene una perplejidad OOD de codigo de 2,1196 frente a 2,0342 de la referencia de 4 bits, por lo que resulta viable para chat tecnico sin salir del equipo.
- Generacion y autocompletado de codigo asistido en IDE: con un MoE de aproximadamente 7.000 millones de parametros activos y 2,1196 de perplejidad sobre codigo retenido, el modelo mantiene coherencia sintactica y semantica en un formato que carga directamente LM Studio o llama.cpp.
- Despliegue en servicios de backend con offload hibrido GPU+RAM: la model card indica soporte para tarjetas NVIDIA de 8-24 GB con offload parcial y para AMD RDNA 3/RDNA 4 y CDNA via Vulkan/ROCm, lo que permite servir el modelo en maquinas sin GPU de datacenter.
- Prototipado de agentes conversacionales con llama.cpp upstream: al no requerir kernels ni forks, la integracion en pipelines existentes de llama-server o de wrappers de Ollama no necesita cambios en el motor de inferencia.
- Evaluacion comparativa de tecnicas de cuantizacion extrema (1 y 2 bits): el repo incluye datos reproducibles de WikiText-2 PPL, OOD Code PPL y throughput, utiles para investigar la degradacion de calidad en MoE de gran tamano.
- Reduccion de coste de inferencia en entornos con VRAM limitada: pasar de la referencia MXFP4 de 51,37 GB a la IQ2_XXS de 26,71 GB libera casi la mitad de la VRAM a cambio de elevar la perplejidad WikiText-2 de 6,0091 a 7,1677, una relacion cuantificada en la propia model card.
- Despliegue muy restringido en memoria con IQ1_M (23,94 GB): para entornos donde 27 GB no caben, esta variante ocupa 23,94 GB con una perplejidad WikiText-2 de 8,8777 y una puntuacion OOD de codigo de 2,1785.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (evaluacion con llama-perplexity sin modificar). Las metricas de velocidad corresponden a prompt de 256 tokens (pp256) y generacion hibrida de 64 tokens (tg64) con un presupuesto de VRAM de <=15 GiB.

| Version | Tamano | WikiText-2 PPL (↓) | OOD Code PPL (↓) | 4-bit Code Gap Closed (↑) | Prompt pp256 | Hibrido tg64 (<=15 GiB) |
|---|---|---|---|---|---|---|
| MXFP4 oficial (referencia 4 bits) | 51,37 GB | 6,0091 +/- 0,1455 | 2,0342 +/- 0,0473 | 100,0 % | 720,8 t/s | no disponible |
| Unsloth UD-IQ2_XXS | 26,76 GB | 7,6951 +/- 0,1946 | 2,3025 +/- 0,0571 | 0,0 % | 814,5 t/s | 1,20 t/s |
| NumaroQ-IQ2_XXS (recomendada) | 26,71 GB | 7,1677 +/- 0,1800 | 2,1196 +/- 0,0506 | 68,2 % | 941,3 t/s | 3,25 t/s |
| NumaroQ-IQ1_M (compacta) | 23,94 GB | 8,8777 +/- 0,2321 | 2,1785 +/- 0,0522 | 46,2 % | 537,3 t/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son de perplejidad y rendimiento, no de tareas.

## Requisitos de hardware

- VRAM en inferencia (segun cuantizacion): aproximadamente 27 GB para IQ2_XXS (fichero de 26,71 GB) y aproximadamente 24 GB para IQ1_M (fichero de 23,94 GB); la referencia MXFP4 de 4 bits ocupa 51,37 GB.
- GPU recomendadas: full offload en tarjetas NVIDIA de 32 GB o mas (por ejemplo, A100 40/80 GB, H100, RTX 5090 si se dispone de 32 GB). La model card indica soporte de offload hibrido en tarjetas NVIDIA de 8-24 GB.
- Cabe en GPU de consumo: si, en tarjetas de 24-32 GB (RTX 3090, RTX 4090, RTX 5090). En tarjetas de 8-24 GB requiere offload hibrido GPU + RAM, con el modelo completo mas sistema dentro de 64-96 GB de RAM del host.
- AMD: soporte nativo via Vulkan y ROCm en RDNA 3, RDNA 4 y CDNA.
- Opciones de despliegue: llama.cpp upstream (por ejemplo, llama-server), LM Studio y Ollama; el repo declara compatibilidad con endpoints compatibles.
- Latencia y throughput medidos por el autor en regimen hibrido con <=15 GiB de VRAM: 941,3 t/s de prompt para IQ2_XXS, 537,3 t/s para IQ1_M y 720,8 t/s para MXFP4; 3,25 t/s de generacion para IQ2_XXS frente a 1,20 t/s de Unsloth UD-IQ2_XXS. No hay datos de generacion para IQ1_M ni para MXFP4 en ese presupuesto.

## Comparativa con modelos similares

| Modelo / cuantizacion | Tamano | WikiText-2 PPL | OOD Code PPL | Throughput generacion hibrica | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MXFP4 oficial (referencia 4 bits) | 51,37 GB | 6,0091 | 2,0342 | no disponible | mistral-5-ecosystem-open-weight-license | referenciado en la model card |
| Unsloth UD-IQ2_XXS | 26,76 GB | 7,6951 | 2,3025 | 1,20 t/s | no indicada en la model card | publicacion Unsloth |
| NumaroQ-IQ2_XXS | 26,71 GB | 7,1677 | 2,1196 | 3,25 t/s | mistral-5-ecosystem-open-weight-license | Hugging Face (Numaro) |
| NumaroQ-IQ1_M | 23,94 GB | 8,8777 | 2,1785 | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (Numaro) |

La comparativa se limita a cuantizaciones del mismo modelo base; no hay datos sobre otros MoE de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: el autor no publica evaluaciones de fidelidad ni de tareas abiertas; los unicos datos son de perplejidad, lo que no permite estimar directamente el riesgo de alucinacion.
- Degradacion por cuantizacion agresiva: en IQ1_M la perplejidad WikiText-2 sube a 8,8777 frente a 6,0091 de la referencia de 4 bits y la metrica de cierre de brecha en codigo cae al 46,2 %; en IQ2_XXS la perplejidad es 7,1677 con 68,2 % de brecha cerrada.
- Contexto: la longitud de contexto no esta documentada en la model card; los resultados de perplejidad y velocidad publicados se miden con prompt de 256 tokens, no con secuencias largas.
- Idiomas: no disponible en metadatos; no se garantiza cobertura multilingue.
- Licencia: mistral-5-ecosystem-open-weight-license se etiqueta como "other". Las condiciones exactas de uso comercial dependen del modelo base y deben consultarse en el enlace a la licencia antes de produccion.
- Dependencia del modelo base: los datos de entrenamiento, el contexto y las capacidades del modelo base no se reproducen completos en este repo; conviene revisar la ficha de mistralai/NemoChonk-Nano-95B-A7B-Preview.
- Rendimiento dependiente del runner: el soporte para offload hibrido y para AMD varia segun la version de llama.cpp, LM Studio u Ollama empleada.
- El repositorio completo mide 50,7 GB, ya que aloja varias cuantizaciones; un despliegue solo requiere el fichero GGUF de la variante elegida.

## Enlaces

- Hugging Face: https://huggingface.co/Numaro/NemoChonk-Nano-95B-A7B-Preview-NumaroQ-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE
- Sitio del autor de la cuantizacion: https://numaro.tech
- Ficheros de cuantizacion (rutas relativas citadas en la model card): ./NemoChonk-Nano-95B-A7B-Preview-NumaroQ-IQ2_XXS.gguf y ./NemoChonk-Nano-95B-A7B-Preview-NumaroQ-IQ1_M.gguf
