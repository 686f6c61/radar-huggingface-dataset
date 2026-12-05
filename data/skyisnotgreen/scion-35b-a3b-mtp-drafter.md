# SkyIsNotGreen/Scion-35B-A3B-mtp-drafter

## Resumen

Scion-35B-A3B-mtp-drafter es un modelo auxiliar de decodificacion especulativa (speculative decoding) publicado por el desarrollador independiente SkyIsNotGreen. No es un modelo generativo autonomo: es una cabeza de prediccion de un solo token (k=1) de 50,3 MB que acelera la inferencia del modelo objetivo Scion-35B-A3B, un Mixture-of-Experts de 35B parametros totales y aproximadamente 3B activos. El drafter predice el siguiente token a partir del estado oculto post-normalizacion del modelo objetivo mas el embedding del token siguiente, reutilizando las propias proyecciones `output_norm`, `output` y `token_embd` del modelo base, sin un segundo vocabulario.

La relevancia tecnica reside en su enfoque de entrenamiento y despliegue: el cuerpo del drafter esta congelado y se entrena por autodestilacion contra los tokens greedy del propio modelo objetivo, sobre 3088 ventanas (1024 de fineweb semilla 0, 2048 de semilla 1 y 16 de wikitext). El resultado es una mejora medida de aproximadamente 1,2x en velocidad tipica, con un maximo de 1,37x en el prompt de benchmark, manteniendo las salidas practicamente identicas salvo en empates casi exactos durante la verificacion por lotes.

Es importante subrayar que este artefacto no funciona con llama.cpp estandar: requiere el fork `moe-corr-runtime` del repositorio prism-ml-llama.cpp, que detecta automaticamente el sidecar MTP desde el GGUF. Ademas, existe una segunda cabeza distinta (`Scion-35B-A3B-mtp-strata.gguf`, 96 MiB) para el motor propio Strata, y ambas no son intercambiables. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion k=1 sobre estado oculto post-norm del modelo objetivo (sidecar MTP, sin cuerpo transformer propio) |
| Parametros totales | 25.165.824 (segun safetensors); fichero GGUF de 50,3 MB |
| Parametros activos | no disponible (el modelo objetivo es MoE 35B-A3B; el drafter no es MoE) |
| Longitud de contexto | no disponible de forma autonoma; opera dentro del contexto del modelo objetivo (ejemplos con `-c 4096`) |
| Tipos de cuantizacion | GGUF (fichero unico `Scion-35B-A3B-mtp-drafter.gguf`); no se documentan variantes Q4/Q8/etc. |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El drafter no contiene un transformer completo. Se trata de una cabeza de decodificacion especulativa de k=1 que consume el estado oculto post-normalizacion del modelo objetivo, concatenado con el embedding del siguiente token, y emite una prediccion del token siguiente. Al reutilizar `output_norm`, `output` y `token_embd` del modelo objetivo, evita duplicar la proyeccion de vocabulario, lo que explica su tamano reducido (50,3 MB). El cuerpo del modelo objetivo permanece congelado durante todo el entrenamiento.

El entrenamiento es por autodestilacion contra los tokens greedy generados por el propio Scion-35B-A3B, sobre 3088 ventanas: 1024 de fineweb (semilla 0), 2048 de fineweb (semilla 1) y 16 de wikitext. La aceptacion medida con teacher forcing es de 0,483 en fineweb y 0,360 en wikitext. El autor documenta que se construyo y midio una cabeza multi-token de tipo DSpark para la misma release y no supero a esta cabeza k=1, resultado registrado en el registro negativo del proyecto. La integracion se realiza mediante el mecanismo `draft-mtp-sidecar` del fork, que ejecuta el borrador enteramente contra el contexto del modelo objetivo, sin un modelo draft separado.

## Capacidades

- Aceleracion de inferencia por decodificacion especulativa sobre Scion-35B-A3B: predice el siguiente token para que el modelo objetivo lo verifique por lotes.
- Aceptacion de borradores dependiente del prompt: 0,738 en el prompt de benchmark, 0,46-0,74 en generacion abierta por CLI, 0,44-0,70 en confirmacion de servidor.
- Reutilizacion del vocabulario y de las proyecciones de salida del modelo objetivo, sin proyeccion adicional.
- Soporte de despliegue en servidor (`llama-server`) y CLI (`llama-cli`) del fork `moe-corr-runtime`.
- Sin capacidades generativas propias: no genera texto de forma autonoma, no razona, no ejecuta tool calling ni agentes, no procesa vision ni audio.
- Sin capacidades multilingues propias: hereda el comportamiento del objetivo, pero el entrenamiento del drafter se limita a datos en ingles.
- Backstops opcionales en el motor Strata: `--mtp-period 4` para borradores de periodo confirmado y `--mtp-backoff 8` para pausar el borrado tras una racha de rechazos.

## Casos de uso

- Servicio de inferencia de baja latencia con llama.cpp: cargar el drafter junto al modelo objetivo con `-md` en `llama-server` para reducir el tiempo por token en aproximadamente 1,2x tipico en un RX 7900 XT, util en endpoints interactivos donde la latencia percibida importa.
- Generacion abierta por CLI en estaciones de trabajo: usar `llama-cli` con el sidecar para pasar de 49,0 a 57,2 tok/s en generacion abierta, adecuado para tareas de redaccion o exploracion de prompts en local.
- Evaluacion de tecnicas de decodificacion especulativa: el artefacto sirve como caso de estudio reproducible de destilacion de cabezas k=1 con cuerpo congelado y verificacion por lotes, con metricas de aceptacion por workload publicadas.
- Despliegue en GPU de consumo AMD: el autor mide todo sobre una RX 7900 XT con `-ngl 99`, por lo que es un caso realista para equipos con 20 GB de VRAM y modelos cuantizados en contenedor PQ2_0.
- Ajuste de cabezas para motores alternativos: el flujo documentado para Strata (cabeza de 96 MiB, +20% en prompt fijo, +32% en prompts tecnicos) sirve de referencia para quien quiera entrenar cabezas especificas por motor de inferencia.
- Investigacion sobre aceptacion por longitud de generacion: los datos de aceptacion (83% a 64 tokens, 67% a 800 tokens en Strata) permiten estudiar como decae la aceptacion en generaciones largas y calibrar politicas de backoff.

