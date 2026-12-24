# Wuzbak/PsiCat

## Resumen

Wuzbak/PsiCat es un repositorio de Hugging Face creado el 14 de octubre de 2026 por el usuario Wuzbak que, segun su propia model card, no contiene un modelo de lenguaje ni pesos entrenados, sino lo que el autor describe como "una constitucion mas un registro" (a charter plus a record). El repositorio esta marcado con la etiqueta "superseded" y la model card advierte explicitamente de que ya no describe el proyecto PsiCat actual, redirigiendo a Wuzbak/psicat (actualizado el 24 de diciembre de 2026) como la version vigente.

La relevancia de esta ficha es fundamentalmente documental y de trazabilidad: el autor mantiene el repositorio en lugar de eliminarlo para conservar un registro historico, y la model card corrige una afirmacion previa segun la cual existio un fine-tune de un modelo de lenguaje bajo este nombre, cosa que, segun el propio autor, nunca ocurrio. Por tanto, no hay arquitectura, tamano, contexto ni capacidades tecnicas que evaluar en este repositorio: no se publicaron pesos bajo este identificador.

Para cualquier evaluacion tecnica real, el lector debe consultar el repositorio vigente Wuzbak/psicat, del que esta ficha no dispone de informacion detallada. Los datos disponibles aqui se limitan a metadatos del repositorio (creado el 2026-10-14, actualizado el 2026-12-24, 0 descargas, 0 likes) y a la licencia "defensive-public-commons" bajo la etiqueta generica `license: other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene checkpoint ni pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / defensive-public-commons |
| Formato de pesos | no disponible (no se publicaron pesos) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre arquitectura ni sobre un proceso de entrenamiento, porque el repositorio no aloja ningun modelo. La model card indica literalmente que PsiCat es "una constitucion mas un registro, no un checkpoint", y que no se publicaron pesos bajo este nombre. La citada afirmacion previa de que este repositorio contenia un fine-tune de un modelo de lenguaje queda desmentida por el propio autor.

Los unicos elementos tecnicos mencionados de forma indirecta son referencias al proyecto vigente en Wuzbak/psicat: una "carta" (charter), un "trenzado de cinco hebras" (five-strand braid) con el que el autor "fundamenta" el modelo, y un "anillo Tori" de anchura 64, todos fechados el 2026-12-24. No se aportan detalles sobre que significan tecnicamente estas piezas ni sobre si corresponden a componentes de un modelo entrenado, por lo que no es posible describir arquitectura, datos de entrenamiento ni innovaciones tecnicas.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo o matematicas para este repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo de pensamiento, vision, audio).
- El contenido disponible es documental: una nota de obsolescencia que redirige al repositorio vigente Wuzbak/psicat.

## Casos de uso

Los casos de uso que siguen se refieren al repositorio como registro documental, no a un modelo ejecutable, ya que no hay pesos ni pipeline declarado.

- Trazabilidad de versiones de un proyecto: consultar la model card permite saber que el repositorio fue marcado como obsoleto el 2026-10-14 y que la version vigente es Wuzbak/psicat, util para equipos que auditan dependencias o referencias externas.
- Auditoria de afirmaciones sobre modelos publicados: la card corrige explicitamente la afirmacion de que existio un fine-tune de un modelo de lenguaje, lo que sirve como registro de correccion para quien haya citado el repositorio.
- Archivado de documentacion con licencia propia: el repositorio conserva la constitucion y el registro bajo la licencia "defensive-public-commons", permitiendo estudiar el encuadre legal y de gobernanza del proyecto.
- Deteccion de referencias rotas en pipelines de datos: al estar marcado como "superseded", un sistema que liste modelos por autor puede filtrarlo y evitar intentar descargar artefactos inexistentes.
- Enlace a la version mantenida: la card apunta a Wuzbak/psicat como destino para cualquier evaluacion posterior del proyecto.
- Estudio de practicas de custodia de repositorios: el autor opta por mantener el registro en lugar de borrarlo, lo que puede servir de ejemplo documental en politicas de higiene de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no existir pesos ni checkpoint ejecutable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: no hay modelos comparables identificados en la informacion proporcionada. El repositorio no representa un checkpoint de un modelo de lenguaje, por lo que no procede compararlo con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio obsoleto: la propia model card lo marca como "superseded" y advierte de que nada en el deberia usarse como referencia.
- Ausencia de artefactos: no contiene checkpoint, pesos, pipeline ni idiomas declarados; su uso como modelo es imposible.
- Informacion previa incorrecta: una version anterior de la card insinuaba que el repositorio alojaba un fine-tune de un modelo de lenguaje, afirmacion que el autor retira de forma explicita.
- Licencia no estandar: la licencia figura como `license: other` con nombre "defensive-public-commons", sin texto disponible en la informacion recogida; antes de cualquier reutilizacion hay que localizar y revisar ese texto, ya que las condiciones para uso comercial no se pueden confirmar.
- Riesgo de confusion de identificadores: existe un repositorio vigente con nombre similar en minusculas (Wuzbak/psicat); las referencias al proyecto deben apuntar a esa version actualizada el 2026-12-24.
- Sin metricas de rendimiento ni evaluacion de sesgos, dado que no hay modelo que evaluar.

## Enlaces

- Repositorio modelo (obsoleto): https://huggingface.co/Wuzbak/PsiCat
- Repositorio vigente referenciado: https://huggingface.co/Wuzbak/psicat
