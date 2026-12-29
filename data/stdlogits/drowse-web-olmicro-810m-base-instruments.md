# stdlogits/drowse-web-olmicro-810m-base-instruments

## Resumen

drowse-web-olmicro-810m-base-instruments es un repositorio de artefactos complementarios ("packs") para el modelo stdlogits/drowse-web-olmicro-810m-base, publicado por stdlogits el 29 de diciembre de 2026. No contiene pesos de un modelo en si, sino dos matrices ajustadas sobre las activaciones del modelo base: la llamada "R lens", que lee a que tiende el modelo a decir un vector dado, y la "S lens", que estima que tokens de entrada parece haber leido el modelo.

Los artefactos estan orientados a interpretabilidad y a ejecucion en navegador mediante WebGPU, y se consumen a traves de la aplicacion drowse.ai, cuyo catalogo fija cada descarga a una revision inmutable del repositorio y verifica el digest SHA-256 de cada archivo. El tamano del repositorio es de 0,3 GB y los packs contienen matrices y estadisticas ajustadas, no texto del corpus.

Su relevancia radica en que facilitan analisis de interpretabilidad de un modelo de 810 millones de parametros directamente en el navegador, sin infraestructura de servidor, sobre activaciones ajustadas con FineWeb-Edu (sample-10BT, revision 87f09149). La licencia es mixta por componente (mixed-artifact-licenses), detallada en LICENSES.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene lentes de interpretabilidad ajustadas sobre el modelo base drowse-web-olmicro-810m-base, no pesos de red) |
| Parametros totales | No disponible (el modelo base asociado se denomina olmicro-810m, lo que sugiere 810 M de parametros, pero no se confirma en la informacion) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mixed-artifact-licenses (licencia por componente; ver LICENSES.md) |
| Formato de pesos | Matrices y estadisticas ajustadas para consumo en navegador (manifest con hashes SHA-256); formato de pesos del modelo base no disponible |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura de la red neuronal base; se limita a empaquetar dos lentes de interpretabilidad. La R lens se define como un ajuste sobre las activaciones del modelo que lee a que dispone el modelo a decir un vector concreto, y la S lens como un ajuste que estima que tokens de entrada parece haber leido el modelo. Ambas se ajustaron sobre el corpus FineWeb-Edu, subconjunto sample-10BT en la revision 87f09149; el manifiesto de cada pack registra el corpus exacto y su hash, y el archivo ATTRIBUTION.md correspondiente acredita la fuente.

Los packs almacenan solo matrices ajustadas y estadisticas derivadas, no texto del corpus. No se detalla en la informacion disponible si el entrenamiento del modelo base incluyo RLHF, DPO, cantidad de tokens o composicion del dataset, ni innovaciones tecnicas del modelo base como decodificacion especulativa o atencion lineal.

## Capacidades

- Interpretabilidad de activaciones: la R lens proyecta vectores de activacion a disposiciones de salida del modelo.
- Analisis de lectura de entrada: la S lens estima que tokens de entrada influyen o han sido "leidos" por el modelo.
- Ejecucion en navegador con WebGPU a traves de la aplicacion drowse.ai.
- Verificacion de integridad: cada descarga se fija a una revision inmutable y se comprueba el digest SHA-256 de cada archivo.
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponibles (estas corresponderian al modelo base, no descrito en la informacion proporcionada).

## Casos de uso

- Analisis de mecanismos en navegador: un investigador puede cargar los packs en drowse.ai y explorar que vectores de activacion disponen al modelo de 810 M a emitir determinadas salidas, sin desplegar servidores de inferencia.
- Auditoria de atribucion de entrada: usando la S lens se puede comprobar que tokens de un prompt parecen haber sido leidos por el modelo, util para depurar prompts o detectar dependencias no deseadas del contexto.
- Educacion y divulgacion: al ejecutarse via WebGPU en el navegador, permite demostraciones interactivas de interpretabilidad en articulos, cursos o talleres sin infraestructura adicional.
- Reproducibilidad de experimentos: el manifiesto con hash del corpus (FineWeb-Edu sample-10BT, revision 87f09149) y los digests de los archivos permiten replicar exactamente el ajuste de las lentes.
- Integracion en pipelines de investigacion de seguridad: los packs sirven como base para estudios comparativos de representaciones internas entre modelos de ~810 M de parametros con el mismo pipeline de lentes.
- Versionado de artefactos en produccion de herramientas: el catalogo de drowse.ai fija revisiones inmutables, lo que permite distribuir lentes auditables con control de integridad para equipos que analizan modelos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los packs; el repositorio ocupa 0,3 GB en disco. La inferencia del modelo base de 810 M de parametros requeriria, como referencia general, del orden de 1,6 GB en FP16 o aproximadamente 0,5-0,8 GB en cuantizaciones de 4-8 bits, aunque la informacion no confirma estos datos.
- GPU recomendadas: no disponible; el consumo declarado es via WebGPU en navegador, lo que implica compatibilidad con GPU de cliente que soporten WebGPU, sin modelo concreto indicado.
- Cabe en consumer GPU: no disponible de forma explicita; por el tag webgpu y el tamano del modelo base, es plausible en GPU integradas o dedicadas de gama media, pero no se confirma.
- Opciones de despliegue: aplicacion drowse.ai (catalogo con verificacion SHA-256); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-810m-base-instruments | No disponible (packs de lentes) | No disponible | No disponible | mixed-artifact-licenses | Hugging Face, via drowse.ai |
| stdlogits/drowse-web-olmicro-810m-base | 810 M (segun nombre, no confirmado) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Modelos comparables de interpretabilidad (p. ej. transcoders o sparse autoencoders sobre modelos pequenos) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo generativo, sino artefactos de interpretabilidad; no debe usarse como sustituto de los pesos del modelo base.
- Las lentes estan ajustadas sobre FineWeb-Edu sample-10BT; su validez fuera de dominios similares al corpus no esta garantizada.
- La licencia es mixta por componente (mixed-artifact-licenses); es obligatorio revisar LICENSES.md antes de cualquier uso, incluido el comercial, y las condiciones pueden variar entre archivos.
- No se declaran idiomas soportados ni limitaciones linguisticas; cualquier evaluacion multilingue queda fuera de la informacion disponible.
- La distribucion oficial es a traves de drowse.ai con verificacion SHA-256; descargas manuales desde el repositorio pueden omitir el control de integridad del catalogo.
- No hay benchmarks publicados, por lo que no se puede afirmar calidad ni rendimiento de las lentes.
- Riesgo de interpretacion erronea: las lentes son aproximaciones lineales de la disposicion y lectura de tokens; sus salidas no deben tratarse como explicaciones causales definitivas.
- El modelo tiene cero descargas y cero likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-810m-base-instruments/blob/main/LICENSES.md
- Aplicacion drowse.ai: https://drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
