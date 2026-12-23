# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp es una cuantizacion MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo mediante el cuantizador de precision mixta oQ de oMLX en nivel oQ3.5e (variante enhanced con matriz de importancia). El checkpoint conserva la cabeza de prediccion multi-token (MTP) y la torre de vision, y esta pensado para ejecucion en Apple silicon a traves de la libreria MLX y el runtime oMLX.

El modelo base es un MoE de 95.192B de parametros en el language model, con 3.300B adicionales en la cabeza MTP y 1.670B en el encoder de vision, lo que da un total logico de 100.162B de pesos. El repo ocupa 52.4 GB en disco (48.763 GiB de almacenamiento efectivo) con una media de 4.182 bits por peso. Su interes practico es ofrecer un modelo de razonamiento y codigo de gran escala en un formato ejecutable en equipos Apple de memoria unificada alta, manteniendo el modo thinking y la capacidad image-text-to-text.

La ficha se centra en la informacion disponible de esta cuantizacion concreta: distribucion de bits, evaluacion local en LiveCodeBench v6 y mediciones de velocidad y memoria en un Mac Studio con M5 Ultra de 256 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con cabeza de prediccion multi-token (MTP) y torre de vision; familia mistral_large5 |
| Parametros totales | 100.162B logicos (95.192B language model + 3.300B MTP + 1.670B vision) |
| Parametros activos | 7B segun la nomenclatura A7B del modelo base (dato no detallado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e (precision mixta con matriz de importancia): affine 3-bit grupo 64, affine 4-bit grupo 64, MXFP4 grupo 32, affine 6-bit grupo 64, affine 8-bit grupo 64, BF16 y FP32; media efectiva 4.182 bits/peso |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", misma que el modelo base) |
| Formato de pesos | safetensors MLX (library_name: mlx), cuantizado; tamano del repo 52.4 GB |

## Arquitectura y entrenamiento

La informacion disponible corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos proceden del repositorio base mistralai/NemoChonk-Nano-95B-A7B-Preview sin modificaciones ni fine-tuning. La arquitectura es un transformer MoE de la familia mistral_large5, con expertos enrutados almacenados originalmente en formato MXFP4 (4 bits, grupo 32) y un modulo MTP que permite decodificacion especulativa multi-token. La cabecera MTP se conserva en esta build, con 3.300B de pesos logicos y 1.799 GB de almacenamiento.

La cuantizacion se realizo con oMLX v0.8.6rc2 en nivel oQ3.5e (enhanced), que emplea una matriz de importancia para asignar mas precision a los tensores mas sensibles. La calibracion uso el conjunto interno oqe_code_multilingual (128 muestras de 512 tokens, semilla por defecto) y grupo de 64. La asignacion de bits por tensor queda registrada en config.json. El proceso es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes y version de oMLX produjo pesos identicos bit a bit. No se ofrecen niveles superiores a 4 porque el release base ya almacena los expertos enrutados en MXFP4.

Distribucion de almacenamiento: 47.708B de pesos en affine 3-bit (19.439 GiB), 48.318B en MXFP4 (23.906 GiB), 1.549B en affine 8-bit (1.533 GiB), 0.805B en affine 6-bit (0.609 GiB), 1.750B en BF16 (3.259 GiB) y 0.031B en affine 4-bit. El language model ocupa 43.978 GiB, la vision 3.110 GiB y la cabeza MTP 1.676 GiB.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (evaluado con thinking on).
- Generacion de codigo y resolucion de problemas de programacion competitiva; evaluado en LiveCodeBench v6 con ejecucion de tests publicos y ocultos.
- Procesamiento multimodal image-text-to-text mediante la torre de vision incluida (1.670B de parametros).
- Decodificacion especulativa mediante la cabeza MTP preservada, orientada a acelerar la generacion.
- Cobertura multilingue amplia: 50 idiomas listados, incluidos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y tailandes, entre otros.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el modo thinking y la MTP son compatibles con flujos iterativos, pero no hay datos concretos.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente de programacion en local para Apple silicon: el modelo puede generar y verificar codigo en tareas tipo LiveCodeBench con modo thinking, ejecutandose en un Mac Studio con 256 GB de memoria unificada a unos 114-126 tokens/s de salida.
- Revision de codigo y generacion de tests en pipelines de desarrollo: con 72.6% en LiveCodeBench v6 y soporte multilingue, es adecuado para tareas de sintesis de programas y analisis de fragmentos de codigo, siempre que el flujo no exija latencias de milisegundos.
- Procesamiento de documentos con imagenes: la torre de vision y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas o documentos escaneados junto con texto, en un unico modelo.
- Atencion multilingue en 50 idiomas: util para clasificacion, resumen y respuesta en idiomas minoritarios incluidos en la lista (por ejemplo, neerlandes, estonio, maltes, tamil o urdu) sin modelos separados por idioma.
- Razonamiento de largo alcance con salidas extensas: la evaluacion uso hasta 32.768 tokens de salida maxima por problema, lo que indica viabilidad para tareas que requieren cadenas de razonamiento largas, aunque la longitud de contexto no esta documentada.
- Despliegue en entornos con restricciones de red o privacidad: al ser un checkpoint MLX ejecutable en local con oMLX, permite inferencia sin salida de datos a servicios externos, con un pico de memoria medido de 55.1 GB en la evaluacion y 56.2-58.5 GB en las pruebas de velocidad.
- Investigacion sobre cuantizacion de MoE: la build documenta la asignacion de bits por tensor y la reproducibilidad bit a bit, lo que la hace util como referencia para estudiar el impacto de la precision mixta en modelos MoE con expertos MXFP4.

## Benchmarks y rendimiento

Evaluacion local en LiveCodeBench v6 (175 problemas), con thinking on, muestreo determinista, 32.768 tokens maximos de salida, 4 peticiones en paralelo y servido por oMLX. Media de tres ejecuciones por modelo; las respuestas que alcanzan el limite de tokens cuentan como fallo.

| Nivel | LiveCodeBench v6 | Cortes en limite | Minutos por ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| oQ2e-mtp | 69.1% | 46 de 175 | 184 | 45.0 GB | 2.603.539 |
| oQ2.5e-mtp | 72.6% | 35 de 175 | 162 | 48.0 GB | 2.278.574 |
| oQ2.7e-mtp | 72.0% | 35 de 175 | 159 | 49.4 GB | 2.209.259 |
| oQ3e-mtp | 73.7% | 35 de 175 | 152 | 55.2 GB | 2.222.377 |
| oQ3.5e-mtp (este repo) | 72.6% | 39 de 175 | 151 | 55.1 GB | 2.265.703 |
| oQ4e-mtp | 73.7% | 35 de 175 | 152 | 60.5 GB | 2.121.184 |

Las tres ejecuciones de este repo dieron 72.6%, 72.6% y 73.1%. El autor advierte que diferencias de pocos puntos entre niveles estan dentro de la variacion entre builds: reconstruir oQ2.7e-mtp con otras semillas de calibracion dio 76.0% y 73.1% frente al 72.0% de la build publicada. Solo oQ2e-mtp queda claramente por debajo.

Velocidad y memoria medidas en un Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2; cada peticion envia un prompt de la longitud indicada y genera 1.024 tokens, con la velocidad de salida calculada como tokens generados entre tiempo total (incluye procesamiento del prompt):

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.494 | 114 | 9.0 s | 56.2 GB |
| 8K | 2 | 4.114 | 126 | 16.2 s | 58.5 GB |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 52.4 GB en disco (48.763 GiB de almacenamiento); la memoria pico medida es de 55.1 GB en evaluacion y de 56.2-58.5 GB en inferencia con prompt de 8K, por lo que se recomienda un equipo con al menos 64 GB de memoria unificada.
- Plataforma: exclusivamente Apple silicon; el formato es MLX safetensors y la libreria declarada es mlx.
- GPU recomendadas: Mac Studio con M5 Ultra de 256 GB es la configuracion medida; no hay datos para otros chips Apple ni para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: no es un formato para GPU consumer NVIDIA/AMD; en Apple silicon requiere equipos de gama alta con memoria unificada de 64 GB o superior.
- Opciones de despliegue: oMLX v0.8.6rc2 (runtime usado en las mediciones); vLLM, llama.cpp, Ollama y TGI no estan soportados por este formato segun la informacion disponible.
- Latencia y throughput: con prompt de 8K y 1.024 tokens generados, 114 tok/s de salida y 4.494 tok/s de prefill con 1 peticion; 126 tok/s de salida y 4.114 tok/s de prefill con 2 peticiones en paralelo.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con otras cuantizaciones del mismo modelo base, publicadas por el mismo autor de la evaluacion:

| Modelo | Tamano | LiveCodeBench v6 | Memoria pico | Licencia |
|---|---|---|---|---|
| oQ2e-mtp | 38.7 GB | 69.1% | 45.0 GB | mistral-5-ecosystem-open-weight-license |
| oQ2.5e-mtp | 42.4 GB | 72.6% | 48.0 GB | mistral-5-ecosystem-open-weight-license |
| oQ2.7e-mtp | 44.0 GB | 72.0% | 49.4 GB | mistral-5-ecosystem-open-weight-license |
| oQ3e-mtp | 50.0 GB | 73.7% | 55.2 GB | mistral-5-ecosystem-open-weight-license |
| oQ3.5e-mtp (este repo) | 52.4 GB | 72.6% | 55.1 GB | mistral-5-ecosystem-open-weight-license |
| oQ4e-mtp | 58.5 GB | 73.7% | 60.5 GB | mistral-5-ecosystem-open-weight-license |

No hay datos en la informacion proporcionada para comparar con modelos de otros autores o de la misma categoria (tamano o tarea).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card de la cuantizacion no documenta sesgos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo usa modo thinking y salidas largas (hasta 32.768 tokens), lo que incrementa el coste de respuestas erroneas.
- Diferencias de rendimiento entre niveles de cuantizacion dentro del margen de variacion por semilla de calibracion: el autor recomienda no interpretar diferencias de pocos puntos como mejoras reales.
- La evaluacion es una ejecucion local con harness independiente, no una entrada oficial en leaderboard; los resultados pueden no ser comparables con cifras publicadas de terceros.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (licencia "other"); deben revisarse los terminos del archivo LICENSE.md antes de cualquier uso comercial.
- Plataforma restringida: solo Apple silicon con MLX; no hay soporte documentado para CUDA, ROCm ni despliegues en servidores x86.
- Requisitos de memoria elevados: pico de 55-58.5 GB, lo que excluye equipos Apple con menos de 64 GB de memoria unificada.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto muy largo sin verificar la configuracion del modelo base.
- El recuento de parametros del repositorio aparece sin verificar en los metadatos de Hugging Face; las cifras de esta ficha proceden de la model card del autor de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp/blob/main/LICENSE.md
- Cuantizador oMLX: https://github.com/jundot/omlx
- Niveles alternativos citados en la model card: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
