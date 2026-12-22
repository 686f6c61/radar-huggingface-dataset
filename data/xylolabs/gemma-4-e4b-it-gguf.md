# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Gemma 4 E4B IT GGUF es una coleccion de cuantizaciones en formato GGUF del modelo google/gemma-4-E4B-it, publicada por Xylolabs para su uso con llama.cpp. El modelo base es la variante instruct de Gemma 4 con 4.000 millones de parametros efectivos (E4B) y 7.518.069.290 parametros totales de pesos segun los metadatos del Hub, lo que indica una arquitectura con parametros compartidos o condicionales respecto al recuento total. El repositorio incluye cuantizaciones desde IQ1_S (2,932 GB) hasta Q8_0 (8,031 GB), ademas de proyectores multimodales cuantizados (Q8_0) y en BF16.

La relevancia de esta publicacion radica en que ofrece un rango amplio de niveles de cuantizacion con metricas de degradacion medidas frente a BF16 (divergencia KL y tasa de acuerdo top-1 sobre WikiText-2, conversaciones de chat reservadas y un conjunto held-out), lo que permite elegir el compromiso entre tamano y fidelidad. Incluye tambien un fichero imatrix para cuantizacion con importancia matricial y soporte multimodal mediante llama-mtmd-cli.

El modelo esta orientado a generacion de texto conversacional, con soporte de modo thinking desactivable mediante parametros de plantilla de chat, y se distribuye bajo licencia Apache 2.0. Los idiomas declarados son ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4; arquitectura concreta no especificada en la informacion) |
| Parametros totales | 7.518.069.290 (metadatos del Hub); 4B efectivos segun la nomenclatura E4B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_M, IQ3_S, Q3_K_M, IQ4_NL, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyectores multimodal Q8_0 y BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero imatrix sidecar de 8,89 MB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/gemma-4-E4B-it ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El repositorio corresponde exclusivamente a la cuantizacion del modelo base para llama.cpp, no a un entrenamiento propio.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con imatrix (importancia matricial) y la evaluacion sistematica de la degradacion por nivel de cuantizacion. Se ofrecen metricas de divergencia KL y acuerdo top-1 frente a BF16 en tres conjuntos: WikiText-2, conversaciones de chat reservadas con la plantilla original del modelo, y un conjunto held-out. Los proyectores multimodales se distribuyen en Q8_0 y BF16, lo que permite inferencia con entrada de imagen a traves de llama-mtmd-cli. El modo thinking del modelo base se puede desactivar pasando `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Modo thinking opcional, desactivable mediante parametros de plantilla de chat.
- Capacidades multimodales (entrada de imagen) mediante los proyectores mmproj en Q8_0 o BF16 y llama-mtmd-cli.
- Soporte de plantilla de chat Jinja (`--jinja`), con `llama-server` compatible con los mismos flags.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte multilingue limitado a ingles y coreano segun la model card.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo sin GPU dedicada de gran memoria: las cuantizaciones IQ2_M (3,545 GB) o Q3_K_M (4,058 GB) caben en GPUs consumer de 6-8 GB y mantienen un acuerdo top-1 con BF16 del 85-90 % en WikiText-2.
- Despliegue en servidor con llama-server: el repositorio incluye plantilla Jinja y flags documentados para `llama-server`, lo que facilita exponer una API compatible con clientes de chat.
- Procesamiento de imagenes y texto en local: usando `llama-mtmd-cli` con el proyector `mmproj-gemma-4-E4B-it-Q8_0.gguf` se puede hacer descripcion de imagenes o preguntas visuales sin servicios en la nube.
- Evaluacion de compromiso precision-memoria: las tablas de KL y top-1 por cuantizacion permiten seleccionar el nivel adecuado para un presupuesto de VRAM concreto, por ejemplo Q4_K_M (4,977 GB, 94,02 % top-1 en WikiText-2) como punto de equilibrio.
- Aplicaciones en coreano e ingles: el modelo declara soporte para ambos idiomas, util para asistentes bilingues en esos pares.
- Modo respuesta directa en entornos de baja latencia: desactivando el modo thinking con `enable_thinking:false` se evita el coste de generacion de razonamiento intermedio.
- Integracion en pipelines de llama.cpp: el fichero imatrix y los proyectores permiten reproducir la cuantizacion o ajustar el nivel segun necesidades de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 2,932 GB | 4,445332 | 22,848 % | 3,344569 | 31,402 % | 4,054022 | 26,676 % |
| IQ1_M | 3,014 GB | 3,112024 | 34,814 % | 2,169116 | 46,882 % | 2,594143 | 40,422 % |
| IQ2_XXS | 3,150 GB | 2,540555 | 41,441 % | 1,480131 | 57,382 % | 2,172244 | 47,637 % |
| IQ2_XS | 3,267 GB | 1,493011 | 52,260 % | 0,952257 | 65,569 % | 1,273957 | 59,284 % |
| IQ2_S | 3,317 GB | 1,274678 | 56,407 % | 0,772067 | 69,539 % | 1,020055 | 63,784 % |
| IQ2_M | 3,545 GB | 0,145291 | 85,123 % | 0,120633 | 88,990 % | 0,138921 | 87,559 % |
| IQ3_XXS | 3,620 GB | 0,530705 | 71,172 % | 0,351115 | 80,108 % | 0,439733 | 76,206 % |
| Q2_K | 3,643 GB | 0,116908 | 86,627 % | 0,097999 | 90,284 % | 0,114853 | 88,618 % |
| IQ3_M | 3,717 GB | 0,101507 | 87,417 % | 0,086792 | 90,873 % | 0,104041 | 89,147 % |
| IQ3_S | 3,897 GB | 0,357370 | 76,392 % | 0,216736 | 84,471 % | 0,265997 | 81,922 % |
| Q3_K_M | 4,058 GB | 0,064535 | 89,745 % | 0,061062 | 91,863 % | 0,06197 | 91,382 % |
| IQ4_NL | 4,417 GB | 0,113571 | 85,975 % | 0,077851 | 90,578 % | 0,089579 | 89,353 % |
| IQ4_XS | 4,715 GB | 0,027604 | 93,299 % | 0,027729 | 94,676 % | 0,026384 | 94,304 % |
| Q4_K_S | 4,845 GB | 0,027684 | 93,275 % | 0,023422 | 95,078 % | 0,024669 | 94,627 % |
| Q4_K_M | 4,977 GB | 0,022757 | 94,02 % | 0,020117 | 95,412 % | 0,019967 | 95,02 % |
| Q5_K_S | 5,405 GB | 0,014282 | 95,020 % | 0,011529 | 96,343 % | 0,012316 | 96,098 % |
| Q5_K_M | 5,482 GB | 0,01325 | 95,319 % | 0,010749 | 96,578 % | 0,011395 | 96,255 % |
| Q6_K | 7,073 GB | 0,005638 | 96,961 % | 0,004307 | 98,108 % | 0,004469 | 97,549 % |
| Q8_0 | 8,031 GB | 0,004891 | 97,201 % | 0,004432 | 97,784 % | 0,003869 | 97,608 % |

Nota del autor: en los ficheros marcados con daga en la model card, el texto de calibracion comparte formulaciones con el texto de prueba de chat (en torno al 2 % de sus ventanas de 48 caracteres), por lo que su KL de chat resulta baja; conviene compararlos por WikiText-2 y held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 GB (IQ1_S, 2,932 GB) y 8 GB (Q8_0, 8,031 GB) solo para pesos; hay que anadir la cache KV y el proyector multimodal en caso de uso visual.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para cuantizaciones Q3/Q4; A100, H100 o RTX 4090 para Q6_K y Q8_0 con contextos largos y margen de cache KV.
- Cabe en GPU consumer: si, en tarjetas de 6 GB o superiores con cuantizaciones IQ2_M a Q4_K_M; en 8 GB caben Q4_K_M y Q5_K_S con contexto moderado.
- Opciones de despliegue: llama.cpp (release b12531 o posterior), llama-cli, llama-server y llama-mtmd-cli para multimodal.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 E4B IT GGUF (Xylolabs) | 7.518.069.290 totales, 4B efectivos | No disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (IQ1_S a IQ2_S) muestran una degradacion severa: IQ1_S alcanza solo un 22,848 % de acuerdo top-1 con BF16 en WikiText-2. No son adecuadas para uso en produccion.
- Las cuantizaciones IQ3_S e IQ4_NL rinden peor que cuantizaciones de tamano similar (por ejemplo IQ3_M y Q4_K_S), segun las tablas del autor.
- El texto de calibracion de algunos ficheros comparte formulaciones con el conjunto de prueba de chat, lo que puede inflar artificialmente su fidelidad en esa metrica.
- La model card no documenta el soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede tener condiciones adicionales que deben verificarse en su propia model card.
- El repositorio ocupa 84,7 GB, por lo que descargar el conjunto completo de cuantizaciones no es practico en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