## Benchmarks y rendimiento

Datos medidos por el autor en una RX 7900 XT, decodificacion greedy, emparejado con la release de Scion-35B-A3B:

| Workload | Baseline | Con drafter | Speedup | Aceptacion de borradores |
|---|---:|---:|---:|---:|
| Prompt de benchmark, 400 tokens | 12,41 ms/tok | 9,07 ms/tok | 1,37x | 0,738 |
| Generacion abierta por CLI | 49,0 tok/s | 57,2 tok/s | 1,17x | 0,46-0,74 |
| Confirmacion en servidor | no disponible | no disponible | 1,14-1,21x | 0,44-0,70 |

Aceptacion con teacher forcing: fineweb 0,483; wikitext 0,360.

Datos de la cabeza alternativa para Strata (96 MiB, fichero distinto en el repo del modelo base), misma GPU y greedy, servido: 141,5-142,3 tok/s frente a 117,9-118,3 tok/s sin drafter en el prompt fijo (+20%, 76% de aceptacion), hasta +32% en prompts tecnicos, +7-8% en salida estructurada (JSON, YAML, tablas markdown) y en prompts fuera de la mezcla de entrenamiento, y aceptacion en formato largo retenido del 50,7% (frente a 49,3%). En texto de tokens repetidos, el peor caso de la cabeza anterior (0-13% de aceptacion y -24% frente a sin drafter), la nueva cabeza mide +33% con 96% de aceptacion.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este artefacto, ya que no es un modelo generativo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada: el drafter ocupa 50,3 MB en disco; en VRAM el coste adicional es marginal frente a los pesos del modelo objetivo. El ejemplo del autor usa `--vram-reserve-mib 3072` en Strata.
- GPU recomendadas: RX 7900 XT (20 GB) es la plataforma de medida del autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: si, cabe en GPUs de consumo con suficiente VRAM para el modelo objetivo cuantizado (contenedor PQ2_0); el drafter en si no es el limitante.
- Opciones de despliegue: exclusivamente el fork `sky-is-green/prism-ml-llama.cpp`, rama `moe-corr-runtime`, con `llama-server` o `llama-cli`. No es compatible con llama.cpp estandar, vLLM, Ollama ni TGI.
- Latencia y throughput: 12,41 a 9,07 ms/token en el prompt de benchmark; 49,0 a 57,2 tok/s en generacion abierta por CLI; 1,14-1,21x en servidor. En Strata, 117,9-118,3 a 141,5-142,3 tok/s en prompt fijo.

## Comparativa con modelos similares

No se dispone de datos publicados de otros drafters comparables en la informacion proporcionada. La comparacion interna disponible es entre las dos cabezas del proyecto:

| Cabeza | Tamano | Motor | Aceptacion tipica | Speedup medido | Licencia |
|---|---:|---|---:|---:|---|
| `mtp-drafter.gguf` (este repo) | 50,3 MB | fork `moe-corr-runtime` | 0,44-0,74 | 1,14-1,37x | Apache-2.0 |
| `mtp-strata.gguf` (repo del modelo base) | 96 MiB | Strata | 0,507 en formato largo retenido; 76% en prompt fijo | +7% a +33% | Apache-2.0 |

Las dos cabezas no son intercambiables: la de este repositorio fue ajustada a los estados ocultos del fork y solo acepta un 38% en Strata, donde resulta mas lenta que no usar drafter.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Scion-35B-A3B y el fork de runtime no hace nada util.
- Dependencia estricta del fork `moe-corr-runtime`: no funciona con llama.cpp estandar ni con otros motores, lo que limita portabilidad y mantenimiento a largo plazo.
- La aceleracion es dependiente del prompt: el autor recomienda tratar 1,2x como cifra tipica y 1,37x como mejor caso de benchmark.
- La verificacion por lotes puede invertir empates casi exactos, por lo que la salida no es bit-exacta respecto a la generacion sin drafter.
- Entrenado solo con datos en ingles (fineweb y wikitext); la aceptacion en otros idiomas no esta documentada y probablemente sea menor.
- Capacidad de contexto no definida de forma autonoma; los ejemplos usan 4096 tokens y depende del modelo objetivo.
- Riesgo de confusion entre cabezas: usar la cabeza de este repo en Strata degrada el rendimiento por debajo del baseline.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base; verificar la model card de Scion-35B-A3B antes de desplegar en produccion.
- Proyecto de autor individual con 140 descargas y 1 like en el momento de la consulta: madurez y soporte comunitario limitados.
- No hay benchmarks de calidad publicados; cualquier afirmacion sobre calidad de salida debe atribuirse al modelo objetivo, no al drafter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkyIsNotGreen/Scion-35B-A3B-mtp-drafter
- Modelo base: https://huggingface.co/SkyIsNotGreen/Scion-35B-A3B
- Fork de runtime (rama `moe-corr-runtime`): https://github.com/sky-is-green/prism-ml-llama.cpp/tree/moe-corr-runtime
- Figura de rendimiento del drafter: ./figures/35b-drafter.png (referenciada en la model card)
- Imagen de cabecera: ./assets/hero.webp (referenciada en la model card)
