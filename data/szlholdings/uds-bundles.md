# SZLHOLDINGS/uds-bundles

## Resumen

`uds-bundles` no es un modelo de inteligencia artificial. Se trata de un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS que funciona como puntero o espejo (mirror pointer) hacia un repositorio de GitHub denominado `szl-holdings/uds-bundles`. La propia model card indica explicitamente que la fuente de verdad es el repositorio de GitHub y que este espacio en Hugging Face es unicamente un stub de descubrimiento y alineacion, sin pesos subidos.

El repositorio fue creado y actualizado el 14 de diciembre de 2026, cuenta con cero descargas y cero likes, y no declara licencia, idiomas ni pipeline de inferencia. No contiene ficheros de pesos, tokenizador, configuracion de arquitectura ni documentacion tecnica sobre ningun modelo entrenado.

Por tanto, esta ficha documenta la ausencia de un modelo evaluable: no hay parametros, contexto, cuantizaciones ni capacidades que describir. Cualquier uso practico requeriria acudir al repositorio de GitHub referenciado, cuyo contenido no forma parte de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; stub de descubrimiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (la model card indica "No weights uploaded") |

## Arquitectura y entrenamiento

No hay arquitectura que describir. El repositorio no contiene definicion de transformer, MoE, SSM ni modelo hibrido alguno, ni ficheros de configuracion asociados a un modelo. La model card se limita a declarar que es un puntero espejo al repositorio de GitHub `szl-holdings/uds-bundles`, dentro de lo que el autor denomina "SZL estate alignment pass C".

Tampoco existe informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, procesos de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. No se ha publicado ningun detalle de entrenamiento en la informacion disponible.

## Capacidades

- No se declara ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se declaran capacidades multilingues.
- No se mencionan capacidades especiales como modo de razonamiento, vision o audio.
- El unico proposito declarado es servir de puntero de descubrimiento hacia el repositorio de GitHub del autor.

## Casos de uso

- Localizacion del repositorio fuente: el stub permite a un desarrollador que encuentre el espacio en Hugging Face ser redirigido al repositorio de GitHub `szl-holdings/uds-bundles`, que el autor identifica como fuente de verdad.
- Inventario de activos de una organizacion: util para auditar que espacios publica SZLHOLDINGS en Hugging Face y que relacion declaran con sus repositorios de GitHub.
- Trazabilidad de publicaciones: permite verificar fechas de creacion y actualizacion del espacio (14 de diciembre de 2026) en procesos de catalogacion interna.
- Verificacion de ausencia de pesos: sirve para confirmar que no hay artefactos de modelo descargables antes de intentar integrar el recurso en un pipeline.
- Documentacion de convenciones de publicacion: puede emplearse como ejemplo de patron "stub de descubrimiento" en guias internas sobre como enlazar repositorios de codigo con espacios de Hugging Face.
- Punto de partida para evaluacion manual: un investigador puede usar el enlace al repositorio de GitHub como unico camino para inspeccionar el contenido real, dado que el espacio de Hugging Face no ofrece material tecnico evaluable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplicable; no hay pesos ni modelo que ejecutar.
- GPU recomendadas: no aplicable.
- Compatibilidad con GPU de consumo: no aplicable.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicable, al no existir artefactos de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No procede una comparativa con modelos de lenguaje, ya que `uds-bundles` no es un modelo. Frente a otros repositorios de Hugging Face que si publican pesos, este espacio se distingue por declarar explicitamente la ausencia de los mismos ("No weights uploaded") y por delegar la fuente de verdad a un repositorio externo de GitHub.

| Aspecto | uds-bundles (SZLHOLDINGS) | Repositorio tipico de modelo en HF |
|---|---|---|
| Contenido | Puntero a GitHub, sin pesos | Pesos, configuracion y tokenizador |
| Licencia declarada | no disponible | Habitualmente declarada |
| Idiomas declarados | no disponible | Habitualmente declarados |
| Descargas | 0 | Variable |
| Uso en inferencia | No aplicable | Si |

## Limitaciones y advertencias

- No contiene pesos ni artefactos ejecutables; no puede desplegarse ni evaluarse como modelo.
- La model card no declara licencia, lo que impide determinar condiciones de uso comercial del contenido referenciado desde este espacio.
- No se especifican idiomas soportados ni pipeline, por lo que no hay garantia alguna sobre capacidades linguisticas.
- El contenido tecnico real reside en el repositorio de GitHub `szl-holdings/uds-bundles`, fuera de la informacion proporcionada; su calidad, licencia y estado no pueden verificarse aqui.
- Con cero descargas y cero likes, no existe evidencia de uso o validacion por parte de la comunidad.
- Riesgo de confusion: un lector podria asumir que el espacio aloja un modelo funcional; la propia model card aclara que es un stub de descubrimiento y alineacion.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no hay modelo que los presente.

## Enlaces

- Espacio en Hugging Face: https://huggingface.co/SZLHOLDINGS/uds-bundles
- Repositorio de GitHub referenciado en la model card: `szl-holdings/uds-bundles` (URL completa no disponible en la informacion proporcionada)
- Papers, blogs, demos o repos adicionales: no disponibles
