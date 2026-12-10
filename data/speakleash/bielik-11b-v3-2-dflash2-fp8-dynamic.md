# speakleash/Bielik-11B-v3.2-DFlash2-FP8-Dynamic

## Resumen

Bielik-11B-v3.2-DFlash2-FP8-Dynamic es un modelo borrador (draft model) para decodificacion especulativa, publicado por SpeakLeash y disenado para acelerar la inferencia de Bielik-11B-v3.2-Instruct, el modelo instructivo de 11 mil millones de parametros de la familia Bielik. No es un modelo de proposito general: su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, reduciendo la latencia por token generado sin alterar la distribucion de salida del modelo grande.

El artefacto empaquetado contiene 1.234.060.544 parametros en formato safetensors (aproximadamente 1,3 GB de repositorio) y se distribuye cuantizado en FP8 dinamico mediante el formato compressed-tensors, con pesos E4M3 por canal y activaciones FP8 por token calculadas en tiempo de ejecucion. Esto reduce la huella de memoria del borrador y permite mantenerlo residente junto al modelo objetivo en la misma GPU.

La relevancia de esta publicacion es practica: la decodificacion especulativa es una de las tecnicas mas eficaces para mejorar el throughput en cargas de generacion autoregresiva, y disponer de un borrador ya entrenado, cuantizado y compatible con vLLM elimina el trabajo de entrenamiento y conversion que normalmente requiere adoptar esta tecnica. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`), borrador para decodificacion especulativa DFlash |
| Parametros totales | 1.234.060.544 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones FP8 por token, formato compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) + `mask_embedding.pt` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre una arquitectura transformer con tag `qwen3`, derivado de SPKL-Internal/Bielik-11B-v3.2-DFlash2. Su entrenamiento esta orientado a predecir secuencias de tokens futuros que el modelo objetivo Bielik-11B-v3.2-Instruct acepta o rechaza mediante verificacion paralela. La model card menciona un "dedicated trained mask embedding" (embedding de mascara entrenado especificamente) que se conserva en el fichero `mask_embedding.pt` y que ocupa el token 32127; este embedding es parte del mecanismo DFlash y debe cargarse correctamente para que la decodificacion especulativa funcione como se espera.

El checkpoint distribuido aqui aplica cuantizacion FP8 dinamica: los pesos se almacenan en E4M3 con escala por canal y las activaciones se cuantizan por token en tiempo de ejecucion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un borrador, es previsible que el entrenamiento se haya centrado en la prediccion de continuaciones de texto del modelo objetivo y no en alineamiento conversacional.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa con el metodo DFlash, con un valor recomendado de `num_speculative_tokens` igual a 15.
- Aceleracion de la inferencia de Bielik-11B-v3.2-Instruct sin modificar la distribucion de probabilidad del modelo objetivo (la verificacion garantiza correccion estadistica).
- Integracion nativa con vLLM mediante `--speculative-config` y el backend de atencion `flash_attn`.
- Soporte del embedding de mascara entrenado (token 32127) necesario para el esquema DFlash.
- No es un modelo para uso directo en chat, razonamiento, codigo o tool calling: su unica funcion es servir como borrador.
- Capacidades multilingues: no disponibles como modelo independiente; hereda el comportamiento del modelo objetivo solo a traves de la verificacion.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Bielik-11B-v3.2-Instruct con este borrador en vLLM reduce el tiempo por token en cargas interactivas, lo que mejora la experiencia en asistentes conversacionales con requisitos de respuesta rapida.
- Generacion de codigo en produccion: en pipelines que invocan al modelo instructivo para autocompletado o generacion de parches, el borrador disminuye la latencia por token y aumenta el throughput del endpoint sin cambiar las respuestas finales.
- Procesamiento por lotes de documentos largos: al mantener el modelo objetivo y el borrador en la misma GPU, se puede servir resumen o extraccion sobre lotes grandes con mayor tokens por segundo y menor coste por peticion.
- Despliegue en una sola GPU: al ocupar el borrador cuantizado en FP8 alrededor de 1,3 GB, es viable mantenerlo residente junto al modelo objetivo en GPUs de 24 GB o superiores, habilitando decodificacion especulativa en infraestructura de gama media.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia reproducible para medir la ganancia de DFlash frente a decodificacion especulativa clasica o decodificacion estandar en el mismo hardware.
- Reduccion de costes en API interna: al mejorar el throughput por GPU, se reduce el numero de instancias necesarias para atender un volumen dado de peticiones, con el consiguiente ahorro en cloud.
- Investigacion sobre decodificacion especulativa: el par objetivo-borrador y el embedding de mascara entrenado permiten estudiar tasas de aceptacion y ajustar `num_speculative_tokens` de forma empirica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion, aceleracion medida ni comparaciones con otros borradores.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,3 GB en FP8 (coincide con el tamano del repositorio); hay que sumar la memoria del modelo objetivo Bielik-11B-v3.2-Instruct, que en FP8 ronda los 11-12 GB y en BF16 alrededor de 22 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para servir el par completo; en GPUs de 24 GB es posible con el objetivo cuantizado en FP8.
- Cabe en GPU de consumo: si, siempre que el modelo objetivo se sirva cuantizado (por ejemplo, FP8 u 8 bits) y se reserve memoria para el KV cache.
- Opciones de despliegue: vLLM es el soporte documentado, con `--attention-backend flash_attn`, `--max-num-batched-tokens 4096` y `--speculative-config '{"method":"dflash","model":"./Bielik-11B-v3.2-DFlash2-FP8-Dynamic","num_speculative_tokens":15}'`. No se documentan llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; dependeran de la tasa de aceptacion del borrador y del hardware. La configuracion recomendada sugiere 15 tokens especulativos por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash2-FP8-Dynamic | 1,23 B (borrador) | no disponible | Borrador especulativo DFlash para Bielik-11B-v3.2-Instruct | Apache 2.0 | Hugging Face |
| Bielik-11B-v3.2-DFlash2 (original) | no disponible | no disponible | Borrador especulativo sin cuantizar | no disponible | Hugging Face (SPKL-Internal) |
| Bielik-11B-v3.2-Instruct | ~11 B | no disponible | Modelo objetivo instructivo | no disponible | Hugging Face (SPKL-Internal) |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con otros borradores especulativos de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse para generar respuestas directamente; su salida solo tiene sentido verificada por Bielik-11B-v3.2-Instruct.
- La aceleracion depende de la tasa de aceptacion; si el dominio de la tarea difiere del entrenamiento del borrador, la ganancia puede ser marginal o incluso negativa.
- Requiere cargar correctamente el embedding de mascara (`mask_embedding.pt`, token 32127); la model card indica verificar en los logs de vLLM que se ha cargado el embedding dedicado.
- El ejemplo de la model card referencia rutas de SPKL-Internal en lugar de speakleash; conviene ajustar el identificador del modelo objetivo y del borrador a las rutas locales reales.
- Sesgos y riesgo de alucinacion: no evaluados de forma independiente para este artefacto; al ser un borrador, los sesgos del modelo objetivo se manifiestan solo tras la verificacion.
- Idiomas y contexto: no disponibles; deben consultarse en la ficha de Bielik-11B-v3.2-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo puede tener condiciones distintas que deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2-FP8-Dynamic
- Modelo base (borrador sin cuantizar): https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash2
- Modelo objetivo: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-Instruct
- Repositorio de referencia del autor: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash2/tree/8e81ebba9c16703b5a61b3093aaf4cbae2f1de23
- Organizacion SpeakLeash: https://huggingface.co/speakleash
