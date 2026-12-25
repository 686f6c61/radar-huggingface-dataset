# ProprietaryLegal/DeepSeek-V4-Flash-V100

## Resumen

DeepSeek-V4-Flash-V100 es un repositorio de recetas de despliegue y parches para ejecutar el modelo DeepSeek-V4-Flash (un transformer disperso tipo MoE de 284B parametros totales y unos 13B activos) sobre ocho tarjetas NVIDIA V100-SXM2-32GB de 2017 mediante llama.cpp. No contiene pesos: los pesos son los ficheros GGUF de unsloth (`UD-Q4_K_XL`, 144 GiB en 5 shards), y lo que publica este repositorio son parches, notas de investigacion y mediciones.

El trabajo lo firma Nick Mermiges, fundador de PLI Labs (ProprietaryLegal), orientado a despliegue legal on-premises sobre hardware propio. Su relevancia es doble: por un lado documenta por primera vez mediciones de DeepSeek-V4-Flash en la generacion Volta (sm70), con 12,9 tok/s de generacion y 205-209 tok/s de lectura de prompt con 8K tokens de contexto; por otro, identifica y reporta el fallo de llama.cpp que hacia que el modelo devolviera texto incoherente con la cache K cuantizada (`--cache-type-k q8_0`) manteniendo un endpoint `/health` sano.

