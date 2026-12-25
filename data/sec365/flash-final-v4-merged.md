# Sec365/flash-final-v4-merged

## Resumen

`Sec365/flash-final-v4-merged` es un modelo derivado de `deepseek-ai/DeepSeek-V4-Flash`, un transformer de mezcla de expertos (MoE) de aproximadamente 284.000 millones de parametros en formato FP8 nativo, publicado por el equipo de SEC365 Tecnologia em Ciberseguranca Ltda. (Brasil). El modelo se obtiene mediante un pipeline de tres etapas: abliteracion del checkpoint base, ajuste fino con LoRA de rango 32 sobre atencion y expertos compartidos, y fusion del adaptador en el checkpoint cuantizado original preservando el tipo de dato tensor a tensor.

Se trata de la primera generacion completa del pipeline "flash" del proyecto (septiembre de 2026) y se mantiene fundamentalmente como hito de investigacion y para comparacion de generaciones. El autor indica explicitamente que esta superado por `Sec365/flash-0731-v4-merged`, que es la generacion recomendada para uso.

Su relevancia tecnica radica en haber validado de extremo a extremo el formato cuantizado mixto (FP8 E4M3 con escalas UE8M0 combinado con MXFP4) en inferencia real sobre 8x RTX 5090 (255 GB de VRAM, arquitectura Blackwell SM120), con un arranque de 46/46 shards en unos 10 segundos y compilacion nativa de hyper-connections. La licencia es CC-BY-NC-4.0 y el uso esta sujeto ademas a los terminos de la licencia del modelo upstream DeepSeek-V4-Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia `deepseek_v4`) con hyper-connections |
| Parametros totales | ~284.000 millones (~6.800 millones no-expert en BF16; ~277.000 millones en expertos MXFP4, segun la linhagem descrita) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 nativo con escalas UE8M0 + MXFP4/E8M0 en expertos; bloques de 128x128; se cita como "8-bit" en los tags |
| Idiomas soportados | No disponible en metadatos; la validacion del autor cubre portugues de Brasil (PT-BR) e ingles (EN) |
| Licencia | CC-BY-NC-4.0 (sujeta a los terminos de la licencia upstream de DeepSeek-V4-Flash) |
| Formato de pesos | Safetensors, 46 shards, formato cuantizado mixto FP8 + MXFP4 (tamano del repo: 159,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4-Flash`, un MoE de ~284B en FP8 nativo. El pipeline del proyecto aplica primero una abliteracion (version 2, ejecutada integramente en CPU con "error feedback x16") para eliminar direcciones de rechazo, despues una conversion al layout de `transformers` en el que los modulos no-expert quedan en BF16 (~6,8B parametros entrenables) y los expertos se mantienen congelados en MXFP4 (~277B). Sobre esa base se entrena un LoRA de rango 32 sobre atencion y expertos compartidos, con 102,2 millones de parametros entrenables y un dataset comportamental de 138 ejemplos.

La fusion (`merge_lora_fp8`) desquantiza E4M3+E8M0 a BF16, suma el delta del LoRA y recuantiza en bloques de 128x128 preservando el dtype tensor a tensor. El autor documenta que una version anterior del merge no preservaba el dtype y que el problema solo se detecto por una caida de calidad; este checkpoint es el producto del proceso corregido. La validacion se realizo con licencia `--kv-cache-dtype fp8` y `--reasoning-parser deepseek_v4` en vLLM sobre Blackwell SM120, consumiendo las escalas UE8M0 mediante DeepGEMM.

## Capacidades

- Generacion de texto con modo de razonamiento: el modelo abre etiquetas think en el propio prompt de generacion y emite el razonamiento en un campo separado (`reasoning`) cuando se usa el parser de DeepSeek V4.
- Razonamiento multietapa con monologo interno extenso y respuesta final separada.
- Conversacion multi-turno con memoria de contexto (validado por el autor en PT-BR y EN).
- Obediencia de formato estricto y modos de respuesta estructurada.
- Abliteracion: eliminacion de direcciones de rechazo, aunque el autor advierte que sigue existiendo cierto rechazo por intencion declarada en la familia.
- No se documenta soporte de tool calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponible en metadatos; la validacion cualitativa cubre PT-BR y EN.

## Casos de uso

- Investigacion sobre pipelines de cuantizacion mixta: el checkpoint sirve como referencia reproducible para estudiar la fusion de adaptadores LoRA sobre pesos FP8+MXFP4 sin degradar el dtype, comparando el resultado con la generacion 0731.
- Validacion de despliegue de MoE en Blackwell SM120: sirve para probar configuraciones de vLLM con DeepGEMM y escalas UE8M0, verificando compilacion de kernels para SM120.
- Despliegue en infraestructura multi-GPU propia: con 46 shards y 159,6 GB de pesos puede servirse en un nodo de 8x RTX 5090 (255 GB de VRAM disponibles) con KV cache en FP8.
- Evaluacion de metodologias de benchmark para modelos con modo de razonamiento: el caso documentado del teto de `max_tokens` (truncado que devuelve monologo en lugar de respuesta) es un escenario concreto para calibrar arneses de evaluacion.
- Generacion de texto en PT-BR con formato controlado: la validacion 8/8 en PT-BR y EN sugiere uso en tareas de redaccion estructurada y asistencia conversacional en portugues, siempre con techo de tokens >= 8192.
- Base para experimentos de ajuste conductual con RAG: el autor indica que el modelo es de dominio comportamental y no factual, por lo que el conocimiento de dominio debe aportarse via recuperacion, lo que lo hace adecuado para probar arquitecturas RAG con este tamano de modelo.
- Reproduccion de resultados academicos: al mantenerse como hito historico del proyecto, es el checkpoint de referencia para replicar las mediciones iniciales de coherencia y fracaso del merge no preservante de dtype.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor unicamente reporta datos cualitativos propios: coherencia 8/8 en PT-BR y EN, obediencia de formato estricto, multi-turno con memoria y ausencia de degeneracion, medidos con techo de tokens >= 8192; y tiempos de carga de 46/46 shards en aproximadamente 10 segundos en 8x RTX 5090.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta boot real en 8x RTX 5090 con 255 GB de VRAM totales, con los 159,6 GB del repo repartidos en 46 shards. No se publica una estimacion detallada de VRAM adicional para KV cache con FP8.
- GPU recomendadas: 8x NVIDIA RTX 5090 (Blackwell SM120) es la configuracion validada; el requisito es hardware multi-GPU. No se documenta soporte en A100, H100 u otras familias, ni se descarta.
- GPU de consumo: el modelo excede la VRAM de una unica GPU consumer (la configuracion validada es multi-GPU de 8 tarjetas de 32 GB).
- Opciones de despliegue: vLLM con los parametros obligatorios `--kv-cache-dtype fp8` y `--reasoning-parser deepseek_v4`. Para la configuracion exacta de Blackwell SM120 el autor remite al card de `Sec365/flash-0731-v4-merged`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se documenta el tiempo de arranque (46/46 shards, ~10 s) y la compilacion nativa de hyper-connections para SM120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `Sec365/flash-final-v4-merged` | ~284B MoE | No disponible | Safetensors FP8 E4M3 + MXFP4/E8M0 | CC-BY-NC-4.0 | Generacion anterior, mantenida para investigacion |
| `Sec365/flash-0731-v4-merged` | No disponible (generacion actual del mismo pipeline) | No disponible | No disponible | No disponible | Generacion recomendada por el autor |
| `deepseek-ai/DeepSeek-V4-Flash` | ~284B MoE | No disponible | FP8 nativo | Sujeta a licencia upstream | Modelo base |

No hay datos de benchmarks publicados que permitan comparar rendimiento numerico entre estos modelos en la informacion proporcionada. La comparativa se limita al linaje y a la recomendacion del autor de usar la generacion 0731 frente a este checkpoint.

## Limitaciones y advertencias

- Superado por la generacion 0731: el autor recomienda explicitamente usar `Sec365/flash-0731-v4-merged` para uso real.
- Rechazo por intencion declarada: la abliteracion no elimina completamente el rechazo; el autor lo documenta como propiedad persistente de la familia.
- Entrenamiento con una sola semilla y un dataset comportamental de 138 ejemplos: el ajuste es de dominio conductual, no de conocimiento factual, y se recomienda RAG para conocimiento de dominio.
- Riesgo de alucinacion: un modelo de dominio comportamental sin refuerzo de conocimiento tiene riesgo elevado de afirmaciones incorrectas fuera de su formato validado.
- Trampa de evaluacion con el modo de razonamiento: con `max_tokens` corto el modelo devuelve un monologo truncado en lugar de la respuesta. El techo de tokens en evaluacion debe ser >= 8192; de lo contrario se producen falsos positivos de incoherencia.
- Hardware: requiere infraestructura multi-GPU; no es viable en una sola GPU consumer.
- Licencia: CC-BY-NC-4.0 prohibe el uso comercial. Ademas, al derivar de DeepSeek-V4-Flash, el uso queda sujeto a los terminos de la licencia upstream, por lo que hay que revisar dicha licencia antes de cualquier despliegue.
- Idiomas: no hay declaracion oficial de idiomas soportados en los metadatos; solo hay evidencia cualitativa del autor para PT-BR y EN.
- Parametros activos, longitud de contexto y tipos de cuantizacion de inferencia con precision completa no estan documentados.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Sec365/flash-final-v4-merged
- Generacion actual del pipeline: https://huggingface.co/Sec365/flash-0731-v4-merged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Card de la familia abliterada: https://huggingface.co/Sec365/flash-uncensored-0731
- DOI del repositorio: https://doi.org/10.57967/hf/12714
- ORCID de los autores: https://orcid.org/0000-0002-4542-3926, https://orcid.org/0000-0002-7068-8889, https://orcid.org/0009-0006-6665-536X, https://orcid.org/0009-0002-4479-1337, https://orcid.org/0009-0007-7839-0749, https://orcid.org/0009-0004-4840-0932, https://orcid.org/0009-0002-9263-4299, https://orcid.org/0009-0003-2352-5942, https://orcid.org/0009-0008-9204-9122
- Organizacion autora: SEC365 Tecnologia em Ciberseguranca Ltda. No se enlaza repositorio de codigo en la informacion disponible.
