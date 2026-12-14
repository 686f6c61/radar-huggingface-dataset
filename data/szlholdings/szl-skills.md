# SZLHOLDINGS/szl-skills

## Resumen

`szl-skills` es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se trata de un puntero espejo (mirror pointer) hacia el repositorio de GitHub `szl-holdings/szl-skills`, descrito por el autor como parte de una "SZL estate alignment pass C". La fuente de verdad declarada es el repositorio de GitHub, y el espacio en Hugging Face cumple unicamente una funcion de descubrimiento y alineacion.

Por tanto, no nos encontramos ante un modelo de lenguaje entrenado, sino ante un stub de infraestructura. No hay arquitectura, parametros, tokenizador ni ficheros de pesos publicados en esta pagina. Cualquier evaluacion tecnica del contenido real requiere acudir al repositorio de GitHub referenciado, que no forma parte de la informacion proporcionada.

La relevancia de esta ficha es, por tanto, limitada: sirve para documentar que el identificador `SZLHOLDINGS/szl-skills` no debe confundirse con un modelo desplegable. Cualquier pipeline que intente cargarlo como modelo fallara al no existir artefactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publican pesos ni definicion de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el autor indica explicitamente "No weights uploaded") |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura. El repositorio no contiene pesos ni configuracion de modelo, y la model card no describe ninguna red neuronal, dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni innovacion tecnica alguna. El unico dato estructural es que se trata de un stub de descubrimiento que apunta a un repositorio externo de GitHub.

El campo de licencia aparece como "no disponible" en los metadatos, y el autor no especifica condiciones de uso, redistribucion ni entrenamiento. Tampoco se declaran idiomas soportados ni pipeline de inferencia.

## Capacidades

- No se declara ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se declaran modos especiales (thinking, vision, audio) ni etiquetas think.
- El unico contenido funcional es un puntero a un repositorio externo de GitHub.

## Casos de uso

- Inventario de repositorios internos: usar el identificador como referencia en un catalogo de activos de la organizacion SZLHOLDINGS, sin esperar inferencia.
- Trazabilidad de auditoria: registrar que existe un stub de alineacion ("alignment pass C") que apunta a `szl-holdings/szl-skills` en GitHub para tareas de cumplimiento interno.
- Descubrimiento desde Hugging Face: localizar el repositorio de GitHub real a partir del enlace publicado en la model card.
- Pruebas negativas de pipelines: verificar que un cargador de modelos detecta correctamente la ausencia de pesos y falla con un error controlado.
- Documentacion de arquitectura interna: enlazar este stub desde una wiki tecnica que explique la relacion entre los repositorios de Hugging Face y GitHub de la organizacion.
- Monitorizacion de metadatos: vigilar cambios en la model card o en los tags para detectar si en el futuro se publican pesos reales.

En ningun caso estos usos implican ejecutar el repositorio como modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable; no hay pesos que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; ninguno de estos motores puede cargar el repositorio al no existir artefactos de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No existe una categoria de modelos comparable, ya que `szl-skills` no es un modelo sino un stub de descubrimiento. Cualquier comparacion con modelos de lenguaje reales seria enganosa.

## Limitaciones y advertencias

- No contiene pesos: el autor indica explicitamente "No weights uploaded"; cualquier intento de inferencia fallara.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribucion ni modificacion.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica.
- Sin pipeline declarado: los metadatos de Hugging Face no asignan tarea de inferencia.
- Sin datos de entrenamiento ni evaluacion: no es posible valorar sesgos, alucinacion ni calidad, porque no hay modelo subyacente.
- Dependencia de un repositorio externo: la fuente de verdad esta en GitHub y no se ha verificado su contenido en esta ficha.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Riesgo de confusion: el nombre puede llevar a error en busquedas automatizadas de modelos; conviene excluirlo de pipelines de seleccion automatica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-skills
- Repositorio de GitHub referenciado en la model card: `szl-holdings/szl-skills` (no se proporciona URL completa en la informacion disponible)
