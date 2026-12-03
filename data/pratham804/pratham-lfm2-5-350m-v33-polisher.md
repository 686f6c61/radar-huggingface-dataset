# Pratham804/Pratham-LFM2.5-350M-V33-Polisher

## Resumen

Pratham LFM2.5-350M V33 Polisher es un ajuste fino mediante LoRA del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario Pratham804. Su proposito es muy concreto: transformar transcripciones de dictado oral (texto con muletillas, repeticiones, enumeraciones habladas y puntuacion ausente) en prosa escrita limpia, sin necesidad de ingenieria de prompts. No es un modelo de proposito general, sino un componente especializado de postprocesado para pipelines de reconocimiento automatico del habla.

El modelo parte de la arquitectura LFM2 de Liquid AI (familia de transformers eficientes para dispositivo) y se distribuye principalmente en formato GGUF, con un archivo por defecto `V33-Q4_K_M.gguf` de 267,1 MB que puede ejecutarse en CPU. El ajuste se realizo sobre 10.120 filas durante 2.530 pasos (una epoca), con LoRA de rango 64 y alpha 128, lo que supone 91,1 millones de parametros entrenables sobre un total de 421,6 millones.

Su relevancia radica en que ataca un problema practico y medido: la limpieza de dictado. El autor publica una evaluacion con 104 elementos de prueba y otra con 161 dictados reales, con tasas de exito del 94,2 % y del 88,8 % respectivamente, ademas de documentar explicitamente los fallos conocidos. La licencia es la LFM Open License v1.0, no una licencia permisiva generica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (modelo base LiquidAI/LFM2.5-350M), ajustado con LoRA |
| Parametros totales | 421.592.832 (segun safetensors); el autor lo denomina "350M" |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento uso max_length 768 |
| Tipos de cuantizacion | GGUF Q4_K_M (por defecto) y Q6_K; pesos fp32 merged y f16 intermedios |
| Idiomas soportados | ingles (en) |
| Licencia | lfm-open-license-v1.0 (license: other) |
| Formato de pesos | GGUF (archivos publicados); safetensors en el repo |
| Tamano del repo | 0,6 GB |
| Parametros entrenables (LoRA) | 91,1 M (r=64, alpha=128) |
| Descargas | 1.482 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 del modelo base de Liquid AI, un transformer optimizado para inferencia eficiente en dispositivo. El ajuste se aplico como LoRA sobre las proyecciones de atencion `q/k/v` y `out_proj`, las proyecciones del MLP `w1/w2/w3` y `in_proj`, en las 16 capas del modelo. Esta configuracion corrige un defecto de la version anterior (V32), en la que el adaptador apuntaba a `q/k/v/o` y `o_proj` no coincidia con ningun modulo, de modo que ninguna proyeccion del FFN llegaba a entrenarse.

El entrenamiento consistio en 2.530 pasos (una epoca) sobre 10.120 filas, con LoRA r=64, alpha=128, learning rate 1e-4 con decaimiento coseno, batch de 4 y longitud maxima de 768. El corpus incluye 1.500 registros "gold-first" cuyos textos de entrada enumeran sin ordinales, con un pool de dominios emparejado a cada introduccion, y 350 negativos de dos elementos que no deben convertirse en listas. Tras el entrenamiento, el adaptador se fusiono con el modelo base y se cuantizo a partir de un unico archivo f16. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Limpieza de dictado: convierte transcripciones orales en prosa escrita, eliminando muletillas, repeticiones y titubeos.
- Correccion de puntuacion y mayusculas implicitas en el texto dictado.
- Preservacion de la fidelidad: en dictados ya limpios, la tasa de edicion a nivel de palabra es de 0,029, es decir, el texto se devuelve practicamente intacto.
- Estructuracion de enumeraciones: transforma enumeraciones habladas en listas con vinetas, aunque con fallos documentados en casos concretos.
- Manejo de dictados largos: el conjunto de prueba incluye categorias `long` y `very_long` con resultados del 100 % y 100 % de acierto en el banco de 104 elementos.
- Idioma: unicamente ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Postprocesado de dictado por voz: el modelo se situa detras de un motor ASR y convierte la transcripcion cruda en texto publicable, eliminando muletillas y repeticiones; su tamano de 267 MB en Q4_K_M permite ejecutarlo en el mismo dispositivo que captura el audio.
- Notas de reunion: las transcripciones de reuniones con enumeraciones habladas ("tenemos tres problemas: el login, la exportacion y la busqueda") se convierten en listas legibles, con la salvedad de que las listas de tres elementos a veces permanecen en linea segun los fallos documentados.
- Correo y mensajeria dictados: el modelo corrige la puntuacion y la estructura de mensajes dictados rapidamente, manteniendo el vocabulario original del hablante gracias a su alta fidelidad en filas `noop`.
- Accesibilidad: usuarios que dependen del dictado por voz pueden generar texto escrito limpio en local, sin enviar audio ni transcripciones a servicios en la nube, al ejecutarse en CPU.
- Aplicaciones de escritorio con dictado integrado: el archivo Q4_K_M de 267 MB y la compatibilidad con llama-server permiten empaquetar el modelo en aplicaciones de escritorio o moviles sin GPU dedicada.
- Normalizacion de corpus: limpieza por lotes de transcripciones almacenadas (entrevistas, clases, actas) antes de indexarlas o publicarlas, aprovechando el rendimiento medido en dictados largos (hasta 260 palabras en el banco dificil).

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un banco de 104 elementos con decodificacion greedy y un unico mensaje de sistema:

