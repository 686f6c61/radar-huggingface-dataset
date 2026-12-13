# Xylolabs/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es una cuantizacion en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer de tipo mixture-of-experts (MoE) de 8.840.069.624 parametros, entrenado por Zyphra, con un tronco autoregresivo de lenguaje y un conjunto adicional de cabezas de difusion (draft-heads, 0,67B parametros) orientadas a decodificacion especulativa. Esta release GGUF incluye unicamente el tronco autoregresivo, por lo que no habilita el modo de difusion.

El interes de esta ficha reside en que Xylolabs no se limita a convertir pesos: documenta un proceso de cuantizacion con matriz de importancia (imatrix) y publica mediciones de divergencia KL frente al modelo BF16 de referencia, ademas de comparar sus propios ficheros con el Q4_K_M oficial de llama.cpp. Los datos indican una mejora del 85,3 % en la KL media de tres textos (0,216676 frente a 1,470763) con un fichero 2.112.960 bytes mas pequeno.

La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial. El repositorio ocupa 59,3 GB e incluye diez cuantizaciones (de Q8_0 a Q3_K_S) y la matriz de importancia usada para la calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE); esta release expone solo el tronco autoregresivo |
| Parametros totales | 8.840.069.624 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks se midieron con contexto 512) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix incluida en el repo |

## Arquitectura y entrenamiento

El modelo base es un MoE de 8,84B parametros segun el recuento de safetensors. La release GGUF carga unicamente el tronco autoregresivo de lenguaje; las draft-heads de difusion (0,67B) del modelo original no se incluyen, de modo que la decodificacion especulativa por difusion no esta disponible en esta variante. Para ese modo, el autor remite a su release NVFP4, que conserva las draft-heads en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion documentada en esta release es el proceso de cuantizacion: Xylolabs emplea una matriz de importancia (imatrix-ZAYA1.5.gguf, 24,7 MB) para calibrar los pesos y verifica cada fichero con SHA-256 y con un control de calidad interno ("Rule 7"). Las mediciones de fidelidad se realizaron en una NVIDIA H200 con llama.cpp (commit a96a04d, CUDA, -ngl 99, contexto 512) frente a BF16 completo en GPU.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno (etiqueta "conversational").
- Razonamiento con modo "thinking" opcional: el conjunto de evaluacion incluye 7 items con etiquetas think, y el ejemplo de ejecucion usa `--reasoning off`.
- Generacion de codigo y matematicas: no hay benchmarks publicados en la informacion disponible, por lo que no se puede confirmar el nivel.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repo esta vacio.
- Vision y audio: no disponibles; el pipeline es text-generation.
- Decodificacion especulativa por difusion: no disponible en esta release GGUF.

## Casos de uso

- Despliegue en CPU o GPU de gama media: con ficheros de 4,2 a 9,5 GB, el modelo cabe en equipos con 8-12 GB de VRAM o en inferencia mixta CPU/GPU mediante llama.cpp, lo que permite ejecutar un MoE de 8,84B en hardware de consumo.
- Asistentes conversacionales locales: la variante Q5_K_M (6,47 GB) mantiene una KL media de 0,133 y un 85,08 % de top-1, adecuada para chatbots de escritorio con contexto moderado.
- Generacion de texto en lote sin GPU: con Q3_K_M (4,55 GB) o Q3_K_S (4,17 GB) se puede procesar texto en servidores solo-CPU, asumiendo la perdida de fidelidad documentada (KL media de 0,799 y 0,945 respectivamente).
- Prototipado e investigacion: la imatrix y las tablas de KL por tamano permiten estudiar el compromiso entre tamano de fichero y fidelidad antes de elegir una cuantizacion para produccion.
- Integracion en pipelines llama.cpp existentes: al ser GGUF compatible con llama.cpp, se puede enchufar en herramientas ya desplegadas (llama-cli, servidores compatibles con la API de endpoints) sin cambios de infraestructura.
- Evaluacion comparativa de cuantizaciones: el repositorio publica accuracy-by-size.csv y graficas de KL frente a tamano, utiles como referencia metodologica para equipos que calibran sus propias cuantizaciones.
- Razonamiento con modo thinking en tareas acotadas: el modelo soporta respuestas con etiquetas think, util para depuracion de cadenas de razonamiento en entornos controlados.

## Benchmarks y rendimiento

Los datos publicados miden fidelidad de cuantizacion (divergencia KL frente a BF16), no calidad de tarea. Se midieron sobre WikiText-2 (80 x 512), chat (40 x 512) y texto reservado (40 x 512), con contexto 512 y H200.

