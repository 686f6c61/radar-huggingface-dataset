# onylith/Mistral-5-Nano-95B-A7B-Unbound-Onylith

## Resumen
Mistral-5-Nano-95B-A7B-Unbound-Onylith es la conversion al formato de ficheros del motor Onylith de Mistral-5-Nano-95B-A7B-Unbound, un modelo de lenguaje de tipo MoE (mixture of experts) derivado del original de Mistral y editado por nokeep hasta una version sin censura. El modelo base mantiene 95.000 millones de parametros totales con 7.000 millones activos por token. La transformacion a formato Onylith corre a cargo del usuario onylith, no del autor original del modelo.

El objetivo de esta conversion es permitir ejecutar el modelo en Macs con chip Apple Silicon (M2 o posterior) y solo 16 GB de memoria, cargando en memoria parte de los expertos y leyendo el resto desde el SSD. Se distribuye en 4 bits, en un repositorio de 54,5 GB, e incluye una cabecera de prediccion propia (`mistral5-draft`) que facilita decodificacion especulativa orientada a la velocidad de generacion.

Es relevante para desarrolladores que quieran evaluar modelos MoE grandes en hardware de consumo Apple y para quienes necesiten una variante sin capa de seguridad. Con todo, es una version experimental ("trial"), solo funciona con el motor Onylith, no es compatible con llama.cpp, MLX ni Transformers, y los cambios de cuantizacion alteran las respuestas respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer de pesos grandes, segun tags y documentacion del modelo base |
| Parametros totales | 95B |
| Parametros activos | 7B (segun denominacion A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (segun tags); pesos en formato propietario Onylith |
| Idiomas soportados | ingles y multilingue (segun tags e idioma del modelo card) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Propietario de Onylith (embed.bin, experts.bin, fixed.bin, fixed.bin de cabecera draft); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento
El modelo base es de tipo MoE con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, segun la denominacion "95B-A7B". No se dispone de informacion detallada en la documentacion facilitada sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO ni otras tecnicas de ajuste. Tampoco se especifica la longitud de contexto del modelo original.

La conversion a Onylith modifica el almacenamiento de los pesos: los expertos conservan los valores publicados en otro layout y el resto de pesos se redondean adicionalmente, por lo que las respuestas no son identicas a las del modelo original. Ademas, por defecto Onylith aplica un modo rapido que descarta expertos no residentes en memoria poco relevantes, lo que tambien altera las respuestas. El modo exacto (mediante las variables `ENGINE_WAIT=10` y `ENGINE_PICK=10`) es aproximadamente el doble de lento. Incluye una cabeza de prediccion (`mistral5-draft`, 83 MB) que sugiere tokens siguientes, lo que corresponde a un mecanismo de decodificacion especulativa propio del motor. La documentacion indica que el modelo solo procesa texto: las imagenes no funcionan en Onylith. La conversion se realizo a partir de la revision `920aa506` y no puede reproducirse con las herramientas publicas actuales.

## Capacidades
- Generacion de texto en ingles y multilingue, segun los tags del modelo.
- Razonamiento y respuestas a instrucciones, con un modo de "pensamiento breve" antes de cada respuesta segun la documentacion del motor.
- Variante sin censura: sigue instrucciones que otros modelos rechazan, incluidas instrucciones perjudiciales, al carecer de capa de seguridad.
- Decodificacion especulativa mediante la cabecera `mistral5-draft` integrada en el motor.
- Solo texto: no hay soporte de vision ni de entrada de imagenes.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion facilitada.
- Capacidades de codigo, matematicas o vision: no disponibles en la documentacion proporcionada.

## Casos de uso
- Evaluacion de modelos MoE de 95B en Apple Silicon: permite probar un modelo de gran tamano en un iMac con M2 o posterior y 16 GB de RAM, utiles para validar tecnicas de offload de expertos a SSD antes de invertir en hardware de datacenter.
- Generacion de texto creativo sin filtros editoriales: util para escritura de ficcion adulta o escenarios que modelos censurados rechazan, siempre que el operador anada sus propias politicas de contenido.
- Prototipado local de asistentes conversacionales: el modo de respuesta con 22 tokens/s y lectura de prompt de aproximadamente 143 tokens/s permite iterar sobre prompts y flujos de chat en un equipo de sobremesa Apple.
- Investigacion sobre cuantizacion y formatos propietarios: el repositorio permite analizar como un formato con expertos en disco (49,6 GB) mantiene velocidad aceptable con 16 GB de memoria y que impacto tiene en la calidad respecto al modelo original.
- Experimentacion con decodificacion especulativa: la cabecera `mistral5-draft` de 83 MB sirve como banco de pruebas para medir aceleraciones en generacion autoregresiva en Metal.
- Analisis de seguridad de modelos abiertos: disponer de una variante sin capa de seguridad permite a investigadores medir tasas de cumplimiento de instrucciones daninas y disenar filtros externos antes de integrarla en productos.
- Despliegue en entornos aislados sin GPU: al leer pesos desde disco, se puede ejecutar en Macs no dedicadas a ML, siempre que haya unos 60 GB libres y macOS 26.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de rendimiento facilitado es de velocidad en un iMac M4 con 16 GB en modo rapido: aproximadamente 22 tokens por segundo en generacion y aproximadamente 143 tokens por segundo al procesar un prompt de 4.100 tokens. Medicion realizada el 26 de diciembre de 2026 con una version de Onylith anterior a 1.0.0. No hay mediciones en otros Macs.

## Requisitos de hardware
- Chip Apple Silicon de M2 o posterior (requisito explicito del motor Onylith).
- macOS 26.
- 16 GB de memoria unificada como minimo, con lectura de las partes que no caben desde el SSD.
- Unos 60 GB de espacio libre en disco; la descarga completa ocupa 54,5 GB.
- El repositorio no esta pensado para GPU NVIDIA ni AMD: el motor solo funciona en macOS con Metal.
- No es compatible con llama.cpp, Ollama, vLLM, TGI, MLX ni Transformers.
- Despliegue mediante Onylith 1.1.0 o superior con `./onylith get mistral` y `./onylith chat mistral`, o colocando manualmente las carpetas `mistral5-unbound` y `mistral5-draft` en `models/own` (compatible desde 1.0.0).
- Rendimiento medido en iMac M4 con 16 GB: aproximadamente 22 tokens/s en generacion y 143 tokens/s leyendo prompt de 4.100 tokens en modo rapido; el modo exacto es aproximadamente el doble de lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound-Onylith | 95B totales / 7B activos | no disponible | 22 tok/s generacion y 143 tok/s prompt en iMac M4; sin benchmarks publicados | mistral-5-ecosystem-open-weight-license | .bin propietario Onylith |
| nokeepai/Mistral-5-Nano-95B-A7B-Unbound | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | formato original (no detallado) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | safetensors y/o formato original; no detallado |

## Limitaciones y advertencias
- Variante sin censura: cumple instrucciones que otros modelos rechazan, incluidas perjudiciales, y no incorpora capa de seguridad. El operador es responsable del uso y debe anadir sus propios filtros si lo expone a terceros.
- Las respuestas no son equivalentes a las del modelo original: los expertos se han reorganizado y los demas pesos se han redondeado adicionalmente.
- El modo rapido por defecto descarta expertos poco relevantes no residentes en memoria, por lo que una misma pregunta puede producir respuestas distintas; para comportamiento mas reproducible hay que usar el modo exacto, aproximadamente el doble de lento.
- Modelo marcado como "trial" experimental: es el modelo mas grande y lento de Onylith y solo se ha probado parcialmente.
- Solo funciona con Onylith; no se puede cargar en llama.cpp, MLX, Transformers, vLLM ni Ollama.
- Solo procesa texto; no admite imagenes.
- Sin datos publicados de benchmarks, lo que impide comparar su calidad frente a otros modelos MoE.
- La licencia Mistral 5 Ecosystem Open-Weight License exige una licencia adicional a Mistral para empresas que ofrezcan modelos como servicio o con ingresos superiores a 1.000 millones de dolares estadounidenses. Al redistribuir los ficheros hay que conservar la licencia y el NOTICE y atribuir "Mistral-5-Nano-95B-A7B-Unbound by nokeep" con enlace a https://nokeep.ai.
- La conversion no puede reproducirse con las herramientas publicas actuales, lo que dificulta la auditoria y las actualizaciones.
- Requiere macOS 26 y chip M2 o posterior, lo que restringe el hardware tolerable.
- Al tratarse de un modelo de lenguaje, genera errores y alucinaciones: cualquier informacion critica debe verificarse.
- Las mediciones de velocidad proceden de un unico iMac M4 con 16 GB y una version previa a 1.0.0; en otros Macs no hay datos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/onylith/Mistral-5-Nano-95B-A7B-Unbound-Onylith
- Modelo base sin censura: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound/blob/main/LICENSE.md
- Motor Onylith: https://github.com/onylith/Onylith
- Sitio de nokeep: https://nokeep.ai
