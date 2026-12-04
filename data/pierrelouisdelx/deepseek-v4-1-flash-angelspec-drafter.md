# pierrelouisdelx/deepseek-v4.1-flash-angelspec-drafter

## Resumen

DeepSeek-V4.1-Flash AngelSpec Drafter es un conjunto de pesos de un modelo borrador (drafter) para decodificación especulativa, publicado por el usuario pierrelouisdelx sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash. No se trata de un modelo generativo autónomo, sino de un componente auxiliar que propone tokens candidatos para que el modelo principal los verifique en paralelo, acelerando la inferencia sin alterar la distribución de salida del modelo objetivo. El repositorio incluye además un stack de servicio para una única GPU NVIDIA B200 con gestión híbrida de expertos en HBM y RAM UVA pinned.

El interés del artefacto reside en su enfoque de despliegue: combina un drafter afinado con AngelSpec (optimizador MuonAdamW, ponderación de filas reach_worth y e2e_tv=0.5) con un motor que mantiene precisión FP8 sin pérdidas y una cobertura de expertos del 99,95 % sobre un modelo híbrido MoE de 384 expertos por capa. Según la model card, el sistema alcanza 470,4 tok/s por usuario en decodificación sostenida con contexto de 512k y modo thinking activado sobre una sola B200.

El repositorio ocupa 0,7 GB y se distribuye con licencia MIT. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas reportadas son de rendimiento de servicio y de aceptación del drafter, no de calidad de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base híbrido MoE (DeepSeek-V4.1-Flash); drafter de decodificación especulativa AngelSpec con cabezas MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE híbrido; 384 expertos por capa según la model card) |
| Longitud de contexto | 532.480 tokens (`max_model_len`), 512k efectivos |
| Tipos de cuantizacion | FP8 sin pérdidas (lm_head, shared_experts, q_b); UVA-NF4 Engram de 98 GiB |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`mtp_override.safetensors`) |

## Arquitectura y entrenamiento

El drafter se construye sobre DeepSeek-V4.1-Flash, un transformer híbrido con mezcla de expertos (MoE) de 384 expertos por capa, y se especializa en predicción multi-token (MTP) para decodificación especulativa. El entrenamiento del campeón DSpark se realizó sobre trazas SWE y generales del modelo base con thinking activado, empleando el optimizador MuonAdamW de AngelSpec con ortogonalización de Newton-Schulz por cabeza en `wq_b`, la estrategia `lk_hybrid` con `eta=3.0`, ponderación de filas `reach_worth` y un objetivo `e2e_tv=0.5`. El resultado es un drafter de 11 pasos `nextn` que alimenta la verificación del modelo principal.

El motor de servicio (`serve/hybrid_experts.py`) implementa una poda estática de expertos con `K=128/384` que, según el autor, descarta entre el 6,7 % y el 8,4 % de la masa de enrutamiento y provoca errores de sintaxis y bucles de repetición en código general. Para evitarlo, el sistema eleva la cobertura a `K_TOTAL=288/384` combinando 156 expertos fijados a cargas SWE en GPU, 32 ranuras dinámicas por capa con política CLOCK-LRU de dos oportunidades (188 expertos en HBM) y 132 expertos cacheables por capa en RAM UVA pinned (`cudaHostRegister`, ~88 GiB), más un Engram UVA-NF4 de 98 GiB con coste de 0,006 ms por paso. La promoción asíncrona solapada (`hybrid_uva_async_v4`) se captura dentro de CUDA Graphs de DeepInfer, con sincronización síncrona solo en fallos fríos de top-1 (`MAX_SYNC_MISS=1`) y promoción DMA en `bg_stream` para fallos secundarios (`w_share >= 0.18`, `MAX_BG_MISS=1`).

## Capacidades

- Decodificación especulativa multi-token: propone hasta 11 tokens candidatos por paso (`nextn=11`) para verificación paralela por el modelo principal.
- Aceleración de inferencia sin pérdida de calidad: mantiene precisión FP8 íntegra en `lm_head`, `shared_experts` y `q_b`.
- Soporte de contexto largo: operativo hasta 532.480 tokens con el motor de servicio incluido.
- Modo thinking: entrenado con `THINKING=ON` y token de apertura `<think>=128821` (etiquetas think).
- Cargas de trabajo de edición de código (SWE): el drafter se afina específicamente sobre trazas `swe_code_edit` y `swe_retry_think`.
- Gestión híbrida de expertos en una sola GPU: caché CLOCK-LRU en HBM más respaldo en RAM UVA pinned.
- Captura completa en CUDA Graphs mediante DeepInfer, con flujo asíncrono dedicado para promociones DMA.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Aceleración de asistentes de código en producción: el drafter se integra en el pipeline de decodificación especulativa de DeepSeek-V4.1-Flash para elevar el throughput en tareas de edición de código (`swe_code_edit` reporta 470,4 tok/s por usuario), reduciendo el coste por token en entornos con SLA estrictos.
- Servicio de contexto largo en una sola GPU: con 532.480 tokens de ventana y el motor híbrido UVA, permite atender repositorios completos o documentos extensos sin fragmentar el contexto ni recurrir a múltiples aceleradores.
- Razonamiento multi-paso con thinking activado: las cargas `swe_retry_think` y `rmsnorm_cuda_think` muestran entre 246 y 272 tok/s por usuario de extremo a extremo, adecuado para agentes que reintentan y depuran código de forma iterativa.
- Generación de código CUDA y kernels: la carga `rmsnorm_cuda_think` valida el rendimiento en tareas de programación de bajo nivel donde la latencia de decodificación importa más que el throughput agregado.
- Despliegue en infraestructura de una B200: el stack `serve/run_serve.sh` permite levantar un endpoint compatible con 16 peticiones concurrentes y `max-model-len` de 532.480, útil para equipos que solo disponen de un acelerador de 178 GiB de VRAM.
- Investigación en decodificación especulativa: los pesos `mtp_override.safetensors` y las métricas de aceptación (`AL` de 8,812, paso de 6,96 ms a 512k) sirven como referencia reproducible para comparar drafters DSpark, DFly2 y variantes híbridas.
- Evaluación de políticas de caché de expertos: la configuración CLOCK-LRU de dos oportunidades y el umbral `w_share >= 0.18` son parametrizables, lo que permite estudiar el compromiso entre cobertura de enrutamiento y latencia de promoción.

