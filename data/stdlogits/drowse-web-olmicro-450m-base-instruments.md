# stdlogits/drowse-web-olmicro-450m-base-instruments

## Resumen

Este repositorio no contiene un modelo de lenguajes en sentido estricto, sino un paquete de artefactos auxiliares ("instruments") para el modelo Olmicro 450M Base del proyecto drowse. Concretamente aloja dos "lentes": la R lens, que interpreta qué vector de activación inclina al modelo a decir algo, y la S lens, que estima qué tokens de entrada parecen haber sido leídos por la red. El paquete está pensado para cargarse en el navegador a través de drowse.ai, una aplicación basada en WebGPU orientada a interpretabilidad.

El modelo subyacente, `stdlogits/drowse-web-olmicro-450m-base`, tiene 450 millones de parámetros y se distribuye en formato compatible con WebGPU. Los instrumentos se ajustaron sobre activaciones del modelo usando el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`). El paquete no contiene texto del corpus, solo matrices y estadísticas ajustadas.

Es relevante porque documenta una práctica emergente: publicar artefactos de interpretabilidad como repositorios separados, versionados y verificados por SHA-256, para que puedan consumirse desde clientes ligeros como un navegador. Este repositorio concreto se mantiene únicamente por compatibilidad con copias antiguas de drowse.ai abiertas antes de que los paquetes se movieran al repositorio principal del modelo (`packs/`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los instrumentos no son un modelo; dependen de Olmicro 450M Base) |
| Parametros totales | no disponible para el paquete (el modelo asociado tiene 450 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (`mixed-artifact-licenses`, por componente; ver LICENSES.md) |
| Formato de pesos | no disponible (los packs contienen matrices ajustadas y estadísticas, no pesos del modelo) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica un modelo propio. Contiene artefactos derivados del modelo `stdlogits/drowse-web-olmicro-450m-base`: dos "lenses" ajustadas sobre las activaciones del modelo. La R lens mapea un vector de activación a la tendencia del modelo a emitir cierta salida; la S lens mapea estados internos a tokens de entrada que el modelo parece haber procesado. Ambas se ajustaron con datos de FineWeb-Edu (`sample-10BT`, revisión `87f09149`), según indica la model card.

No se documentan detalles de la arquitectura del modelo subyacente (tipo de transformer, datos de entrenamiento completos, si hubo RLHF o DPO) en la información disponible. Los ficheros del paquete son matrices y estadísticas ajustadas; no incluyen texto del corpus de entrenamiento. El manifiesto de cada pack registra el corpus exacto y su hash, y la aplicación cliente verifica cada descarga mediante SHA-256.

## Capacidades

- Interpretabilidad de activaciones: la R lens estima hacia qué salida inclina un vector interno del modelo.
- Interpretabilidad de entradas: la S lens estima qué tokens de entrada parecen haber sido "leídos" por la red.
- Compatible con ejecución en navegador mediante WebGPU a través de drowse.ai.
- Verificación de integridad: cada fichero se referencia por revisión inmutable y se valida con SHA-256.
- No es un modelo generativo: no produce texto, código ni razonamiento por sí mismo.
- No dispone de tool calling, agentes ni capacidades multilingües propias.
- Uso como complemento del modelo `stdlogits/drowse-web-olmicro-450m-base`.

## Casos de uso

- Análisis de atribución de salidas: usando la R lens junto al modelo Olmicro 450M Base, un desarrollador puede inspeccionar qué dirección de activación empuja al modelo hacia un token concreto, útil para depurar comportamientos no deseados.
- Diagnóstico de contexto: la S lens permite estimar qué fragmentos de un prompt están influyendo realmente en la representación interna, lo que ayuda a detectar entradas ignoradas o mal procesadas.
- Educación e investigación en interpretabilidad: al ejecutarse en navegador vía WebGPU, permite que estudiantes inspeccionen activaciones sin infraestructura de GPU local.
- Auditoría de prompts en producción ligera: integrado en una copia de drowse.ai, sirve para revisar de forma interactiva por qué el modelo responde de una manera determinada.
- Reproducibilidad de experimentos: al fijar el corpus (`FineWeb-Edu sample-10BT`, revisión `87f09149`) y el hash en el manifiesto, otros grupos pueden reproducir las lentes y comparar resultados.
- Compatibilidad con clientes antiguos: las copias de drowse.ai abiertas antes del movimiento de los packs pueden seguir cargando estos instrumentos desde este repositorio.
- Desarrollo de nuevas lentes: el formato de matrices y estadísticas sirve como plantilla para entrenar lentes propias sobre el mismo modelo y corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Al no ser un modelo de pesos, el paquete en sí (0,1 GB) es muy ligero; su ejecución práctica depende del modelo Olmicro 450M Base y del runtime de drowse.ai.
- VRAM estimada para el paquete: inferior a 1 GB para almacenar matrices y estadísticas.
- VRAM para el modelo subyacente (450 M): no disponible en la información proporcionada; a título orientativo, un modelo de 450 M en cuantización de 8 bits puede caber holgadamente en GPUs de consumo, pero no se aportan cifras oficiales.
- GPU recomendadas: no disponibles; el stack objetivo es WebGPU, por lo que se ejecuta sobre la GPU del navegador (integrada o dedicada).
- Cabe en GPU de consumo: previsiblemente sí, siempre que el navegador exponga WebGPU, si bien no hay datos confirmados.
- Opciones de despliegue: drowse.ai (cliente web con WebGPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este paquete (instruments) | Olmicro 450M Base | Herramientas tipo SAE / probes |
|---|---|---|---|
| Naturaleza | Lentes ajustadas (R y S) | Modelo de 450 M | Matrices de interpretabilidad |
| Parametros | no disponible | 450 M | no disponible |
| Contexto | no disponible | no disponible | depende del modelo |
| Licencia | mixed-artifact-licenses | no disponible en esta ficha | variable |
| Ejecución | navegador (WebGPU) | navegador (WebGPU) | habitualmente offline |
| Disponibilidad | Hugging Face (legacy) | Hugging Face (`packs/`) | no aplica |

No se han identificado comparativas oficiales publicadas en la información disponible.

## Limitaciones y advertencias

- Este repositorio está marcado como legado: los packs activos viven ahora en `stdlogits/drowse-web-olmicro-450m-base`, bajo `packs/`. Usarlo en nuevas integraciones puede llevar a dependencias obsoletas.
- La licencia es mixta por componente (`mixed-artifact-licenses`); es imprescindible revisar LICENSES.md antes de cualquier uso comercial o redistribución.
- Las lentes son aproximaciones estadísticas ajustadas sobre activaciones: no ofrecen garantías causales y pueden producir interpretaciones erróneas.
- El corpus de ajuste (FineWeb-Edu) introduce sus propios sesgos en las lentes; no se documentan análisis de sesgo específicos.
- El paquete no contiene texto del corpus y no es un modelo generativo; no debe usarse para generar contenido.
- La ejecución depende de WebGPU y de las versiones del navegador; puede no funcionar en entornos sin WebGPU.
- No se especifican idiomas soportados ni longitudes de contexto para el modelo asociado en esta información.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base-instruments
- Repositorio principal del modelo y packs: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base
- Aplicación drowse.ai: https://drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base-instruments/blob/main/LICENSES.md
