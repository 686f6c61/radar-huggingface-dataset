# stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments

## Resumen

El repositorio `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments` reúne un conjunto de "micro instrumentos" opcionales para el modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro`, ambos del autor stdlogits. No se trata de un modelo de lenguaje con pesos propios, sino de un paquete de artefactos de interpretabilidad pensados para ejecutarse en navegador a través de WebGPU y cargarse desde la aplicación drowse.ai.

Los instrumentos son dos lentes de interpretabilidad denominadas R lens y S lens: la R lens lee aquello a lo que un vector de activaciones dispone al modelo a decir, mientras que la S lens indica qué tokens de entrada parece que el modelo ha leído. Ambas se ajustaron sobre activaciones del modelo base usando el corpus FineWeb-Edu (`sample-10BT`, revisión `87f09149`).

El repositorio ocupa 0,6 GB y contiene matrices y estadísticas ajustadas, no texto del corpus. Su relevancia es acotada: sirve a quien quiera inspeccionar el comportamiento interno del modelo Sprout 1.1 Micro desde el navegador, no a quienes busquen un modelo generativo con pesos y tokens de contexto. El catálogo de drowse.ai fija cada descarga a una revisión inmutable y verifica el SHA-256 de cada fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene artefactos de interpretabilidad, no pesos del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | mixed-artifact-licenses (licencias por componente, ver LICENSES.md) |
| Formato de pesos | no disponible (matrices y estadísticas ajustadas; no se especifica formato) |

## Arquitectura y entrenamiento

El repositorio no describe una arquitectura de red neuronal propia. Contiene dos instrumentos de interpretabilidad, R lens y S lens, ajustados sobre las activaciones del modelo `stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro`. La R lens produce una lectura de lo que un vector de activaciones dispone al modelo a decir; la S lens produce una lectura de qué tokens de entrada el modelo parece haber procesado.

El entrenamiento de las lentes se realizó sobre FineWeb-Edu (`sample-10BT`, revisión `87f09149`), y el manifiesto de cada paquete registra el corpus exacto y su hash. Cada paquete incluye un fichero `ATTRIBUTION.md` con la atribución del corpus. Los paquetes contienen matrices ajustadas y estadísticas; no incluyen texto del corpus. No se proporcionan datos sobre el número de tokens, composición detallada del dataset, número de pasos de ajuste ni métodos de regularización de las lentes. Tampoco se menciona RLHF, DPO ni ninguna innovación de entrenamiento del modelo base.

## Capacidades

- Lectura de vectores de activación: la R lens indica a qué contenido dispone el modelo a decir un vector dado.
- Lectura de tokens de entrada: la S lens indica qué tokens de entrada el modelo parece haber leído.
- Ejecución en navegador mediante WebGPU, integrada en la aplicación drowse.ai.
- Verificación de integridad: el catálogo de drowse.ai fija revisiones inmutables y comprueba SHA-256 de cada fichero.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, porque el repositorio no contiene un modelo generativo.

## Casos de uso

- Inspección de activaciones en el navegador: un investigador puede cargar las lentes en drowse.ai y observar qué disposiciones semánticas activa un vector del modelo Sprout 1.1 Micro en tiempo de ejecución, sin infraestructura de servidor.
- Análisis de atribución de tokens de entrada: la S lens permite comprobar, para una pasada concreta, qué tokens de la petición el modelo parece haber procesado, útil para depurar prompts largos o datos irrelevantes.
- Educación y divulgación sobre interpretabilidad: las dos lentes ofrecen una interfaz acotada para mostrar a desarrolladores cómo se leen vectores y tokens internos, ejecutándose íntegramente en cliente.
- Auditoría de reproducibilidad de artefactos: el manifiesto con hash del corpus y la verificación SHA-256 del catálogo permiten reproducir y comprobar qué corpus y qué revisión se usaron en el ajuste.
- Integración en flujos de depuración de prompts: la S lens ayuda a identificar qué fragmentos de un prompt no están siendo atendidos por el modelo, con ejecución local en navegador y sin enviar datos a terceros.
- Experimentación docente en entornos sin GPU dedicada: al apoyarse en WebGPU y en pilas de inferencia en navegador, las lentes pueden usarse en equipos de sobremesa con GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no es un modelo con pesos que cargar en VRAM, sino artefactos de interpretabilidad para drowse.ai.
- GPU recomendadas: no disponibles; se indica soporte WebGPU, sin lista de GPU concretas.
- Compatibilidad con GPU de consumo: depende del modelo base Sprout 1.1 Micro y de la aplicación drowse.ai; no se proporcionan requisitos específicos.
- Opciones de despliegue: instalación a través de drowse.ai (catálogo con revisión inmutable y verificación SHA-256). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio: 0,6 GB.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo generativo con parámetros, contexto o licencia comparable a un LLM, y la información proporcionada no identifica alternativas equivalentes de lentes de interpretabilidad para modelos ejecutados en WebGPU.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no tiene ventana de contexto propia; sus especificaciones de arquitectura y parámetros aparecen como "no disponible".
- Licencia mixta por componente (`mixed-artifact-licenses`): los términos se aplican artefacto a artefacto según `LICENSES.md`; no hay una licencia única que autorice uso comercial sin revisar ese fichero.
- Idiomas soportados no disponibles; el corpus de ajuste es FineWeb-Edu, de naturaleza predominantemente inglesa, y la información no confirma cobertura multilingüe de las lentes.
- Los instrumentos son lecturas aproximadas de activaciones: las lentes reflejan asociaciones estadísticas del ajuste sobre FineWeb-Edu y no constituyen una prueba causal del comportamiento del modelo.
- El repositorio solo se instala correctamente a través de drowse.ai, que fija revisiones inmutables y verifica SHA-256; una descarga manual de ficheros individuales puede desalinearse con el catálogo.
- Uso en producción: no se documentan latencias, estabilidad ni soporte; las advertencias de la model card no ofrecen garantías de servicio.
- Idiomas, sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments
- Modelo base: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro
- Aplicación drowse.ai: https://drowse.ai
- Licencias: https://huggingface.co/stdlogits/drowse-web-sprout-1.1-btga-bgdn-micro-instruments/blob/main/LICENSES.md
- Corpus de ajuste (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
