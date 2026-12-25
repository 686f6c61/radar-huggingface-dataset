# obuntu-os/obuntu-s1-v4

## Resumen

Obuntu S1 v4 es un modelo de clasificación de intenciones y enrutamiento de comandos desarrollado por obuntu-os, pensado para actuar como primera etapa ("System-1") en un asistente de voz y escritorio. Recibe cada petición del usuario, escrita o hablada, y devuelve una ruta de decisión (act, type, answer, describe, ground, pilot, escalate o stop), un modo de percepción (none, atspi o vision) y, cuando procede, una de 761 acciones predefinidas de Obuntu con los slots rellenados de forma determinista.

El modelo parte de sentence-transformers/all-MiniLM-L6-v2 (22 millones de parámetros, Apache-2.0) y añade mean pooling más cuatro cabezas lineales. La entrega se hace en ONNX con cuantización dinámica int8 y atención fusionada QAttention, en un único archivo de 23,1 MB que se ejecuta en CPU a aproximadamente 1 ms por inferencia.

La relevancia de esta versión radica en la mejora de seguridad en el enrutamiento: reduce los falsos positivos de acción (evita ejecutar comandos cuando el usuario solo estaba conversando) y mejora la precisión de intención en conjuntos como SLURP y MASSIVE, con verificación explícita de funcionamiento en CPUs sin AVX-VNNI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de all-MiniLM-L6-v2, mean pooling y 4 cabezas lineales |
| Parametros totales | 22 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 dinámica con QAttention fusionada (formato ONNX) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (s1.int8.onnx, 23,1 MB); los pesos no se alojan en git |

## Arquitectura y entrenamiento

El modelo usa como columna vertebral all-MiniLM-L6-v2, un encoder transformer de 22 millones de parámetros, sobre el que se aplica mean pooling y cuatro cabezas lineales que producen la ruta, el tipo de percepción, el job y la acción concreta. La salida de acción solo se ejecuta si la confianza es mayor o igual a 0,5, la acción es segura y todos los detalles se han entendido; los slots se rellenan de forma determinista.

Respecto a v3.1, se añadieron 2.993 filas de entrenamiento de intent-kinds estrictamente descontaminadas y 3.205 paráfrasis coloquiales sintéticas, trampas léxicas disjuntas, contrastes dentro de la aplicación y cadenas de varios pasos, sin solapamiento con 16.874 textos de evaluación retenidos. El entrenamiento incorpora destilación de etiquetas blandas mediante un ensamble de profesores con 3 semillas, una etapa de RLVR analítico exacto que penaliza false_act, wrong_act y unsafe_misroutes con un ancla KL, y un model soup 50/50 del mismo basin. El formato de exportación se mantiene idéntico al de v3.1.

## Capacidades

- Clasificación de intención y enrutamiento de comandos en 8 rutas (act, type, answer, describe, ground, pilot, escalate, stop).
- Selección de una de 761 acciones de Obuntu con rellenado determinista de slots.
- Selección del modo de percepción: none, atspi o vision.
- Enrutamiento de peticiones de voz y de texto (voice intent classification).
- Política de seguridad por umbral de confianza (p >= 0,5) para evitar acciones no deseadas.
- Ejecución en CPU sin dependencia de AVX-VNNI (verificado con 300/300 coincidencias exactas de ruta e intención y diferencia máxima de probabilidad de 0,0091).
- Capacidad de encadenamiento de pasos múltiples en la decisión de enrutamiento.
- No es un modelo generativo: no produce texto libre ni razonamiento abierto.

## Casos de uso

- Asistente de voz de escritorio: el modelo decide si la petición debe responderse, escribirse en un campo, ejecutarse como acción del sistema o escalarse, con latencia de ~1 ms en CPU que permite procesar el flujo de audio sin cuello de botella.
- Enrutador previo en un pipeline de agentes: coloca S1 v4 como primera capa para clasificar y filtrar peticiones antes de invocar un modelo grande, reduciendo coste y latencia en las rutas que no requieren generación.
- Automatización segura de acciones del sistema: la política de confianza con umbral 0,5 y la penalización explícita de false_act evitan ejecutar comandos cuando el usuario solo estaba conversando, requisito crítico en escritorio.
- Control por voz con contexto de aplicación: el campo de percepción permite elegir entre atspi (accesibilidad) y vision según la tarea, útil para asistentes que interactúan con interfaces gráficas.
- Filtrado de trampas léxicas en asistentes conversacionales: la versión v4 reduce los falsos act en voice_test del 51,22% al 88,47% de acierto en trampas léxicas y chat, escenario habitual cuando el usuario hace preguntas parecidas a comandos.
- Despliegue en dispositivos con CPU sin soporte VNNI: el modelo verificado sin AVX-VNNI permite integrarlo en equipos antiguos o virtualizados con 300/300 coincidencias exactas frente al entorno con VNNI.
- Enrutamiento multilingüe no aplica: el modelo está entrenado solo en inglés, por lo que no es apto para peticiones en castellano sin adaptación.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a evaluación pareada frente a v3.1 con umbral de confianza 0,5.

