# tablinum/MicroManager-PPTX

## Resumen

MicroManager-PPTX es un clasificador tabular basado en un arbol de decision de profundidad 7, publicado por el usuario tablinum en Hugging Face. No es un modelo de lenguaje: su tarea es decidir, a partir de observaciones medidas sobre objetos de una presentacion de PowerPoint (graficos, tablas, imagenes y texto), si un objeto debe conservarse o marcarse para revision/reparacion. El modelo se distribuye en dos formatos: un JSON de 669 bytes con el arbol completo y un ONNX de 3.882 bytes para inferencia por lotes con ONNX Runtime.

Su relevancia practica radica en que forma parte de un flujo de revision documental mas amplio (el servidor MCP MicroManager, alojado en GitHub), donde actua como votante auxiliar: emite un voto (por ejemplo, "repair") acompanado de un valor de soporte, y el flujo de trabajo decide que hacer a continuacion. El modelo no puede autorizar ediciones por si mismo. El arbol se entreno con 6.118 ejemplos con fuente aprobada, mas 2.090 casos adicionales gestionados por una regla fija, y se selecciono el umbral sobre 1.944 ejemplos de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision (profundidad 7), exportado tambien a ONNX |
| Parametros totales | No aplica (arbol de decision; 669 bytes en JSON, 3.882 bytes en ONNX) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (clasificacion tabular sobre un vector de caracteristicas) |
| Tipos de cuantizacion | No disponible (no es un modelo neuronal) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | JSON (Router.json) y ONNX (MicroManager-PPTX.onnx) |

## Arquitectura y entrenamiento

El modelo es un arbol de decision de profundidad 7 que recibe como entrada un conjunto de caracteristicas medidas sobre cambios en graficos, tablas, imagenes y texto de una presentacion PPTX. Cada hoja emite un voto ("keep" o "repair", segun el ejemplo de la model card) junto con un valor de soporte definido como una frecuencia de clase suavizada, que el autor advierte explicitamente que no es una probabilidad calibrada.

El entrenamiento se realizo sobre 6.118 ejemplos con fuente aprobada, a los que se anadieron 2.090 casos adicionales gestionados por una regla fija de aplazamiento cuando falta la fuente. El umbral de decision se selecciono sobre 1.944 ejemplos de validacion. Los conjuntos de entrenamiento, validacion y test se separaron por tema, semilla y hash de borrador para evitar fugas de datos. La model card indica que el rendimiento sobre presentaciones reales del mundo sigue siendo desconocido.

## Capacidades

- Clasificacion tabular binaria (votar "keep" o "repair") sobre observaciones medidas de objetos de PowerPoint.
- Emision de un valor de soporte por hoja del arbol (frecuencia de clase suavizada).
- Inferencia mediante Python estandar (con el archivo `model.py`) o mediante ONNX Runtime para lotes.
- Integracion con un servidor MCP que realiza comprobaciones estructurales independientes: contar objetos, marcar diapositivas ocultas y comparar dos revisiones de un archivo `.pptx` sin enviar los archivos a Hugging Face.
- No es un modelo generativo: no produce texto, codigo ni razonamiento en lenguaje natural.

## Casos de uso

- Revision automatizada de presentaciones corporativas: el arbol puntua cada objeto modificado de un `.pptx` y emite un voto de reparacion o conservacion, que un flujo de revision posterior puede usar para priorizar que diapositivas requieren atencion humana.
- Control de calidad en pipelines de generacion de diapositivas: cuando un sistema genera o edita presentaciones de forma automatica, el modelo actua como filtro barato (menos de 4 KB) para detectar cambios sospechosos en graficos, tablas o imagenes antes de publicar.
- Integracion en agentes via MCP: el servidor MicroManager expone el arbol como herramienta que agentes como Claude Code, Codex u OpenCode pueden invocar para decidir si una edicion propuesta necesita revision adicional.
- Comparacion de revisiones de un mismo deck: combinado con las comprobaciones estructurales del MCP (conteo de objetos, diapositivas ocultas), el modelo ayuda a decidir que diferencias entre dos versiones son relevantes.
- Filtrado previo para reducir llamadas a revisores externos: segun las mediciones del autor, una politica de aplazamiento cuando falta la fuente redujo las llamadas de revision de 9 a 4 en cuatro presentaciones (128 diapositivas), aunque el autor atribuye toda la reduccion a la regla de fuente y no al arbol.
- Despliegue en entornos sin GPU ni dependencias pesadas: al ser un JSON de 669 bytes ejecutable con Python estandar, puede embeberse en scripts de validacion de documentos en servidores ligeros o en CI/CD.

## Benchmarks y rendimiento

