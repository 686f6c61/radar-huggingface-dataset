# paulccg/Loyal-6GB-TQ1_0-GGUF

## Resumen

Loyal-6GB-TQ1_0-GGUF es una conversion no oficial a GGUF del modelo Loyal 6GB de LoyalAI (27B parametros, 26.895.998.464 pesos segun metadatos del Hub), realizada por el usuario paulccg para poder ejecutarlo con una version estandar (stock) de llama.cpp sin parches personalizados. El modelo base emplea pesos ternarios empaquetados con el formato TQ1_0 y ocupa 6,2 GB en disco (5,74 GiB segun la model card), lo que permite inferencia en CPU sobre equipos de consumo con 16 GiB de RAM. Se distribuye con licencia Apache 2.0.

La relevancia de esta conversion reside en que elimina la dependencia de un fork parcheado de llama.cpp: el autor aplica una transformacion de signos (fold de Hadamard) directamente sobre las columnas de pesos una sola vez, de modo que el runtime estandar puede usar su modo de signo identidad ya existente. El resultado conserva el 98,7 % de coincidencia en las predicciones top-1 frente al original (2.021 de 2.048) y una perplejidad practicamente identica en WikiText-2 (10,59678 frente a 10,59639).

El modelo esta orientado a generacion de texto conversacional con modo de razonamiento ("thinking") activado por defecto y etiquetas think propias de la familia Qwen3, ya que el modelo base deriva de Qwen3.8-27B. Su publico objetivo son desarrolladores que necesitan un LLM de ~27B en un portatil o servidor pequeño sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base derivado de Qwen3.8-27B); pesos ternarios TQ1_0 empaquetados en GGUF |
| Parametros totales | 26.895.998.464 (aprox. 26,9B segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens en los comandos de ejemplo de la model card; el autor evalua planes de memoria hasta 256K y cita 128K con cache Q8 como estimacion de asignacion, no como capacidad verificada |
| Tipos de cuantizacion | TQ1_0 (ternaria, empaquetado propio de GGUF); cache KV en F16 o Q8_0 |
| Idiomas soportados | no disponible en los metadatos del Hub (la evaluacion del autor usa pasajes en ingles de WikiText-2) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero, 5,74 GiB en disco / 6,2 GB en el repo) |

## Arquitectura y entrenamiento

El repositorio es una conversion de formato, no un entrenamiento: el autor indica explicitamente que no hubo entrenamiento ni cuantizacion adicional. Loyal 6GB es un modelo de 27B parametros cuyos pesos se almacenan en formato ternario TQ1_0; el modelo base utiliza un parche que invierte signos en determinadas activaciones tras una transformada de Hadamard. La conversion aplica esos signos una sola vez sobre las columnas de pesos correspondientes, de forma que llama.cpp estandar pueda operar con su modo de signo identidad ya existente. Se trata de un enfoque documentado previamente por Mogra AI para su conversion TQ2_0 a iPhone.

La verificacion de pesos reportada es exhaustiva: 24.326.963.200 valores transformados coinciden con el original multiplicado por el signo previsto, los 95.027.200 escalares de bloque y las 451 tensores no tocados son identicos byte a byte, y cada uno de los 368 bloques de entrada y salida se comprueba durante la conversion. La comparacion de predicciones sobre ocho pasajes de WikiText-2 muestra 27 cambios en la eleccion top-1 (2.021 de 2.048 aciertan igual), 1.030 aciertos correctos frente a 1.028 del original y una divergencia KL media de 0,0005363 nats por posicion. Los ficheros capturados con el parche de Loyal y con el llama.cpp estandar (b13638) producen token IDs y logits identicos byte a byte.

El modelo base incluye plantilla de chat y modo "thinking" por defecto; la model card enlaza a las notas de muestreo de Loyal (temperatura 1, top-p 0,95, top-k 20, min-p 0) y desactiva el razonamiento con `--reasoning off` y la kwarg `enable_thinking: false`. Existe ademas una variante combinada de 6,40 GB con prediccion multi-token (MTP) que anade una capa de prediccion de Qwen3.8 compartiendo los pesos de vocabulario.

## Capacidades

