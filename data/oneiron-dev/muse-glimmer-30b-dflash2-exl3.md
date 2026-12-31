# oneiron-dev/Muse-Glimmer-30B-DFlash2-EXL3

## Resumen

Muse-Glimmer-30B-DFlash2-EXL3 es un modelo borrador (*drafter*) para decodificación especulativa, publicado por el usuario oneiron-dev en Hugging Face y diseñado específicamente para acelerar la inferencia del modelo base meta-models/Muse-Glimmer-30B (un modelo de 30.000 millones de parámetros de la familia Qwen3). El repositorio contiene 696.111.360 parámetros en pesos cuantizados a 3 bits con el formato EXL3 de ExLlamaV3, y ocupa 1,4 GB en disco.

El problema que resuelve es la latencia de generación autoregresiva: el borrador propone hasta 7 tokens por paso que el modelo objetivo verifica en una sola pasada, aceptando los que coinciden con su propia distribución. Según las mediciones del autor, esto eleva la tasa de decodificación greedy en una NVIDIA GeForce RTX 5090 de 81,73 a 271,79 tokens por segundo (un 3,33x) sobre 80 prompts de IFEval, con un pico de 14.862,3 MiB de memoria GPU asignada entre objetivo, borrador y cachés.

Es relevante ahora porque permite ejecutar un modelo de 30B en una única GPU de consumo con latencias competitivas, siempre que el escenario sea de un solo usuario. No está pensado para servir en lote (*batched serving*), donde la decodificación batched convencional puede ser más rápida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash-2 sobre base Qwen3 (tags: qwen3, dflash2, drafter) |
| Parametros totales | 696.111.360 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (el ejemplo de uso configura 4096 tokens de contexto en el objetivo) |
| Tipos de cuantizacion | EXL3 a 3 bits, con tasas mixtas (3.0 bpw mixed-rate) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del borrador: la model card no detalla el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se especifica es que el modelo se obtuvo por conversion a EXL3 de 3 bits de un borrador previo en BF16, y que funciona por decodificacion especulativa con profundidad de borrador 7 (*draft depth 7*): en cada paso el borrador propone 7 tokens y el modelo objetivo Muse-Glimmer-30B los verifica en una sola pasada, conservando los que acepta.

La innovacion tecnica destacable es la cuantizacion mixta a 3.0 bits por peso (EXL3) aplicada al borrador, que reduce el pico de memoria GPU respecto al borrador BF16 y aun asi mejora la velocidad (1,147x la tasa del borrador BF16). La longitud media de aceptacion (*acceptance length tau*) medida es de 4,369 tokens por paso de verificacion, frente a 4,419 del borrador BF16, lo que indica que la cuantizacion apenas degrada la aceptacion.

## Capacidades

- Generacion de texto como borrador especulativo: propone hasta 7 tokens por paso para que el objetivo los verifique en una unica pasada.
- Aceleracion de la decodificacion greedy del objetivo Muse-Glimmer-30B en ExLlamaV3 1.7.6 o superior.
- Compatibilidad nativa con DFlash-2 en ExLlamaV3 (soporte de DFlash-2 incluido en la libreria).
- Funcionamiento con el objetivo EXL3 turboderp/Muse-Glimmer-30B-exl3 en la rama 4.00bpw.
- No es un modelo autonomo: no ejecuta tool calling, agentes, razonamiento multi-paso, vision ni audio por si mismo; estas capacidades dependen del modelo objetivo.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.

## Casos de uso

- Aceleracion de un chatbot local de usuario unico: emparejado con el objetivo EXL3 en ExLlamaV3, permite respuestas interactivas a 271,79 tok/s en una RTX 5090 en lugar de 81,73 tok/s, lo que mejora de forma apreciable la percepccion de fluidez en conversaciones de un solo turno.
- Generacion de codigo en estaciones de trabajo con una sola GPU: con una ventana configurada de 4096 tokens, el borrador reduce el tiempo de espera al completar funciones o explicar conceptos tecnicos, como el ejemplo de la model card sobre coalescing de memoria GPU.
- Evaluacion comparativa de estrategias de decodificacion: permite medir el impacto de la cuantizacion del borrador (EXL3 3.0 bpw frente a BF16) sobre la tasa de aceptacion y la velocidad final en un banco controlado como IFEval.
- Prototipado de pipeline de inferencia con decodificacion especulativa: sirve para validar la integracion de DFlash-2 y de borradores cuantizados antes de decidir una configuracion de produccion.
- Servicios de inferencia de turno unico y baja concurrencia: escenarios como generacion de resumenes bajo demanda, completado de texto o asistencia puntual, donde un solo usuario a la vez se beneficia directamente del 3,33x.
- Investigacion sobre compresion de borradores: el repositorio documenta metricas de aceptacion (4,369 tokens por paso) y comparaciones por fila (146/160 frente a 145/160 de coincidencia con decodificacion simple), utiles para estudiar cuanta fidelidad se pierde al cuantizar un drafter a 3 bits.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados independientemente), decodificacion greedy en una NVIDIA GeForce RTX 5090, 80 prompts de google/IFEval:

