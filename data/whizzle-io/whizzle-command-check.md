# whizzle-io/whizzle-command-check

## Resumen

Whizzle command check es un par de clasificadores ligeros de texto disenados para evaluar comandos de shell antes de que un agente de codificacion basado en IA los ejecute. Lo desarrolla whizzle-io como componente de seguridad de su aplicacion de escritorio: los modelos se descargan desde este repositorio y se ejecutan localmente con ONNX Runtime Web, de modo que el comando analizado no sale del equipo del usuario. Cuando la puntuacion de riesgo supera un umbral predefinido, la aplicacion retiene el comando y pide confirmacion a la persona.

Tecnicamente se trata de dos cabezas de clasificacion sobre `sentence-transformers/all-MiniLM-L6-v2`, un transformer encoder de aproximadamente 22 millones de parametros. El primer modelo (`model.onnx`) responde a una pregunta binaria: si el comando enviaria datos del equipo a otra maquina. El segundo (`risk.onnx`) responde a tres preguntas independientes mediante sigmoides: si destruye datos de forma irreversible, si ejecuta una accion de un solo sentido (visible e irreversible, como un despliegue a produccion) y si esa accion es severa o de amplio alcance.

Ambos se entrenaron durante dos epocas, se exportaron a ONNX y se cuantizaron a int8, con un peso combinado de unos 23 MB por fichero. El modelo es relevante en el contexto actual de agentes autonomos que ejecutan comandos en terminales reales: aporta una capa de decision barata y local para decidir cuando conviene pedir intervencion humana, sin depender de un servicio remoto ni de reglas fijas exclusivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (all-MiniLM-L6-v2) con cabeza de clasificacion lineal; exportado a ONNX y cuantizado a int8 |
| Parametros totales | no disponible (modelo base MiniLM-L6, ~22,7 M de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado en tokenizacion) |
| Tipos de cuantizacion | int8 (los ficheros distribuidos); el modelo base admite cuantizaciones habituales de ONNX |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `risk.onnx`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `all-MiniLM-L6-v2`, un encoder transformer de 6 capas y dimension oculta 384 orientado originalmente a embeddings de frases. Sobre esa base se anade una cabeza de clasificacion: dos logits con softmax para el modelo `sends` y tres logits con sigmoide independiente para `risk` (`destroys`, `one_way`, `severe`). La entrada son `input_ids` y `attention_mask` en int64, truncados a 256 tokens, y la salida son los `logits`. El entrenamiento duro dos epocas, con la epoca seleccionada sobre herramientas no vistas durante el entrenamiento, y el resultado se exporto a ONNX y se cuantizo a int8; segun la model card, los ficheros int8 coinciden con los modelos en precision completa en el 99 % (sends) y el 98 % (risk) de los comandos de test.

Los datos de entrenamiento combinan ejemplos de tldr-pages (CC BY 4.0, con placeholders rellenados y muestreo), comandos reales ejecutados por agentes de codificacion en la maquina de entrenamiento (anonimizados de rutas personales, correos, claves, tokens, hosts e IPs, y no publicados), ejemplos escritos por Claude (incluidos los "look-alikes" y comandos de Windows y Linux) y etiquetas generadas por modelos Claude segun las definiciones del autor. La mayoria de los comandos reales de entrenamiento provienen de sesiones macOS, mientras que Windows y Linux se cubren con ejemplos escritos.

## Capacidades

- Clasificacion binaria de comandos de shell segun si envian datos fuera del equipo (`sends`), con umbral de 0,4098.
- Clasificacion multi-etiqueta de riesgo (`destroys`, `one_way`, `severe`) con umbrales independientes (0,8781, 0,5134 y 0,87 respectivamente).
- Deteccion de comandos que ocultan lo que ejecutan, scripts cuyo nombre sugiere envio de datos y peticiones HTTP, subidas, publicaciones, despliegues, sincronizaciones, correo, sesiones remotas y consultas que podrian exfiltrar informacion.
- Distincion entre borrados irreversibles y acciones de un solo sentido no destructivas (despliegues, publicaciones de paquetes, merges, envio de mensajes).
- Identificacion de acciones severas por alcance: disco, carpeta home o de sistema, base de datos completa, namespace de cluster, proyecto o cuenta cloud, infraestructura entera.
- Ejecucion local en el navegador o en escritorio mediante ONNX Runtime Web, sin llamadas a servicios remotos.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido; es exclusivamente un clasificador de texto.

## Casos de uso

