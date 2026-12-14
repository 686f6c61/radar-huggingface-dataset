# SZLHOLDINGS/szl-ouroboros

## Resumen

szl-ouroboros es un repositorio alojado en Hugging Face por la organizacion SZLHOLDINGS bajo la etiqueta `szl-estate`. Segun la propia model card, generada por una auditoria interna del estate el 6 de diciembre de 2026 (LAP105), el repositorio **no contiene pesos de modelo**: la auditoria recursiva del arbol de ficheros no encontro ningun fichero de pesos y el contenido se describe como "repositorio de tooling del estate (ficheros operativos, no un modelo entrenable)". El tamano del repositorio es de 0.0 GB y cuenta con 10 ficheros.

A pesar de estar etiquetado con el pipeline `text-generation` y la libreria `transformers`, no existe evidencia de que haya un modelo entrenado, pesos, tokenizador ni configuracion de inferencia publicados. El repositorio funciona como artefacto interno de gobernanza, linaje y trazabilidad dentro de la doctrina "measured truth" de SZLHOLDINGS, y la propia card indica que cero descargas es lo esperado para repositorios de linaje, tooling o canary.

Por tanto, esta ficha documenta un artefacto de gobernanza y no un modelo de lenguaje utilizable. Cualquier evaluacion de capacidades, benchmarks o despliegue carece de sentido con la informacion disponible; se detalla a continuacion lo que si consta y se marcan explicitamente como no disponibles los datos que no existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (sin ficheros de pesos; repositorio de tooling) |
| Parametros totales | no disponible (no se encontraron ficheros de pesos en la auditoria) |
| Parametros activos | no aplica (no es un modelo MoE identificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (ningun fichero de pesos en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO u otros). La auditoria LAP105 del 6 de diciembre de 2026 confirma que no existen ficheros de pesos en el arbol recursivo del repositorio, por lo que no hay artefacto entrenado que analizar.

El repositorio se describe como "estate tooling repository" con ficheros operativos. Su funcion dentro del estate de SZLHOLDINGS parece ser la de registro de linaje y gobernanza (provenance-governed), no la de distribucion de un modelo. No consta innovacion tecnica alguna asociada.

## Capacidades

- No se puede confirmar ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas o vision: no hay pesos publicados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- La unica "capacidad" verificable es servir como artefacto de gobernanza y trazabilidad dentro del estate SZLHOLDINGS.

## Casos de uso

- Auditoria de linaje de artefactos internos: el repositorio puede consultarse como registro de procedencia dentro del estate, ya que la card referencia recibos de auditoria (SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/).
- Documentacion de gobernanza: util como ejemplo de plantilla de card unificada generada por auditoria automatica para repositorios sin modelo.
- Referencia de cumplimiento de licencia: al declarar Apache 2.0 de forma explicita, sirve para verificar la politica de licencias del estate.
- Formacion interna: puede usarse como caso de estudio de como distinguir repositorios de tooling frente a repositorios de modelos en un catalogo grande.
- Trazabilidad de versiones: los metadatos de creacion (26 de noviembre de 2026) y actualizacion (12 de diciembre de 2026) permiten reconstruir la cronologia del artefacto.
- No es adecuado para ningun caso de uso de inferencia, generacion de texto, despliegue en produccion ni evaluacion de calidad de modelo, al no existir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No existe modelo entrenado sobre el que medir MMLU, HumanEval, GSM8K ni ninguna otra metrica.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica (no hay pesos que cargar).
- GPU recomendadas: no aplica.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplica; el repositorio no contiene artefactos de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existe una categoria de modelos comparable, ya que szl-ouroboros no es un modelo de lenguaje sino un repositorio de tooling y gobernanza. Cualquier comparacion con modelos de text-generation seria enganosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni configuracion de modelo; no puede ejecutarse inferencia con el.
- Las etiquetas `text-generation` y `transformers` pueden inducir a error: no implican la existencia de un modelo funcional.
- El campo de idiomas no esta informado, por lo que no puede garantizarse ningun soporte linguistico.
- Aunque la licencia declarada es Apache 2.0, su aplicacion practica es irrelevante sin artefacto de modelo; conviene verificar con el autor si cubre los ficheros operativos internos.
- Cero descargas y cero likes en el momento de la auditoria: es un artefacto interno, no validado por la comunidad.
- No debe citarse como modelo en comparativas tecnicas ni en evaluaciones de rendimiento: hacerlo distorsionaria cualquier analisis.
- La informacion de la card procede de una auditoria interna del propio autor; no hay verificacion externa independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-ouroboros
- Recibo de auditoria citado en la card (referencia interna, no URL publica verificada): SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