| Metrica | Valor |
|---|---|
| Tasa de decodificacion agrupada (EXL3 draft 3.0 bpw) | 271,79 tok/s |
| Velocidad frente a EXL3 objetivo sin borrador | 3,326x (IC 95% emparejado [3,100; 3,565]) |
| Velocidad frente al borrador BF16 | 1,147x |
| Tasa base del objetivo EXL3 sin borrador | 81,73 tok/s |
| Longitud de aceptacion tau (EXL3 draft) | 4,369 tokens por paso |
| Longitud de aceptacion tau (BF16 draft) | 4,419 tokens por paso |
| Filas greedy con los mismos token IDs que decodificacion simple (EXL3 draft) | 146/160 |
| Filas greedy con los mismos token IDs que decodificacion simple (BF16 draft) | 145/160 |
| Pico de memoria GPU asignada (objetivo + borrador + caches) | 14.862,3 MiB |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, puesto que el borrador no es un modelo independiente y no genera respuestas por si solo.

## Requisitos de hardware

- Memoria GPU estimada: el pico medido en el escenario de prueba fue de 14.862,3 MiB para objetivo, borrador y caches juntos, sin contar el contexto adicional del usuario. Esa cifra corresponde a un modelo objetivo de 30B cuantizado a 4.00 bpw en EXL3.
- GPU recomendadas: NVIDIA GeForce RTX 5090 es la plataforma de medida declarada; se requiere una tarjeta con al menos ~15 GB libres mas el espacio de contexto que se pretenda usar. No hay medidas en A100, H100 ni otras arquitecturas.
- Tarjetas de consumo: cabe en tarjetas de gama alta de consumo con 16 GB o mas de VRAM (RTX 5090, RTX 4090 y similares), siempre que la suma de objetivo, borrador y caches entre en la memoria.
- Despliegue: ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash-2; requiere el checkout de exllamav3 a v1.7.6 para el ejemplo `examples/chat.py`. El comando de ejemplo usa `-m ./Muse-Glimmer-30B-exl3 -dm ./Muse-Glimmer-30B-DFlash2-EXL3 -ndt 7 -cs 4096 -mode muse -topk 1 -maxr 128 -tps`.
- Latencia y rendimiento: 271,79 tok/s agrupados en decodificacion greedy, sin incluir el prefill, con un solo usuario y hasta 128 tokens nuevos; el tiempo se midio mediante la API Python de ExLlamaV3 en un mismo proceso.
- No se recomienda su uso en servicio con lotes concurrentes; en ese caso la decodificacion batched simple puede resultar mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-DFlash2-EXL3 (EXL3, 3.0 bpw) | 696 M | No disponible | 271,79 tok/s en RTX 5090 (3,326x frente a objetivo sin borrador); 1,147x frente al borrador BF16 | Apache 2.0 | Hugging Face, oneiron-dev |
| Borrador BF16 de Muse-Glimmer-30B | No disponible en el repositorio | No disponible | 1,147x mas lento que el EXL3 con mayor pico de memoria GPU | No disponible | Repositorio no identificado en la informacion |
| turboderp/Muse-Glimmer-30B-exl3 (rama 4.00bpw) | No disponible | No disponible | Objetivo sin borrador verificado a 81,73 tok/s en RTX 5090 | No disponible | Hugging Face, turboderp |
| Muse-Glimmer-30B (meta-models, modelo base) | ~30B (por el nombre) | No disponible | No aplica como borrador | No disponible | Hugging Face, meta-models |

## Limitaciones y advertencias

- Solo funciona emparejado con meta-models/Muse-Glimmer-30B; el autor solo ha medido la combinacion con turboderp/Muse-Glimmer-30B-exl3, rama 4.00bpw, y otras compilaciones EXL3 no estan testadas.
- Rendimiento optimizado para un solo usuario a la vez; en servicio con varios usuarios concurrentes puede ser mas lento que la decodificacion batched convencional.
- La salida puede diferir de la decodificacion simple del mismo objetivo: solo 146 de 160 filas greedy tenian identicos token IDs que la decodificacion simple, y la version se acepto con una regla relativa en lugar de una prueba de exactitud.
- Riesgo de alucinacion: como borrador especulativo hereda el comportamiento del modelo objetivo; el filtro de verificacion reduce pero no elimina las divergencias en la generacion.
- Idiomas: solo ingles segun los metadatos; no hay soporte multilingue declarado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso debe respetar la licencia del modelo objetivo con el que se empareja.
- Requiere ExLlamaV3 1.7.6 o superior con soporte nativo de DFlash-2 y el objetivo EXL3 descargado por separado; sin ello el borrador no es funcional.
- No es un modelo generativo autonomo: no debe evaluarse con benchmarks de calidad de texto, sino por su tasa de aceptacion y velocidad.
- Caveat de memoria: el pico medido de 14.862,3 MiB no incluye el contexto adicional que se configure, por lo que hay que reservar ese margen en la tarjeta.
- Los datos de rendimiento no estan verificados de forma independiente (`verified: false` en el model-index).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-EXL3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Objetivo EXL3 emparejado: https://huggingface.co/turboderp/Muse-Glimmer-30B-exl3/tree/4.00bpw
- Datos de version: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-EXL3/resolve/main/oneiron-release.json
- Dataset de evaluacion: google/IFEval
- No se han encontrado papers, blogs ni demo adicionales en la informacion disponible.
