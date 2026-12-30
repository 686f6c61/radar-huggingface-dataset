# Trecto/Muse-Glimmer-1.5-30B-BCQ

## Resumen
Muse-Glimmer-1.5-30B-BCQ es una cuantizacion del modelo denso meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Trecto el 27 de diciembre de 2026. El modelo base es un transformer denso de 30.000 millones de parametros y 52 capas, orientado a tareas agenticas y de programacion. Esta version no es una conversion oficial ni cuenta con el respaldo de los autores del modelo original.

La particularidad de esta ficha es el formato: emplea BCQ (XCOAL), un formato de pesos nativo del motor PreonStar (`p36`) disenado especificamente para la GPU AMD BC-250 con 16 GB de memoria. No es GGUF ni safetensors estandar; solo se ejecuta en PreonStar sobre Vulkan, lo que limita enormemente su portabilidad frente a otras cuantizaciones.

El peso total descargado es de 14,6 GB y la ocupacion de los pesos en RAM de GPU es de 11,07 GiB, mas la cache KV. La cuantizacion mantiene una divergencia KL de 0,0370 y un acuerdo top-1 del 93,36 % respecto al modelo en BF16. Resulta relevante para quien necesite ejecutar un modelo denso de 30B en hardware AMD BC-250 por debajo de 16 GB de VRAM, a cambio de atarse al ecosistema PreonStar y de perder la vision del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), 52 capas |
| Parametros totales | 30B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.406 tokens en pruebas; servidor configurable hasta 8.192 (`--ctx 8192`) |
| Tipos de cuantizacion | BCQ (layout XCOAL); codecs por tensor `pv3`, `nf4b`, `q6r`, `q8r`; media 3,49 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | BCQ nativo (no GGUF); safetensors por capa dentro del layout BCQ |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas y 30.000 millones de parametros. La cuantizacion BCQ mantiene la topologia original y reduce los pesos de cada capa con codecs distintos segun el tensor, alcanzando una media de 3,49 bits por peso. La capa de salida (`lm_head`) se divide en dos bloques: 65.536 filas "calientes" en `q8r` y 136.512 filas "frias" en `nf4b`; la matriz de embeddings se almacena en BF16 (2,50 GiB) y se lee desde disco en lugar de residir en RAM de GPU. La norma final se guarda en `trunk.safetensors`.

No se publican en la informacion disponible datos sobre el proceso de entrenamiento del modelo base: ni numero de tokens, ni composicion del dataset, ni si se aplico RLHF o DPO. Tampoco se documentan innovaciones de arquitectura mas alla de la propia cuantizacion BCQ. La model card indica que el codificador de vision del modelo base no se incluye en esta version.

## Capacidades
- Generacion de texto conversacional y de proposito general.
- Razonamiento y modo de razonamiento (etiquetas think) segun las funcionalidades del servidor PreonStar.
- Programacion y tareas de escritura de codigo, segun la descripcion del modelo base ("agentic work and coding").
- Llamadas a herramientas en paralelo (`parallel tool calls`) y esquemas JSON estrictos.
- Reutilizacion de prefijos y cache KV en disco.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision: no disponible; el codificador de vision del modelo base no esta incluido.

## Casos de uso
- Asistentes de programacion locales en equipos con AMD BC-250: el modelo, al ser denso y de 30B, resulta adecuado para completar y revisar codigo en un entorno domestico o de laboratorio cuando no se dispone de GPU de altas prestaciones.
- Automatizacion de tareas agenticas: PreonStar expone `parallel tool calls` y esquemas JSON estrictos, lo que permite integrar el modelo en flujos con herramientas externas y razonamiento multipaso.
- Servidores de chat privados en local: `p36-server` ofrece endpoints de chat, razonamiento y reutilizacion de prefijos, lo que facilita mantener conversaciones multi-turno sobre la ventana de 4.406 a 8.192 tokens.
- Despliegue en entornos de I+D con restricciones de memoria: al ocupar 11,07 GiB en RAM de GPU, cabe en las 16 GB de una placa BC-250, algo inalcanzable para modelos densos de 30B sin cuantizacion agresiva.
- Reparto de la carga entre varias maquinas: `p36-stage --muse-glimmer` permite repartir el modelo en dos o mas nodos, util para laboratorios con varias BC-250.
- Escritura asistida de documentacion tecnica: la ventana de contexto de 8.192 tokens y la generacion de texto conversacional permiten redactar y revisar documentos largos en local.
- Prototipado de aplicaciones que requieran salida JSON fiable: los esquemas JSON estrictos del servidor reducen la necesidad de postprocesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (la model card indica expresamente que no se ejecuto ninguna suite de benchmarks sobre esta cuantizacion).

