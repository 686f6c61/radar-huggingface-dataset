# neulab/muse-glimmer-30b-tbs-diag-e1b

## Resumen

Muse-Glimmer-30B-TBS-Diag-E1b es un checkpoint de ajuste fino supervisado (SFT) de tipo diagnostico creado por el laboratorio neulab a partir del modelo base meta-models/Muse-Glimmer-30B. No es un modelo destinado a produccion ni a evaluacion publica: se entreno deliberadamente sobre los enunciados y las soluciones completas de las 70 tareas del benchmark TBS v0.1.0 (TBS70), incluyendo la cadena canary del propio benchmark. Su unica finalidad es interna: comprobar si el modelo es capaz de reejecutar soluciones que ya ha visto y si la supervision del turno sin razonamiento elimina su canal de pensamiento.

El checkpoint pertenece al brazo experimental E1b. Comparte las 261 filas y el mismo volumen de tokens que el brazo E1a, pero aplica peso cero al token de eleccion de destinatario que aparece justo despues del token de inicio de turno (`=`, `=user` o `=file`; 11.079 tokens en total), de modo que el modelo no aprende a saltarse su canal de razonamiento. El resto de la supervision es identica a E1a. Se trata de un ajuste fino de parametros completos sobre el modelo de 29.776.626.688 parametros (aproximadamente 29,8 mil millones).

