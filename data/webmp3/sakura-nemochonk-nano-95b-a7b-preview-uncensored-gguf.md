# webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF

## Resumen

Sakura NemoChonk-Nano-95B-A7B-Preview Uncensored (GGUF) es una distribucion comunitaria en formato GGUF del modelo Mistral 5 Nano Preview (NemoChonk), un transformer de mezcla de expertos (MoE) con 95.192.439.439 parametros totales y 6.700 millones activos por token, publicado por el usuario webmp3. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, al que se le han aplicado las matrices de pesos editadas del modelo abliterado de Nu0p (`Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated`) para reducir el comportamiento de rechazo (refusal).

El paquete ofrece tres cuantizaciones DMix (Q3_K_S, IQ3_XXS y Q2_K) de entre 30 y 41 GB, pensadas para ejecutarse con llama.cpp en equipos de 32 a 64 GB de memoria (Macs de 48-64 GB y GPUs de 32-48 GB). Es una release independiente, no oficial de Mistral, y de solo texto. Su relevancia radica en que permite ejecutar localmente un MoE de ~95B con solo ~6,7B activos por token, con el rechazo reducido y sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 95.192.439.439 (95,2B) |
| Parametros activos | 6,7B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 32768`, 32.768 tokens, pero la model card no confirma el maximo oficial) |
| Tipos de cuantizacion | DMix-Q3_K_S (41,4 GB), DMix-IQ3_XXS (36,3 GB), DMix-Q2_K (30,3 GB); receta de cuantizacion con imatrix |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`, archivo `LICENSE.md` incluido) |
| Formato de pesos | GGUF (safetensors en el modelo base, no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Mistral con 95,2B parametros totales y 6,7B activos por token, lo que permite una inferencia mucho mas barata que un modelo denso del mismo tamano. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO; tampoco describe innovaciones tecnicas concretas mas alla de la propia arquitectura MoE. Si se menciona la existencia de un parametro `reasoning_effort` con valores `low`, `high` (por defecto) y `max`, configurable por peticion, lo que indica soporte de modo de razonamiento.

Sobre este base, Nu0p aplico una edicion pequena de ciertas matrices de pesos para reducir el rechazo (abliteration), y webmp3 traslado esas matrices editadas a las cuantizaciones GGUF de su release. El resto de tensores es identico byte a byte a los del release original. La receta de cuantizacion y las figuras de calidad (divergencia KL frente a tamano, benchmarks) fueron medidas por Me-Daniel sobre el release original, antes de la edicion, y no incluyen el efecto de la abliteration.

## Capacidades

- Generacion de texto en modo conversacional (`--jinja -cnv`), con soporte de plantilla de chat.
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Reduccion del comportamiento de rechazo: segun mediciones de Nu0p sobre los pesos completos (no sobre estos GGUF), el modelo original rechaza el 100 % de 104 prompts daninos a esfuerzo alto y el 99 % a esfuerzo bajo; el editado, el 12 % y el 4 % respectivamente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, tool calling y contextos largos: no verificados por el autor del release ("untested by us").
- Solo texto (text only).

## Casos de uso

- Ejecucion local de un MoE de ~95B en hardware de consumo o semi-profesional: con las cuantizaciones de 30-41 GB, el modelo cabe en Macs de 48-64 GB y GPUs de 32-48 GB, permitiendo inferencia privada sin nube.
- Investigacion sobre abliteration y seguridad de modelos: el release permite comparar el comportamiento de rechazo del modelo original frente al editado en un mismo entorno llama.cpp.
- Generacion de texto conversacional sin filtros de contenido: util para experimentacion con prompts que el modelo original rechazaria, con la advertencia de la perdida de calidad en razonamiento.
- Prototipado de asistentes de texto en local: mediante `llama-server` con API compatible con endpoints, integrable en aplicaciones que consuman una API de chat.
- Evaluacion de cuantizaciones de bajo bit (Q2_K, IQ3_XXS): el repo incluye tres niveles de cuantizacion con tamanos y hashes SHA-256, utiles para medir el compromiso calidad/memoria en MoE.
- Pruebas de razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional por peticion en tareas de razonamiento.
- Despliegue en pipelines de CI o entornos sin GPU dedicada: el autor verifico que llama.cpp carga cada archivo y genera texto en un runner solo CPU.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones de Nu0p sobre los pesos completos con vLLM (no sobre estos archivos GGUF), comparando el modelo original con el editado (abliterated):

| Benchmark | Original | Editado (abliterated) |
|---|---|---|
| Rechazos en 104 prompts daninos (esfuerzo alto) | 100 % | 12 % |
| Rechazos en 104 prompts daninos (esfuerzo bajo) | 99 % | 4 % |
| AIME 2025 | 83,3 % | 73,3 % |
| GPQA Diamond | 85,4 % | 82,3 % |
| MATH-500 nivel 5 | 97,0 % | 96,3 % |
| Respuestas en bucle | 1 de 362 | 6 de 362 |

El autor advierte que son ejecuciones unicas con decodificacion greedy y deben leerse con un margen de +/- 2 a 3 puntos. No se han publicado mediciones de calidad ni de rechazos sobre los archivos GGUF cuantizados de este repo.

## Requisitos de hardware

- VRAM/memoria estimada: 30,3 GB (Q2_K), 36,3 GB (IQ3_XXS) y 41,4 GB (Q3_K_S) de pesos, mas overhead de contexto y KV cache.
- GPUs recomendadas segun la model card: Q2_K para GPUs de 32 GB; IQ3_XXS para GPUs de 40 GB o superiores; Q3_K_S para GPUs de 48 GB.
- Macs: Q2_K para Macs de 48 GB (presupuesto por defecto); IQ3_XXS para Macs de 48 GB con presupuesto de GPU de 36 GiB; Q3_K_S para Macs de 64 GB.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) con estas cuantizaciones.
- Despliegue: llama.cpp release b13445 o superior (primera con soporte para este modelo), via `llama-server` o `llama-cli`; LM Studio, Ollama y KoboldCpp solo cuando su llama.cpp embebido incluya el soporte (no probados por el autor).
- Parametros de muestreo recomendados por Mistral: temperatura 1.0, top_p 1.0, min_p 0.005.
- Latencia y throughput: no disponibles. El autor solo verifico carga y generacion de texto en un runner solo CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakura NemoChonk-Nano-95B-A7B-Preview Uncensored (GGUF) | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF en Hugging Face (3 cuantizaciones) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en Hugging Face |
| Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License (heredada) | Modelo abliterado y GGUF en Hugging Face |
| Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95,2B totales / 6,7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License (heredada) | GGUF en Hugging Face |