| Metrica frente al BF16 | Resultado |
|---|---|
| Divergencia KL | 0,0370 |
| Acuerdo top-1 | 93,36 % |

Rendimiento en una AMD BC-250 (PreonStar v2026.12.27, 3 ejecuciones):

| Prueba | Resultado | Rango |
|---|---|---|
| Prefill 0 a 2K tokens (`chunk=256`) | 180,7 t/s | 178,3–205,4 t/s |
| Decode 128 tokens a 2K de contexto | 22,0 t/s | 21,7–23,7 t/s |

## Requisitos de hardware
- VRAM estimada: 11,07 GiB de pesos en RAM de GPU, mas cache KV; el repo descargado ocupa 14,6 GB.
- GPU objetivo: AMD BC-250 con 16 GB de memoria; es el unico hardware documentado por el autor.
- Compatibilidad consumer: si, en la BC-250. No se documenta compatibilidad con GPUs NVIDIA (RTX 4090, A100, H100) ni con CPUs; el backend CPU no esta disponible.
- Opciones de despliegue: exclusivamente PreonStar (`p36-server`, `p36-bench`, `p36-stage`) sobre Vulkan, version minima v2026.12.27. No es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato BCQ nativo.
- Latencia y throughput: en una BC-250, prefill 180,7 t/s y decode 22,0 t/s a 2K de contexto.
- Limitaciones concretas: `--batched-session` no ha sido probado; no hay backend CPU.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no contiene datos de otros modelos comparables, y la cuantizacion BCQ solo se ejecuta en PreonStar, lo que impide comparar directamente con cuantizaciones GGUF convencionales.

## Limitaciones y advertencias
- El modelo solo se ejecuta en PreonStar (`p36`) sobre Vulkan, version minima v2026.12.27; ninguna otra toolchain lo soporta.
- Es una conversion no oficial, no avalada ni fabricada por los autores del modelo base.
- Licencia Apache-2.0, pero los pesos han sido modificados (cuantizados) y debe consultarse la politica de uso del modelo base (`USAGE_POLICY.md`).
- No se incluye el codificador de vision del modelo base, por lo que no hay capacidades visuales.
- No hay soporte de `p36-agent`, ni de CPU, y `--batched-session` no ha sido probado.
- Al ser denso, todos los pesos se leen en cada token, lo que penaliza el rendimiento frente a modelos MoE.
- La divergencia KL de 0,0370 y el acuerdo top-1 de 93,36 % implican un cierto grado de deriva respecto al modelo en BF16; la model card no documenta riesgos de sesgo ni de alucinacion.
- No se ha publicado ninguna suite de benchmarks sobre esta cuantizacion.
- No se documentan idiomas soportados.
- El contexto mas largo probado es de 4.406 tokens; aunque el servidor acepta `--ctx 8192`, ese extremo no ha sido validado en la model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Trecto/Muse-Glimmer-1.5-30B-BCQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Repositorio PreonStar: https://github.com/Trecto34/PreonStar
- Repositorio bcq-quant: https://github.com/Trecto34/bcq-quant
- Incidencias bcq-quant: https://github.com/Trecto34/bcq-quant/issues
- Documentacion de inferencia distribuida: https://github.com/Trecto34/PreonStar/blob/main/docs/distributed-inference.md
- Coleccion BCQ: https://huggingface.co/collections/Trecto/preonstar-bcq-quants-6b29915bd1307a000a8d34fe
