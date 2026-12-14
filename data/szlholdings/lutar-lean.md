# SZLHOLDINGS/lutar-lean

## Resumen

lutar-lean es un repositorio publicado en Hugging Face por la organizacion SZLHOLDINGS que, segun su propia model card, no contiene pesos de ningun modelo. Se describe explicitamente como un "mirror pointer" (espejo de referencia) hacia el repositorio de GitHub `szl-holdings/lutar-lean`, correspondiente a una "SZL estate alignment pass C". La fuente de verdad declarada es el repositorio de GitHub, y este espacio de Hugging Face funciona unicamente como stub de descubribilidad.

Por tanto, no existe informacion disponible sobre arquitectura, tamano de parametros, longitud de contexto, datos de entrenamiento ni capacidades del supuesto modelo. El repositorio no tiene descargas ni likes, no declara licencia, idiomas ni pipeline, y fue creado y actualizado en la misma marca temporal (2026-12-14), lo que es coherente con un espacio vacio de contenido tecnico.

Esta ficha se redacta para dejar constancia rigurosa de la ausencia de artefactos desplegables: cualquier evaluacion tecnica del modelo requiere consultar el repositorio de GitHub referenciado, cuyo contenido no forma parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se han subido pesos) |

## Arquitectura y entrenamiento

No disponible. La model card no describe arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). El unico dato tecnico es que el repositorio de Hugging Face no aloja pesos y actua como puntero a un repositorio externo de GitHub.

El termino "alignment pass C" que aparece en la descripcion sugiere un proceso interno de la organizacion, pero no se aporta ninguna definicion ni documentacion tecnica al respecto en la informacion disponible.

## Capacidades

- No se documenta ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- No se documentan capacidades especiales (modo de razonamiento, vision, audio).
- El repositorio no contiene pesos, por lo que no es ejecutable ni evaluable directamente.

## Casos de uso

- Evaluacion de trazabilidad de repositorios: el espacio puede servir para localizar el repositorio de GitHub de origen de un proyecto interno de SZLHOLDINGS, sin implicar uso del modelo en produccion.
- Auditoria de artefactos publicados: util para verificar que un espacio de Hugging Face no contiene pesos y que la fuente de verdad esta en otro sistema.
- Descubribilidad de proyectos internos: el stub permite que buscadores y catalogos de Hugging Face enlacen al repositorio real.
- Documentacion de gobernanza: registrar la existencia de un "alignment pass" interno sin exponer artefactos.
- Integracion en catalogos de modelos: un pipeline de inventario puede marcar este espacio como no desplegable y redirigir al repositorio de GitHub.
- Formacion interna: ejemplo de practica de publicacion de punteros sin pesos para evitar duplicidad de artefactos.

No se puede recomendar ningun caso de uso de inferencia, generacion o despliegue porque no hay modelo disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No hay informacion sobre parametros, contexto, rendimiento ni licencia que permita establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar ni ejecutar ningun modelo desde este espacio.
- No se declara licencia, por lo que el uso comercial y la redistribucion quedan sin marco legal explicito en Hugging Face.
- No se declaran idiomas soportados ni pipeline, lo que impide validar su idoneidad para tareas concretas.
- La model card remite a un repositorio de GitHub externo cuya disponibilidad, licencia y contenido no estan verificados en la informacion proporcionada.
- Riesgo de confusion: el nombre "lutar-lean" y la etiqueta "alignment pass C" pueden interpretarse erroneamente como un modelo entrenado; conviene tratarlo como un puntero de descubribilidad.
- Ausencia total de senales de adopcion (0 descargas, 0 likes) y de documentacion tecnica adicional.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/lutar-lean
- Repositorio de GitHub referenciado en la model card: `szl-holdings/lutar-lean` (URL completa no disponible en la informacion proporcionada)