El repositorio esta marcado como superseded: para DeepSeek-V4.1-Flash sobre ocho o doce V100 existen recetas posteriores (Volta 8X AmPLIfy y Volta 12X AmPLIfy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (sparse attention) tipo mixture-of-experts, segun la model card del modelo base |
| Parametros totales | 284B |
| Parametros activos | ~13B |
| Longitud de contexto | 8192 tokens en la receta medida (`-c 8192`); limite maximo del modelo base: no disponible |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (144 GiB, 5 ficheros) de unsloth; cache KV en f16 recomendada (q8_0 requiere llama.cpp posterior al 2026-07-07 o parches) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache-2.0 (texto y parches del repositorio; el modelo base tambien es Apache-2.0) |
| Formato de pesos | GGUF (no incluidos en este repositorio) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash, de arquitectura transformer con atencion dispersa y diseno mixture-of-experts: 284B parametros en total con aproximadamente 13B activos por token. El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; toda la informacion se centra en el servido en Volta.

La innovacion tecnica documentada es de infraestructura, no de entrenamiento. Con una cache KV cuantizada, llama.cpp aplica una rotacion de la clave; en este modelo esa rotacion lo sacaba de su atencion dispersa a un camino de respaldo con matematicas incorrectas, produciendo texto incoherente en CPU y CUDA. La incidencia se reporto en llama.cpp el 2026-07-07 (issue #25382) y se corrigio ese mismo dia upstream (PR #25202). El repositorio incluye cuatro parches que desactivan la rotacion para este modelo, un conjunto experimental `patches-rotation-aware/` que hace la rotacion correctamente (un 6,8 % mas lento en decodificacion, con una sola ejecucion de prueba) y un experimento de tensor parallel (`patches-tensor-parallel/`) que carga en ocho tarjetas pero falla en un assert al empezar a generar.

## Capacidades

- Generacion de texto en contexto largo: en las pruebas se recupera una frase exacta dentro de un prompt de unos 7.000 tokens.
- Redaccion y cribado legal: el autor reporta una pantalla de redaccion legal con 6 aciertos de 6.
- Ejecucion de inferencia en GPU Volta mediante llama.cpp compilado con `-DCMAKE_CUDA_ARCHITECTURES=70`.
- Servido como endpoint HTTP con `/health` via `llama-server`.
- Reparto por capas entre tarjetas (`-sm layer`) y FlashAttention (`-fa 1`) con cache KV en f16.
- No hay evidencia en este repositorio de tool calling, function calling, agentes, capacidades multimodales ni soporte de audio: no disponible.

## Casos de uso

- Despliegue legal on-premises: el repo esta orientado a ejecutar un modelo de 284B sin salir de hardware propio, con pesos abiertos y licencia Apache-2.0, para organizaciones que no pueden enviar documentos a APIs externas.
- Aprovechamiento de parques de V100 existentes: permite dar uso a tarjetas V100-SXM2-32GB de 2017 sin migrar a A100/H100, con 12,9 tok/s por peticion y una decodificacion predecible.
- Revision de documentos extensos: con 8K de contexto y 205-209 tok/s de lectura de prompt, se pueden procesar contratos y escritos de miles de tokens y localizar pasajes concretos.
- Redaccion asistida con verificacion posterior: el cribado legal 6/6 documentado sirve como base para borradores que un abogado revisa, no para salida automatica.
- Reproduccion de incidencias de servido: los parches y `RESEARCH-NOTES.md` permiten a otros equipos diagnosticar cache KV cuantizada y atencion dispersa en llama.cpp.
- Referencia para portar recetas a otras generaciones: el mismo patron (reparto por capas, FlashAttention, f16 en cache) se reutiliza en las recetas Volta 8X y 12X AmPLIfy para DeepSeek-V4.1-Flash.
- Evaluacion interna de infraestructura: las cifras de escalado (10 tarjetas rinden casi igual y 14 caen a la mitad por trafico PCIe) sirven para dimensionar nodos antes de comprar hardware.

## Benchmarks y rendimiento

| Medicion (8x V100-SXM2-32GB, una peticion) | Resultado |
|---|---|
| Generacion | 12,9 tok/s |
| Lectura de prompt de 8K tokens | 205 a 209 tok/s |
| Escalado a 10 tarjetas | Aproximadamente igual |
| Escalado a 14 tarjetas | Aproximadamente la mitad de velocidad (cruza entre placas por PCIe con mas frecuencia) |
| Prueba funcional | Pantalla de redaccion legal 6 de 6; recuperacion literal de una frase en un prompt de unos 7.000 tokens |
| Sobrecoste del parche de rotacion correcta | ~6,8 % mas lento en decodificacion |

Condiciones: `llama-bench`, 3 ejecuciones, reparto por capas, FlashAttention activada, cache KV en f16, 245 W por tarjeta y `-b 2048 -ub 1024` para los 12,9 tok/s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM necesaria: pesos `UD-Q4_K_XL` de 144 GiB, que exigen el reparto entre varias tarjetas; con 8x V100-SXM2-32GB (256 GB) queda margen para cache KV.
- GPUs recomendadas: 8x NVIDIA V100-SXM2-32GB, generacion Volta (sm70), compilando con `CMAKE_CUDA_ARCHITECTURES=70`.
- Escalado: 10 tarjetas aportan poco o nada extra; 14 tarjetas rinden aproximadamente la mitad por el trafico PCIe entre placas.
- Cabida en GPU consumer: no disponible con estos pesos; el modelo requiere 144 GiB solo en pesos, por lo que no entra en una GPU consumer individual.
- Despliegue: llama.cpp (`llama-server`), con soporte de `-ngl 999`, `-sm layer`, `-fa 1`, `-b 2048`, `-ub 1024`, `-c 8192`. El tensor parallel en llama.cpp no esta operativo en este repositorio (falla en un assert).
- Cache KV: f16 recomendada; q8_0 solo con llama.cpp posterior al 2026-07-07 o con los parches incluidos.
- Latencia y throughput: 12,9 tok/s de generacion y 205-209 tok/s de lectura de prompt con 8K; no se publican percentiles de latencia ni prestaciones bajo concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en V100 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash (este repo) | 284B totales, ~13B activos | 8192 en la receta | 12,9 tok/s generacion; 205-209 tok/s prompt | Apache-2.0 | GGUF en unsloth; parches y notas en este repo |
| DeepSeek-V4.1-Flash-1017 (Volta 8X AmPLIfy) | no disponible | no disponible | Receta sucesora sobre 8x V100; sin cifras en la informacion disponible | no disponible | Repositorio GitHub enlazado |
| DeepSeek-V4.1-Flash-1214 (Volta 12X AmPLIfy, NVFP4) | no disponible | no disponible | Receta sucesora sobre 12x V100; sin cifras en la informacion disponible | no disponible | Repositorio GitHub enlazado |
| Modelos GGUF de llama.cpp sobre V100 en general | no disponible | no disponible | no disponible | Variable | Disponible |

La informacion proporcionada no incluye modelos comparables de otros fabricantes en la misma categoria y generacion de GPU.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar los GGUF de unsloth no es ejecutable.
- Receta obsoleta: el propio autor la marca como superseded en favor de DeepSeek-V4.1-Flash con las recetas Volta 8X y 12X.
- Los parches estan hechos para un branch de llama.cpp de julio de 2026 (commit `8e7f3c017`), no para versiones recientes.
- Riesgo de salida incoherente con cache KV cuantizada en versiones antiguas de llama.cpp; se recomienda `--cache-type-k f16`.
- El parche de rotacion correcta solo se valido con una ejecucion; el autor lo califica de no probado.
- El tensor parallel esta sin terminar y aborta al generar.
- Escalado no monotono: pasar de 10 a 14 tarjetas reduce el rendimiento a la mitad.
- No hay datos de benchmarks estandar ni de sesgos del modelo base en la informacion disponible.
- Requisitos de idioma y de contexto maximo del modelo base, no disponibles.
- Nada de lo publicado constituye asesoramiento legal, segun el propio aviso del autor.
- Licencia Apache-2.0 en el modelo base y en los parches; llama.cpp es MIT y los GGUF proceden de unsloth.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/DeepSeek-V4-Flash-V100
- Repositorio GitHub: https://github.com/ProprietaryLegal/deepseek-v4-flash-v100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Pesos GGUF (unsloth): https://huggingface.co/unsloth/DeepSeek-V4-Flash-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue #25382 (incidencia de cache K cuantizada): https://github.com/ggml-org/llama.cpp/issues/25382
- PR #25202 (correccion upstream): https://github.com/ggml-org/llama.cpp/pull/25202
- Confirmacion en build limpio (#26423): https://github.com/ggml-org/llama.cpp/issues/26423
- Branch del parche: https://github.com/Mermiges/llama.cpp/tree/ds4-volta-fix
- Branch de rotacion correcta: https://github.com/Mermiges/llama.cpp/tree/ds4-rotation-aware
- Branch de tensor parallel: https://github.com/Mermiges/llama.cpp/tree/ds4-tensor-parallel
- Receta sucesora Volta 8X: https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Receta sucesora Volta 12X: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Web de PLI Labs: https://proprietarylegal.ai
- Labs: https://proprietarylegal.ai/labs.html
- Investigacion: https://proprietarylegal.ai/research/index.html
- GitHub del autor: https://github.com/ProprietaryLegal
- Hugging Face del autor: https://huggingface.co/ProprietaryLegal
