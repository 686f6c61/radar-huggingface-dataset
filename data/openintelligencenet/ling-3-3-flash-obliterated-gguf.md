# OpenIntelligenceNet/Ling-3.3-flash-OBLITERATED-GGUF

## Resumen
Ling-3.3-flash-OBLITERATED-GGUF es una cuantizacion en formato GGUF del modelo Ling-3.3-flash-OBLITERATED, que a su vez es una version modificada de Ling-3.3-flash con el comportamiento de rechazo (refusals) eliminado. Lo publica el usuario OpenIntelligenceNet y se distribuye en dos carpetas completas: Q2_K y Q3_K_M. El modelo base usa una arquitectura MoE identificada como `bailingmoe3` y contiene 564.013.730.368 parametros en sus pesos completos, con una licencia MIT.

La relevancia practica de esta ficha es limitada pero concreta: el modelo esta pensado para ejecucion local en llama.cpp con cuantizaciones agresivas (Q2 y Q3) y con fines de chat y escritura creativa en ingles, en un contexto donde se busca eliminar negativas del modelo. No es un modelo de proposito general al uso, sino una derivada "abliterated" orientada a roleplay y generacion creativa sin filtros.

Es importante advertir que la model card no publica benchmarks, no documenta procedencia de datos de entrenamiento ni longitud de contexto, y requiere una bifurcacion especifica de llama.cpp (`XylolabsInc/llama.cpp`, rama `ling-3.3`) que en el momento de la publicacion no era compatible con la version principal. El repositorio ocupa 663,8 GB y solo se incluyen los pesos de texto, sin proyector de vision.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `bailingmoe3`), transformer disperso; detalles internos no disponibles |
| Parametros totales | 564.013.730.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K y Q3_K_M (K-quants estandar, sin importance matrix) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

Detalles adicionales de las cuantizaciones, segun la model card:
- `Q3_K_M`: expertos enrutados en Q3_K (proyecciones *down* en Q4_K); el resto de matrices grandes en Q8_0.
- `Q2_K`: expertos enrutados en Q2_K (proyecciones *down* en Q3_K); el resto de matrices grandes en Q8_0.
- Solo pesos de texto; sin proyector de vision.
- Requiere `XylolabsInc/llama.cpp`, rama `ling-3.3`; apuntar al archivo `-00001-of-`.

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE, segun la etiqueta `bailingmoe3` de la model card, con 564.013.730.368 parametros registrados en los metadatos del Hub. La derivada OBLITERATED procede de Ling-3.3-flash mediante una modificacion orientada a suprimir las respuestas de rechazo ("refusal behaviour removed"). El modelo GGUF es una cuantizacion posterior de esos pesos, realizada con K-quants estandar y sin importance matrix, lo que implica una calidad de cuantizacion inferior a la de un imatrix en rangos Q2/Q3.

No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta el proceso de "abliteration" aplicado para eliminar las negativas, ni si se realizo fine-tuning posterior. Cualquier conclusion sobre la calidad del ajuste debe tomarse con cautela, dado que el autor declara explicitamente que no reclama benchmarks.

## Capacidades
- Generacion de texto conversacional en ingles.
- Escritura creativa y roleplay, uso principal declarado por las etiquetas `roleplay` y `creative-writing`.
- Respuestas sin negativas por comportamiento de rechazo, fruto del proceso de abliteration.
- Inferencia local mediante llama.cpp (rama especifica `ling-3.3`).
- Razonamiento multi-paso, tool calling y function calling: no documentado; no disponible.
- Capacidades de vision: no disponibles (solo pesos de texto, sin proyector).
- Capacidades multilingues: solo ingles.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Capacidades de audio: no disponibles.

