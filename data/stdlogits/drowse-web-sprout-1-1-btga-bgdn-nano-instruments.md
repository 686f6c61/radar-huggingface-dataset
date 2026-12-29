# stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments

## Resumen

`stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments` es un repositorio de artefactos auxiliares ("packs" de instrumentos) para el modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano`, distribuido por el usuario `stdlogits` y pensado para ejecutarse en navegador mediante WebGPU a través de la aplicación drowse.ai. No es un modelo de lenguaje en sí: contiene lentes de interpretabilidad (denominadas R lens y S lens) ajustadas sobre las activaciones del modelo base, junto con matrices y estadísticas derivadas.

La R lens está diseñada para leer qué disposición de respuesta induce un vector de activación del modelo, mientras que la S lens aproxima qué tokens de entrada parece haber "leído" el modelo. Ambas se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`). El repositorio pesa aproximadamente 0,3 GB y se publica con licencias mixtas por componente.

Su relevancia es acotada pero específica: facilita análisis de interpretabilidad de un modelo pequeño orientado a inferencia en navegador sin necesidad de infraestructura de servidor, y se integra en un catálogo que fija revisiones inmutables y verifica el SHA-256 de cada fichero descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene artefactos de interpretabilidad, no pesos de un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `mixed-artifact-licenses` (licencias por componente, ver `LICENSES.md`) |
| Formato de pesos | No disponible (packs con matrices ajustadas y estadísticas; formato exacto no especificado) |

Datos adicionales del repositorio: tamaño aproximado de 0,3 GB, etiquetas `drowse`, `webgpu` e `interpretability`, y 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de red neuronal propia. Contiene dos instrumentos de interpretabilidad ajustados sobre las activaciones internas del modelo `drowse-web-sprout-1.1-btga-bgdn-nano`: la R lens, que mapea vectores de activación a la tendencia de salida del modelo, y la S lens, que estima la atribución de tokens de entrada. El ajuste se realizó sobre FineWeb-Edu en su variante `sample-10BT` (revisión `87f09149`).

Cada pack incluye un `ATTRIBUTION.md` con la atribución del corpus y un manifiesto que registra el corpus exacto y su hash. Los packs almacenan matrices y estadísticas ajustadas, no texto del corpus. No se detalla en la información disponible el método de ajuste (por ejemplo, regresión, descenso de gradiente o técnicas basadas en Jacobiano), ni hiperparámetros, ni el número de activaciones utilizadas.

## Capacidades

- Lectura de disposición de salida de un vector de activación mediante la R lens.
- Estimación de atribución de tokens de entrada mediante la S lens.
- Ejecución en navegador a través de WebGPU, integrada en la aplicación drowse.ai.
- Carga opcional desde el catálogo de drowse.ai, con fijación a revisión inmutable y verificación de SHA-256 por fichero.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, ya que el repositorio no contiene un modelo generativo propio.

## Casos de uso

- Auditoría de atribución de tokens en producción: la S lens permite inspeccionar qué tokens de una entrada parecen haber influido en la respuesta del modelo base, útil para depurar prompts problemáticos.
- Análisis de sesgos en respuestas: la R lens permite leer la disposición del modelo hacia ciertas salidas antes de que se materialicen, lo que ayuda a detectar tendencias no deseadas.
- Investigación en interpretabilidad mecanística: los packs sirven como material reproducible para estudiar representaciones internas de un modelo pequeño ejecutado en navegador.
- Demos educativas en web: al cargarse en el navegador mediante WebGPU, permiten enseñar técnicas de interpretabilidad sin infraestructura de servidor.
- Integración en pipelines de evaluación de prompts: los instrumentos pueden incorporarse a flujos que comparan comportamientos entre versiones del modelo base.
- Verificación de integridad de artefactos: el catálogo de drowse.ai fija revisiones inmutables y verifica SHA-256, lo que resulta útil en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa aproximadamente 0,3 GB, por lo que el almacenamiento necesario es reducido.
- La ejecución está pensada para navegador con WebGPU; no se especifican requisitos de VRAM para los packs en sí.
- No se documentan GPU recomendadas, latencia ni throughput.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; la vía de instalación indicada es la aplicación drowse.ai.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada repositorios comparables de instrumentos de interpretabilidad para modelos ejecutados en navegador.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni admite inferencia generativa por sí mismo.
- Las lentes son aproximaciones ajustadas sobre un corpus concreto (FineWeb-Edu `sample-10BT`); su validez fuera de ese dominio no está garantizada.
- La licencia es `mixed-artifact-licenses` y se aplica por componente; es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinación, límites de contexto ni cobertura idiomática.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el 2026-12-29, por lo que no existe validación comunitaria pública.
- La instalación recomendada pasa por drowse.ai; no se detallan alternativas de carga manual ni compatibilidad con otros runners.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano
- Aplicación drowse.ai: https://drowse.ai
- Licencias: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-nano-instruments/blob/main/LICENSES.md
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
