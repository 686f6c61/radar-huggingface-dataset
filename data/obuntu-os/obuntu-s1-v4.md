# obuntu-os/obuntu-s1-v4

## Resumen

OSmund S1 v4 es un modelo encoder pequeno derivado de `sentence-transformers/all-MiniLM-L6-v2` (22 millones de parametros) que funciona como enrutador de intenciones de sistema («System-1 router») y clasificador de intenciones de voz. Desarrollado por obuntu-os (ahora OSmund), lee cada peticion escrita o hablada y devuelve una ruta de nivel superior (`route`: act, type, answer, describe, ground, pilot, escalate o stop), el tipo de percepcion necesaria (`none`, `atspi` o `vision`), un `job` y, cuando la ruta es `act`, una de entre 761 acciones de OSmund. Los slots se rellenan de forma determinista y el modelo solo actua si la confianza es al menos 0,5, la accion es segura y todos los detalles se han entendido.

Su relevancia practica esta en el despliegue: pesa 23,1 MB en ONNX int8 con operador `QAttention` fusionado, corre en CPU en torno a 1 ms por inferencia y forma parte activa de OSmund Voice, Pilot y el AI router. La v4 anade filas de entrenamiento de «intent-kinds» descontaminadas, parafrasis coloquiales sinteticas, trampas lexicas disjuntas y cadenas multi-paso, ademas de destilacion de ensamblados docentes de 3 semillas y una etapa de RLVR analitico para penalizar `false_act`, `wrong_act` y desvios inseguros. La card reporta ganancias moderadas pero consistentes frente a v3.1 en las suites de evaluacion emparejadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base `all-MiniLM-L6-v2`) con mean pooling y 4 cabezas lineales |
| Parametros totales | 22 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico con `QAttention` fusionado (ONNX) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`s1.int8.onnx`, 23,1 MB) |
| Entrada/salida | tokenizer.json, labels.json, actions.jsonl, export.json |
| Libreria | onnx |
| Tamano del repo | 0,0 GB (los pesos no estan en git; se instalan con `obuntu-model-fetch s1`) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder `sentence-transformers/all-MiniLM-L6-v2` (22 M de parametros, Apache-2.0) como extractor de representaciones, aplica mean pooling y anade 4 cabezas lineales que producen la ruta, el tipo de percepcion, el `job` y la accion concreta entre las 761 disponibles. La salida se exporta a ONNX con cuantizacion int8 dinamica y `QAttention` fusionado, en un unico fichero de 23,1 MB pensado para inferencia en CPU a aproximadamente 1 ms.

El entrenamiento de la v4, segun la card, incorpora 2.993 filas de entrenamiento «intent-kinds» estrictamente descontaminadas, 3.205 parafrasis coloquiales sinteticas con trampas lexicas disjuntas, contrastes dentro de la aplicacion y cadenas multi-paso (sin solapamiento con 16.874 textos reservados), destilacion mediante etiquetas suaves de un ensamblado de profesores con 3 semillas, una segunda etapa de RLVR analitico exacto que penaliza `false_act`, `wrong_act` y desvios inseguros anclada con KL, y un «model soup» 50/50 dentro de la misma cuenca. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. La card indica tambien una comprobacion de seguridad sin VNNI: 300/300 coincidencias exactas de ruta e intencion con AVX-VNNI oculto (`novnni.so`, diferencia maxima de probabilidad 0,0091).

## Capacidades

- Clasificacion de intencion y enrutamiento jerarquico: devuelve `route`, `perception`, `job` y, para la ruta `act`, una de 761 acciones.
- Enrutado de peticiones tipadas y habladas en ingles, con relleno determinista de slots.
- Decodificacion de comandos con umbral de confianza (0,5) y bloqueo de acciones si falta algun detalle o la accion no es segura.
- Clasificacion de intenciones de voz orientada a dispositivos y aplicaciones («intent-kinds»), con rechazo de falsos positivos de tipo `act`.
- Seleccion de percepcion: ninguna, accesibilidad via AT-SPI o vision.
- Cadenas multi-paso de comandos.
- Ejecucion en CPU sin requisitos GPU, validada en arquitecturas sin VNNI.
- No es un modelo generativo: no produce texto libre ni mantiene conversacion; emite etiquetas y acciones.

## Casos de uso

- Enrutado de comandos en un asistente de escritorio Linux: el modelo recibe la transcripcion o el texto del usuario y decide si debe ejecutar una accion, escribir, responder, describir, usar acceso a accesibilidad, usar vision, pasar al modo piloto, escalar a otro modelo o detenerse; su latencia en torno a 1 ms permite resolver el enrutado antes de invocar cualquier componente posterior.
- Control por voz de aplicaciones: a partir de intenciones como «abre la calculadora» o «pon musica», selecciona la accion correcta entre 761 y los slots necesarios, con umbral de confianza que evita ejecuciones erroneas.
- Filtro previo a modelos generativos: se usa como primera etapa para descartar peticiones que no son acciones y decidir si se delega en un modelo grande, reduciendo coste y latencia en el AI router de OSmund.
- Autenticacion de seguridad de acciones: ante el riesgo de `false_act` o `wrong_act`, el modelo exige que todos los slots esten completos y que la accion este marcada como segura; encaja en escenarios con acciones irreversibles (borrar ficheros, lanzar procesos) donde se quiere una capa barata de deteccion.
- Enrutado offline en dispositivos sin GPU: al estar en int8 ONNX y funcionar en CPU (incluida AVX sin VNNI), sirve para equipos modestos o entornos aislados como router local de comandos.
- Deteccion de intencion en pipelines de investigacion de voz: puede usarse como componente de clasificacion sobre conjuntos tipo SLURP, MASSIVE, HWU64 o CLINC150, con las metricas publicadas como referencia de rendimiento.

