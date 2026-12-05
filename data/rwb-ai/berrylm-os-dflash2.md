# rwb-ai/BerryLM-OS-DFlash2

## Resumen

BerryLM-OS-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por rwb-ai como complemento del modelo objetivo BerryLM-OS. No es un modelo de lenguaje autonomo: su funcion es proponer bloques de tokens que el modelo principal verifica en una sola pasada, acelerando la generacion sin alterar la distribucion de salida. Se basa en la tecnica DFlash 2 de block-diffusion drafting, que predice un bloque completo de 7 tokens de forma paralela en lugar de secuencialmente.

El modelo tiene aproximadamente 407 millones de parametros propios en bf16 (815 MB), con 5 capas decodificadoras de tamano oculto 2048 y 16 cabezas de consulta frente a 2 cabezas clave-valor. Se condiciona sobre los estados ocultos de las capas 3, 11, 20, 28 y 37 de BerryLM-OS, proyectados a 2048 dimensiones y normalizados, sobre una ventana deslizante de 2048 posiciones de contexto. Los embeddings de tokens y la cabeza LM se comparten con el modelo objetivo y no se almacenan en este repositorio.

Su relevancia es practica: permite acelerar la inferencia de BerryLM-OS en vLLM, SGLang y llama.cpp manteniendo exactamente la misma distribucion de salida gracias al muestreo por rechazo. La licencia Apache 2.0 y su reducido tamano lo hacen desplegable en hardware modesto como componente auxiliar. Los idiomas soportados son rus e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 5 capas con block-diffusion drafting (DFlash 2) |
| Parametros totales | 407.480.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 posiciones sobre features del objetivo; bloque de 8 posiciones (1 ancla + 7 borradores) |
| Tipos de cuantizacion | bf16 (pesos nativos); GGUF BF16 para llama.cpp |
| Idiomas soportados | ru, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El borrador es un transformer decodificador de 5 capas con tamano oculto 2048, 16 cabezas de consulta y 2 cabezas clave-valor de dimension 256, y MLP de 6144. Incorpora dos anadidos propios de DFlash 2: convoluciones agrupadas dinamicas de dos tomas en cada capa y un selector de candidatos de rango 256 que reasigna puntuaciones a los 16 tokens mas probables de cada posicion para elegir la ruta borrador. La entrada es un bloque de 8 posiciones compuesto por el ultimo token aceptado (ancla) y 7 tokens de mascara (id 180215); las 7 predicciones se generan de forma simultanea. El modelo atiende a las features del objetivo sobre una ventana deslizante de 2048 posiciones y al propio bloque en ambas direcciones.

