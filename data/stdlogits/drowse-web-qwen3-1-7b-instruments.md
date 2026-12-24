# stdlogits/drowse-web-qwen3-1.7b-instruments

## Resumen

`stdlogits/drowse-web-qwen3-1.7b-instruments` es un paquete de artefactos auxiliares para la aplicación web de interpretabilidad mecánica drowse.ai, construido sobre el modelo Qwen3 de 1,7 mil millones de parámetros. No contiene pesos de un modelo de lenguaje, sino matrices y estadísticas ajustadas sobre las activaciones internas de `stdlogits/drowse-web-qwen3-1.7b` para permitir el análisis de interpretabilidad directamente en el navegador mediante WebGPU.

El paquete incluye dos "lentes" (R lens y S lens) y un conjunto de "unidades" que describen neuronas y cabezas de atención. Las lentes se ajustaron sobre el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`). La R lens interpreta qué tiende a decir el modelo ante un vector concreto; la S lens estima qué tokens de entrada parece haber leído el modelo. El conjunto de unidades asocia lecturas y contrastes por capa a esas lentes y a las estadísticas neutrales del paquete principal.

Su relevancia radica en que traslada técnicas de interpretabilidad (lens fitting, análisis de neuronas y cabezas de atención) a un entorno de ejecución en el navegador con WebGPU, sin requerir acceso a un checkpoint tradicional de Transformers. El repositorio ocupa 2,3 GB y su licencia es mixta por componente (`mixed-artifact-licenses`), distinta según el artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefactos de interpretabilidad ajustados sobre Qwen3 1.7B; matrices y estadísticas, no pesos de modelo) |
| Parametros totales | No disponible (el modelo base Qwen3 tiene 1,7B; este repo no contiene pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componente (`mixed-artifact-licenses`), detallada en LICENSES.md |
| Formato de pesos | `safetensors` (matrices ajustadas y estadísticas; no es un checkpoint de Transformers) |

## Arquitectura y entrenamiento

El paquete no define una arquitectura de red neuronal propia: es un conjunto de artefactos derivados del modelo base `stdlogits/drowse-web-qwen3-1.7b`. Se compone de dos lentes (R lens y S lens), ajustadas por drowse sobre las activaciones del modelo, y de un paquete de unidades con lecturas y contrastes por capa para neuronas y cabezas de atención. Las unidades están vinculadas a las lentes y a las estadísticas neutrales del paquete principal de drowse.

Las lentes y el paquete de unidades se ajustaron sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`); cada paquete incluye un `ATTRIBUTION.md` con la atribución del corpus y un manifiesto que registra el corpus exacto y su hash. Los paquetes almacenan matrices y estadísticas ajustadas, no texto del corpus. No hay información sobre el proceso de entrenamiento del modelo base ni sobre uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Interpretabilidad mecánica de modelo base: la R lens indica qué tiende a decir el modelo ante un vector de activación; la S lens estima qué tokens de entrada parece haber leído.
- Análisis de neuronas y cabezas de atención: el paquete de unidades proporciona lecturas y contrastes por capa.
- Ejecución en navegador: los artefactos están diseñados para cargarse mediante WebGPU a través de drowse.ai.
- Integridad verificable: la instalación se realiza mediante el catálogo de drowse.ai, que fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada archivo.
- No es un modelo de generación de texto: no soporta tool calling, agentes, visión, audio ni otras capacidades generativas por sí mismo; estas provienen del modelo base Qwen3 que acompaña al paquete principal.
- Capacidades multilingües: no disponibles (dependen del modelo base, no descritas para estos artefactos).

## Casos de uso