## Benchmarks y rendimiento

La card publica una evaluacion emparejada frente a v3.1 con umbral de confianza 0,5. No se aportan resultados de MMLU, HumanEval o GSM8K, puesto que el modelo no es generativo.

| Conjunto reservado | n | v3.1 | v4 | Delta |
|---|---:|---:|---:|---:|
| 6-set macro route acc | 12.794 | 90,14 % | 91,16 % | +1,02 pts (p = 0,0497) |
| OSmund test (route / intent) | 1.001 | 98,90 % / 91,71 % | 98,50 % / 92,98 % | -0,40 / +1,27 |
| Everyday phrasing (route / intent) | 70 | 77,14 % / 62,50 % | 81,43 % / 67,50 % | +4,29 / +5,00 |
| SLURP test | 2.972 | 90,04 % | 91,02 % | +0,98 (p = 0,018) |
| MASSIVE held-out | 2.360 | 89,53 % | 90,72 % | +1,19 (p = 0,011) |
| HWU64 test | 995 | 92,96 % | 93,27 % | +0,30 |
| CLINC150 test | 5.396 | 92,25 % | 92,01 % | -0,24 |
| 6-set bad auto-actions (`false_act` + `wrong_act`) | 12.794 | 50 + 64 = 114 | 54 + 49 = 103 | -11 (0 unsafe) |
| `intent-kinds` held-out (`kind_acc` / `open_app` misuse) | 1.200 | 22,1 % / 1,2 % (15) | 44,2 % / 0,0 % (0) | +22,1 / -15 |
| `voice_test` lexical traps & chat (sin `false_act`) | 980 | 51,22 % (478 falsos) | 88,47 % (113 falsos) | +37,24 (p = 1,6e-102) |

## Requisitos de hardware

- Inferencia en CPU: es el escenario previsto; el paquete ONNX int8 ocupa 23,1 MB y la card reporta en torno a 1 ms por inferencia en CPU.
- VRAM: no requiere GPU; no se especifica un minimo de memoria RAM.
- GPU recomendadas: no disponibles (no es un modelo orientado a GPU).
- Compatibilidad en consumer GPU: irrelevante dado su tamano, pero podria ejecutarse en cualquier GPU mediante ONNX Runtime sin necesidad de optimizacion.
- Opciones de despliegue: ONNX Runtime en CPU; la card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y proposito.
- Latencia y throughput: aproximadamente 1 ms por inferencia en CPU segun la card; no se publican cifras de throughput.
- Comprobacion de portabilidad: coincidencia exacta ruta/intencion 300/300 con AVX-VNNI oculto (`novnni.so`), con diferencia maxima de probabilidad 0,0091.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la informacion proporcionada con clasificadores de intencion equivalentes. Como referencia directa se usa la version anterior del propio modelo.

| Modelo | Parametros | Contexto | Rendimiento (macro ruta 6 sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSmund S1 v4 | 22 M | no disponible | 91,16 % | Apache-2.0 | ONNX int8 23,1 MB via `obuntu-model-fetch s1` |
| OSmund S1 v3.1 | 22 M | no disponible | 90,14 % | Apache-2.0 | version anterior |
| `all-MiniLM-L6-v2` (base) | 22 M | no disponible | no disponible (no es un router de 761 acciones) | Apache-2.0 | Hugging Face |

Alternativas de clasificacion de intenciones en el mismo rango de tamano: no disponible.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue declarado.
- Salidas cerradas: 8 rutas y 761 acciones predefinidas; no puede gestionar peticiones fuera de ese espacio ni generar texto libre.
- Riesgo de `false_act` o `wrong_act` aun tras la v4: los benchmarks muestran 113 falsos positivos de `act` en 980 textos de chat y trampas lexicas, por lo que conviene mantener validacion posterior y el umbral de confianza.
- Idioma limitado y rendimiento inferior en parafrasis cotidianas (81,43 % de ruta y 67,50 % de intencion en el conjunto de 70 ejemplos).
- No se documentan sesgos conocidos ni el tratamiento de temas sensibles.
- Licencia Apache-2.0: permite uso comercial con atribucion; conviene conservar los avisos del modelo base.
- Los pesos no estan en el repositorio de git; requieren `obuntu-model-fetch s1` y verificacion de la tarball con SHA-256.
- No se indica longitud de contexto ni requisitos minimos de memoria RAM; conviene medirlos en produccion.
- La precision declarada depende de la cuantizacion int8 dinamica; diferencias de hasta 0,0091 en probabilidad en entornos sin VNNI, sin cambio de decision en la prueba realizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obuntu-os/obuntu-s1-v4
- Sitio del proyecto: https://osmund.uk
- GitHub Release `model-s1-v4`: https://github.com/osmund-os/obuntu/releases/tag/model-s1-v4
- Documentacion y codigo de entrenamiento: https://github.com/osmund-os/obuntu-ai/blob/master/docs/models/obuntu-s1.md
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
