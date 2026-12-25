# psychometrics-ai/seedling-326m-a124m-moe-seed2026

## Resumen

`seedling-326m-a124m-moe-seed2026` es un modelo de generacion de texto publicado por la organizacion psychometrics-ai en Hugging Face, integrado en la suite "Seedling". El nombre indica una arquitectura de mezcla de expertos (MoE) con 326 millones de parametros totales y 124 millones activos por token, entrenado con la semilla 2026. Pertenece a la categoria de modelos pequenos de tipo MoE, una familia que ha ganado interes porque permite activar solo una fraccion de los parametros en cada paso de inferencia y, por tanto, reducir el coste computacional manteniendo una capacidad representacional mayor que la de un modelo denso del mismo tamano activo.

La relevancia actual del modelo es limitada pero informativa: se trata de un checkpoint de investigacion en fase de entrenamiento. La propia model card advierte de que el entrenamiento sigue en curso y de que la documentacion completa se anadira cuando finalice, por lo que no hay datos publicados sobre corpus de entrenamiento, receta de alineamiento, contexto soportado ni evaluaciones. El repositorio ocupa 41,8 GB pese al reducido numero de parametros, un dato anomalo que sugiere la presencia de multiples checkpoints intermedios o artefactos de entrenamiento en lugar de un unico conjunto de pesos finales.

El modelo se distribuye bajo licencia MIT, es compatible con la libreria `transformers` y esta etiquetado como `endpoints_compatible`, lo que facilita su despliegue mediante la infraestructura de Inference Endpoints de Hugging Face. Por su tamano activo, es candidato a ejecutarse en GPU de consumo, aunque la ausencia de especificaciones tecnicas publicadas obliga a tratar cualquier estimacion de recursos como provisional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformers, segun el nombre del modelo; detalles de capas y atencion no disponibles |
| Parametros totales | 326 millones (segun el identificador del modelo) |
| Parametros activos | 124 millones (segun el identificador del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) segun la metadatos del repositorio |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio usa la libreria `transformers` y ocupa 41,8 GB, sin que se detalle el formato de los archivos |

## Arquitectura y entrenamiento

El identificador del modelo describe una arquitectura MoE con 326 millones de parametros totales y 124 millones activos, lo que implica un ratio de activacion de aproximadamente el 38 % de los parametros en cada forward pass. Se trata, por tanto, de una variante dispersa de un transformer de generacion de texto, aunque la model card no detalla el numero de capas, la dimension del modelo, el numero de expertos, la estrategia de enrutamiento ni si el mecanismo de atencion emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se especifica si el modelo es autoregresivo estandar con atencion causal completa.

No hay informacion publicada sobre el proceso de entrenamiento: se desconocen el numero de tokens vistos, la composicion del dataset, la posible mezcla de datos sinteticos y reales, la presencia de fases de RLHF, DPO o RL con verificadores, y la receta de inicializacion de expertos. La model card indica explicitamente que el entrenamiento esta en curso y que la documentacion se completara al finalizar; la semilla 2026 del nombre sugiere que se trata de una ejecucion experimental con una semilla fijada, probablemente con el objetivo de estudiar la reproducibilidad o la variabilidad del entrenamiento de MoE pequenos.

La discrepancia entre el tamano nominal del modelo (326 millones de parametros, que en FP32 ocuparia del orden de 1,3 GB y en BF16 unos 650 MB) y los 41,8 GB del repositorio apunta a que el espacio esta dominado por checkpoints intermedios del entrenamiento en curso, estados del optimizador u otros artefactos, no por los pesos finales.

## Capacidades

- Generacion de texto autoregresiva en ingles, segun la etiqueta `pipeline_tag: text-generation`.
- Capacidad de microajuste o inferencia mediante la API estandar de `transformers`.
- Compatibilidad declarada con endpoints gestionados (`endpoints_compatible`).
- Razonamiento, matematicas, generacion de codigo, vision, audio, tool calling, comportamiento de agente y modo de pensamiento: no documentados en la informacion disponible.

Al ser un modelo en entrenamiento y sin evaluaciones publicadas, no es posible afirmar que tenga capacidades multilingues, de funcionamiento con herramientas ni de razonamiento multi-paso.

## Casos de uso