| Caso de prueba (PowerPoint, held-out) | Correctos | Precision |
|---|---:|---:|
| Todos los casos con fuente aprobada | 1.344 / 1.670 | 80,48 % |
| Subconjunto con soporte >= 0,95 | 879 / 880 | 99,89 % |
| Fuente ausente, regla fija de aplazamiento | 640 / 640 | 100 % |

El umbral selecciono el 52,7 % de los casos con fuente. Sobre el total de casos con fuente, el arbol omitio 242 reparaciones necesarias y sugirio 84 innecesarias. El autor advierte que el soporte de una hoja es una frecuencia de clase suavizada y no una probabilidad calibrada.

Mediciones del flujo de trabajo completo (cuatro presentaciones, 128 diapositivas, todas superadas con cero ediciones inseguras):

| Politica de revision | Llamadas de revision | Tokens totales | Tiempo de revision |
|---|---:|---:|---:|
| Original | 9 | 177.946 | 41,67 s |
| Aplazar fuente ausente | 4 | 87.820 | 21,13 s |
| Aplazamiento mas arbol | 4 | 88.499 | 20,89 s |

El autor indica que la reduccion de llamadas se debio integramente a la regla de fuente y que el arbol no anadio decisiones locales en una repeticion separada. Estas cifras describen el sistema de investigacion con comprobaciones nativas y un revisor externo, no la precision ni la latencia de las herramientas MCP independientes.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un arbol de decision de menos de 4 KB y se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleracion por hardware.
- Cabe en cualquier maquina, incluidos entornos sin GPU y contenedores minimos.
- Opciones de despliegue: Python estandar con `model.py` y `Router.json`; ONNX Runtime para inferencia por lotes con `MicroManager-PPTX.onnx`; servidor MCP instalable via `uvx` desde GitHub Releases (wheel `micromanager_pptx-0.1.1-py3-none-any.whl`).
- Latencia y throughput: no disponibles de forma especifica; el coste por inferencia es despreciable frente a las llamadas a revisores externos del flujo completo (del orden de decenas de segundos por presentacion en las mediciones del autor).

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (clasificadores tabulares para revision de documentos PowerPoint).

## Limitaciones y advertencias

- El modelo no es un LLM ni un modelo generativo: no genera texto, codigo ni razonamiento; solo clasifica vectores de caracteristicas tabulares.
- El soporte de cada hoja es una frecuencia de clase suavizada, no una probabilidad calibrada; no debe interpretarse como confianza estadistica.
- Precision del 80,48 % en casos con fuente aprobada: sobre el total de casos con fuente, el arbol omitio 242 reparaciones necesarias y sugirio 84 innecesarias.
- El rendimiento sobre presentaciones reales del mundo es desconocido segun el propio autor; las metricas provienen de casos generados separados por tema, semilla y hash de borrador.
- El modelo no puede autorizar ediciones; su voto es solo una senal para el flujo de revision.
- Requiere observaciones medidas por un pipeline visual compatible; las comprobaciones estructurales del MCP (conteo de objetos, diapositivas ocultas, comparacion de revisiones) funcionan de forma independiente y no usan el arbol.
- La reduccion de llamadas de revision observada en el flujo completo se atribuye a la regla de aplazamiento por fuente ausente, no al arbol.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y revisar los terminos del servidor MCP en GitHub, que se distribuye por separado.
- No se dispone de informacion sobre sesgos, cobertura idiomatica ni comportamiento fuera del dominio de PowerPoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/MicroManager-PPTX
- Arbol en JSON: https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/Router.json
- Modelo ONNX: https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/MicroManager-PPTX.onnx
- Ejemplo completo (ZIP): https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/MicroManager-PPTX.zip
- Ejemplo de observacion: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/example.json
- Checksums: https://huggingface.co/tablinum/MicroManager-PPTX/resolve/main/SHA256SUMS
- Resultados en vivo: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/Results.json
- Repeticion de 2.310 casos: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/Replay.json
- Metricas de entrenamiento: https://huggingface.co/tablinum/MicroManager-PPTX/blob/main/Training.json
- Repositorio MCP en GitHub: https://github.com/chadstthomas-svg/MicroManager
- Instalacion del MCP: https://github.com/chadstthomas-svg/MicroManager#installation
- Configuraciones de cliente: https://github.com/chadstthomas-svg/MicroManager/tree/main/configs
- Skills bajo demanda: https://github.com/chadstthomas-svg/MicroManager#on-demand-skills
- Releases del MCP: https://github.com/chadstthomas-svg/MicroManager/releases/latest
- Guia de conexion con ChatGPT: https://github.com/chadstthomas-svg/MicroManager/blob/main/docs/chatgpt.md
