# stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments

## Resumen

`stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments` es un repositorio de artefactos complementarios ("packs") para el modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico`, ambos del autor stdlogits. No se trata de un modelo de lenguaje con pesos propios, sino de un paquete de instrumentos de interpretabilidad —una "R lens" y una "S lens"— pensados para cargarse en la aplicación drowse.ai y ejecutarse en el navegador mediante WebGPU.

El problema que resuelve es el acceso a técnicas de interpretabilidad de activaciones sin infraestructura local: la R lens indica qué tendería a decir el modelo a partir de un vector de activación, y la S lens qué tokens de entrada parece haber "leído". Los packs contienen matrices y estadísticas ajustadas, no texto del corpus, y se instalan a través del catálogo de drowse.ai, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero.

Su relevancia es acotada pero específica: facilita el análisis de mecanismos internos de un modelo pequeño directamente en el navegador, con trazabilidad de procedencia del corpus de ajuste (FineWeb-Edu, `sample-10BT`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (artefactos de interpretabilidad, no son pesos de un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componente (`mixed-artifact-licenses`, ver `LICENSES.md`) |
| Formato de pesos | No disponible (matrices ajustadas y estadísticas; no se indica el formato exacto) |

Otros datos del repositorio: tamaño aproximado de 0,2 GB, etiquetado con `drowse`, `webgpu` e `interpretability`, y 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura de red neuronal propia. Lo que distribuye son dos lentes (R y S) ajustadas por drowse sobre las activaciones del modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico`. Según la model card, la R lens "lee lo que un vector dispone al modelo a decir" y la S lens indica "qué tokens de entrada parece que ha leído"; es decir, funcionan como sondas lineales sobre representaciones internas.

El ajuste se realizó sobre el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`). Cada pack incluye un `ATTRIBUTION.md` con la atribución del corpus y un manifiesto que registra el corpus exacto y su hash. Los packs almacenan matrices y estadísticas ajustadas, no texto del corpus. No se detallan hiperparámetros de ajuste, función de pérdida ni procedimiento de validación.

## Capacidades

- Aplicación de dos lentes de interpretabilidad sobre las activaciones del modelo base: R lens (sesgo de salida) y S lens (lectura de tokens de entrada).
- Ejecución en navegador mediante WebGPU a través de drowse.ai.
- Verificación de integridad: cada descarga se fija a una revisión inmutable y se comprueba el SHA-256 de cada fichero.
- Registro de procedencia del corpus de ajuste (FineWeb-Edu `sample-10BT`, revisión `87f09149`) mediante `ATTRIBUTION.md` y manifiesto.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o capacidades multilingües: no documentado en la información disponible (corresponden al modelo base, no a estos instrumentos).

## Casos de uso

- Auditoría de sesgos en navegador: aplicar la R lens sobre activaciones del modelo base para identificar hacia qué tipos de afirmación se inclina ante un prompt dado, sin desplegar infraestructura de servidor.
- Análisis de atribución de entrada: usar la S lens para determinar qué tokens del prompt parecen haber sido "leídos" con más peso en una generación, útil en depuración de prompts.
- Investigación educativa en interpretabilidad: reproducir experimentos de sondas lineales sobre activaciones con un corpus documentado (FineWeb-Edu `sample-10BT`), gracias al manifiesto y hash incluidos.
- Verificación de reproducibilidad: comparar el hash del corpus y las revisiones fijadas por el catálogo de drowse.ai para validar que los artefactos corresponden a la versión declarada.
- Depuración de alucinaciones en el modelo base: correlacionar regiones de activación con salidas no fundamentadas mediante la R lens, para estudiar qué vectores disparan afirmaciones no sustentadas.
- Integración en herramientas de inspección web: drowse.ai carga estos packs desde su catálogo con verificación SHA-256, lo que permite usar las lentes como parte de una herramienta de análisis en el navegador sin instalar dependencias locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al tratarse de artefactos de interpretabilidad de ~0,2 GB ejecutables vía WebGPU, no se dispone de requisitos de VRAM específicos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: presumiblemente sí, dado el uso de WebGPU en navegador, pero no se documentan modelos concretos.
- Opciones de despliegue: drowse.ai (catálogo con descargas fijadas a revisión inmutable y verificación SHA-256). No se documentan vLLM, llama.cpp, Ollama ni TGI porque estos packs no son pesos de un modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments | Packs de lentes R y S para interpretabilidad en navegador | No disponible | No disponible | Mixta por componente | HF (0,2 GB) + catálogo drowse.ai |
| stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico | Modelo base asociado | No disponible | No disponible | No disponible | HF |
| Alternativas de sondas lineales para interpretabilidad (p. ej., `transformerlens`) | Librería de interpretabilidad | No aplica | No aplica | No disponible en esta ficha | No disponible |

No se dispone de información suficiente para comparar frente a alternativas equiparables en filas de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Estos packs no son un modelo de lenguaje: no generan texto ni responden a prompts por sí mismos; requieren el modelo base `stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico`.
- Las lentes son aproximaciones ajustadas sobre activaciones; su fidelidad interpretativa depende del ajuste y del corpus (FineWeb-Edu, dominio educativo en inglés principalmente), lo que puede sesgar la señal fuera de ese dominio.
- Licencia mixta por componente (`mixed-artifact-licenses`): las condiciones varían según el artefacto, por lo que es obligatorio revisar `LICENSES.md` antes de cualquier uso, incluido el comercial.
- Sin garantías sobre uso comercial: no se documenta permiso explícito para producción.
- El corpus de ajuste no se distribuye con los packs (solo matrices y estadísticas), pero la atribución debe conservarse según `ATTRIBUTION.md`.
- No se documentan idiomas soportados ni rendimiento multilingüe.
- La instalación recomendada es a través de drowse.ai con verificación SHA-256; descargas manuales sin verificación pueden comprometer la integridad.
- No se han publicado benchmarks ni métricas de evaluación de la calidad de las lentes.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico
- Licencias: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-pico-instruments/blob/main/LICENSES.md
- Aplicación: https://drowse.ai
- Corpus de ajuste (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