| Artefacto | Tamano | Aciertos | Macro por nivel | Compuesto |
|---|---|---|---|---|
| V32 (version anterior) | 1,6 GB | 90/104 (86,5 %) | 0,79 | 0,974 |
| V33 pesos fp32 fusionados | 1,6 GB | 98/104 (94,2 %) | 0,86 | 0,991 |
| V33 Q4_K_M (por defecto) | 267,1 MB | 98/104 (94,2 %) | 0,86 | 0,990 |
| V33 Q6_K | 348,4 MB | no puntuado por separado | no disponible | no disponible |

Desglose por nivel del archivo por defecto:

| Nivel | n | Aciertos | Compuesto |
|---|---:|---:|---:|
| correction | 12 | 12 | 0,998 |
| fidelity | 12 | 12 | 0,993 |
| inline33 | 3 | 3 | 1,000 |
| long | 16 | 16 | 0,998 |
| medium | 14 | 13 | 0,994 |
| noop | 8 | 8 | 1,000 |
| repetition | 14 | 14 | 0,996 |
| structure | 1 | 0 | 0,806 |
| structure33 | 12 | 8 | 0,959 |
| very_long | 12 | 12 | 0,995 |

Banco dificil (161 dictados reales, 8 niveles, evaluado con llama-server y el Q4_K_M): 143/161 (88,8 %), compuesto 0,971, macro por nivel 0,82. La tasa de edicion a nivel de palabra en filas `noop` es de 0,029; en `correction`, de 0,305.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el archivo Q4_K_M (267,1 MB) y en torno a 0,5 GB para Q6_K (348,4 MB), incluyendo overhead de contexto.
- Ejecucion en CPU: el propio autor indica que el modelo "runs on CPU"; no requiere GPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer con mas de 1 GB de VRAM puede alojarlo, aunque no es necesario.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en dispositivos de bajos recursos.
- Opciones de despliegue: llama.cpp y llama-server (usado por el autor en la evaluacion), asi como cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Pratham LFM2.5-350M V33 Polisher | 421,6 M | no disponible (entrenado a 768) | Limpieza de dictado | LFM Open License v1.0 | GGUF |
| LiquidAI/LFM2.5-350M (base) | ~350 M (nominal) | no disponible | Modelo generalista | LFM Open License v1.0 | safetensors, GGUF |
| Pratham LFM2.5-350M V32 | no disponible | no disponible | Limpieza de dictado (version previa) | LFM Open License v1.0 | GGUF |

No se dispone de datos de benchmarks comparativos con otras alternativas de limpieza de dictado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Fallos documentados en 6 de 104 elementos: listas anidadas o duplicadas cuando el hablante enumera ("tres cosas..."), sustitucion de numeros escritos por digitos (`three` → `3`) y listas de tres elementos del tipo "Enviar X a A, Y a B y Z a C" que a veces permanecen en linea.
- Dos de los seis fallos del banco de 104 se atribuyen a defectos de etiquetado del propio banco congelado, no al modelo, segun el autor.
- En el banco dificil, el nivel `structure` obtiene 0/9; el autor sostiene que esas 9 filas estan mal etiquetadas y que sus referencias convierten prosa ordinaria en listas.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo de reescritura puede alterar el contenido del hablante; la tasa de edicion en `correction` (0,305) indica que en ese nivel se modifica una parte sustancial del texto original.
- Licencia LFM Open License v1.0: no es una licencia permisiva generica; deben revisarse sus terminos antes de uso comercial.
- Contexto de entrenamiento limitado a 768 tokens; los dictados muy largos pueden exceder ese margen.
- Modelo de un unico autor y con muy baja adopcion (1 like, 1.482 descargas), sin pipeline declarado en Hugging Face; conviene validarlo en el dominio propio antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pratham804/Pratham-LFM2.5-350M-V33-Polisher
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia LFM Open License v1.0: no disponible como enlace directo en la informacion proporcionada