- Generacion de texto conversacional en un unico turno o multi-turno con plantilla de chat incluida.
- Modo de razonamiento ("thinking") activado por defecto y desactivable por parametro; etiquetas think.
- Codigo y matematicas: no hay evidencia especifica en la informacion disponible; se heredaria del modelo base Qwen3.8-27B, sin benchmarks publicados en esta ficha.
- Tool calling / function calling: la model card remite a las notas de muestreo del modelo base para llamadas a herramientas, sin detallar compatibilidad.
- Capacidades multilingues: no disponible (no se declaran idiomas en los metadatos).
- Vision y audio: no disponibles; la pipeline tag es text-generation.
- Ejecucion en CPU sin GPU mediante llama.cpp estandar con `-ngl 0` y `--no-repack`.
- Compatibilidad con decodificacion especulativa / MTP solo mediante la variante separada Loyal-6GB-MTP-GGUF.

## Casos de uso

- Chat local en portatil de 16 GiB: ejecutar `llama-cli` con TQ1_0 y contexto de 2K mantiene un pico de 6,30 GiB de memoria de proceso medido, dejando margen para el sistema operativo y otras aplicaciones.
- Asistente conversacional de un solo turno en escritorio: el modo thinking desactivado funciona y devuelve la respuesta esperada en el test del autor sobre CPU Linux x86-64 con llama.cpp b13638.
- Integracion en herramientas de linea de comandos sin GPU: al soportar llama.cpp stock, se puede empaquetar como binario junto con el GGUF de 5,74 GiB para entornos sin acelerador.
- Prototipado y evaluacion de modelos ternarios por investigadores: el repositorio incluye pesos verificados, hashes y comparativas de logits que permiten reproducir la comparacion original frente a conversion.
- Verificacion de integridad en pipelines de despliegue: el autor publica SHA256SUMS y un convertidor local con Node.js 22 sin dependencias npm para generar el GGUF desde el original y validar los 368 bloques.
- Experimentacion con contexto largo en maquinas modestas: el plan de memoria con cache Q8 a 128K estima 10,29 GiB, util como referencia para asignaciones, siempre con la caveat de que no se ha validado la precision a esa longitud.
- Despliegue en servidor CPU como sustituto de un modelo 27B en cuantizacion baja: permite comparar perplejidad (10,59678 en WikiText-2) con el original antes de decidir migracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos medidos son del autor y comparan la conversion con el original:

| Metrica | Original (parche Loyal) | Convertido (parche Loyal) | Convertido (stock b13638) |
|---|---:|---:|---:|
| Top-1 cambiado vs original | 0 | 27 | 27 |
| Aciertos correctos | 1.028 | 1.030 | 1.030 |
| Perplejidad (WikiText-2) | 10,59639 | 10,59678 | 10,59678 |

| Metrica adicional | Valor |
|---|---|
| Coincidencia top-1 | 2.021 de 2.048 |
| Divergencia KL media | 0,0005363 nats por posicion |
| Valores transformados verificados | 24.326.963.200 |
| Escalares de bloque identicos | 95.027.200 |
| Tensores no tocados identicos | 451 |
| Memoria pico proceso (2K, F16 cache) | 6,30 GiB |
| Tamano en disco | 5,74 GiB |

## Requisitos de hardware

- VRAM/RAM para inferencia: ~6,30 GiB de pico en CPU a 2K con cache F16; buffer planificado de 6,13 GiB. Para 128K con cache Q8_0, estimacion de asignacion de 10,29 GiB, reduciendo el margen en un equipo de 16 GiB con 3 GiB libres.
- GPU recomendadas: no se especifican; el autor solo ha probado en CPU Linux x86-64 sin modificar. En tarjetas consumer el fichero cabria por tamano en GPUs de 8-12 GB (RTX 3060/4060/4070), pero no hay validacion publicada.
- Cabe en consumer GPU? Posiblemente por memoria, pero el repositorio no aporta pruebas; la model card advierte que no se ha probado en GPU ni telefono.
- Despliegue: llama.cpp b13638 stock (`llama-cli -hf ... --no-repack --fit off -ngl 0 -fa on -c 2048 -t 4 -tb 4 -b 512 -ub 128`), compatibilidad con otros runtimes GGUF no documentada. Existe version MTP de 6,40 GB si se necesita.
- Latencia y throughput: no disponible; no se publican tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento/estado |
|---|---|---|---|---|---|
| Loyal-6GB-TQ1_0-GGUF (este) | 26,9B | 2048 en ejemplos; estimado hasta 128K-256K | GGUF TQ1_0 | Apache 2.0 | PPL WikiText-2 10,59678 |
| LoyalAI/loyal-6gb (base) | 27B | no disponible | original con parche | Apache 2.0 | PPL 10,59639; requiere parche |
| paulccg/Loyal-6GB-MTP-GGUF | ~27B + capa MTP | no disponible | GGUF combinado, 6,40 GB | no disponible | MTP sin metricas publicadas |
| mogra-ai/loyal-6gb-iphone | no disponible | no disponible | TQ2_0 para iPhone | no disponible | conversion para movil |