El entrenamiento se realizo con la libreria speculators del proyecto vLLM, usando una implementacion propia del objetivo de DFlash 2 (no publicado por el autor original). El conjunto de entrenamiento contiene aproximadamente 0,94 millones de secuencias (2,4 mil millones de tokens) cuyas respuestas genero el propio BerryLM-OS con temperatura 1,0, top-p 0,95 y top-k 20; el 60 % con razonamiento activado y el 40 % sin el. Se entrenaron 6 epocas con tamano de bloque 8. Cada token emitido pasa por verificacion del modelo objetivo mediante muestreo por rechazo, de modo que el borrador solo altera la velocidad, no la distribucion de salida (salvo diferencias de coma flotante por el computo por lotes).

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa: propone bloques de 7 tokens en una sola pasada.
- Aceleracion de inferencia sobre BerryLM-OS sin cambiar la distribucion de salida gracias al muestreo por rechazo.
- Compatibilidad con decodificacion probabilistica (`draft_sample_method: probabilistic`) o codiciosa (greedy) segun configuracion.
- Integracion con vLLM (metodo `dflash`, PR #57384), SGLang (algoritmo `DFLASH`, PR #55435) y llama.cpp (tipo `draft-dflash`, PR #30234).
- Soporte de tool calling y parser de razonamiento heredados del modelo objetivo (flags `--tool-call-parser berrylm`, `--reasoning-parser berrylm`).
- Idiomas: rus e ingles, heredados de la distribucion de entrenamiento de BerryLM-OS.
- No es un modelo autonomo: no genera texto por si mismo fuera del bucle especulativo.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar BerryLM-OS con `--spec-model rwb-ai/BerryLM-OS-DFlash2 --spec-method dflash --spec-tokens 7` reduce la latencia por token al verificar bloques de 7 en una pasada, manteniendo la calidad del modelo objetivo.
- Servicio de chat de baja latencia con SGLang: configurar `--speculative-algorithm DFLASH --speculative-num-draft-tokens 8` permite servir conversaciones multi-turno con menor tiempo hasta el primer token efectivo en el flujo de decodificacion.
- Despliegue en local con llama.cpp y GGUF: usar `BerryLM-OS-Q6_K.gguf` junto con `BerryLM-OS-DFlash2-BF16.gguf` en `llama-server` con `--spec-type draft-dflash` para entornos de escritorio o estaciones sin GPUs de datacenter.
- Pipelines de generacion de codigo asistida: al heredar tool calling y parser de razonamiento de BerryLM-OS, el par objetivo-borrador puede integrarse en asistentes de IDE o CI/CD donde la latencia de autocompletado es critica.
- Reduccion de coste en inferencia por lotes: al aumentar los tokens aceptados por paso de verificacion, se reduce el numero de pasos del modelo grande, bajando el coste computacional por token emitido en tareas de resumen o extraccion.
- Evaluacion e investigacion en decodificacion especulativa: sirve como referencia reproducible de DFlash 2 sobre un objetivo abierto, util para comparar estrategias de drafting (probabilistico frente a greedy) y tamanos de bloque.
- Prototipado de asistentes en ruso e ingles: adecuado para demos y entornos de investigacion donde se necesita un par objetivo-borrador ligero con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 815 MB en bf16 (0,41 B de parametros propios); los embeddings y la cabeza LM se comparten con el objetivo y no se duplican.
- VRAM total: la del modelo objetivo BerryLM-OS mas el borrador; el borrador en si cabe en cualquier GPU consumer con mas de 1 GB libre.
- GPUs recomendadas: cualquier GPU que ya ejecute BerryLM-OS (A100, H100, RTX 4090, etc.); el borrador no impone requisitos adicionales significativos.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB libre adicional respecto al objetivo.
- Opciones de despliegue: vLLM (rama con PR #57384, requiere `VLLM_USE_V2_MODEL_RUNNER=1`), SGLang (PR #55435), llama.cpp (PR ggml-org/llama.cpp#30234) con GGUF.
- Latencia y throughput: no disponibles de forma cuantitativa; la model card indica que el borrador cambia la velocidad de generacion, no la distribucion de salida, pero no publica cifras de aceptacion ni speedup.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BerryLM-OS-DFlash2 | 0,41 B propios | ventana 2048 sobre features del objetivo; bloque de 8 | Borrador especulativo DFlash 2 para BerryLM-OS | apache-2.0 | Hugging Face |
| EAGLE-3 (drafters genericos) | variable, tipicamente 0,5-1 B | depende del objetivo | Borrador especulativo con interfaz EAGLE3 | variable | Hugging Face, vLLM |
| Medusa heads | cabezas adicionales sobre el objetivo | depende del objetivo | Decodificacion especulativa con multiples cabezas | variable | Repositorios de investigacion |
| Lookahead / n-gram drafting | sin parametros propios | depende del objetivo | Borrador heuristico sin modelo | no aplica | vLLM, llama.cpp |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador emparejado con BerryLM-OS; no puede generar texto sin el modelo objetivo.
- Requiere revisiones concretas de vLLM, SGLang o llama.cpp con soporte DFlash2; las versiones estables actuales pueden no incluirlo.
- El parametro `--spec-tokens` debe ser 7 (bloque de 8 posiciones); otros valores rompen el supuesto de entrenamiento.
- El objetivo de entrenamiento DFlash 2 no esta publicado; la implementacion usada es propia del autor y puede diferir de la original.
- El borrador hereda los sesgos y el riesgo de alucinacion de BerryLM-OS, ya que la distribucion de salida es la del objetivo (salvo diferencias de coma flotante).
- Idiomas limitados a rus e ingles; el rendimiento en otros idiomas no esta documentado.
- El muestreo probabilistico puede no ser siempre superior al greedy; la model card solo afirma que con los ajustes de BerryLM-OS acepta mas tokens.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo BerryLM-OS debe verificarse por separado.
- No se publican cifras de speedup ni tasas de aceptacion, por lo que el beneficio real depende del hardware, la carga y los parametros de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rwb-ai/BerryLM-OS-DFlash2
- Modelo base BerryLM-OS: https://huggingface.co/rwb-ai/BerryLM-OS
- GGUF del objetivo y del borrador: https://huggingface.co/rwb-ai/BerryLM-OS-GGUF
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Libreria speculators: https://github.com/vllm-project/speculators
- vLLM PR #57384: https://github.com/vllm-project/vllm/pull/57384
- SGLang PR #55435: https://github.com/sgl-project/sglang/pull/55435
- llama.cpp PR #30234: https://github.com/ggml-org/llama.cpp/pull/30234