| Conjunto retenido | n | v3.1 | v4 | Delta |
|---|---:|---:|---:|---:|
| Macro route acc (6 conjuntos) | 12.794 | 90,14% | 91,16% | +1,02 pts (p = 0,0497) |
| Obuntu test (ruta / intención) | 1.001 | 98,90% / 91,71% | 98,50% / 92,98% | -0,40 / +1,27 |
| Everyday phrasing (ruta / intención) | 70 | 77,14% / 62,50% | 81,43% / 67,50% | +4,29 / +5,00 |
| SLURP test | 2.972 | 90,04% | 91,02% | +0,98 (p = 0,018) |
| MASSIVE held-out | 2.360 | 89,53% | 90,72% | +1,19 (p = 0,011) |
| HWU64 test | 995 | 92,96% | 93,27% | +0,30 |
| CLINC150 test | 5.396 | 92,25% | 92,01% | -0,24 |
| Bad auto-actions (false_act + wrong_act) | 12.794 | 114 | 103 | -11 (0 inseguras) |
| intent-kinds held-out (kind_acc / open_app misuse) | 1.200 | 22,1% / 1,2% (15) | 44,2% / 0,0% (0) | +22,1 / -15 |
| voice_test traps & chat (sin falso act) | 980 | 51,22% (478 falsos) | 88,47% (113 falsos) | +37,24 (p = 1,6e-102) |

## Requisitos de hardware

- Inferencia en CPU pura: el modelo se distribuye como ONNX int8 de 23,1 MB y se ejecuta a ~1 ms por inferencia en CPU, por lo que no requiere GPU.
- VRAM estimada: no aplica en despliegue CPU; en caso de llevar a GPU, el tamaño de 23,1 MB cabe en cualquier GPU consumer.
- GPU recomendadas: no necesarias; el uso previsto es CPU. No se publican recomendaciones de GPU concretas.
- Cabe en GPU consumer: sí, pero el despliegue objetivo es CPU.
- Opciones de despliegue: runtime ONNX Runtime con el archivo s1.int8.onnx y el tokenizer.json; el autor indica que los pesos no están en git y se instalan con `obuntu-model-fetch s1`. No se documentan recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1 ms por inferencia en CPU; no se publican métricas de throughput agregado.
- Verificación de compatibilidad: 300/300 coincidencias exactas de ruta e intención con AVX-VNNI desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obuntu-s1-v4 | 22 M | No disponible | Enrutamiento e intención (8 rutas, 761 acciones) | Apache-2.0 | Hugging Face (metadatos) y release de GitHub; pesos vía `obuntu-model-fetch s1` |
| sentence-transformers/all-MiniLM-L6-v2 | 22 M | No disponible | Embeddings de frases | Apache-2.0 | Hugging Face |
| Obuntu S1 v3.1 | 22 M | No disponible | Enrutamiento e intención | Apache-2.0 | Referenciado en la model card; sin enlace directo en la información disponible |

La comparación con otros clasificadores de intención (por ejemplo, modelos entrenados sobre SLURP, MASSIVE, HWU64 o CLINC150) no está disponible porque esos modelos no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta castellano ni otros idiomas; todas las evaluaciones publicadas son en inglés.
- No es generativo: no responde preguntas ni redacta texto libre; su única salida es decisión de ruta, percepción, job y acción.
- Riesgo de falso act o wrong act: aunque v4 reduce los casos (103 sobre 12.794 frente a 114 en v3.1), siguen existiendo, y el modelo depende del umbral de 0,5 y de la regla de acción segura para no ejecutar comandos.
- Sesgos conocidos: no se documentan sesgos específicos en la model card, pero el entrenamiento con paráfrasis sintéticas y profesores puede introducir sesgos léxicos; no disponible un análisis publicado.
- Rendimiento en lenguaje coloquial limitado: en everyday phrasing alcanza 81,43% de ruta y 67,50% de intención, lejos de los conjuntos académicos.
- CLINC150 ligeramente a la baja (-0,24 puntos frente a v3.1), por lo que una actualización no es monótonamente mejor.
- Los pesos no están en el repositorio de git: la disponibilidad depende de `obuntu-model-fetch s1`; el repositorio de Hugging Face tiene tamaño 0,0 GB y 0 descargas, lo que sugiere publicación muy reciente y poca validación externa.
- No hay información pública sobre el contexto máximo ni sobre el comportamiento con entradas largas; el uso previsto son peticiones cortas de voz o texto.
- Licencia Apache-2.0: permite uso comercial con atribución, pero no hay aviso adicional sobre patentes ni marcas; se recomienda revisar el tiempo de ejecución que la acompaña (runtime de Obuntu).
- Producción: la dependencia del umbral de confianza y de las reglas de seguridad de slots significa que un cambio de umbral o de catálogo de acciones requiere recalibración.

## Enlaces

- Hugging Face: https://huggingface.co/obuntu-os/obuntu-s1-v4
- GitHub release: https://github.com/obuntu-os/obuntu/releases/tag/model-s1-v4
- Documentación y código de entrenamiento: https://github.com/obuntu-os/obuntu-ai/blob/master/docs/models/obuntu-s1.md
- SHA-256 del tarball obuntu-model-s1-v4.tar.gz: ee90774d0d6783fa1ea8b1fe37d8a58bb1378e08f9369a60990cb3498a25f659