- Análisis en navegador de decisiones del modelo: un investigador puede inspeccionar, sin salir del navegador con WebGPU, qué tokens de entrada parecen influir en una activación concreta mediante la S lens, útil para depurar comportamientos del modelo Qwen3 1.7B que acompaña al paquete principal.
- Estudio de neuronas y cabezas de atención: explorar las lecturas y contrastes por capa del paquete de unidades para localizar componentes que responden a patrones concretos, sin necesidad de instrumentar manualmente un entorno Python.
- Educación en interpretabilidad: visualizar cómo se relacionan vectores de activación con texto esperado mediante la R lens, útil en talleres o material didáctico sobre IA explicable.
- Auditoría de seguridad en prototipos: combinar la S lens y las unidades para identificar si una activación concreta está asociada a tokens sensibles en entradas de ejemplo, como primer filtro en un análisis de riesgos.
- Reproducción de análisis con hashes fijados: no depender de dependencias móviles gracias a que el catálogo de drowse.ai fija revisión inmutable y verifica SHA-256 de cada archivo, lo que facilita repetir experimentos.
- Distribución de artefactos de interpretabilidad en herramientas web: integrar los paquetes en una interfaz web propia mediante drowse.ai para que usuarios finales inspeccionen activaciones sin instalar un stack de Python ni GPU dedicada.
- Comparación cualitativa entre modelos pequeños: si se dispone de paquetes equivalentes para otros modelos, contrastar cómo se comportan sus neuronas y cabezas en tareas supervisadas, siempre cargando los paquetes correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como modelo independiente; al ser artefactos de interpretabilidad para drowse en navegador, el requisito real es el del modelo base Qwen3 1.7B junto con el paquete principal de drowse.
- GPU recomendadas: no disponible; la ejecución es vía WebGPU en navegador, por lo que se requiere un navegador compatible con WebGPU y una GPU que lo soporte.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con soporte WebGPU razonable, aunque no se proporcionan medidas concretas.
- Opciones de despliegue: instalación mediante drowse.ai; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un checkpoint de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Naturaleza | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen3-1.7b-instruments | Artefactos de interpretabilidad (lentes y unidades) para Qwen3 1.7B | No aplica (base 1,7B) | No disponible | Mixta por componente | Hugging Face + drowse.ai |
| stdlogits/drowse-web-qwen3-1.7b | Modelo base y paquete principal de drowse | 1,7B | No disponible | No disponible | Hugging Face + drowse.ai |
| Qwen3 1.7B (modelo base genérico) | LLM | 1,7B | No disponible en la información proporcionada | No disponible | Hugging Face |

No se dispone de otros paquetes de interpretabilidad equivalentes comparables en la información suministrada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse como checkpoint de Transformers ni cargarse con AutoModel o autoModelForCausalLM; es un paquete de artefactos para drowse.
- Requiere el ecosistema drowse: la instalación debe hacerse mediante drowse.ai, que fija revisión inmutable y verifica SHA-256; fuera de ese flujo no hay garantía de uso correcto.
- Dependencia del navegador y WebGPU: la ejecución requiere un navegador con soporte WebGPU y una GPU compatible; no hay soporte documentado para servidores sin navegador.
- Licencia mixta: los derechos varían según el componente del repositorio; es imprescindible revisar LICENSES.md antes de uso en producción o redistribución.
- Sesgos y alucinación: no hay evaluación publicada de sesgos ni de fiabilidad de las interpretaciones; las lentes y unidades son aproximaciones estadísticas ajustadas sobre FineWeb-Edu y pueden no reflejar todos los dominios.
- Corpus de ajuste limitado: las lentes se ajustaron sobre un subconjunto de FineWeb-Edu (`sample-10BT`), por lo que su comportamiento fuera de dominios cercanos al corpus educativo web no está caracterizado.
- Idiomas y contexto: no se documentan idiomas soportados ni longitud de contexto; dependen del modelo base y no están verificados para estos artefactos.
- Ausencia de benchmarks: no hay resultados publicados que permitan estimar calidad, latencia o throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments
- Licencias del repositorio: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments/blob/main/LICENSES.md
- Paquete principal de drowse para Qwen3 1.7B: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Aplicación web: https://drowse.ai
- Repositorio de drowse: https://github.com/stdlogits/drowse
- Repositorio de drowse.ai: https://github.com/stdlogits/drowse.ai
- Corpus FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