| Cuantizacion | Bytes | KL WikiText-2 | KL chat | KL reservado | KL media | Top-1 medio | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---|
| Q8_0 | 9.527.012.448 | 0,050397 | 0,047166 | 0,036534 | 0,044699 | 90,85 % | 19/33 + 5/7 |
| Q6_K | 7.380.704.352 | 0,263141 | 0,063353 | 0,053833 | 0,126776 | 88,43 % | 19/33 + 5/7 |
| Q5_K_M | 6.467.394.656 | 0,119039 | 0,087422 | 0,194026 | 0,133496 | 85,08 % | 19/33 + 6/7 |
| Q5_K_S | 6.290.709.600 | 0,164183 | 0,131332 | 0,208409 | 0,167975 | 83,51 % | 19/33 + 5/7 |
| Q4_K_M | 5.612.344.992 | 0,301535 | 0,149283 | 0,199209 | 0,216676 | 79,12 % | 18/33 + 5/7 |
| Q4_K_S | 5.305.112.224 | 0,418959 | 0,218710 | 0,445081 | 0,360917 | 76,67 % | 18/33 + 6/7 |
| IQ4_XS | 5.054.502.560 | 0,850947 | 0,289694 | 0,241039 | 0,460560 | 74,30 % | 19/33 + 5/7 |
| Q3_K_L | 4.883.584.672 | 1,160929 | 0,365891 | 0,333652 | 0,620157 | 70,43 % | 20/33 + 5/7 |
| Q3_K_M | 4.553.283.232 | 1,054827 | 0,721971 | 0,620200 | 0,798999 | 68,49 % | 21/33 + 7/7 |
| Q3_K_S | 4.167.866.016 | 1,114599 | 1,068931 | 0,651969 | 0,945166 | 63,77 % | 20/33 + 6/7 |

Referencia BF16: 19/33 + 6/7 respuestas correctas. El Q4_K_M oficial de llama.cpp obtiene 17/33 + 5/7 y una KL media de 1,470763, frente a 0,216676 del Q4_K_M de Xylolabs. No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde unos 4,2 GB (Q3_K_S) hasta unos 9,5 GB (Q8_0) solo para pesos; anadir margen para KV cache segun contexto.
- GPU recomendadas: H200 para las mediciones publicadas; cualquier GPU con 8-12 GB o mas puede alojar las cuantizaciones bajas. No se especifican requisitos minimos oficiales.
- GPU de consumo: si, cabe en tarjetas de 8 GB (Q3_K_S, Q3_K_M) y de 12 GB (Q4_K_M, Q5_K_M, Q6_K) con contexto corto.
- Despliegue: llama.cpp (llama-cli, llama-server) con `-ngl 99`; tambien valido en entornos compatibles con la API de endpoints. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor solo indica que las pruebas se hicieron en H200 con contexto 512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (GGUF, Xylolabs) | 8,84B (MoE) | no disponible | GGUF | Apache-2.0 | Solo tronco autoregresivo; imatrix propia |
| ZAYA1.5-8B-Diffusion (NVFP4, Xylolabs) | 8,84B + 0,67B draft heads | no disponible | NVFP4 | Apache-2.0 | Conserva draft-heads BF16 y decodificacion especulativa |
| ZAYA1.5-8B-Diffusion (base, Zyphra) | 8,84B + 0,67B draft heads | no disponible | safetensors | Apache-2.0 | Modelo original con cabezas de difusion |
| Q4_K_M oficial de llama.cpp (mismo modelo) | 8,84B | no disponible | GGUF | Apache-2.0 | KL media 1,470763; 17/33 + 5/7 |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Esta release no incluye las draft-heads de difusion: la decodificacion especulativa del modelo original no funciona con estos ficheros.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_L, Q3_K_M, Q3_K_S) estan marcadas por el propio autor como por debajo del umbral recomendado.
- La perdida de fidelidad crece de forma marcada en Q3: la KL media pasa de 0,217 (Q4_K_M) a 0,945 (Q3_K_S) y el top-1 cae del 79,12 % al 63,77 %.
- El conjunto de evaluacion es pequeno (33 items normales y 7 con etiquetas think), por lo que las diferencias de respuestas correctas entre cuantizaciones no son concluyentes.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni rendimiento multilingue.
- La longitud de contexto del modelo no se documenta; las pruebas se hicieron con contexto 512, insuficiente para validar ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene revisar el NOTICE y el LICENSE del repo por si anaden condiciones de atribucion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Release NVFP4 con draft-heads: https://huggingface.co/Xylolabs/ZAYA1.5-8B-Diffusion-NVFP4
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio)
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
