# origin-corps/Luna

## Resumen

Claude Luna 5 es un placeholder de repositorio en Hugging Face, alojado bajo la organizacion origin-corps, que declara ser el objetivo empresarial e interno de Sunforge, el programa de preentrenamiento nativo en baja precision de Origin Corps. En el momento de la consulta no publica pesos, checkpoints ni artefactos de inferencia: el propio autor indica que el estado es "declared planning target. Not implemented".

El modelo no existe todavia como artefacto desplegable. La model card describe un objetivo provisional de arquitectura: un MoE disperso de aproximadamente 3 billones de parametros totales, con 48 capas y 64 expertos, enrutamiento Top-1 a Top-4 con promedio Top-2, y un presupuesto de entrenamiento de 128T, 192T o 256T tokens segun la variante. La innovacion propuesta es entrenar los pesos nativamente a ~1,75 o ~2,00 bits por parametro (BPW) desde la inicializacion, en lugar de cuantizar un modelo FP a posteriori o aplicar fake quantization durante el fine-tuning.

Su relevancia actual es limitada para desarrolladores: no hay pipeline, idiomas, cuantizaciones ni resultados de evaluacion publicados. Ademas, el nombre "Claude Luna 5" es una designacion interna de Origin Corps y el autor aclara explicitamente que no guarda relacion con Anthropic ni con productos de Anthropic. Cualquier evaluacion tecnica debe considerar este repositorio como una declaracion de intenciones, no como un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (planificado): 48 capas x 64 expertos, enrutamiento Top-1 a Top-4 con promedio Top-2 |
| Parametros totales | Aproximadamente 3T (objetivo provisional declarado, no implementado) |
| Parametros activos | No disponible (el objetivo declarado es Top-1 a Top-4 con promedio Top-2, sin cifra concreta) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Entrenamiento nativo en baja precision a ~1,75 BPW y ~2,00 BPW (objetivo declarado); no hay artefactos de cuantizacion publicados |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (sin pesos, checkpoints ni artefactos de inferencia publicados) |

## Arquitectura y entrenamiento

La model card describe un objetivo de arquitectura MoE disperso de escala empresarial: aproximadamente 3 billones de parametros totales distribuidos en 48 capas con 64 expertos por capa, y un esquema de enrutamiento que abarca Top-1 a Top-4 con promedio Top-2. El presupuesto de tokens de entrenamiento se declara como provisional, con opciones de 128T, 192T o 256T tokens, y la orientacion es de despliegue empresarial e interno.

El rasgo tecnico diferenciador de Sunforge es el preentrenamiento nativo en anchos de bit bajos: los pesos del modelo se mantienen en ~1,75 o ~2,00 BPW desde la inicializacion, mientras que gradientes y estado del optimizador pueden usar mayor precision. El autor menciona dos componentes de su ecosistema de ingenieria asociados al programa: Transformers-Fusion, descrito como un motor de cuantizacion en C++20, y CodeFusion, un espacio de trabajo lanzador para Windows. No se proporcionan datos sobre composicion del dataset, numero efectivo de tokens procesados, tecnicas de alineacion como RLHF o DPO, ni innovaciones de decodificacion especulativa o atencion lineal. Tampoco se ha publicado ningun resultado de entrenamiento.

## Capacidades

- Generacion de texto: no disponible; no hay artefactos de inferencia publicados.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Estado del repositorio: placeholder de planificacion; no ofrece funcionalidad ejecutable.

## Casos de uso

