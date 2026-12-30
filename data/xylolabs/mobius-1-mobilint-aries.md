# Xylolabs/mobius-1-Mobilint-ARIES

## Resumen

`mobius-1-Mobilint-ARIES` es un paquete de pesos cuantizados (`.mxqpack`) del modelo `vllm-sr/mobius-1`, empaquetado por Xylolabs Inc. para ejecutarse en el acelerador NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una distribucion optimizada del original, con proyecciones gate y up en 4 bits, el resto de pesos en 6 bits y activaciones en 16 bits, orientada a despliegue en hardware NPU en lugar de GPU.

El modelo resuelve un problema acotado y bien definido: la clasificacion zero-shot. Recibe un texto o un objeto JSON y devuelve una probabilidad para cada opcion de respuesta. El paquete solo acepta texto (sin las seis extensiones del modelo original) y procesa cada peticion en una sola pasada, con preguntas nombradas de tipo `choice`, `noul` (si/no) o `score`.

Es relevante ahora porque demuestra un caso real de cuantizacion que preserva decisiones con casi total fidelidad respecto al modelo en GPU: 99,26 % de decisiones identicas en Decision Bench y 99,29 % en KLUE, con una divergencia KL media de 0,0005, mientras reduce el consumo a 14,51 GiB de memoria de tarjeta y 21,7 W de media en el MLA100. Tamano del repo: 18,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `vllm-sr/mobius-1`; cuantizacion gate/up 4-bit, resto 6-bit, activaciones 16-bit) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion (`--max-seq-len 4096`) |
| Tipos de cuantizacion | .mxqpack: 4-bit en gate/up, 6-bit en el resto de pesos, 16-bit en activaciones |
| Idiomas soportados | no disponible (se cita evaluacion en coreano/KLUE) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxqpack` (Mobilint MLA100) |
| Modelo base | vllm-sr/mobius-1 (revision `2085611f76`) |
| Pipeline | zero-shot-classification |
| Libreria | mobilint (mblt-open-runtime, `aries-rt`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `vllm-sr/mobius-1` (tipo de transformer, numero de capas, dimensiones, datos de entrenamiento, uso de RLHF o DPO). Lo unico documentado es el esquema de cuantizacion del paquete: proyecciones gate y up en 4 bits, resto de pesos en 6 bits y activaciones en 16 bits, generado con el pipeline `tensix-bfp-gptq` de Xylolabs (segun la referencia del repositorio de assets).

El punto tecnico destacable es la evaluacion de fidelidad de la cuantizacion frente al modelo original en GPU, medida por precision en conjuntos con respuesta conocida, porcentaje de decisiones identicas y divergencia KL media. En el MLA100, 240 peticiones con 385 preguntas produjeron las mismas 385 decisiones que el modelo cuantizado ejecutado en GPU, y 382 coincidieron con las del original.

## Capacidades

- Clasificacion zero-shot: asigna una probabilidad a cada opcion de respuesta a partir de un texto o un objeto JSON.
- Tipos de pregunta: `choice` (seleccion entre opciones), `noul` (si/no) y `score` (puntuacion).
- Procesamiento de una sola pasada por peticion, con multiples preguntas por peticion (hasta 385 preguntas agregadas en 240 peticiones en la bateria medida).
- Entrada basada en `state` y `questions` con identificador (`id`) por linea de entrada.
- Capacidades multilingues basadas en la evaluacion reportada en coreano (KLUE) e ingles (Decision Bench).
- Restriccion explicita: el paquete admite solo texto; no incluye las seis extensiones del modelo original.
- No hay informacion disponible sobre tool calling, agentes, codigo, matematicas o vision.

## Casos de uso

- Moderacion de contenido en clasificacion binaria: cada mensaje se evalua con una pregunta de tipo `noul` y el modelo devuelve una probabilidad, aprovechable para umbrales configurables.
- Enrutamiento de tickets de soporte: con preguntas de tipo `choice` se clasifica cada incidencia en una categoria sin entrenar un clasificador dedicado.
- Evaluacion de encuestas y formularios: el modelo puntua respuestas abiertas mediante preguntas de tipo `score`, util para convertir texto libre en una escala comparable.
- Triaje de documentos legales o financieros: la clasificacion zero-shot permite definir las opciones en tiempo de inferencia, sin reentrenamiento, cuando las categorias cambian con frecuencia.
- Sistemas empotrados o en el borde: al ejecutarse en NPU MLA100 con 14,51 GiB de memoria y 21,7 W de media, es adecuado para despliegues con restriccion de consumo antes que de latencia.
- Agrupacion de lotes en arquitecturas con multiples aceleradores: la eficiencia energetica documentada (619 J por peticion) permite dimensionar el coste operativo de procesos por lotes.
- Clasificacion de texto en coreano: el modelo mantiene 77,50 % de precision en KLUE frente a 78,21 % del original, por lo que es viable en entornos linguisticos coreanos.

## Benchmarks y rendimiento

Precision de los pesos del paquete frente al original, sobre preguntas con respuesta conocida:

| Conjunto | Preguntas | Precision original | Precision paquete | Decisiones iguales | KL media |
|---|---:|---:|---:|---:|---:|
| Decision Bench | 949 | 94,42 % | 94,10 % | 99,26 % | 0,0005 |
| KLUE (coreano) | 280 | 78,21 % | 77,50 % | 99,29 % | 0,0006 |
| Todos, con Jev Decision Index | 1.229 | 90,72 % | 90,32 % | 99,56 % | 0,0004 |

Ejecucion real en MLA100 (240 peticiones, 385 preguntas): 385 decisiones identicas a los pesos redondeados en GPU; 382 iguales a las del original.

| Longitud de entrada (tokens) | Peticiones | Mediana de tiempo por peticion |
|---|---:|---:|
| Hasta 512 | 94 | 10,2 s |
| 513 a 1.024 | 88 | 25,3 s |
| 1.025 a 2.048 | 47 | 43,6 s |
| Mas de 2.048 | 11 | 94,1 s |

## Requisitos de hardware

- Acelerador objetivo: Mobilint ARIES (MLA100), con `aries-open-driver` v0.2.0 o superior y `aries-rt` de `mblt-open-runtime` v0.9.0 o superior.
- Memoria de tarjeta: 14,51 GiB en el MLA100.
- Consumo: 21,7 W de media; 619 J por peticion.
- Sistema operativo: Linux x86-64 (el script de instalacion documentado es para esta plataforma).
- Medidas tomadas con la tarjeta en un dock USB4 junto a otro acelerador en uso, por lo que la latencia observada incluye esa sobrecarga.
- Gemelos de ejecucion: `aries-rt decide` sobre el archivo `.mxqpack` con `--max-seq-len 4096`.
- Dependencias de cliente: `transformers>=5.17`, `torch`, `accelerate`, `pillow` y `huggingface_hub`.
- Latencia observada: mediana de 10,2 s por peticion hasta 512 tokens y 94,1 s por encima de 2.048 tokens.
- No se documentan opciones de despliegue en GPU para el paquete; la comparacion con GPU se refiere a los pesos redondeados originales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobius-1-Mobilint-ARIES | no disponible | 4096 (ejemplo) | 90,32 % en 1.229 preguntas | Apache 2.0 | Paquete `.mxqpack` para MLA100 |
| vllm-sr/mobius-1 (original) | no disponible | no disponible | 90,72 % en 1.229 preguntas | no disponible | Checkpoint en Hugging Face |
| Alternativas de clasificacion zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El paquete solo acepta texto: no incluye las seis extensiones presentes en el modelo original.
- La ventana de contexto documentada en el ejemplo es de 4096 tokens; entradas por encima de 2048 tokens multiplican la latencia (mediana de 94,1 s).
- Precision inferior en coreano (77,50 %) que en el conjunto mixto, por lo que el uso en ese idioma requiere validacion propia.
- Requiere hardware y controladores especificos (MLA100, `aries-open-driver` y `aries-rt`); no hay ruta de despliegue generica documentada para el paquete.
- El modelo se anuncia para clasificacion zero-shot, no para generacion de texto libre; no hay informacion sobre tool calling ni agentes.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el archivo NOTICE y las atribuciones correspondientes.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas de Mobilint, Inc.
- Riesgo de calibracion: la KL media frente al original es baja (0,0004-0,0006), pero las decisiones individuales pueden diferir en aproximadamente el 0,5-0,7 % de los casos.
- No se han publicado datos sobre sesgos ni sobre comportamiento fuera de los dominios evaluados (Decision Bench y KLUE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/mobius-1-Mobilint-ARIES
- Modelo base: https://huggingface.co/vllm-sr/mobius-1/tree/2085611f7658f3e6d1dc174b914cf7a76d32eb36
- Repositorio de empaquetado (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Script de instalacion (v0.10.0): https://raw.githubusercontent.com/XylolabsInc/mblt-open-runtime/v0.10.0/scripts/install.sh
