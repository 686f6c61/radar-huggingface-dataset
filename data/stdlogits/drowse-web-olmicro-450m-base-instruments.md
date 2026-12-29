# stdlogits/drowse-web-olmicro-450m-base-instruments

## Resumen

`stdlogits/drowse-web-olmicro-450m-base-instruments` es un repositorio de artefactos complementarios (denominados "packs de instrumentos") para el modelo `stdlogits/drowse-web-olmicro-450m-base`, un modelo base de 450 millones de parámetros orientado a ejecución en navegador mediante WebGPU. Lo publica el usuario `stdlogits` dentro del ecosistema drowse.ai, una aplicación que carga modelos y sus instrumentos de análisis en el navegador.

El repositorio no contiene pesos de un modelo nuevo, sino dos lentes de interpretabilidad ajustadas por el autor sobre las activaciones del modelo base: la lente R, que indica qué palabra un vector de activación dispone al modelo a generar, y la lente S, que indica qué tokens de entrada parece haber "leído" el modelo. Ambos instrumentos son matrices y estadísticas ajustadas sobre el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`), sin texto del corpus.

Su relevancia es acotada pero específica: permite inspeccionar el comportamiento interno de un modelo de 450M que corre íntegramente en el navegador, sin servidor, para tareas de interpretabilidad ligera y depuración a nivel de activaciones. El tamaño del repositorio es de 0,1 GB y la licencia es mixta por componente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene lentes de interpretabilidad, no un modelo; no se especifica la arquitectura del modelo base) |
| Parámetros totales | 450M (modelo base referenciado); el pack en sí no es un modelo de pesos |
| Parámetros activos | no disponible (no consta que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (`license: other`, con `LICENSES.md` por componente) |
| Formato de pesos | no disponible (el repo contiene matrices y estadísticas de lentes, no pesos de modelo; tamaño del repo 0,1 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base `olmicro-450m-base` en la documentación proporcionada (ni tipo de transformer, ni composición de datos, ni si emplea RLHF o DPO). Lo que sí se describe son los instrumentos: las lentes R y S se ajustan sobre las activaciones del modelo, y el corpus de ajuste es FineWeb-Edu `sample-10BT` en la revisión `87f09149`. La lente R mapea un vector a la distribución de tokens que el modelo estaría predispuesto a generar; la lente S mapea qué tokens de entrada parecen haber sido "leídos" por el modelo.

No hay información sobre innovaciones técnicas del modelo ni sobre datos de entrenamiento. El pack contiene matrices de las lentes y estadísticas asociadas, y cada pack incluye un `ATTRIBUTION.md` y un manifiesto que registra el corpus exacto y su hash.

## Capacidades

- Interpretabilidad de activaciones en dos modalidades: lente R (sesgo de salida de un vector) y lente S (tokens de entrada que el modelo parece haber leído).
- Inspección local en navegador mediante WebGPU, sin servidor ni llamadas a red.
- Integración con la aplicación drowse.ai, cuyo catálogo fija cada descarga a una revisión inmutable del repositorio y verifica el SHA-256 de cada fichero.
- Trazabilidad de datos: manifiesto con el corpus y hash, más atribución.
- No se documentan otras capacidades (generación, código, matemáticas, visión, tool calling, agentes, multilingüe).

## Casos de uso

- **Análisis de sesgo de salida en el navegador**: usar la lente R para observar, para un vector de activación dado, qué tokens tiende a producir el modelo de 450M; útil para depurar prompts y detectar asociaciones no deseadas sin levantar infraestructura.
- **Diagnóstico de atención a tokens de entrada**: usar la lente S para identificar qué partes de una entrada evoca el modelo, lo que ayuda a depurar casos de contexto ignorado o mal atribuido...
- **Docencia y formación en interpretabilidad**: el tamaño de 450M y la ejecución en WebGPU permiten demostrar técnicas de probing con lentes en un portátil sin GPU dedicada.
- **Investigación reproducible**: al fijar la revisión del repositorio y verificar SHA-256 con drowse.ai, los experimentos pueden reproducirse exactamente sobre las mismas matrices y estadísticas.
- **Depuración de aplicaciones cliente**: validar que el modelo base se comporta como se espera en la app drowse antes de distribuirlo, inspeccionando las activaciones con las lentes cargadas.
- **Verificación de procedencia**: dado que el manifiesto registra el corpus y su hash, la lente sirve como pieza auditable en un flujo de estudio de modelos pequeños con datos de entrenamiento conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no disponible para el pack en sí; el pack ocupa 0,1 GB y se ejecuta en cliente.
- GPU recomendadas: equipos con soporte de WebGPU y una GPU compatible (por ejemplo, integradas modernas o dedicadas de gama media en adelante); no consta una lista oficial.
- ¿Cabe en GPU de consumo? Sí, el tamaño del repositorio (0,1 GB) y el diseño para WebGPU indica que está pensado para clientes de gama consumer, aunque no se detalla el hardware mínimo.
- Opciones de despliegue: drowse.ai como entorno oficial; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible; no se han identificado alternativas comparables documentadas para packs de lentes de interpretabilidad de un modelo base de 450M en navegador.

## Limitaciones y advertencias

- El repositorio solo cuesta con el modelo base `stdlogits/drowse-web-olmicro-450m-base`; no es un modelo autónomo.
- Las lentes son ajustes propios del autor sobre FineWeb-Edu `sample-10BT`; su validez fuera de ese dominio y de ese modelo base no está garantizada.
- La licencia es mixta por componente: revisar `LICENSES.md` antes de uso comercial o redistribución.
- No se documentan idiomas soportados, contexto máximo ni cuantizaciones; no asumir capacidades adicionales.
- Las matrices y estadísticas son artefactos de interpretación, no generan texto por sí mismos.
- No hay métricas publicadas de fidelidad de las lentes ni de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base-instruments
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base-instruments/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/stdlogits/drowse-web-olmicro-450m-base
- Aplicación drowse.ai: https://drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