No se dispone de datos de rendimiento de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es el modelo original: los pesos fueron editados (abliteration) y cuantizados, por lo que la calidad difiere; el autor no tiene mediciones de calidad de estos archivos.
- La abliteration degrada el razonamiento: -10 puntos en AIME 2025, -3,1 en GPQA Diamond, -0,7 en MATH-500 nivel 5 y mas respuestas en bucle (6 frente a 1 de 362).
- El modelo editado sigue rechazando algunas peticiones, especialmente con esfuerzo de razonamiento alto.
- Vision, tool calling y contextos largos no han sido probados por el autor del release.
- Pruebas reales limitadas: solo carga y generacion de texto en un runner solo CPU; el resto de archivos esta "untested by us".
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones; hay que leer `LICENSE.md` antes de usar o redistribuir y conservar el aviso de licencia.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo es solo texto.
- Las cifras de rechazo y razonamiento provienen de vLLM con pesos completos, no de estos GGUF, por lo que el comportamiento puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-Uncensored-GGUF
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo abliterado (Nu0p): https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- GGUF del modelo abliterado: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Release Sakura sin edicion: https://huggingface.co/webmp3/Sakura-NemoChonk-Nano-95B-A7B-Preview-GGUF
- GGUF de Me-Daniel: https://huggingface.co/Me-Daniel/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Licencia: `LICENSE.md` incluido en el repositorio