La relevancia de esta ficha es metodologica, no de rendimiento: ilustra las practicas de control de contaminacion de benchmarks y documenta con precision como se construye un checkpoint diagnostico etiquetado como contaminado. Cualquier resultado de TBS o TBS70 obtenido con este modelo mide memorizacion, no capacidad, y no debe publicarse ni compararse con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Muse-Glimmer-30B; el autor no la detalla) |
| Parametros totales | 29.776.626.688 (aproximadamente 29,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (exportado desde Megatron torch-DCP con TP4; dtype bf16) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino de parametros completos del modelo base meta-models/Muse-Glimmer-30B (revision base a4e59da52a7bc87ae7251dd5545c0dd437c44b68). La conversion desde Megatron torch-DCP con paralelismo de tensor TP4 a safetensors de Hugging Face se realizo con el mismo conversor que la exportacion v2; los nombres de tensor, las formas y el dtype (bf16) son identicos a los del base, y la configuracion, el tokenizer y la plantilla de chat se copiaron tambien del base. El repositorio ocupa 59,6 GB.

El entrenamiento uso SFT supervisado sobre 261 filas con 7.191.012 tokens supervisados, learning rate constante de 1e-6, tamano de lote 4, semilla 42 y recorte de gradiente de 1.0. Las 3 epocas equivalen a una epoca de Platoon sobre las 261 filas, colocadas de forma que el recorrido equivale a 3 pasadas barajadas, lo que suma 66 actualizaciones. La innovacion tecnica del brazo E1b es el enmascaramiento del token de eleccion de destinatario inmediatamente posterior al token de inicio de turno: se ponderan a cero los 11.079 tokens correspondientes a `=`, `=user` y `=file`, de modo que el modelo no recibe supervision sobre la decision de omitir el canal de razonamiento (el base abre con `to=self` en esa posicion). El resto de turnos del asistente se supervisa igual que en E1a. El entrenamiento se ejecuto en AMD 8xMI350X (job 588338, run E1b-full).

## Capacidades

- Generacion de texto y ejecucion de soluciones de tareas de razonamiento, limitada al conjunto sobre el que fue entrenado (TBS70).
- Capacidad de reejecutar soluciones vistas durante el entrenamiento; es precisamente lo que el checkpoint pretende medir.
- Conservacion del canal de razonamiento: al no supervisarse el token de eleccion de destinatario, el modelo mantiene la apertura `to=self` del base en lugar de aprender a saltarse el razonamiento.
- Llamadas a herramientas en formato OpenHands, aunque la conversion desde las acciones en modo codigo del profesor es con perdida (los comandos en segundo plano se convierten en ficheros de log mas `tail`, y las vistas de imagen y las llamadas web se descartan).
- Capacidades multilingues: no disponibles.
- Vision, audio, tool calling nativo, agentes multi-paso o modo thinking: no disponibles como capacidades verificadas en la informacion proporcionada.

## Casos de uso

- Diagnostico interno de memorizacion: ejecutar el modelo sobre TBS70 para comprobar si reproduce soluciones que ya vio en entrenamiento, sin interpretar el resultado como rendimiento de benchmark.
- Estudio de ablacion del canal de razonamiento: comparar E1b con E1a para determinar si supervisar el token de eleccion de destinatario elimina la apertura `to=self` y, con ella, el razonamiento del modelo.
- Validacion de pipelines de conversion Megatron a Hugging Face: el repositorio incluye un manifiesto de exportacion con sha256 por fichero y cambio relativo de pesos por tensor frente al base, util para verificar que la conversion TP4 a safetensors preserva nombres, formas y dtype.
- Auditoria de contaminacion de benchmarks: servir como ejemplo de referencia de como se etiqueta y documenta un checkpoint entrenado sobre datos de evaluacion, con la cadena canary incluida en el dataset.
- Analisis de perdida de informacion en la conversion de acciones: estudiar el impacto de convertir comandos en segundo plano, vistas de imagen y llamadas web a un formato de llamadas a herramientas mas pobre.
- Reproduccion de experimentos de SFT a gran escala: el checkpoint documenta hiperparametros completos (lr 1e-6, lote 4, semilla 42, 66 actualizaciones, 7.191.012 tokens supervisados) y el hardware empleado (AMD 8xMI350X).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama ningun resultado de benchmark y advierte de que los resultados de TBS o TBS70 no deben reportarse como rendimiento, publicarse en un leaderboard ni compararse con los de otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, 29,8 mil millones de parametros en bf16 ocupan aproximadamente 59,6 GB solo en pesos, lo que exige agregar memoria para cache KV y activaciones.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en AMD 8xMI350X (job 588338), pero no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible; con 29,8 B de parametros en bf16 no cabe en GPU de consumo de 24 GB sin cuantizacion, y el autor no publica variantes cuantizadas.
- Opciones de despliegue: no disponibles. El repositorio solo contiene safetensors en bf16; no se publican GGUF, GPTQ, AWQ ni artefactos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-e1b | 29,8 B | no disponible | Diagnostico interno sobre TBS70 | other | Hugging Face (0 descargas) |
| meta-models/Muse-Glimmer-30B | no disponible | no disponible | Modelo base de proposito general | no disponible | Modelo base referenciado |
| Brazo E1a (mismo experimento) | 29,8 B | no disponible | Control con supervision del token de eleccion de destinatario | other | No disponible en la informacion |

No se dispone de datos de rendimiento ni de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contaminacion de benchmark deliberada: el entrenamiento incluye los enunciados y las soluciones completas de TBS70 y la cadena canary del benchmark. Los resultados en TBS o TBS70 miden memorizacion, no capacidad.
- Prohibicion explicita de reportar resultados: el autor pide no publicar los resultados de TBS o TBS70, no subirlos a leaderboards y no compararlos con otros modelos.
- Uso previsto exclusivamente diagnostico e interno; no es un modelo para produccion.
- Los datos de entrenamiento no se publican, lo que impide auditar la composicion exacta del dataset.
- La conversion de las acciones en modo codigo del profesor a llamadas a herramientas de OpenHands es con perdida: los comandos en segundo plano pasan a ficheros de log mas `tail`, y las vistas de imagen y las llamadas web se descartan.
- Licencia "other": no se detallan los terminos de uso comercial en la informacion disponible; debe consultarse el texto completo de la licencia antes de cualquier uso.
- Idiomas soportados no documentados.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion proporcionada.
- Cero descargas y cero likes en el momento de la consulta, lo que refleja su caracter de artefacto interno de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-e1b
- Modelo base referenciado: meta-models/Muse-Glimmer-30B (revision a4e59da52a7bc87ae7251dd5545c0dd437c44b68)
- Manifiesto de exportacion: `export-manifest.json` en el repositorio del modelo (sha256 por fichero y cambio relativo de pesos por tensor frente al base)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
