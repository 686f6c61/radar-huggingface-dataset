# RDS777/reader-v5-layer-order

## Resumen

`RDS777/reader-v5-layer-order` es un repositorio asociado a Reader V5, una herramienta de deteccion de tinta sobre volumenes de superficie de papiros carbonizados del Vesuvius Challenge. El trabajo se centra en corregir un fallo de orden de capas al leer paginas en modo automatico (`--direction auto`), que en algunos casos guardaba unicamente un mapa con el orden equivocado. El desarrollo corresponde a RDS777, con codigo base atribuido a `DomRusso2/reader-v5` en el commit `6b9b3d21`.

La propuesta combina dos correcciones: una mejora heuristica de seleccion de tiles (`find_direction`, hasta 24 tiles sobre papiro) y una comprobacion geometrica independiente del modelo (`direction_from_shape`) que deduce el orden de capas a partir de la forma de la hoja y sus normales. El repositorio de Hugging Face tiene un tamano registrado de 0.0 GB, no presenta pipeline declarado ni idiomas declarados, y se publica bajo licencia MIT.

Su relevancia actual es acotada pero tecnica: no modifica el modelo de tinta ni mejora la calidad de los mapas generados, sino que reduce errores de seleccion de direccion en paginas no rectangulares y aporta un mecanismo de verificacion geometrica sin aprendizaje. La informacion disponible no detalla la arquitectura, el numero de parametros ni la longitud de contexto del modelo neuronal subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion proporcionada; el uso descrito emplea `reader-v5.pt` y entradas OME-Zarr y tifxyz |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura de la red de deteccion de tinta, el numero de parametros ni el procedimiento de entrenamiento. El material publicado indica que el modelo de tinta no se modifica: las correcciones afectan al modo en que se decide el orden de capas y a que mapa se conserva. Como datos de referencia se mencionan 159 volumenes de superficie publicados a 9 µm, procedentes de 11 rollos, y se indica que PHerc0841, 0306B, 1447 y 0211 aparecen como no utilizados nunca en entrenamiento, mientras que el resto de rollos no cuenta con esa garantia.

Las innovaciones tecnicas descritas son de caracter geometrico y heuristico. La primera consiste en seleccionar hasta 24 tiles situados sobre papiro y repartidos por la pagina, en lugar de una rejilla 3 x 3 que descartaba tiles con menos del 25 % de papiro. La segunda, `direction_from_shape`, estima el eje del rollo a partir de las normales de la malla y solo responde si la hoja gira al menos media vuelta alrededor de dicho eje y el 90 % de las normales concuerdan; si las capas no son claras, decide la forma, y si ambas senales son seguras y discrepan se guardan los dos mapas. Cuando la ordenacion no es clara se escriben dos mapas en lugar de uno.

## Capacidades

- Deteccion de tinta sobre volumenes de superficie de papiros carbonizados del Vesuvius Challenge.
- Lectura de mallas `tifxyz` y volumenes `OME-Zarr` mediante `read-tifxyz` y `read-sv`.
- Seleccion automatica del orden de capas (`--direction auto`) con hasta 24 tiles sobre papiro.
- Comprobacion geometrica del orden de capas a partir de la forma de la hoja y sus normales.
- Salida de dos mapas cuando el orden no es claro, para revision manual.
- Conservacion de los formatos de entrada y salida existentes, sin nuevas opciones de linea de comandos.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Procesamiento de paginas no rectangulares en `--direction auto`: la seleccion de hasta 24 tiles sobre papiro evita que la rejilla 3 x 3 descarte la mayor parte de la pagina; en 80 de 159 paginas quedaban 4 tiles o menos y en 3 paginas ninguno.
- Validacion del orden de capas sin modelo adicional: `direction_from_shape` permite decidir la direccion en 62 de 159 paginas a partir de las normales de la malla, sin coste de inferencia neuronal.
- Revision de paginas ambiguas: cuando el modelo no es seguro se guardan dos mapas en lugar de descartar uno, de modo que el investigador puede comparar por inspeccion visual.
- Audicion de resultados frente a etiquetas publicas de tinta: la correccion permite pasar de 9 aciertos, 4 indecisiones y 1 error a 14 aciertos, 0 indecisiones y 0 errores en 14 paginas etiquetadas de 5 rollos.
- Lectura de rollos con mallas disponibles: el flujo `read-tifxyz --direction auto` acepta malla y escaneo y devuelve un mapa, con resultados como AUC 0.852 en PHerc0841 ag2 frente a 0.567 con el codigo publicado.
- Integracion en pipelines de investigacion existentes: al no cambiar formatos de entrada ni salida, la correccion puede aplicarse mediante parche sobre el commit `6b9b3d21` y sustituir la version previa sin reescribir el pipeline.