- Evaluacion de arquitecturas MoE de baja precision: el repositorio sirve como referencia documental del objetivo de diseno de Sunforge (MoE de ~3T parametros, 48 capas x 64 expertos, enrutamiento Top-2 promedio) para equipos que disenan sus propias estrategias de preentrenamiento nativo a ~1,75-2,00 BPW, aunque no permite ejecutar inferencia.
- Seguimiento de compromisos de evaluacion: la model card establece que los pesos y los resultados de evaluacion se publicaran solo cuando existan y superen las puertas de evaluacion del proyecto; puede monitorizarse el repositorio para detectar la primera publicacion real.
- Integracion de motor de cuantizacion: el proyecto menciona Transformers-Fusion como motor de cuantizacion en C++20, relevante para desarrolladores que analicen pipelines de cuantizacion de baja precision, si bien no hay codigo ni binarios enlazados en la informacion disponible.
- Automatizacion de lanzamiento en Windows: CodeFusion se presenta como espacio de trabajo lanzador para Windows dentro del ecosistema de ingenieria de Origin Corps; su utilidad practica queda condicionada a la disponibilidad de artefactos, actualmente inexistentes.
- Referencia para analisis de licencias: el repositorio declara licencia MIT y una advertencia de marca sobre el nombre "Claude Luna 5"; puede emplearse como caso de estudio de gobernanza de nombres y licencias en repositorios de modelos.
- Base para pruebas de infraestructura de despliegue: no es posible desplegar el modelo con vLLM, llama.cpp, Ollama, TGI ni otra herramienta, porque no hay pesos ni checkpoints; cualquier prueba de infraestructura debe usar otro artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los pesos, benchmarks de model card y resultados de evaluacion solo se publicaran cuando existan y superen las puertas de evaluacion del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No existen pesos publicados y el objetivo declarado (~3T parametros totales en MoE con entrenamiento nativo a ~1,75-2,00 BPW) no va acompanado de cifras medidas de memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la informacion disponible; un modelo de ~3T parametros en MoE no es, por escala, candidato a ejecucion en GPU de consumo en su configuracion completa.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no hay checkpoints, pesos GGUF ni safetensors en el repositorio.
- Latencia y throughput: no disponible.
- Recomendacion operativa: no aprovisionar hardware para este repositorio hasta que se publique un checkpoint ejecutable.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de rendimiento, contexto ni parametros activos medidos, por lo que no es posible establecer una comparativa tecnica defendible con alternativas de la misma categoria. A modo de referencia estructural, el objetivo declarado se situa en la categoria de MoE de escala trillonaria con preentrenamiento de baja precision, pero sin datos publicados la comparacion queda abierta.

| Aspecto | origin-corps/Luna | Alternativa 1 | Alternativa 2 |
|---|---|---|---|
| Parametros totales | ~3T (objetivo declarado) | No disponible | No disponible |
| Parametros activos | No disponible | No disponible | No disponible |
| Longitud de contexto | No disponible | No disponible | No disponible |
| Rendimiento en benchmarks | No disponible | No disponible | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad de pesos | No (placeholder) | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos, checkpoints ni artefactos de inferencia; no es posible evaluar, desplegar ni integrar el modelo.
- Todas las cifras de arquitectura y entrenamiento (~3T parametros, 48 capas x 64 expertos, 128T/192T/256T tokens, ~1,75/~2,00 BPW) son objetivos de planificacion provisionales y pueden cambiar antes de la implementacion.
- No hay informacion sobre sesgos, datos de entrenamiento, composicion del dataset ni regimen de alineacion, por lo que no puede evaluarse el riesgo de sesgo ni de alucinacion.
- La licencia MIT se declara sobre el repositorio, pero al no existir artefactos no hay terminos especificos de uso asociados a pesos; cualquier uso comercial queda pendiente de la publicacion real.
- El nombre "Claude Luna 5" es una marca de proyecto de Origin Corps y no un producto de Anthropic; no existe afiliacion, patrocinio ni uso de marca de Anthropic. Conviene no confundir el repositorio con modelos de Anthropic en documentacion interna o catalogos.
- El repositorio aparece con 0 descargas y 0 likes, y fue creado el 5 de diciembre de 2026 con ultima actualizacion el 26 de diciembre de 2026; su actividad es minima.
- No se ha publicado pipeline, idiomas soportados ni resultados de evaluacion, lo que impide verificar cualquier afirmacion funcional sobre el modelo.
- En produccion, tratar este repositorio como una declaracion de intenciones documental y no como una dependencia tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/origin-corps/Luna
- Organizacion Origin Corps en Hugging Face: https://huggingface.co/origin-corps
- Paper, blog, repositorio de codigo y demo: no disponible en la informacion proporcionada.
