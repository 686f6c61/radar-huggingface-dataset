# redmingwei/hetero-moe-router

## Resumen

`redmingwei/hetero-moe-router` no es un modelo de lenguaje entrenado, sino un repositorio de registro de experimentos sobre enrutamiento en arquitecturas de mezcla de expertos (MoE) con modalidades heterogéneas. Lo publica el usuario redmingwei y agrupa tres experimentos previos (enrutador con expertos congelados, expertos descongelados y esquema de experto compartido más expertos enrutados) que, según la propia model card, fracasaron total o parcialmente. El repositorio tiene 0 descargas, 1 like y un tamaño de 0,0 GB, coherente con que solo contiene pesos en formato de `state_dict` crudo y ficheros de informe, no un modelo listo para inferencia.

El interés técnico del artefacto es documental: registra un resultado negativo reproducible sobre por qué un enrutador MoE no aprende cuando la función objetivo solo depende de la modalidad y no del contenido, de modo que el enrutador no recibe gradiente informativo. La model card describe que el experimento de experto compartido más expertos enrutados sí logró la fusión cross-modal (coseno de 0,029 a 0,107 y proporción de correlación positiva del 73,8 % al 96,7 %), mientras que el enrutamiento siguió colapsando. El autor enlaza además a un modelo completo posterior, `HeteroMoEProjSpace-v2`, y a una iteración v62.3 con held-out de 0,9076 y balanceo de carga de 0,612.

No se dispone de arquitectura de lenguaje, número de parámetros, contexto ni idiomas: no es un modelo generativo y no debe evaluarse como tal. Cualquier uso previsto es de análisis de dinámica de entrenamiento en MoE, no de despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con enrutador sobre representaciones de proyección; variantes con expertos congelados, descongelados y experto compartido más expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `state_dict` crudo guardado con `torch.save`; no compatible con `from_pretrained` |

## Arquitectura y entrenamiento

El repositorio documenta tres configuraciones de enrutamiento sobre un espacio de proyección heterogéneo. La variante de la raíz mantiene los expertos congelados y reduce la pérdida de tarea de 52,97 a 13,09, pero las métricas de sonda (0,390 y 0,296) indican que el enrutador no aprende. La variante `unfrozen/` descongela e inicializa aleatoriamente los expertos: la pérdida baja hasta 0,112, pero la carga por experto queda en `[0,295, 0,814, 0,890, 0,001]`, es decir, colapso hacia unos pocos expertos. La variante `shared-routed/` emplea la forma `y = x + SharedExpert(fusion) + routed experts(dispatch)`, con pérdida de 0,10, carga `[0,001, 0,999, 0,9997, 0,0001]` y fusión cross-modal exitosa, aunque el enrutamiento vuelve a colapsar.

La conclusión que el autor extrae es que la causa raíz es una función objetivo que depende solo de la modalidad y no del contenido, de modo que el enrutador no recibe gradiente útil. Esa observación motiva dos cambios en la iteración v62: sustituir la tarea por clasificación real con entropía cruzada y etiquetas verdaderas, y ampliar la capa de fusión de 256 a 1024 dimensiones (suma de subespacios). La model card incluye una corrección explícita: las cifras de v62.0 (held-out 0,9016, balanceo 0,8774, entropía de enrutamiento 0,5016) no son válidas como evidencia de no colapso porque `proj_space.router` se creaba de forma perezosa, no se cargaba con `load_state_dict` ni entraba en el optimizador, por lo que se medía un módulo inicializado al azar; las cifras válidas son las de v62.3 (held-out 0,9076, balanceo 0,612). No se especifican volúmenes de datos, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- No es un modelo generativo: no produce texto, código, matemáticas ni visión.
- Registro reproducible de experimentos de enrutamiento MoE con modalidades heterogéneas.
- Documentación de un modo de fallo concreto: colapso del enrutador por objetivo dependiente solo de la modalidad.
- Evidencia de fusión cross-modal exitosa en la variante de experto compartido (coseno 0,029 a 0,107; correlación positiva 73,8 % a 96,7 %).
- Trazabilidad de correcciones metodológicas: identificación de módulos creados de forma perezosa que invalidan métricas previas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de pensamiento.

## Casos de uso

- Análisis de colapso de enrutadores MoE: usar los informes y las cargas por experto registradas para estudiar por qué un enrutador converge a soluciones degeneradas cuando la señal de supervisión no distingue contenido.
- Diseño de funciones objetivo para enrutamiento: el resultado negativo sirve como referencia para justificar tareas de clasificación con etiquetas reales en lugar de objetivos ligados solo a la modalidad.
- Auditoría de métricas de entrenamiento: la corrección sobre `proj_space.router` creado de forma perezosa es un caso práctico para revisar si los módulos entran realmente en el optimizador y en `load_state_dict`.
- Investigación en fusión multimodal: la variante `shared-routed/` aporta un punto de partida medido para separar la fusión (que funcionó) del despacho a expertos (que falló).
- Reproducción de experimentos: los `state_dict` crudos permiten recargar los pesos con `torch.load` en un entorno propio para replicar las curvas de pérdida.
- Docencia y divulgación: material para explicar balanceo de carga, entropía de enrutamiento y modos de fallo típicos en MoE sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las cifras que aparecen en la model card son pérdidas de tarea, cargas por experto y métricas de sonda de los experimentos, y el propio autor advierte que las curvas de `report.json` no deben citarse como indicadores de rendimiento.

| Experimento | Pérdida de tarea | Carga por experto | Sonda | Veredicto |
|---|---|---|---|---|
| Raíz (congelado) | 52,97 a 13,09 | no disponible | 0,390 / 0,296 | El enrutador no aprende |
| `unfrozen/` (descongelado) | 52,97 a 0,112 | `[0,295, 0,814, 0,890, 0,001]` | 0,256 / 0,266 | Colapso |
| `shared-routed/` (compartido más enrutado) | 52,97 a 0,10 | `[0,001, 0,999, 0,9997, 0,0001]` | no disponible | Fusión correcta, enrutamiento colapsado |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se publican recuentos de parámetros.
- GPU recomendadas: no disponible; al tratarse de pesos de un experimento de enrutamiento, cualquier GPU consumer con memoria suficiente para cargar los `state_dict` debería bastar, pero no se especifica.
- Compatibilidad con GPU consumer: no confirmada por falta de datos de tamaño.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que los pesos son `state_dict` crudos y no un modelo `from_pretrained`.
- Latencia y throughput: no disponibles; no es un modelo de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (registros de experimentos de enrutamiento MoE). El propio autor remite a `HeteroMoEProjSpace-v2` como modelo completo derivado de esta línea de trabajo, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- No es un modelo utilizable en producción: son registros de experimentos, no un modelo entrenado para tareas.
- Los pesos son `state_dict` crudos de `torch.save`; no se cargan con `from_pretrained` y requieren reconstruir la clase del modelo.
- Las curvas de pérdida de `report.json` no deben citarse como métricas de rendimiento.
- Las cifras de v62.0, v62.1 y v62.2 sobre el enrutador están invalidadas por el uso de un módulo creado de forma perezosa; solo son válidas las de v62.3.
- Los tres experimentos registrados fracasaron o quedaron a medias en el enrutamiento, con colapso de carga hacia uno o dos expertos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero al no haber modelo funcional el valor práctico es documental.
- Sin datos de sesgos, alucinación o cobertura idiomática porque no hay modelo de lenguaje subyacente.

## Enlaces

- Hugging Face: https://huggingface.co/redmingwei/hetero-moe-router
- Modelo completo derivado: https://huggingface.co/redmingwei/HeteroMoEProjSpace-v2