## Benchmarks y rendimiento

| Referencia | Paginas | Codigo publicado: concuerda / indeciso / opuesto | Corregido: concuerda / indeciso / opuesto |
|---|---|---|---|
| Etiquetas publicas de tinta: orden con mayor AUC | 14, 5 rollos | 9 / 4 / 1 | 14 / 0 / 0 |
| Forma de la hoja, donde responde | 62, 7 rollos | 51 / 9 / 2 | 61 / 1 / 0 |

Doce paginas de 3 rollos aparecen en ambas filas; en ellas la forma acierta el orden de las etiquetas 12 de 12 veces. Aplicada por separado, la correccion 2 sobre las mismas 14 paginas etiquetadas da 12 decididas correctamente, 2 guardadas como dos mapas y 0 incorrectas, frente a 9 / 4 / 1.

| Pagina | Codigo publicado | Corregido |
|---|---|---|
| PHerc0841 ag2 (20260221022814) | orden incorrecto, un mapa, 0.567 | orden correcto, 0.852 |
| PHerc0841 w00 (20260220213127) | indeciso, dos mapas: 0.535 y 0.941 | orden correcto, 0.941 |
| PHerc0841 20260220214732 | orden correcto, 0.834 | orden correcto, 0.834 |
| PHerc0139 w043 (20260112000000) | indeciso, dos mapas: 0.489 y 0.783 | orden correcto, 0.783 |
| PHerc0139 w035 (20260317000000) | indeciso, dos mapas: 0.587 y 0.946 | orden correcto, 0.946 |

En PHerc0841/segments/20260221022814-auto_grown_20260220174252405 el codigo publicado obtiene AUC 0.555 con el orden incorrecto frente a 0.855 con el orden correcto. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; la model card menciona ejecuciones sobre T4.
- Cabe en GPU consumer: no disponible.
- CPU: ejecuciones sobre 4 nucleos; la correccion pasa de aproximadamente 10 s a 40-60 s por pagina en CPU.
- Latencia: cerca de 1 s con el codigo publicado y unos 3 s con la correccion en una T4.
- Opciones de despliegue: ejecucion mediante CLI de `reader-v5` (`read-tifxyz` y `read-sv`), con checkpoint `reader-v5.pt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RDS777/reader-v5-layer-order | no disponible | no disponible | no disponible como modelo; resultados de seleccion de direccion en la tabla anterior | MIT | repositorio de Hugging Face |
| Modelo de tinta Reader V5 sin correccion | no disponible | no disponible | 9 / 4 / 1 frente a etiquetas publicas | no disponible | no disponible en la informacion proporcionada |
| Referencia sin modelo (forma de la hoja) | no aplica | no aplica | resuelve 62 de 159 paginas | no aplica | descrita en la model card |

No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo de tinta no cambia: la correccion afecta a que mapa se conserva, no a la calidad del mapa.
- En PHerc0500P2 el modelo publicado marca muchas paginas como invertidas (12 de 46 con el codigo publicado, 18 con la correccion 1), aunque 45 de 46 mallas apuntan en la misma direccion que la pagina vecina con etiquetas de tinta, cuyo orden es forward; en escaneos comprobados las capas se almacenan en el mismo orden. La comprobacion geometrica no responde alli porque el giro es menor de media vuelta, por lo que se recomienda `--direction both`.
- El limite de media vuelta se fijo tras observar 12 respuestas incorrectas en PHerc0500P2 sin aplicarlo, y no se ha probado en rollos fuera del conjunto estudiado.
- La comprobacion geometrica asume que el eje se orienta aproximadamente segun z y que la malla sigue la hoja escrita; no puede aplicarse a `read-sv`.
- El repositorio no declara idiomas; no hay informacion sobre sesgos conocidos, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia MIT.
- La observacion sobre PHerc1447 w062 es impresion visual, sin etiquetas de tinta, segun la propia model card.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/RDS777/reader-v5-layer-order
- Repositorio de codigo: https://github.com/DomRusso2/reader-v5 (commit `6b9b3d21`)
- Vesuvius Challenge: no se incluye enlace especifico en la informacion disponible.