## Benchmarks y rendimiento

Métricas de servicio verificadas sobre 1× B200 con contexto de 512k, thinking activado y FP8 sin pérdidas:

| Carga de trabajo | `device_forward` (media) | Decodificación sostenida (`completion_TPS`) | Extremo a extremo (`tok/s/u`) |
|---|---:|---:|---:|
| `swe_code_edit` (código de 2,8k) | 9,3 ms (98,6 pasos/s) | 470,4 (pico 483,9) | 140,6 (incluye prefill frío) |
| `swe_retry_think` | 11,5 ms | 316–363 | 272,2 |
| `rmsnorm_cuda_think` | 10,8 ms | 302–363 | 246,3 |
| `quicksort_think` (`finish=stop`) | 11,1 ms | 262–302 | 244,4 |

Comparativa de drafters sobre modelo podado con `K=64`:

| Modelo | `nextn` | Media 12k (`tok/s/u`) | AL a 512k | Paso a 512k | Decodificación pura a 512k (`tok/s/u`) | VRAM |
|---|---:|---:|---:|---:|---:|---:|
| `hb12_angelspec` (DSpark campeón) | 11 | 1.129,6 | 8,812 | 6,96 ms | 1.257,1 | 69,30 GiB |
| `hb12_think` (DSpark previo) | 11 | 1.105,6 | 8,655 | 6,93 ms | 1.245,3 | 69,30 GiB |
| `DFly2-B12` (`ac=4` híbrido FT) | 11 | ~780 (P[1]=1.125,7, AL=10,23) | 6,993 | 9,38 ms | 741,6 | 71,42 GiB |
| `DFly2-B10` (`ac=16` FT) | 9 | ~450 | 7,504 | 9,89 ms | 755,4 | 71,22 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el motor de referencia opera con 178 GiB de VRAM en una NVIDIA B200, más 220 GiB de RAM del sistema para el respaldo UVA pinned.
- GPU recomendadas: NVIDIA B200 (única configuración verificada). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en tarjetas consumer; el modelo base híbrido MoE de 384 expertos por capa y el respaldo de 88 GiB en RAM pinned exceden la VRAM de cualquier GPU doméstica.
- Despliegue: el repositorio incluye `serve/run_serve.sh` con DeepInfer y CUDA Graphs; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 470,4 tok/s por usuario en decodificación sostenida (`swe_code_edit`), 1.257,1 tok/s por usuario en decodificación pura a 512k con el modelo podado a `K=64`.
- Latencia: `device_forward` de 9,3 a 11,5 ms según carga; paso de 6,96 ms a 512k.
- Concurrencia: `--max-concurrent 16` en el lanzamiento de referencia.

## Comparativa con modelos similares

| Modelo | Tipo | `nextn` | AL a 512k | Decodificación pura a 512k (`tok/s/u`) | VRAM | Licencia |
|---|---|---:|---:|---:|---:|---|
| `hb12_angelspec` (este) | Drafter DSpark + AngelSpec | 11 | 8,812 | 1.257,1 | 69,30 GiB | MIT |
| `hb12_think` | Drafter DSpark previo | 11 | 8,655 | 1.245,3 | 69,30 GiB | no disponible |
| `DFly2-B12` | Drafter híbrido `ac=4` | 11 | 6,993 | 741,6 | 71,42 GiB | no disponible |
| `DFly2-B10` | Drafter híbrido `ac=16` | 9 | 7,504 | 755,4 | 71,22 GiB | no disponible |

La comparativa se limita a los drafters reportados en la propia model card; no se dispone de datos de modelos alternativos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere DeepSeek-V4.1-Flash como verificador y no produce salidas válidas por sí solo.
- La poda estática de expertos (`K=128/384`) degrada la calidad en código general (errores de sintaxis y bucles de repetición); el motor híbrido la compensa, pero introduce complejidad operativa y dependencia de la caché en RAM UVA.
- El rendimiento reportado está verificado únicamente en 1× NVIDIA B200 con 178 GiB de VRAM; no hay evidencia de portabilidad a otras GPU.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible; el drafter hereda las características del modelo base.
- Idiomas soportados: no documentados; el entrenamiento se centra en trazas SWE y generales, presumiblemente en inglés.
- La licencia MIT se aplica al repositorio del drafter, pero el uso comercial del modelo base DeepSeek-V4.1-Flash queda sujeto a su propia licencia, no detallada aquí.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- Las métricas de la model card provienen del propio autor y no han sido replicadas de forma independiente.
- La configuración de sincronización (`MAX_SYNC_MISS=1`, `MAX_BG_MISS=1`, `w_share >= 0.18`) es sensible al patrón de enrutamiento; cargas con distribución de expertos distinta a SWE pueden degradar el throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pierrelouisdelx/deepseek-v4.1-flash-angelspec-drafter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
