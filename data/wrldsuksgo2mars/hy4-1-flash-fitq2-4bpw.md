# wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw

## Resumen

Hy4.1-flash-FITQ2-4bpw es una cuantizacion del modelo multimodal Hy4.1-flash de Tencent, publicada por el usuario wrldsuksgo2mars el 25 de diciembre de 2026. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de tipo image-text-to-text, con 88.660.434.553 parametros totales segun los metadatos del Hub, orientado a generacion conversacional multimodal.

La cuantizacion emplea el metodo FITQ 2.0 a una media de 4,08 bits por peso sobre las matrices codificadas del modelo de lenguaje, con los expertos enrutados promediando 3,94 bits. El paquete ocupa 209,88 GB en 27 ficheros safetensors, de los cuales 126,72 GB corresponden a las tablas Engram, almacenadas sin modificar.

Su relevancia practica es limitada: el modelo solo se puede cargar con CuteAFD (builds de desarrollo posteriores a v9.0.0), y ni Transformers ni vLLM ni otros runtimes estandar pueden importar este repositorio. Ademas, la licencia subyacente es la tencent-hy-license, no una licencia abierta permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tablas Engram; multimodal image-text-to-text |
| Parametros totales | 88.660.434.553 (metadatos del Hub); 126,72 GB corresponden a tablas Engram |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha; en CuteAFD el motor asigna 1,21 millones de tokens de KV cache con drafter en una RTX PRO 6000 (96 GB) |
| Tipos de cuantizacion | FITQ 2.0 (4,08 bits por peso de media; expertos enrutados a 3,94 bits; capas 1-3 a 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other", no abierta permisiva) |
| Formato de pesos | safetensors (27 ficheros, 209,88 GB) |

## Arquitectura y entrenamiento

Arquitectura Mixture-of-Experts derivada de tencent/Hy4.1-flash, con una etapa de vision que permite entrada image-text-to-text. Incluye tablas Engram de gran tamano (126,72 GB) que el motor de inferencia lee desde disco a traves de memoria del host, sin redondear, por lo que requieren almacenamiento local rapido. El modelo dispone ademas de un drafter (decodificacion especulativa) con una tasa de aceptacion del 46,3 % de los tokens propuestos, verificada sobre la variante `fitq-allocation`.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion se realizo con FITQ 2.0: las matrices codificadas se ejecutan en INT8 en prefill y decode, la atencion permanece en BF16 y la KV cache en INT8. En los expertos enrutados de las capas 1 a 3 se forzaron 2 bits por peso, frente a los 0,5-1,75 bits que FITQ habria elegido; esta variante es mas fiel al original en texto plano (KL media 0,0251 frente a 0,0425 de `fitq-allocation` en un test de 5.955 posiciones), a cambio de 1,43 GB mas de peso y una ventana de KV cache algo menor (1,21 frente a 1,38 millones de tokens).

## Capacidades

- Generacion de texto conversacional y multimodal image-text-to-text (la entrada de imagen no fue probada por el autor).
- Agente y sesiones con texto dado al modelo: el autor evalua fidelidad tanto sobre respuestas generadas como sobre texto de entrada.
- Salida estructurada (structured output), evaluada dentro del test de fidelidad.
- Decodificacion especulativa mediante drafter integrado.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades matematicas y de codigo: no disponibles en la informacion proporcionada.
- Idiomas: no disponibles en la informacion proporcionada.
- Vision: etiquetada en pipeline como image-text-to-text, pero el autor indica explicitamente que la entrada de imagen no ha sido probada.

## Casos de uso

- Evaluacion de fidelidad de cuantizaciones: el paquete incluye referencias y metricas (KL media, mediana, coincidencia de primera eleccion) que permiten reproducir comparaciones frente al modelo BF16 original, util para investigar tecnicas de cuantizacion extrema en MoE.
- Inferencia de texto en una sola GPU de 96 GB: el autor confirma funcionamiento solo-texto en una RTX PRO 6000 con 96.906 MiB ocupados, incluyendo el drafter, lo que permite desplegar un MoE de 88.000 millones de parametros en hardware de estacion de trabajo.
- Servicio conversacional de alto contexto: con 1,21 millones de tokens de KV cache disponibles en esa misma tarjeta, es adecuado para sesiones de agente largas con mucho texto de contexto, siempre que se acepte la ventana de memoria practicamente completa.
- Prototipado de decodificacion especulativa: el drafter integrado (46,3 % de aceptacion sobre 8 textos de 256 tokens a temperatura 0, mismos resultados con y sin el) sirve para estudiar el equilibrio entre latencia y calidad en entornos de investigacion.
- Analisis de texto de entrada con salida estructurada: aunque la distancia al original es mayor en texto dado que en respuestas (KL 0,44 frente a 0,0058 en decode), sobre ficheros fuente se situa en torno a 0,006, lo que lo hace viable para procesar ficheros de codigo en pipelines internos.
- Banco de pruebas para integracion de runtimes: dado que ni Transformers ni vLLM soportan el formato, sirve como caso de prueba para validar implementaciones de motores que lean safetensors con matrices codificadas y tablas Engram en host memory.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente metricas de fidelidad frente al modelo original:

| Texto | Paso | Posiciones | KL media | Misma primera eleccion |
|---|---|---|---|---|
| Respuestas escritas por Hy4.1-flash | Decode | 11.667 | 0,0058 | 97,0 % |
| Respuestas escritas por Hy4.1-flash | Prefill | 11.549 | 0,0058 | 97,1 % |
| Texto solo dado al modelo | Decode | 6.253 | 0,44 | 88,2 % |
| Texto solo dado al modelo | Prefill | 6.371 | 0,34 | 88,8 % |

| Comparacion (10 textos, 5.955 posiciones) | KL media esta version | KL media fitq-allocation | Loss token real esta version | fitq-allocation | Original |
|---|---|---|---|---|---|
| 10 textos planos | 0,0251 | 0,0425 | 2,854 | 2,836 | 2,833 |
| Los mismos como respuestas | 0,0052 | 0,0055 | 2,135 | 2,135 | 2,129 |
| 5 respuestas propias | 0,0033 | 0,0033 | 0,445 | 0,444 | 0,441 |

## Requisitos de hardware

- VRAM: 96.906 MiB (94,6 GiB) medidos en una RTX PRO 6000 de 96 GB con el drafter activo y solo texto.
- GPU recomendada: una RTX PRO 6000 (96 GB) sin Sparks, unica configuracion probada. No se ha probado en dos tarjetas ni con Sparks ni con entrada de imagen.
- Cabe en GPU consumer: no, el peso del paquete (209,88 GB) excede la VRAM de cualquier GPU consumer; parte de las tablas Engram se leen desde disco via memoria del host.
- Almacenamiento: se recomienda disco local rapido, por la lectura de tablas Engram sin redondear desde disco.
- Motores de despliegue: exclusivamente CuteAFD (builds de desarrollo de la rama `dev` posteriores a v9.0.0). Transformers, vLLM y otros runtimes no pueden cargar el repositorio.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es la tasa de aceptacion del drafter (46,3 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| Hy4.1-flash-FITQ2-4bpw | 88.660.434.553 totales | No disponible (1,21 M tokens de KV cache en RTX PRO 6000) | FITQ 2.0, 4,08 bpw | tencent-hy-license | Solo CuteAFD (dev) | KL 0,0058 en respuestas |
| Hy4.1-flash-FITQ2-4bpw, rama fitq-allocation | Identicos salvo expertos capas 1-3 a 0,5-1,75 bits | 1,38 M tokens de KV cache con drafter | FITQ 2.0 | tencent-hy-license | Solo CuteAFD (dev) | KL 0,0060 en respuestas; 0,0425 en texto plano |
| tencent/Hy4.1-flash (original) | No disponible en los datos | No disponible | BF16 (referencia) | tencent-hy-license | Hugging Face | Referencia de fidelidad |
| Otras familias comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo CuteAFD en builds de desarrollo de `dev`; Transformers, vLLM y compania no cargan el repositorio. No existe release que pueda cargarlo.
- La entrada de imagen, el despliegue en dos tarjetas y Sparks no han sido probados por el autor.
- El consumo de memoria sin drafter no ha sido medido.
- La fidelidad empeora notablemente sobre texto dado al modelo (KL 0,44 en decode frente a 0,0058 en respuestas); la mayor parte proviene de texto dado en sesiones de agente y alrededor de salida estructurada.
- Las comparaciones de calidad se apoyan en muestras pequenas: 10 textos planos y 5 respuestas propias, y un unico texto (un chat log) concentra el 51 % del KL total de esta version.
- Estar mas cerca del original no implica predecir mejor el texto real: la diferencia de loss en texto plano (0,018 con error estandar 0,016) no es medible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; se recomienda validar en el dominio de uso.
- Idiomas soportados: no disponibles; el soporte multilingue no esta documentado.
- Licencia: tencent-hy-license, con restricciones de uso que deben revisarse antes de cualquier despliegue comercial. No es una licencia abierta permisiva.
- La lectura de tablas Engram desde disco sin redondear puede provocar cuellos de botella si el almacenamiento no es local y rapido.
- La variante `fitq-allocation` se comporta de forma practicamente identica en respuestas y ocupa 1,43 GB menos, a cambio de mayor distancia al original en texto plano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw
- Rama alternativa `fitq-allocation`: https://huggingface.co/wrldsuksgo2mars/Hy4.1-flash-FITQ2-4bpw/tree/fitq-allocation
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia tencent-hy-license: https://huggingface.co/tencent/Hy4.1-flash/blob/0db369642c550cab91645d0c4a6bc1739da2ac0c/LICENSE
- Motor CuteAFD: https://github.com/tpurtell/cuteafd
- Guia del modelo en CuteAFD: https://github.com/tpurtell/cuteafd/blob/dev/docs/models/hy4_flash.md#hy41-flash
- Dataset de fidelidad: https://huggingface.co/datasets/wrldsuksgo2mars/cuteafd-fidelity
