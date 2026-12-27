# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit es una cuantizacion en 4 bits para Apple MLX del modelo NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16, publicada por Xylolabs. El modelo original de NVIDIA emplea una arquitectura híbrida `nemotron_h` de tipo MoE (mixture of experts) con aproximadamente 30 mil millones de parámetros totales y del orden de 3 mil millones activos por token, disenada para generacion de texto y conversacion con un coste de inferencia bajo relativo a su tamano.

La relevancia de esta variante concreta radica en que traslada un modelo de clase servidor a equipos Apple Silicon mediante cuantizacion mixta (4/6/8 bits con escalado afín y grupo de 64, con normas, escalas y sesgos en BF16), reduciendo el repo a 20,3 GB y permitiendo ejecutar el modelo con hasta 32K de contexto en Mac con 36 GB de memoria unificada. Incluye soporte para decodificacion especulativa MTP en `oMLX >= 0.8.6rc1`.

Con 750 descargas y 1 like en el momento de la consulta, la ficha se dirige a desarrolladores interesados en inferencia local en macOS con protocolo MLX y licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (hibrida, base MoE) |
| Parametros totales | ~30B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | MLX 4-bit OBS con mezcla 4-bit/6-bit/8-bit, afin g=64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 20,3 GB |
| Libreria | mlx (`mlx-lm`) |
| Modelo base | `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (`a9904d24`) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `nemotron_h`, correspondiente al modelo base de NVIDIA Nemotron 3.5 Lightning 30B-A3B. El sufijo del nombre indica un modelo MoE con ~30B parametros totales y ~3B activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. La model card no aporta detalles adicionales sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; estos datos no estan disponibles en la informacion proporcionada.

La publicacion de Xylolabs es una cuantizacion post-entrenamiento con OBS (obfuscated/optimized binary scaling en la nomenclatura del autor) sobre el checkpoint BF16, con precision mixta 4/6/8 bits y afin de grupo 64. La evaluacion de la fidelidad frente a BF16 reporta una divergencia KL media de 0,019470 en WikiText-2 y 0,019010 en prosa held-out, con una tasa de coincidencia top-1 del 94,25% y 94,65% respectivamente. Como comparacion interna, la variante 8-bit del mismo autor baja la KL a 0,004752 y 0,005568 con 97,17% y 97,06% de top-1, a cambio de 34,98 GB de repo.

El autor menciona soporte de decodificacion especulativa MTP (multi-token prediction) en `oMLX >= 0.8.6rc1`, activable con `mtp_enabled = true`; no se publican cifras de aceleracion en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva y modo conversacional (tags `text-generation` y `conversational`).
- Razonamiento y respuesta a instrucciones, segun corresponde al modelo base de NVIDIA; no se detalla en la model card disponible.
- Generacion de codigo: el autor propone explicitamente usarlo como modelo para agentes de programacion via `mlx-lm` (prompt de ejemplo para agentes).
- Soporte de decodificacion especulativa MTP en `oMLX >= 0.8.6rc1`.
- Capacidades multilingues: no disponibles; el campo de idiomas no está poblado en la ficha del repo.
- Tool calling y uso multi-paso: no disponible como dato verificado; el tag `conversational` sugiere soporte de chat multi-turno.
- Vision, audio: no disponibles.

## Casos de uso

- Inferencia local en MacBook Pro con 36 GB de memoria unificada y ventana de 32K: el modelo cabe segun la tabla del autor y permite generar texto y mantener conversaciones largas completamente en local sin GPU dedicada.
- Agentes de programacion en escritorio Apple Silicon: el autor incluye un prompt para que un agente de codigo ejecute el modelo en `mlx-lm`; el formato MoE con ~3B activos mantiene la latencia por token manejable para bucles de llamada a herramientas.
- Chat conversacional de larga duracion: 32K de contexto permiten retener historial extenso en asistentes personales o tecnicos ejecutados en Mac Studio o MacBook Pro con 48-64 GB.
- Servidor de desarrollo interno en Mac mini con 48 GB: la combinacion MLX + `oMLX serve` permite exponer el modelo como servicio local (`omlx serve --model-dir ./models`) para pruebas de integracion antes de llevar el modelo a produccion.
- Prototipado con decodificacion especulativa MTP: permite medir en hardware de escritorio la ganancia de throughput de MTP frente a decodificacion estandar antes de adoptarla en entornos con GPU.
- Evaluacion cualitativa y comparacion de cuantizaciones: el repo incluye cifras de KL y top-1 frente a BF16 y 8-bit, utiles para decidir si la perdida de 4-bit es aceptable en tareas sensibles antes de desplegar.
- Investigacion aplicada sobre arquitecturas MoE hibridas en Apple Silicon: util para experimentar con `nemotron_h` sin acceso a cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Unicamente se reportan metricas de fidelidad de cuantizacion frente al BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS (4/6/8 bits, g=64) | 20,29 GB | 0,019470 | 94,25% | 0,019010 | 94,65% |
| Xylolabs MLX 8-bit (referencia) | 34,98 GB | 0,004752 | 97,17% | 0,005568 | 97,06% |

## Requisitos de hardware

- Repo cuantizado de 20,3 GB: memoria unificada minima recomendada 36 GB en Apple Silicon segun la tabla del autor.
- Configuraciones verificadas por el autor: MacBook Pro 36 GB (32K contexto), MacBook Pro/Mac mini 48 GB, MacBook Pro/Mac Studio 64 GB, Mac Studio 128 GB, Mac Studio Ultra 256 GB, todas a 32K de contexto.
- No cabe en GPUs consumer con 16-24 GB de VRAM en formato MLX; el formato MLX esta orientado a Apple Silicon con memoria unificada.
- Despliegue: `mlx_lm.generate --model Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit --prompt "Hello"` o `omlx serve --model-dir ./models` para servidor local con soporte MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit | ~30B totales / ~3B activos | 32K | 4-bit OBS MLX (20,29 GB) | OpenMDW-1.1 | Hugging Face (MLX) |
| Xylolabs NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit | ~30B totales / ~3B activos | 32K | 8-bit MLX (34,98 GB) | OpenMDW-1.1 | Hugging Face (MLX) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | ~30B totales / ~3B activos | no disponible | BF16 | OpenMDW-1.1 (modelo base) | Hugging Face (BF16) |

No se dispone de alternativas externas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion 4-bit, la fidelidad top-1 frente a BF16 es del 94,25% en WikiText-2 y 94,65% en held-out; tareas sensibles a exponentes pequeños pueden degradarse.
- El recuento de parametros esta sin verificar; los valores de 30B/3B provienen del nombre del modelo y no de una medicion del repo.
- El tamaño del repo es de 20,3 GB, por lo que no es apto para equipos con menos de 36 GB de memoria unificada sin recortar contexto.
- La cuantizacion esta orientada exclusivamente a MLX/Apple Silicon; no es directamente utilizable en vLLM, TGI o llama.cpp sin reconversion.
- Licencia OpenMDW-1.1: es necesario revisar los terminos del modelo base NVIDIA y la nota de atribucion (`NOTICE`) para uso comercial; no se detallan restricciones especificas en la informacion disponible.
- No se especifican idiomas soportados; el rendimiento en castellano u otras lenguas no está documentado.
- No se detallan mitigaciones de sesgos ni tasas de alucinacion para esta variante.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-4bit/
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
