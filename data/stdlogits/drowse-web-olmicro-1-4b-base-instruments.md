# stdlogits/drowse-web-olmicro-1.4b-base-instruments

## Resumen

`stdlogits/drowse-web-olmicro-1.4b-base-instruments` es un paquete de artefactos auxiliares ("instruments") para el modelo base `stdlogits/drowse-web-olmicro-1.4b-base`, publicados por el usuario `stdlogits` en Hugging Face. No es un modelo de lenguaje en sí, sino un conjunto de lentes de interpretabilidad (R lens y S lens) entrenadas por drowse sobre las activaciones del modelo base y empaquetadas para su uso en navegador mediante WebGPU.

El paquete permite inspeccionar el comportamiento interno del modelo base: la R lens estima hacia qué salida dispone un vector de activación al modelo, y la S lens estima qué tokens de entrada parecen haber sido "leídos". Las lentes se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`) y los packs almacenan matrices y estadísticas ajustadas, no texto del corpus.

Es relevante porque ilustra una tendencia creciente: distribuir artefactos de interpretabilidad versionados e inmutables junto al modelo, con verificación de integridad por SHA-256 y licencias por componente, orientados a ejecución local en el navegador. El repositorio ocupa 0,5 GB y se creó el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefacto de interpretabilidad; el modelo base asociado es Olmicro 1.4B Base) |
| Parametros totales | No disponible (el nombre indica 1.4B para el modelo base; este repo contiene matrices ajustadas, no pesos del modelo) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` / `mixed-artifact-licenses` (licencias por componente, según `LICENSES.md`) |
| Formato de pesos | Matrices y estadísticas ajustadas en formato propio del ecosistema drowse (formato de fichero no especificado); descarga verificada por SHA-256 |

## Arquitectura y entrenamiento

El repositorio no contiene un transformer entrenado, sino dos componentes de interpretabilidad denominados R lens y S lens, ajustados por drowse sobre las activaciones de `stdlogits/drowse-web-olmicro-1.4b-base`. La R lens modela la distribución de salida asociada a un vector de activación ("qué dispone al modelo a decir"), y la S lens modela la atribución de tokens de entrada ("qué tokens parece haber leído el modelo"). No se documenta en la información disponible el método exacto de ajuste (por ejemplo, regresión logística por capa, probing lineal o técnicas de atribución por gradientes).

El corpus de ajuste es FineWeb-Edu, subconjunto `sample-10BT` en la revisión `87f09149`; cada pack incluye un `ATTRIBUTION.md` con la atribución del corpus y un manifiesto que registra el corpus exacto y su hash. Los packs contienen matrices y estadísticas ajustadas, sin texto del corpus. No hay información sobre entrenamiento con RLHF, DPO ni datos adicionales.

## Capacidades

- Inspección de activaciones del modelo base Olmicro 1.4B Base mediante R lens (disposición de salida) y S lens (atribución de tokens de entrada).
- Empaquetado como artefactos de navegador para ejecución con WebGPU a través de la aplicación drowse.ai.
- Verificación de integridad por SHA-256 y fijación a revisiones inmutables del repositorio por parte del catálogo de drowse.ai.
- Trazabilidad del corpus de ajuste mediante manifiestos y ficheros de atribución.
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso, visión, audio ni multilingüismo propias de este repositorio.

## Casos de uso

- Auditoría de comportamiento del modelo base: cargar los packs en drowse.ai para visualizar, por capa y token, qué entradas parecen haber influido en la predicción del modelo Olmicro 1.4B Base y detectar atajos o sesgos.
- Investigación en interpretabilidad reproducible: usar las lentes ajustadas y el manifiesto con hash del corpus para reproducir análisis sobre un subconjunto fijo de FineWeb-Edu (`sample-10BT`, revisión `87f09149`).
- Detección de memorización y contaminación: la S lens permite estimar qué tokens de entrada el modelo parece haber leído, útil para estudiar si ciertas cadenas provienen de datos de entrenamiento.
- Depuración de prompts en producción local: ejecutar las lentes en el navegador con WebGPU para diagnosticar por qué el modelo base responde de forma inesperada ante una entrada concreta, sin enviar datos a servicios externos.
- Educación y demostraciones: explicar de forma interactiva en el navegador cómo se representan conceptos y atribuciones en un modelo de 1.4B, empleando drowse.ai como interfaz.
- Integración en pipelines de evaluación: incorporar los packs verificados por SHA-256 como parte de un proceso de evaluación de interpretabilidad que compruebe la integridad de los artefactos antes de ejecutar los análisis.
- Comparación entre checkpoints: fijar la revisión del repositorio y repetir el análisis con distintas versiones del modelo base para medir cambios en la disposición de salida y la atribución de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,5 GB en disco; el espacio en memoria dependerá de las matrices cargadas y no se documenta de forma explícita.
- Ejecución prevista en navegador mediante WebGPU (etiqueta `webgpu`), por lo que se requiere un navegador con soporte WebGPU y una GPU compatible (por ejemplo, GPU integradas o dedicadas recientes con WebGPU habilitado).
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) ni requisitos de VRAM; el modelo base asociado es de 1.4B, lo que en principio cabe en GPU de consumo, pero la información disponible no detalla cuantizaciones ni requisitos.
- Opciones de despliegue: aplicación drowse.ai (instalación de packs a través de su catálogo, con descarga fijada a una revisión inmutable y verificación SHA-256). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada paquetes de lentes de interpretabilidad comparables ni alternativas equivalentes para el modelo base Olmicro 1.4B Base.

## Limitaciones y advertencias

- Este repositorio no contiene el modelo generativo, sino artefactos de interpretabilidad; no puede utilizarse por sí solo para inferencia de texto.
- Las licencias son mixtas y se aplican por componente (`mixed-artifact-licenses`); es obligatorio revisar `LICENSES.md` antes de cualquier uso, incluido el comercial.
- El ajuste de las lentes se realizó sobre FineWeb-Edu `sample-10BT` en una revisión concreta; los resultados pueden no generalizar a otros dominios o idiomas.
- La R lens y la S lens son aproximaciones: no garantizan una explicación causal completa del comportamiento del modelo y pueden reflejar sesgos del corpus de ajuste.
- No se documentan idiomas soportados ni contexto máximo.
- La instalación se recomienda únicamente a través de drowse.ai, que verifica SHA-256 y fija revisiones inmutables; descargas manuales fuera de ese catálogo no tienen garantía de integridad.
- Riesgo de alucinación: no aplica directamente a este repositorio, pero sí al modelo base al que acompañan las lentes.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-1.4b-base-instruments/blob/main/LICENSES.md
- drowse.ai: https://drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
