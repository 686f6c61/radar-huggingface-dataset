# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp es una cuantizacion MLX de nivel oQ2e realizada por VeryBoringDataCo sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo multimodal de tipo imagen-texto a texto con arquitectura Mistral Large 5 y diseno MoE (95B parametros totales, 7B activos, segun el nombre del checkpoint). La cuantizacion emplea el cuantizador de precision mixta oQ de oMLX v0.8.6rc2, conserva la cabeza de prediccion multi-token (MTP) y la torre de vision, y ocupa 38,7 GB en disco.

El modelo resuelve el problema de ejecutar un LM multimodal de gran escala en Apple Silicon con un presupuesto de memoria reducido: el checkpoint completo requiere un peso efectivo medio de 3,091 bits por parametro, con el 90% de los pesos logicos almacenados en formato affine de 2 bits (grupo 64) y solo un 1,747% en BF16. Es relevante ahora porque permite inferencia local de un modelo de ~100.000B parametros logicos en equipos con 48-64 GB de memoria unificada, manteniendo la cabeza MTP para decodificacion especulativa.

La evaluacion publicada en la model card se limita a LiveCodeBench v6, donde esta variante obtiene un 69,1% (mediana de tres ejecuciones), por debajo de los niveles superiores de cuantizacion (hasta 73,7% en oQ3e y oQ4e) pero con un ahorro de entre 11,3 y 21,8 GB respecto a ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral Large 5) con mezcla de expertos (MoE), torre de vision y cabeza de prediccion multi-token (MTP) |
| Parametros totales | 100.162B logicos en el checkpoint cuantizado; 95,192B en el modelo de lenguaje, 1,670B en vision y 3,300B en la cabeza MTP |
| Parametros activos | 7B (segun la denominacion A7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (nivel 2, modo enhanced con matriz de importancia); mezcla de affine 2-bit grupo 64, MXFP4 grupo 32, affine 8-bit grupo 64, BF16 y FP32; media efectiva de 3,091 bits/peso |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (identica a la del modelo base) |
| Formato de pesos | MLX safetensors, para Apple silicon |

## Arquitectura y entrenamiento

El checkpoint deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview mediante cuantizacion de solo pesos: no hay ajuste fino ni otras modificaciones respecto al modelo base. La arquitectura subyacente es Mistral Large 5 en configuracion MoE, con 95,192B parametros logicos en el modelo de lenguaje, un modulo de vision de 1,670B y una cabeza MTP de 3,300B que se conserva en el proceso de cuantizacion. La cabeza MTP permite prediccion multi-token y, por tanto, decodificacion especulativa sobre los tokens ya generados.

La cuantizacion se realizo con oMLX v0.8.6rc2 en nivel oQ2e, usando matriz de importancia para asignar precision por tensor, calibracion con el conjunto oqe_code_multilingual (128 muestras de 512 tokens, semilla por defecto), grupo de 64 y la asignacion por tensor registrada en config.json. El proceso es determinista: reconstruir oQ2.7e-mtp con los mismos ajustes en la misma version de oMLX produjo pesos identicos bit a bit. La distribucion de almacenamiento es: 90,194B en affine 2-bit (26,250 GiB, 2,50 bits/peso efectivos), 3,221B en MXFP4 grupo 32 (1,594 GiB, 4,25 bits/peso), 4,997B en affine 8-bit grupo 64 (4,945 GiB, 8,50 bits/peso), 1,750B en BF16 (3,259 GiB) y 0B en FP32. oQ no ofrece niveles superiores a 4 para este modelo porque el release base ya almacena los pesos de expertos enrutados en formato de 4 bits (MXFP4).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multilingue en 49 idiomas, incluidos espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, hindi, nepalies, urdu y oriya.
- Comprension de imagenes y razonamiento imagen-texto a texto (pipeline image-text-to-text), con torre de vision incluida en el checkpoint.
- Generacion de codigo, evaluada con LiveCodeBench v6 y puntuacion de 69,1% en modo thinking.
- Modo thinking activado durante la evaluacion, con hasta 32.768 tokens de salida maximos.
- Prediccion multi-token (MTP) para decodificacion especulativa, con la cabeza MTP preservada en el checkpoint.
- Conversacion multi-turno (etiqueta conversational).
- No se dispone de informacion sobre soporte de tool calling, function calling, uso de agentes o capacidades de audio.

## Casos de uso

- Asistente local multimodal en Mac: ejecutar inferencia imagen-texto en un Mac Studio con 48-64 GB de memoria unificada, donde el checkpoint de 38,7 GB en disco deja margen para el contexto y la ejecucion en paralelo.
- Analisis de codigo en local: evaluar y generar soluciones sobre problemas de programacion, gracias al rendimiento medido en LiveCodeBench v6 (69,1%) y a la cabeza MTP que acelera la generacion de salida.
- Prototipado de aplicaciones multilingues: cubrir 49 idiomas sin cambiar de modelo, util para bases de conocimiento o interfaz de usuario en idiomas con menos recursos como nepalies, oriya o canarés.
- Investigacion en cuantizacion de precisión ultra baja: este checkpoint sirve para comparar niveles oQ (2e, 2.5e, 2.7e, 3e, 3.5e, 4e) con diferencias medibles de tamano (38,7 a 58,5 GB) y de LiveCodeBench v6 (69,1% a 73,7%).
- Despliegue en servidor de inference oMLX con procesamiento en paralelo: los datos publicados muestran 4.010-4.546 tok/s de prefill y hasta 225 tok/s de salida con 8 peticiones paralelas a 8K de contexto.
- Evaluacion reproducible de decodificacion especulativa: la cabeza MTP conservada y la naturaleza determinista del cuantizador permiten repetir experimentos bit a bit con la misma version de oMLX.
- Documentacion o transcripcion de imagenes en el borde: un solo modelo cubre vision y generacion de texto para tareas como extraccion de campos u OCR asistido en escritorio.

## Benchmarks y rendimiento

LiveCodeBench v6 (175 problemas, evaluados ejecutando cada programa generado contra los tests publicos y ocultos; ejecucion local con arnes independiente, mediana de tres ejecuciones, thinking activado, muestreo determinista, 32.768 tokens de salida maximos, 4 peticiones paralelas servidas por oMLX):

| Nivel | Puntuacion | Cortes en el limite | Minutos por ejecucion | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| oQ2e-mtp (este repo) | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repositorio dieron 69,1%, 69,7% y 69,1%. El autor advierte que diferencias de pocos puntos entre niveles estan dentro de la variacion entre builds: reconstruir oQ2.7e-mtp con otras semillas de calibracion dio 76,0%, 73,1%, 76,0% y 76,6%, frente al 72,0% del build publicado con semilla por defecto. Solo oQ2e-mtp queda claramente por debajo. No se han publicado resultados de otros benchmarks (MMLU, GSM8K, HumanEval o similares) en la informacion disponible.

Velocidad y memoria (Mac Studio con M5 Ultra y 256 GB, oMLX v0.8.6rc2; cada peticion envia un prompt de la longitud indicada y genera 1.024 tokens; la velocidad de salida incluye el procesamiento del prompt):

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo de pared | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.508 | 107 | 9,6 s | 42,4 GB |
| 8K | 2 | 4.075 | 119 | 17,2 s | 44,9 GB |
| 8K | 4 | 4.114 | 174 | 23,5 s | 49,6 GB |
| 8K | 8 | 4.010 | 225 | 36,4 s | 55,8 GB |
| 16K | 1 | 4.546 | 91 | 11,2 s | 42,8 GB |

## Requisitos de hardware

- Plataforma: exclusivamente Apple silicon (formato MLX safetensors, libreria mlx).
- Memoria unificada: 38,7 GB de pesos en disco; 42,4 GB de memoria pico medidos con prompt de 8K y una peticion, y hasta 55,8 GB con 8 peticiones en paralelo. En evaluacion con salidas largas el pico fue de 45,0 GB.
- Equipos recomendados: Mac Studio con chip M5 Ultra y 256 GB (configuracion medida por el autor); en la practica se necesita un equipo con al menos 48 GB de memoria unificada para uso con un contexto moderado y 64 GB para paralelismo.
- GPU de consumo (NVIDIA, AMD): no aplica; este repositorio no ofrece pesos GGUF ni safetensors estandar, solo MLX.
- Opciones de despliegue: oMLX v0.8.6rc2 (servidor utilizado en las mediciones); no se documentan otras opciones como llama.cpp, Ollama, vLLM o TGI para este formato.
- Rendimiento medido: prefill de 4.010-4.546 tok/s y salida de 91-225 tok/s según contexto y paralelismo en M5 Ultra; 151-184 minutos por ejecucion de LiveCodeBench v6 con 175 problemas y 4 peticiones paralelas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp (este) | 100,16B logicos (7B activos) | no disponible | 69,1% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 38,7 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100,16B logicos (7B activos) | no disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 50,0 GB |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,16B logicos (7B activos) | no disponible | 73,7% | mistral-5-ecosystem-open-weight-license | MLX safetensors, 58,5 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,16B logicos (7B activos aprox.) | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Safetensors sin cuantizar; tamano no disponible |

Las alternativas de otros fabricantes con arquitectura comparable no estan documentadas en la informacion disponible. La diferencia dentro de la propia familia (69,1% frente a 73,7%) debe interpretarse con cautela por la variacion entre semillas de calibracion descrita por el autor.

## Limitaciones y advertencias

- El nivel oQ2e es el de menor calidad de la familia: 69,1% frente a 72-73,7% en los niveles superiores, con 46 de 175 problemas cortados por limite de tokens.
- La sensibilidad a la calibracion puede mover la puntuacion varios puntos: el mismo nivel con otras semillas dio hasta 76,6% en lugar de 72,0%.
- Al ser una cuantizacion de solo pesos, no se corrige ningun sesgo ni limitacion heredados del modelo base, sobre el que no hay informacion de entrenamiento disponible.
- Ejecucion restringida a Apple silicon: no hay versiones GGUF, para CUDA ni para servidores Linux con GPU NVIDIA.
- Requisito minimo practico de unos 48 GB de memoria unificada (42,4 GB pico con una peticion a 8K), lo que descarta equipos de consumo tipicamente de 16-32 GB.
- La licencia mistral-5-ecosystem-open-weight-license es "other" y condiciona el uso comercial; hay que revisar LICENSE.md del repositorio antes de desplegar.
- Aunque se declaran 49 idiomas, no se han publicado evaluaciones multilingues especificas en la informacion disponible.
- No hay datos publicados sobre contexto maximo, tool calling, agentes ni comportamiento en produccion con cadenas largas de herramientas; conviene validarlo antes de uso agentico.
- Riesgo de alucinacion: no cuantificado en la model card; en un cuantizado a 2 bits con el 90% de pesos en ese nivel, la probabilidad de degradacion en tareas de conocimiento general es mayor que en el modelo base.
- El recuento de parametros del repositorio aparece sin verificar segun la metadata de Hugging Face; el tamano de pesos real esta documentado por el autor (38,7 GB en disco).
- Solo 141 descargas y 1 like: hay poca validacion comunitaria de este checkpoint concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia: LICENSE.md en el repositorio
- Variante oQ2.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
- Variante oQ2.7e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
- Variante oQ3e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante oQ3.5e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Variante oQ4e-mtp: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
