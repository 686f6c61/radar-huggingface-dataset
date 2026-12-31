# stdlogits/drowse-web-gemma3-270m-instruments

## Resumen

`stdlogits/drowse-web-gemma3-270m-instruments` es un repositorio de artefactos complementarios para la aplicacion web [drowse.ai](https://drowse.ai), construida sobre el modelo Gemma 3 270M de Google. No contiene pesos de un modelo de lenguaje en si mismos, sino packs de instrumentos de interpretabilidad que la aplicacion carga en el navegador para visualizar activaciones, neuronas y cabezas de atencion del modelo de 270 millones de parametros.

El paquete incluye dos tipos de "lentes" (R lens y S lens) ajustadas sobre activaciones del modelo, un pack de unidades que lee neuronas y contrastes por capa, y una version reempaquetada de Gemma Scope 2 (un autoencoder disperso de 16.000 caracteristicas sobre el flujo residual tras la capa 12) de Google DeepMind. El autor, stdlogits, ha movido posteriormente estos packs al repositorio principal `stdlogits/drowse-web-gemma3-270m`, bajo el directorio `packs/`, por lo que este repositorio se mantiene solo por compatibilidad con copias antiguas de la aplicacion.

Su relevancia radica en que demuestra un caso practico de interpretabilidad mecanistica ligera ejecutada en WebGPU, sin servidor: los artefactos se descargan con revision inmutable y verificacion SHA-256 de cada fichero, y estan pensados para inspeccionar el comportamiento interno de un modelo pequeno en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene artefactos de interpretabilidad, no una arquitectura de modelo propia; referencia a Gemma 3 270M) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Other (`mixed-artifact-licenses`, por componente; ver `LICENSES.md`) |
| Formato de pesos | Safetensors (matrices ajustadas y estadisticas, no checkpoint de Transformers) |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo de lenguaje propio. Distribuye artefactos generados a partir de las activaciones de Gemma 3 270M: las lentes R y S se ajustan sobre el modelo y leen, respectivamente, la disposicion de un vector a predecir ciertos token y los token de entrada que el modelo parece haber procesado; el pack de unidades lee neuronas y contraste por capa, ligados a esas lentes y a estadisticas neutrales del pack base.

Las lentes se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT`, revision `87f09149`). Cada pack registra en su `ATTRIBUTION.md` la atribucion al corpus y en su manifiesto el corpus exacto y su hash; los packs contienen matrices y estadisticas, no texto del corpus. Ademas se reempaqueta sin cambios el autoencoder disperso Gemma Scope 2 de Google DeepMind, concretamente `resid_post/layer_12_width_16k_l0_medium` (16.000 caracteristicas), adaptado para su uso en navegador.

## Capacidades

- Interpretabilidad mecanistica en el navegador sobre Gemma 3 270M, facilitando la inspeccion de activaciones y representaciones.
- Lectura de "intencion" mediante lentes R: que tiende a decir el modelo dado un vector.
- Lectura de "lectura de entrada" mediante lentes S: que token de entrada parece haber procesado.
- Analisis de neuronas y cabezas de atencion mediante el pack de unidades.
- Feature attribution sobre el flujo residual tras la capa 12 con las 16.000 caracteristicas de Gemma Scope 2.
- Ejecucion en cliente WebGPU, alineada con el tag `webgpu`.
- Descarga verificable: revision inmutable y comprobacion SHA-256 por fichero.
- No ofrece generacion de texto, razonamiento, codigo ni tool calling por si mismo; estas capacidades residen en el modelo base Gemma 3 270M y no en estos artefactos.

## Casos de uso

- Visualizacion de activaciones en estudios de interpretabilidad: cargar los packs desde drowse.ai para inspeccionar como responde el modelo de 270 millones a prompts concretos y observar patrones en neuronas y cabezas.
- Educacion en interpretabilidad mecanistica: usar las lentes R y S para explicar a estudiantes como el modelo asocia vectores internos con palabras y como lee secuencias de entrada.
- Analisis de feature attribution con Gemma Scope 2: emplear el autoencoder disperso de 16.000 caracteristicas para descomponer la activacion residual tras la capa 12 y aislar caracteristicas interpretables.
- Inspeccion offline de modelos sin servidor GPU: ejecutar las herramientas en navegador mediante WebGPU para laboratorios docentes o entornos con restricciones de red y de infraestructura.
- Diagnostico de sesgos y comportamientos internos: analizar que neuronas y features se activan ante prompts sensibles como apoyo a auditorias cualitativas.
- Integracion en aplicaciones web de investigacion: embeber drowse.ai en un catalogo propio con descargas fijadas a revisiones inmutables y verificacion criptografica de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no reporta metricas de calidad de lentes, tasas de acierto ni tiempos de ejecucion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el repo pesa 0.8 GB y los artefactos estan orientados a WebGPU, lo que sugiere ejecucion en el propio dispositivo del usuario.
- GPU recomendadas: no disponible; el uso concreto depende del navegador y del motor WebGPU, no se especifican modelos.
- Compatibilidad con GPU de consumo: se asume plausible su ejecucion en navegadores con WebGPU en equipos de consumo, pero no se aportan datos exactos.
- Opciones de despliegue: a traves de drowse.ai (catalogo de la aplicacion) y sus packs en `packs/`; no procede vLLM, llama.cpp, Ollama ni TGI, ya que no se trata de un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / pack | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/drowse-web-gemma3-270m-instruments` | Pack de interpretabilidad para Gemma 3 270M | Repo 0.8 GB | No disponible | Mixed-artifact-licenses | Hugging Face, uso via drowse.ai |
| `stdlogits/drowse-web-gemma3-270m` | Modelo base y packs movidos a `packs/` | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| `google/gemma-scope-2-270m-it` | Autoencoder disperso de interpretabilidad | 16.000 caracteristicas (reempaquetado) | No aplica | Licencia de Google (no detallada aqui) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo ni un checkpoint de Transformers; solo funciona como pack de artefactos cargado por drowse.ai.
- Este repositorio queda como copia de compatibilidad: el autor indica que los packs activos viven ahora en `stdlogits/drowse-web-gemma3-270m`, bajo `packs/`, por lo que puede quedar sin actualizaciones.
- Licencia mixta por componente (`mixed-artifact-licenses`): el uso comercial exige revisar `LICENSES.md` en detalle, incluyendo los terminos de Gemma Scope 2 y del modelo Gemma subyacente.
- El pack de Gemma Scope 2 reempaqueta un artefacto de Google DeepMind sin cambios, por lo que sus terminos y eventuales sesgos de caracteristicas se heredan.
- La informacion publica no detalla metricas de calidad, idiomas ni procedencia completa de las estadisticas, lo que limita su evaluacion cuantitativa.
- El tamano de descarga (0.8 GB) y la dependencia de WebGPU pueden suponer barreras en navegadores o equipos sin soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments
- Repositorio principal con los packs movidos: https://huggingface.co/stdlogits/drowse-web-gemma3-270m
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gemma3-270m-instruments/blob/main/LICENSES.md
- Aplicacion: https://drowse.ai
- Codigo de la aplicacion: https://github.com/stdlogits/drowse.ai
- Gemma Scope 2 para 270M: https://huggingface.co/google/gemma-scope-2-270m-it/tree/49801301620db3e196553c903380aa21f42506fa
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
