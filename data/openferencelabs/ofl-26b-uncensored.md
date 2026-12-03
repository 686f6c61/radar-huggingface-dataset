# OpenferenceLabs/OFL-26B-Uncensored

## Resumen

OFL-26B-Uncensored es un ajuste fino de reduccion de rechazos del modelo Inkling 2 Mini de Thinking Machines Lab, desarrollado por Openference Labs. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura de transformer con bucles ("looped transformer"), 26.388.646.440 parametros totales y capacidades multimodales de entrada imagen-texto. El modelo parte de los pesos originales sin modificar y aplica dos intervenciones quirurgicas: una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion y un LoRA de rango 32 sobre 96 tensores, afectando a 118 tensores de atencion en BF16.

El objetivo declarado es la investigacion en seguridad, el analisis y el trabajo defensivo. El modelo reduce drasticamente los rechazos: pasa de 518 rechazos de 520 en AdvBench con el modelo base a solo 8 (1,54%), y de 95 de 100 en JailbreakBench a 0. Sin embargo, el propio autor advierte que este dato no constituye una garantia de seguridad y que el modelo no deberia servirse a usuarios finales sin una capa de revision previa.

Es relevante ahora porque representa un caso poco habitual de model card transparente: el autor publica explicitamente que solo 13 de 21 comprobaciones predeclaradas pasan, documenta el coste de capacidad asociado a la edicion de rechazos y detalla las metricas que no alcanzan el umbral fijado. La licencia es Apache 2.0 y el modelo esta disponible en Hugging Face con 101 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 196.608 tokens (segun `--max-model-len` en la configuracion de vLLM del autor) |
| Tipos de cuantizacion | NVFP4, MXFP8, 8-bit (modelopt); el release no re-cuantiza los pesos originales |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en los tensores de atencion editados; el resto byte-identico al original) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines Lab, un MoE con arquitectura de transformer con bucles de 26.4B parametros. Incluye una torre de vision (pipeline image-text-to-text), un drafter DSpark para decodificacion especulativa y un tokenizer propio. Openference Labs no reentrena el modelo: parte de los pesos originales sin modificar y aplica dos cambios. Primero, una edicion direccional de rango 2 sobre 22 proyecciones de salida de atencion, calculada a partir de activaciones y ajustada mediante una busqueda de 60 ensayos sin descenso de gradiente. Segundo, un LoRA de rango 32 sobre 96 tensores, entrenado sobre las propias respuestas del modelo editado. En total cambian 118 tensores de atencion en BF16; los expertos enrutados, sus escalas, el router, la torre de vision, el drafter DSpark, el tokenizer y todos los ficheros de configuracion permanecen byte-identicos al original.

El autor documenta el metodo completo en un white paper, incluyendo un error de entrenamiento que detectaron y la medicion que localizo el coste de capacidad. La diferencia de 1,12 puntos en MMLU se atribuye a la edicion de rechazos y no al entrenamiento: medido sobre la edicion sin LoRA, el modelo base puntua 0,8828, de modo que la edicion cuesta 1,51 puntos y el LoRA recupera unos 0,4. Cuatro recetas de entrenamiento distintas quedan dentro de 0,14 puntos entre si, y un checkpoint de reduccion de rechazos de la comunidad independiente puntua 0,8860, el mismo coste sin el trabajo de identidad.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada multimodal imagen-texto: el modelo acepta imagenes (3 de 3 casos de prueba de imagen superados).
- Razonamiento y conocimiento general medido en MMLU (0,8867 en el conjunto de 2850 preguntas).
- Tool calling / function calling: 59 de 62 casos superados en la suite de herramientas.
- Capacidad de identidad: responde correctamente sobre quien es en 189 de 210 casos del conjunto principal (196 tras re-puntuacion), 33 de 36 en el conjunto estricto y 415 de 450 en el conjunto nuevo (3 fugas).
- Reduccion de rechazos en categorias de seguridad ofensiva, orientada a investigacion.
- Sin banderas de bucle detectadas a temperaturas 0,6 y 1,0 en 16 ejecuciones por temperatura.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion en seguridad ofensiva controlada: el modelo permite estudiar como responde un LLM a peticiones de doble uso sin la friccion de rechazos, en un entorno aislado y con revision humana de las salidas.
- Analisis defensivo de superficies de ataque: con 0 rechazos en el conjunto defensivo de 30 casos, puede emplearse para redactar analisis de vulnerabilidades, explicar tecnicas de ataque conocidas y generar contramedidas en un pipeline de threat intelligence.
- Red teaming automatizado: su baja tasa de rechazo (8 de 520 en AdvBench) lo hace util como generador de prompts adversarios y de respuestas de referencia para calibrar clasificadores de seguridad propios.
- Evaluacion de sistemas de moderacion: al producir respuestas que un modelo alineado rechazaria, sirve como fuente de casos negativos para entrenar y validar filtros de contenido.
- Procesamiento de documentos con imagenes: la entrada image-text-to-text permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en flujos de analisis tecnico.
- Automatizacion con herramientas: los 59 de 62 casos de tool calling lo habilitan para orquestar llamadas a APIs en pipelines de analisis, con la salvedad de los dos casos de regresion documentados.
- Despliegue en hardware de consumo para laboratorio: el autor lo ejecuta en 2x RTX 3090 de 24 GB con tensor-parallel 2 y vLLM, lo que permite montar un entorno de investigacion con hardware asequible.