Alternativas de terceros comparables por tamano y despliegue en CPU solo se citan de forma indirecta (Qwen3.8-27B como origen). No hay datos de benchmarks independientes que permitan comparar rendimiento con otros modelos 27B.

## Limitaciones y advertencias

- La evaluacion de calidad se limita a ocho pasajes cortos en ingles de WikiText-2; no hay evidencia de comportamiento en conversaciones largas, tool calls, codigo ni ejecucion en GPU.
- La coincidencia del 98,7 % en top-1 implica que un 1,3 % de las predicciones pueden cambiar; el autor advierte que los cambios pueden ser aciertos o errores y no permiten inferir mejora.
- El contexto de 2048 tokens del comando de ejemplo es bajo para tareas modernas; los planes de 128K y 256K son estimaciones de asignacion de memoria, no capacidades verificadas de calidad.
- Idiomas no declarados: si se necesita castellano u otro idioma no ingles, no hay informacion.
- Licencia Apache 2.0 permisiva para uso comercial, pero al ser una conversion no oficial no se garantiza soporte del desarrollador original de LoyalAI.
- Verificacion de pesos frente al original confirma identidad del fichero, no el comportamiento del modelo base ni sus sesgos; no se documentan sesgos conocidos.
- El modo thinking activado por defecto consume tokens de razonamiento; desactivarlo requiere parametros adicionales y puede alterar la calidad.
- Requiere llama.cpp reciente (b13638) y desactivar repack (`--no-repack`) para evitar comportamientos no previstos.
- El convertidor local necesita 7 GB libres y Node.js 22+ para ejecutarse sin navegador.

## Enlaces

- Hugging Face: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Revision del original: https://huggingface.co/LoyalAI/loyal-6gb/tree/5a1e0aadca6e25468146e0ef18e1f191102de693
- Notas de muestreo del base: https://huggingface.co/LoyalAI/loyal-6gb#recommended-sampling-settings
- Variante MTP: https://huggingface.co/paulccg/Loyal-6GB-MTP-GGUF
- Conversion iPhone de Mogra AI: https://huggingface.co/mogra-ai/loyal-6gb-iphone
- Modelo origen Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp b13638: https://github.com/ggml-org/llama.cpp/releases/tag/b13638
- Calculadora y convertidor (repositorio): https://github.com/paul-cch/which-gguf
- Estudio y resultados medidos: https://github.com/paul-cch/which-gguf/tree/main/tools/loyal#measured-results
- Protocolo de comparacion: https://github.com/paul-cch/which-gguf/tree/f2c4f194f40ac966d1958daf3164d571e97fbb93/tools/loyal
- Pagina de conversion: https://paul-cch.github.io/which-gguf/loyal-6gb/#convert
- Pagina de memoria por contexto: https://paul-cch.github.io/which-gguf/loyal-6gb/#run
- Estimacion 128K Q8: https://paul-cch.github.io/which-gguf/quick/#repo=paulccg/Loyal-6GB-TQ1_0-GGUF&quant=TQ1_0&ctx=131072&memory=16&reserve=3&kv=q8_0&device=cpu&rev=308080e8ccc5fd73b5a3b66fd5a18c3f224a8080
- Convertidor offline (zip): https://paul-cch.github.io/which-gguf/loyal-6gb/loyal-converter.zip
- Space de comparacion: https://huggingface.co/spaces/paulccg/which-gguf
- Descarga directa del GGUF: https://huggingface.co/paulccg/Loyal-6GB-TQ1_0-GGUF/resolve/v1.0/Loyal-6GB-TQ1_0.gguf?download=true
