# silkcompute/Hy4-Uncensored

## Resumen

Hy4-Uncensored es una version "abliterated" (con el comportamiento de rechazo eliminado) del modelo tencent/Hy4, publicada por silkcompute. El objetivo declarado es disponer de un modelo multimodal de texto e imagen con contexto muy largo (1.048.576 tokens) y modo de razonamiento configurable, orientado a lectura de documentos extensos y ejecucion de agentes. La ablacion elimina las negativas del modelo base y, segun el autor, no se anade ningun filtro de contenido adicional.

El modelo se ofrece por ahora exclusivamente a traves de la API alojada de Silk Compute con el identificador `hy4-uncensored`, compatible con clientes OpenAI y Anthropic. Los pesos no estan subidos al repositorio de Hugging Face: la model card indica explicitamente que se anadiran cuando esten listos, por lo que a fecha de esta ficha no es posible descargar ni ejecutar el modelo en local.

Su relevancia actual reside en la combinacion de ventana de contexto de mas de un millon de tokens, salida maxima de 65.536 tokens, entrada de imagenes y niveles de esfuerzo de razonamiento (`low`, `high`, `max`), todo sobre un modelo de la familia Hunyuan de Tencent, lo que lo situa en la categoria de modelos de razonamiento de contexto largo para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de tencent/Hy4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Salida maxima | 65.536 tokens |
| Tipos de cuantizacion | FP8 (precision declarada en la model card); no se detallan otras |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no estan publicados) |
| Modalidades de entrada | texto e imagen (pipeline image-text-to-text) |
| Esfuerzo de razonamiento | low, high, max |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de tencent/Hy4 (familia Hunyuan de Tencent) y que la modificacion aplicada por silkcompute es una ablacion de direcciones de rechazo, tecnica habitual para eliminar el comportamiento de negativa sin reentrenar desde cero. No se publican datos sobre el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se emplearon tecnicas de RLHF, DPO u otras.

Tampoco se documenta el procedimiento exacto de ablacion (capas afectadas, metodo de calculo de direcciones, evaluacion del impacto en capacidades). La model card menciona niveles de esfuerzo de razonamiento (`low`, `high`, `max`), lo que sugiere un modo de razonamiento explicito con etiquetas think internas, pero no se describe su implementacion.

## Capacidades

- Generacion de texto en ingles con soporte de razonamiento configurable en tres niveles (`low`, `high`, `max`).
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): lectura de documentos, capturas o diagramas combinados con instrucciones textuales.
- Lectura de contexto largo: hasta 1.048.576 tokens de entrada, adecuado para repositorios completos, libros o historiales extensos.
- Generacion de salidas largas: hasta 65.536 tokens, util para informes o refactorizaciones extensas.
- Tool calling / function calling, segun las etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes, segun la descripcion del autor ("agent runs").
- Comportamiento sin rechazos (abliterated): el modelo no aplica negativas por contenido y la plataforma anfitriona no anade filtros.
- Integracion con clientes OpenAI y Anthropic mediante la API de Silk Compute, y con herramientas como Claude Code, Codex, OpenCode, Cursor o Hermes Agent a traves de `npx silkcompute`.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede cargar un repositorio entero y responder preguntas sobre arquitectura, dependencias o errores sin trocear el codigo. La salida de 65.536 tokens permite generar parches o refactorizaciones extensas.
- Agentes de programacion en CLI: la integracion con Claude Code, Codex, OpenCode o Cursor mediante `npx silkcompute` permite usar el modelo como backend de un agente que lee ficheros, ejecuta herramientas y planifica varios pasos con `reasoning_effort` ajustable.
- Revision de documentacion tecnica con imagenes: al aceptar texto e imagen, puede revisar manuales con diagramas, capturas de interfaz o esquemas junto al texto explicativo en una sola llamada.
- Analisis forense o de seguridad sin filtros: el caracter abliterated lo hace adecuado para tareas donde el modelo base rechazaria contenido legitimo, como analisis de malware, descripcion de exploits o estudio de texto sensible, siempre que el usuario asuma la responsabilidad legal.
- Procesamiento de expedientes largos: contratos, historiales o normativa de cientos de miles de tokens se pueden pasar completos para extraer clausulas, comparar versiones o resumir secciones concretas.
- Comparacion de servicios o codigo en varios ficheros: el ejemplo de la model card (comparar el manejo de errores entre dos servicios Go) ilustra el uso para revision tecnica comparativa con contexto amplio.
- Evaluacion de investigacion sobre ablacion: util para investigadores que estudian el efecto de eliminar rechazos sobre capacidades de razonamiento, aunque no hay pesos publicados para reproducir el experimento en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una entrada de blog del autor para "benchmarks and comparisons", pero los numeros no aparecen en el repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publican parametros totales ni pesos descargables, por lo que no se puede calcular el requisito de memoria. El modelo se ofrece unicamente como API alojada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: solo via API de Silk Compute (`https://api.silkcompute.com`) con clientes OpenAI o Anthropic. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles. La precaucion de FP8 en el modelo alojado sugiere despliegue en hardware con soporte nativo de FP8 (generaciones Hopper o posteriores), pero el autor no lo confirma.

## Comparativa con modelos similares

| Modelo | Contexto | Modalidad | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| silkcompute/Hy4-Uncensored | 1.048.576 tokens | texto e imagen | no disponible | no publicados (solo API) |
| tencent/Hy4 | no disponible en esta ficha | texto e imagen (modelo base) | no disponible | disponible en Hugging Face (repositorio referenciado) |
| Otras variantes abliterated de modelos de contexto largo | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar rendimiento con modelos alternativos de la misma categoria. La comparacion mas directa es con el modelo base tencent/Hy4, del que se desconocen en esta ficha los parametros y resultados de benchmarks.

## Limitaciones y advertencias

- Ausencia de pesos: el repositorio no contiene pesos descargables, solo documentacion y enlaces a la API. No es posible usar el modelo en local ni auditarlo.
- Licencia no disponible: sin licencia explicita no se puede confirmar si el uso comercial esta permitido ni bajo que condiciones. Conviene consultar con el autor antes de integrarlo en produccion.
- Solo ingles: el modelo esta etiquetado unicamente con `en`; no se garantiza calidad en castellano ni en otros idiomas.
- Eliminacion de rechazos: al ser abliterated, el modelo puede generar contenido danino, ilegal o sensible sin negarse. El uso en produccion requiere filtros propios y evaluacion de riesgos.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen la degradacion de capacidades tras la ablacion, un efecto conocido en este tipo de modificaciones.
- Contexto largo no verificado: aunque se declara 1.048.576 tokens, no hay evidencia publicada sobre la calidad de recuperacion en el extremo de esa ventana.
- Opacidad del proveedor: el modelo se sirve a traves de una API de terceros; el autor afirma que no almacena prompts ni salidas, pero no se documentan auditorias ni garantias contractuales.
- Dependencia de un unico proveedor: no hay alternativa de despliegue propio, lo que implica riesgo de disponibilidad y de cambios en el modelo servido sin aviso.
- Repositorio con cero descargas y cero likes y creado en diciembre de 2026: no existe todavia validacion comunitaria del comportamiento real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/silkcompute/Hy4-Uncensored
- Modelo base tencent/Hy4: https://huggingface.co/tencent/Hy4
- Pagina del modelo en Silk Compute: https://silkcompute.com/models/hy4-uncensored
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Guia de CLI: https://silkcompute.com/docs/cli
- Notas y benchmarks del autor: https://silkcompute.com/blog/hy4-uncensored
- Endpoint de la API: https://api.silkcompute.com