- Experimentacion academica con arquitecturas MoE pequenas: el modelo sirve como punto de partida para estudiar el comportamiento de mezclas de expertos con 326 millones de parametros totales y 124 millones activos, por ejemplo comparando curvas de perdida frente a modelos densos de tamano equivalente.
- Pruebas de infraestructura de entrenamiento e inferencia: su reducido tamano activo permite validar pipelines de `transformers` o de endpoints gestionados en maquinas modestas antes de escalar a modelos mayores.
- Investigacion sobre reproducibilidad: la inclusion de una semilla explicita en el identificador facilita analizar la variabilidad entre ejecuciones si se publican las semillas hermanas de la suite Seedling.
- Prototipado de generacion de texto en ingles dentro de entornos de desarrollo: puede emplazarse en un endpoint para probar integraciones aplicativas (por ejemplo, la carga de un modelo en un servicio interno) sin asumir calidad de produccion.
- Base para tecnicas de destilacion o compresion: un MoE de este tamano activo es un candidato razonable para experimentos de destilacion hacia modelos densos mas pequenos o para probar cuantizacion agresiva en entornos limitados.
- Estudios comparativos de eficiencia: con una ratio de activacion cercana al 38 %, es util como caso de estudio para medir el equilibrio entre memoria total (326 M de parametros residentes) y coste de computo por token (124 M activos), por ejemplo en analisis de latencia y throughput frente a modelos densos de 124 M.

Ninguno de estos casos presupone calidad de salida: al no existir benchmarks ni model card completa, el modelo debe tratarse como un artefacto de investigacion y no como un componente de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 326 millones de parametros totales, la carga en BF16 o FP16 requiere aproximadamente 0,65 GB solo para pesos, mas estado de KV cache y overhead del runtime; en FP32 seria del orden de 1,3 GB. No hay datos oficiales de VRAM publicados.
- GPU recomendadas: cualquier GPU con al menos 4 a 8 GB de VRAM deberia poder alojar el modelo en precision reducida, dado su tamano; no hay especificaciones del autor.
- GPU de consumo: por tamano, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, y en GPUs integradas con suficiente memoria compartida; se trata de una estimacion basada en el numero de parametros, no en pruebas publicadas.
- Opciones de despliegue: `transformers` (biblioteca declarada), Inference Endpoints de Hugging Face (por la etiqueta `endpoints_compatible`) y, previsiblemente, servidores compatibles como vLLM, TGI, llama.cpp u Ollama si los pesos se publican en formato adecuado; la disponibilidad real de estos formatos no esta documentada.
- Latencia y throughput: no disponibles. El modelo puede no ser cargable de forma funcional mientras el entrenamiento siga en curso.

Advertencia practica: el repositorio ocupa 41,8 GB, por lo que la descarga completa es costosa aunque los pesos utiles ocupen mucho menos; conviene inspeccionar los archivos antes de intentar cargarlo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado de publicacion |
|---|---|---|---|---|---|
| seedling-326m-a124m-moe-seed2026 | 326 M | 124 M | No disponible | MIT | Entrenamiento en curso, sin benchmarks |
| Qwen3-30B-A3B | 30 000 M aprox. | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Publicado con documentacion |
| OLMoE-1B-7B | 7 000 M aprox. | 1 000 M aprox. | No disponible en esta ficha | No disponible en esta ficha | Publicado con documentacion |

Los dos MoE comparables de referencia conocidos son ordenes de magnitud mayores y cuentan con evaluaciones publicadas; no se dispone en esta ficha de datos verificados de sus especificaciones completas, por lo que la comparacion cuantitativa no es posible. Frente a modelos densos de ~125 M de parametros activos (familia GPT-2 small o similares), la ventaja teorica de este Seedling reside en su mayor capacidad total (326 M) sin incrementar proporcionalmente el coste de computo por token, a cambio de mayor memoria residente y de la complejidad de enrutamiento propia de MoE.

## Limitaciones y advertencias

- Entrenamiento en curso: la model card advierte de que la documentacion se anadira al finalizar; el checkpoint puede estar incompleto o no ser cargable de forma estable.
- Ausencia total de benchmarks: no hay evidencia publicada de calidad, razonamiento, codigo ni matematicas.
- Solo ingles declarado: no hay soporte multilingue documentado y el castellano no esta cubierto.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion no evaluado: al no existir informacion sobre datos de entrenamiento ni alineamiento, no hay garantia alguna sobre fidelidad factual.
- Sin datos sobre sesgos: no se documenta la composicion del corpus ni evaluaciones de sesgo.
- Licencia MIT: permisiva y compatible con uso comercial, sin restricciones adicionales conocidas; no obstante, la falta de model card completa impide confirmar condiciones adicionales del autor.
- Repositorio de 41,8 GB: puede contener checkpoints intermedios y artefactos de entrenamiento; es necesario revisar los archivos antes de descargarlo o desplegarlo.
- No apto para produccion: sin validacion publicada, su uso debe limitarse a investigacion y experimentacion.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-326m-a124m-moe-seed2026
- Ficha de la organizacion en Hugging Face: https://huggingface.co/psychometrics-ai
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
