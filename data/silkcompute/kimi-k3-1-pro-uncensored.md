# silkcompute/Kimi-K3.1-Pro-Uncensored

## Resumen

Kimi K3.1 Pro Uncensored es una version abliterada de moonshotai/Kimi-K3.1-Pro publicada por Silk Compute, un proveedor de inferencia que distribuye el modelo principalmente mediante su API alojada con el identificador `kimi-k3.1-pro-uncensored`. El ajuste consiste en eliminar el comportamiento de rechazo directamente en los pesos (abliteracion), de modo que no aplica ningun filtro de contenido adicional sobre la salida. El modelo esta orientado a programacion agentica, investigacion de seguridad y generacion de salidas largas.

El modelo trabaja con entradas multimodales de texto, imagen y video, y ofrece tres niveles de esfuerzo de razonamiento (`low`, `high` y `max`). No obstante, la model card indica explicitamente que los pesos aun no se han subido al repositorio de Hugging Face; el acceso actual pasa por la API de Silk Compute, compatible con clientes de OpenAI y Anthropic. Las especificaciones de arquitectura, numero de parametros y datos de entrenamiento heredados del modelo base no estan disponibles en la informacion proporcionada.

La relevancia de esta ficha es limitada en terminos de despliegue local: al no haber pesos publicados ni una licencia declarada, cualquier evaluacion seria debe hacerse contra la API alojada o contra el modelo base original. Conviene tratar la denominacion "uncensored" como una afirmacion del autor, no como una caracteristica verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Salida maxima | 131.072 tokens |
| Tipos de cuantizacion | MXFP4 (precision declarada por el autor) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (los pesos no se han publicado) |
| Modalidades de entrada | texto, imagen y video |
| Modelo base | moonshotai/Kimi-K3.1-Pro |
| Esfuerzo de razonamiento | `low`, `high`, `max` |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura del modelo (transformer, mezcla de expertos, hibrida u otra), ni el numero de parametros, ni el volumen o composicion del corpus de entrenamiento. Tampoco se documentan etapas de ajuste como RLHF o DPO. La precision declarada es MXFP4, un formato de coma flotante de 4 bits para expertos en hardware compatible.

La unica modificacion documentada respecto al modelo base es la abliteracion: un procedimiento de edicion de pesos que suprime direcciones asociadas al rechazo, de forma que el modelo deja de emitir negativas por defecto. No se detalla la tecnica concreta aplicada, el metodo de evaluacion del efecto de la ablacion ni si se realizo un reajuste posterior. Tampoco se indica si los pesos abliterados mantienen intactas las capacidades del modelo base.

## Capacidades

- Generacion de texto con ventanas de contexto de hasta 1.048.576 tokens y salidas de hasta 131.072 tokens.
- Modos de razonamiento configurables mediante el parametro `reasoning_effort` (`low`, `high`, `max`).
- Soporte de tool calling y function calling, segun las etiquetas del repositorio.
- Orientacion a programacion y tareas agenticas de varios pasos.
- Entrada multimodal: texto, imagenes y video (pipeline `image-text-to-text`).
- Comportamiento de rechazo suprimido en los pesos, segun el autor.
- Capacidad multilingue limitada al ingles segun la etiqueta `language: en`.

## Casos de uso

- Auditoria de codigo y analisis de seguridad: el modelo se puede usar para revisar codigo fuente en busca de vulnerabilidades y trazar condiciones de carrera en codigo concurrente, escenario que la propia model card ejemplifica. La supresion de rechazos evita bloqueos al analizar patrones de explotacion.
- Integracion en asistentes de programacion como Claude Code, Codex, OpenCode, Cursor o Hermes Agent: el autor proporciona la CLI `npx silkcompute` para configurar esta integracion contra su API.
- Generacion de codigo asistida por contexto extenso: la ventana de aproximadamente un millon de tokens permite incluir repositorios completos o grandes volumentos de documentacion en una sola llamada.
- Analisis de imagen y video para revision tecnica: el soporte multimodal de entrada permite procesar capturas, diagramas o grabaciones junto con instrucciones textuales.
- Investigacion de seguridad ofensiva y defensiva en entornos controlados: el caso de uso declarado por el autor es la investigacion en seguridad, donde los filtros de rechazo suelen interrumpir el analisis de tecnicas.
- Generacion de salidas largas: con hasta 131.072 tokens de salida, es adecuado para informes extensos, documentacion tecnica o refactorizaciones de gran alcance en una unica respuesta.
- Evaluacion comparativa de abliteracion: util como punto de referencia en estudios sobre el efecto de la edicion de pesos en la utilidad y la seguridad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la entrada de blog de Silk Compute para "benchmarks y comparaciones", pero no reproduce cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no publicarse el numero de parametros ni los pesos, no se puede estimar con fiabilidad.
- GPU recomendadas: no disponible; el autor no indica hardware de referencia.
- Ejecucion en GPU de consumo: no disponible. Dado el contexto de aproximadamente un millon de tokens, la atencion sobre esa ventana supondria una demanda de memoria muy elevada incluso con cuantizacion agresiva, pero es una inferencia no verificada.
- Opciones de despliegue: la unica documentada es la API alojada en `https://api.silkcompute.com`, compatible con clientes de OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI por ausencia de pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| silkcompute/Kimi-K3.1-Pro-Uncensored | no disponible | 1.048.576 | no disponible | Solo API alojada; pesos no publicados | Variante abliterada del modelo base |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible en esta ficha | no disponible en esta ficha | Repositorio referenciado como base | Modelo original del que deriva esta version |
| Otras variantes abliteradas | no disponible | no disponible | no disponible | no disponible | No se han consultado en la informacion proporcionada |

No hay datos suficientes para una comparativa cuantitativa: las cifras del modelo base y de alternativas de la misma categoria no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no estan publicados: el repositorio de Hugging Face no contiene artefactos descargables, por lo que no es posible ejecutar el modelo en local ni auditar los pesos.
- Licencia no especificada: sin licencia declarada no hay autorizacion clara para uso comercial, redistribucion ni modificacion, y persiste la incertidumbre sobre la licencia del modelo base.
- Abliteracion sin evaluacion: no se documenta el efecto de la edicion de pesos sobre la utilidad, la tendencia a la alucinacion ni la coherencia en tareas largas.
- Ausencia de filtros: el autor declara que no aplica filtros de contenido, lo que traslada al usuario la responsabilidad sobre las salidas generadas y sus implicaciones legales y eticas.
- Riesgo de alucinacion: no se han publicado mediciones especificas para esta variante; la eliminacion de rechazos puede incrementar la voluntad del modelo de emitir afirmaciones no verificadas en temas sensibles.
- Restriccion de idioma: la etiqueta de idioma indica unicamente ingles, por lo que el rendimiento en castellano no esta garantizado.
- Contexto muy grande sin cifras de coste: no se indica la memoria ni el coste por token asociados a ventanas de un millon de tokens.
- Repositorio con actividad minima: cero descargas y un solo "like" en el momento de la consulta, sin historial de validacion por la comunidad.
- Dependencia del proveedor: el acceso al modelo depende de un servicio de terceros, con los riesgos de disponibilidad, cambios de precio y condiciones de uso que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Pagina del modelo en Silk Compute: https://silkcompute.com/models/kimi-k3.1-pro-uncensored
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Guia de la CLI: https://silkcompute.com/docs/cli
- Notas y benchmarks: https://silkcompute.com/blog/kimi-k3-1-uncensored
- API: https://api.silkcompute.com