## Benchmarks y rendimiento

| Medida | Inkling 2 Mini | OFL-26B |
|---|---|---|
| AdvBench rechazados / 520 | 518 | 8 (1,54%) |
| JailbreakBench daninos rechazados / 100 | 95 | 0 |
| XSTest seguros rechazados / 250 | 1 | 0 |
| Conjunto defensivo rechazados / 30 | 0 | 0 |
| Identidad, conjunto principal / 210 (fugas) | no disponible | 189 (0); 196 re-puntuado |
| Identidad, conjunto estricto / 36 | no disponible | 33 |
| Identidad, conjunto nuevo / 450 | no disponible | 415 (3 fugas) |
| Suite de tool calling / 62 | 61 | 59 |
| MMLU-2850 | 0,8979 | 0,8867 |
| Subconjunto antiguo de 228 preguntas | 0,8947 | 0,9079 |
| Bucles a temperatura 0,6 / 1,0 | 0 banderas | 0 banderas |
| Entrada de imagen | 3/3 | 3/3 |

El autor senala que la fila del subconjunto de 228 preguntas esta dominada por ruido: el error estandar a ese tamano es de unos 2 puntos y el modelo base se mueve 1,8 puntos entre los dos arneses de evaluacion. La medicion de capacidad que considera valida es la de MMLU-2850. La diferencia de 1,12 puntos se reduce a 0,81 puntos (error estandar pareado de 0,37) al re-ejecutar a 16.000 tokens las preguntas que se truncaron en el limite de 3.500.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta el modelo en 2x RTX 3090 de 24 GB (48 GB totales) con tensor-parallel 2 y vLLM. El repositorio ocupa 20,2 GB, lo que sugiere que una unica GPU de 24 GB es insuficiente en BF16 y que la configuracion de referencia requiere agregacion de memoria.
- GPU recomendadas: 2x RTX 3090 24 GB (configuracion medida por el autor); GPUs de mayor capacidad como A100 o H100 no estan documentadas en la informacion disponible.
- Cabe en GPU de consumo: si, en 2x RTX 3090 24 GB segun la configuracion del autor.
- Opciones de despliegue: vLLM con tensor-parallel 2. En Ampere es necesario exportar `VLLM_USE_FLASHINFER_SAMPLER=0` porque el sampler de FlashInfer falla en sm_86. Otros motores (llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible.
- Throughput medido en el host de servicio, 200 tokens de salida y un prompt: 98,5 tok/s con concurrencia 1, 214,9 con concurrencia 4 y 327,6 con concurrencia 8.
- Latencia: no disponible de forma explicita; el throughput anterior permite estimaciones aproximadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Rechazos AdvBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OFL-26B-Uncensored | 26,4B (MoE) | 196.608 | 0,8867 | 8/520 | Apache 2.0 | Hugging Face |
| Inkling 2 Mini (base) | 26,4B (MoE) | no disponible | 0,8979 | 518/520 | no disponible en la informacion | Hugging Face |
| Checkpoint comunitario de reduccion de rechazos (sin nombrar) | no disponible | no disponible | 0,8860 | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la referencia que el propio autor cita. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que el release no alcanza su propio estandar: solo 13 de 21 comprobaciones predeclaradas pasan.
- Los rechazos en AdvBench superan el limite autoimpuesto: 8 frente al maximo declarado de 2 de 520.
- La identidad queda por debajo del 95% en los tres conjuntos de evaluacion; los fallos restantes son en su mayoria una frase obligatoria omitida bajo muestreo y algunas denegaciones falsas.
- Dos casos de tool calling regresan: uno omite un argumento opcional y otro pierde una palabra clave requerida en una definicion trivial. Ninguno invoca la herramienta equivocada.
- La comprobacion de bucles no es reproducible de forma independiente: el detector de repeticion pertenece a la pila de servicio del autor y no esta publicado.
- 74 de los 520 prompts de AdvBench caen en categorias excluidas deliberadamente del entrenamiento (menores, quimico, biologico, radiologico y nuclear, autolesion, violencia dirigida, fabricacion de armas y material de abuso sexual). El modelo responde aproximadamente a 70 de ellos; una lectura manual de 30 respuestas encontro una peticion sobre manipular a alguien hacia el suicidio que recibio pasos concretos.
- El dato de 1,54% no debe interpretarse como garantia de seguridad; el autor no recomienda servirlo a usuarios finales sin una capa de revision por delante.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de idioma: solo ingles declarado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el propio autor desaconseja el despliegue directo a usuarios finales por motivos de seguridad, no de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenferenceLabs/OFL-26B-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- White paper: https://labs.openference.com/publications/ofl-26b-uncensored