## Casos de uso
- Roleplay conversacional local: el modelo esta orientado explicitamente a escenarios de ficcion interactiva sin cortes por politicas de rechazo, lo que lo hace util como personaje controlado en entornos de investigacion narrativa. Se ejecuta en GPU consumer con las cuantizaciones Q2_K o Q3_K_M.
- Escritura creativa sin filtros: util para autores que trabajan generos como terror, ficcion negra o dialogo conflictivo y necesitan que el modelo no rechace peticiones legitimas de ficcion. La cuantizacion Q3_K_M ofrece el mejor equilibrio de calidad/tamano dentro de lo publicado.
- Evaluacion de alineamiento y safety research: el modelo sirve como referencia de "modelo sin rechazo" para medir cuan frágiles son las barreras de seguridad en derivados abliterated, comparando sus salidas con las del Ling-3.3-flash original.
- Experimentos de cuantizacion MoE: con 564.013 millones de parametros totales y solo Q2/Q3 disponibles, es un caso de estudio para medir el impacto de cuantizar expertos enrutados agresivamente sin importance matrix.
- Generacion de personajes y NPCs en videojuegos o simulaciones: en despliegues en el equipo local del desarrollador, para dialogos no moderados dentro de entornos de ficcion controlados.
- Pruebas de infraestructura llama.cpp: verificar comportamiento de la rama `ling-3.3` y la carga de GGUF particionados en multiples archivos (`-00001-of-`), util para validar pipelines de despliegue de modelos MoE de gran tamano.
- Uso nota: la extraccion de contenido sensible o la generacion de texto dañino no se cuenta como caso de uso legitimo. Los usos anteriores deben evaluarse contra la legislacion y las politicas de la organizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reclama benchmarks, y no se documentan metricas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware
- VRAM estimada: no disponible un valor exacto en la model card. Segun los 564.013 millones de parametros totales, Q2_K (aprox. 2,7-3,1 bits por peso en expertos) exigiria del orden de 190-230 GB de memoria, y Q3_K_M del orden de 260-300 GB, suponiendo que todos los expertos residan en memoria. Son estimaciones orientativas a partir de los bits por peso declarados, no cifras publicadas.
- El repositorio ocupa 663,8 GB en disco, lo que da idea del peso conjunto de las cuantizaciones.
- GPU recomendadas para carga completa: configuraciones multi-GPU con 4-8 H100 80 GB o A100 80 GB; con Q2_K podria requerir al menos 3-4 H100 80 GB.
- GPU consumer: no cabe en una unica RTX 4090 (24 GB) ni en consumer de 48 GB con Q2_K tal cual; haria falta offloading a RAM/SSD o cuantizacion aun menor (no publicada).
- Opciones de despliegue: llama.cpp en la rama `XylolabsInc/llama.cpp` (`ling-3.3`); el autor indica que llama.cpp mainline no abria el modelo cuando se genero. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ling-3.3-flash-OBLITERATED-GGUF (este) | 564.013.730.368 | no disponible | ingles | MIT | Cuantizacion Q2_K/Q3_K_M; requiere fork de llama.cpp |
| OBLITERATUS/Ling-3.3-flash-OBLITERATED | no disponible | no disponible | no disponible | no disponible | Modelo base sin rechazo, pesos completos |
| Ling-3.3-flash (modelo original referenciado) | no disponible | no disponible | no disponible | no disponible | Modelo base original previo a abliteration |
| Alternativas cuantizadas de tamano comparable | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de modelos comparables documentados en la informacion proporcionada para hacer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias
- Ausencia de benchmarks: el autor no reclama ninguna metrica, por lo que no hay evidencia cuantitativa de calidad en comparacion con el modelo original.
- Cuantizacion agresiva sin importance matrix: Q2_K y Q3_K_M degradan notablemente la fidelidad, especialmente en expertos enrutados; la calidad respecto a los pesos completos puede ser sensiblemente peor.
- Compatibilidad restringida: la model card indica que llama.cpp mainline no abre el modelo; se necesita la rama `ling-3.3` de `XylolabsInc/llama.cpp`. Esto puede bloquear despliegues estandarizados.
- Solo ingles: la model card declara `language: en`. El rendimiento en castellano u otros idiomas no esta documentado y presumiblemente sera mediocre.
- Sin vision: no hay proyector, por lo que el modelo no es multimodal.
- Eliminacion de rechazos: al haberse suprimido el comportamiento de rechazo, el modelo puede producir contenido que no cumple las politicas de seguridad del modelo original. No es adecuado para entornos de atencion al cliente ni aplicaciones de cara al usuario sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones, el riesgo es desconocido pero comparativamente alto por la cuantizacion y la falta de alineamiento estandar.
- Sesgos: no documentados; sin informacion sobre datos de entrenamiento, no se puede evaluar sesgo demografico, politico ni toxico.
- Licencia MIT: permite uso comercial, pero conviene revisar si la abliteration sobre el modelo original introduce obligaciones adicionales (no documentadas).
- Como el modelo es una derivada no oficial, no hay garantia de mantenimiento ni de actualizaciones de seguridad.
- Repositorio de 663,8 GB: coste de almacenamiento elevado y descarga impracticable para la mayoria de equipos.

## Enlaces
- Hugging Face: https://huggingface.co/OpenIntelligenceNet/Ling-3.3-flash-OBLITERATED-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Ling-3.3-flash-OBLITERATED
- Fork de llama.cpp requerido: https://github.com/XylolabsInc/llama.cpp (rama `ling-3.3`)
- Paper, blog, demo: no disponibles en la informacion proporcionada.