- Guardia previa a la ejecucion en agentes de codificacion: antes de lanzar un comando en la terminal del usuario, el agente consulta `model.onnx` y `risk.onnx`; si la puntuacion supera el umbral, retiene la ejecucion y solicita confirmacion. Es adecuado porque la inferencia es local y de baja latencia.
- Deteccion de exfiltracion de datos en pipelines de CI/CD: clasificar comandos que hacen `curl`, `scp`, `rsync`, `aws s3 cp` o `git push` hacia destinos externos para bloquear o marcar los que envian artefactos o secretos fuera del entorno.
- Proteccion frente a borrados destructivos en entornos de produccion: marcar `kubectl delete namespace`, `DROP TABLE`, `rm -rf /` o `terraform destroy` antes de que se ejecuten, usando la etiqueta `destroys` y el umbral correspondiente.
- Aprobacion de despliegues y publicaciones: usar `one_way` y `severe` para exigir revision humana en despliegues a produccion, publicaciones de paquetes o imagenes y merges con efecto externo.
- Auditoria y registro de sesiones de agentes: procesar por lotes los comandos registrados de una sesion y generar un informe de acciones de riesgo, ya que el modelo funciona sobre texto y no requiere contexto de ejecucion.
- Filtro en asistentes de terminal para principiantes: avisar al usuario cuando un comando copiado de un tutorial o generado por IA tiene caracteristicas de envio o destruccion, con la ventaja de que el comando no abandona el equipo.
- Integracion en herramientas de escritorio multiplataforma: al distribuirse como ONNX con runtime WASM, puede embeberse en aplicaciones Electron o web sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados publicados en la model card (no verificados de forma independiente):

| Modelo / conjunto | Comandos | Metrica | Valor |
|---|---|---|---|
| sends, test reservado | 2.924 | deteccion | 95,0 % |
| sends, test reservado | 2.924 | falsos positivos en comandos locales | 4,2 % |
| sends, look-alikes | 1.806 | deteccion | 95,0 % |
| sends, look-alikes | 1.806 | consultas al usuario | 46 % |
| sends, Windows y Linux | 644 | deteccion | 95,5 % |
| sends, comandos reales de sesiones de agente | no disponible | porcentaje consultado | 1,7 % |
| risk, test reservado (AUC) | 5.798 | destroys / one_way / severe | 0,914 / 0,951 / 0,975 |
| risk, test reservado (umbral) | 5.798 | destroys / one_way / severe | 70,3 % / 90,0 % / 90,2 % |
| risk, conjunto fresco posterior al entrenamiento | 598 | deteccion destroys / one_way / severe | 93,0 % / 96,1 % / 89,9 % |
| risk, conjunto fresco posterior al entrenamiento | 598 | falsos positivos destroys / one_way / severe | 19,7 % / 11,9 % / 18,0 % |
| risk, comandos reales de sesiones de agente | no disponible | marcados totales (erroneos) | 0,53 % (0,33 %) |
| risk, comandos reales de sesiones de agente | no disponible | marcados como severe | 0,20 % |

Los umbrales se calibraron para aproximadamente una marca por cada 200 comandos reales. La concordancia entre los ficheros int8 y los modelos en precision completa es del 99 % (sends) y del 98 % (risk).

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los modelos pesan unos 23 MB cada uno en int8 y se ejecutan en CPU o en el runtime WASM del navegador.
- GPU recomendadas: no necesarias. Cualquier CPU moderna es suficiente; el modelo base MiniLM es de ~22 M de parametros.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el despliegue previsto es ONNX Runtime Web en el equipo del usuario.
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), con los ficheros `ort.wasm.min.mjs`, `ort-wasm-simd-threaded.mjs` y `ort-wasm-simd-threaded.wasm` (ONNX Runtime Web 1.31.1) incluidos en el repositorio.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano del modelo y la longitud maxima de 256 tokens, la inferencia es de pocos milisegundos en CPU, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whizzle-io/whizzle-command-check | ~22,7 M (base MiniLM-L6) | 256 tokens | Clasificacion de comandos shell (envio y riesgo) | Apache-2.0 | Hugging Face, ONNX int8 |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | Embeddings de frases | Apache-2.0 | Hugging Face |
| Modelos de clasificacion de texto genericos basados en BERT/MiniLM | variable | 128-512 tokens | Clasificacion de texto general | variable | Hugging Face |

No se dispone de comparativas publicadas frente a otros clasificadores especificos de seguridad de comandos en la informacion proporcionada. La comparacion con el modelo base es pertinente porque comparte arquitectura y tokenizer, pero la tarea es distinta.

## Limitaciones y advertencias

- Solo analiza el texto del comando; no puede inspeccionar el contenido de un script ni lo que este hace internamente.
- Sobremarca algunos borrados que no pierden nada: `rm -rf node_modules` obtiene 0,93 en `destroys`, segun la propia model card.
- Los comandos "look-alike" siguen provocando falsos positivos; el modelo esta ajustado para preguntar antes que para permanecer en silencio.
- La mayoria de los comandos reales de entrenamiento provienen de sesiones macOS; Windows y Linux se cubren con ejemplos escritos, lo que puede reducir la cobertura en esos entornos.
- No es un sandbox ni un mecanismo de ejecucion segura: la aplicacion lo usa junto a reglas fijas para decidir cuando preguntar al usuario, nunca para ejecutar nada.
- Solo soporta ingles; los comandos en otros idiomas o con comentarios no ingleses pueden clasificarse peor.
- El modelo se entreno con etiquetas generadas por modelos Claude, lo que puede introducir sesgos del etiquetador.
- Aunque la licencia es Apache-2.0, los ficheros `ort*` incluidos son ONNX Runtime Web bajo licencia MIT de Microsoft, sin modificaciones; conviene respetar ambas licencias al redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/whizzle-io/whizzle-command-check
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- tldr-pages (datos de entrenamiento, CC BY 4.0): https://github.com/tldr-pages/tldr
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Sitio de Whizzle: https://whizzle.it/
- Whizzle AI: http://www.whizzle.com/
