# stdlogits/drowse-web-olmicro-275m-base

## Resumen

drowse-web-olmicro-275m-base es una adaptación del modelo base `allenai/olmicro-275m-base` (275,49 millones de parámetros) preparada por el usuario stdlogits para [drowse.ai](https://drowse.ai), una aplicación que ejecuta el modelo en el navegador mediante WebGPU y lo inspecciona y dirige durante la generación de texto. No es un modelo afinado para instrucciones: es un modelo de completado puro ("raw completion") pensado para ser leído y "steered" internamente mientras produce tokens, no para conversar con él vía chat.

El repositorio contiene los pesos en `float16` (con cómputo en `float32`), el tokenizador y un "core geometry pack" con estadísticas neutras y variedades (manifolds) de conceptos por contexto, además de "lenses" (R y S) y "attention neurons" empaquetados bajo `packs/`. El motor de ejecución es [melatonin](https://github.com/stdlogits/melatonin), el runtime WebGPU de drowse, y los artefactos están diseñados para instalarse a través de la propia aplicación, que verifica los hashes SHA-256 de cada fichero.

La relevancia de esta ficha es que documenta un caso poco común: un modelo de 275M distribuido como artefacto de navegador con pesos, lentes de interpretabilidad y geometría de activaciones, con licencia por componentes. Las etiquetas del repositorio incluyen `safetensors`, `olmikro`, `drowse`, `webgpu`, `interpretability`, `base-model`, `text-generation` y `custom_code`; los idiomas no constan en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer; etiqueta `custom_code` en el Hub) |
| Parametros totales | 275.493.760 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens (dos variantes de contexto) |
| Tipos de cuantizacion | f16 (pesos float16 con computo float32); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (por componentes, ver LICENSES.md) |
| Formato de pesos | safetensors (f16); empaquetado junto a tokenizador y packs de geometria |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Lo que sí documenta es el modelo del que deriva: `allenai/olmicro-275m-base`, de 275,49 millones de parámetros, etiquetado como base-model y text-generation. Los artefactos publicados aquí incluyen los pesos en `float16` (convertidos con `browser-runtime/convert_f16_artifacts.py` desde el checkpoint original) y un "core geometry pack" con estadísticas neutras y manifolds de conceptos por contexto, construido en melatonin mediante `webui/scripts/build-hosted-whitener.mjs`.

No se indican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO. La única referencia a datos es indirecta: las "lenses" R y S y los "attention neurons" se ajustaron sobre [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu) (`sample-10BT`, revisión `87f09149`), y las neuronas de atención sobre 1.200 pasajes de 256 tokens. Los packs contienen matrices y estadísticas ajustadas, no texto del corpus. En 2 de las 10 capas, las direcciones de claves y consultas se obtuvieron por análisis de componentes independientes; en las otras 8, las neuronas se caracterizan por los tokens que las activaron. Estos packs no forman parte del entrenamiento del modelo, sino de su análisis.

## Capacidades

- Generación de texto en modo completado puro (raw completion), no ajustado para chat ni instrucciones.
- Contextos de 2048 y 4096 tokens mediante artefactos separados.
- Inspección de activaciones por capa y cabeza mediante las lentes R y S empaquetadas: la R indica a qué tiende a decir algo un vector, la S qué tokens de entrada parece haber leído.
- Neurons de atención por capa (2 capas con direcciones por ICA; 8 capas con tokens activadores).
- Manipulación ("steering") del modelo durante la generación mediante la geometría de conceptos por contexto.
- Ejecución en el navegador mediante WebGPU con el motor melatonin, sin instalación local de dependencias pesadas.
- No se documentan capacidades de tool calling, agentes, matemáticas, visión, audio ni multilingüismo.

## Casos de uso

- Interpretabilidad en el navegador: usar las lentes R y S y las neuronas de atención empaquetadas para inspeccionar qué representaciones internas se activan en cada paso de generación, sin necesidad de instrumentar un runtime de Python.
- Educación en mecanicismo interpretativo: un 275M ejecutándose en WebGPU permite mostrar en tiempo real cómo un vector de activación inclina la salida o qué tokens han sido "leídos", útil en talleres y demos interactivas.
- Steering experimental: modular la geometría de conceptos por contexto para dirigir el completado hacia un registro o un tema y medir el efecto, aprovechando el "core geometry pack".
- Evaluación de artefactos de navegador en CI: el catálogo de drowse fija revisiones inmutables y verifica SHA-256 de cada fichero, de modo que el repo sirve como caso de prueba reproducible para pipelines de distribución y verificación de artefactos.
- Investigación sobre modelos pequeños: con 275M parámetros en f16 y 0,7 GB de repositorio, sirve para experimentos rápidos de probing y ablaciones de activaciones en hardware modesto.
- Prototipos de generación de texto on-device: integrar melatonin para completar textos cortos en cliente sin enviar datos a un servidor, con la advertencia de que el modelo no sigue instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos suman unos 0,7 GB en el repositorio (f16, 275,49M parámetros). El cómputo es en float32, por lo que el pico de memoria depende de la implementación; con la ventana de 4096 tokens los buffers de activación crecen respecto a 2048.
- GPU recomendadas: no se especifican. Al ejecutarse en WebGPU, el requisito es un navegador con WebGPU operativo; una GPU discreta (RTX 3060 o superior) o incluso GPUs integradas modernas deberían bastar, aunque no hay datos de rendimiento publicados.
- GPU de consumo: el modelo cabe holgadamente en cualquier GPU con más de 1-2 GB de memoria; no hay cifras de throughput publicadas.
- Opciones de despliegue: motor [melatonin](https://github.com/stdlogits/melatonin) en el navegador vía WebGPU, a través de la aplicación [drowse.ai](https://drowse.ai). No se documentan vLLM, llama.cpp, Ollama, TGI ni otros backends.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| stdlogits/drowse-web-olmicro-275m-base | 275,49M | 2048 y 4096 | safetensors f16 | mixed-artifact-licenses | Artefactos WebGPU con packs de interpretabilidad |
| allenai/olmicro-275m-base | 275,49M | no disponible | no disponible | no disponible | Modelo base del que deriva este repositorio |
| Alternatives de 250-300M (p. ej. GPT-2 small) | no disponible | no disponible | no disponible | no disponible | Comparativa no disponible: no se aportan datos en la información proporcionada |

La única comparación fiable es con su modelo base, `allenai/olmicro-275m-base`: este repositorio añade cuantización a f16 y los packs de lentes, neuronas y geometría, pero no se publican métricas que permitan afirmar igualdad o pérdida de calidad tras la conversión. No se dispone de datos de modelos comparables de la misma categoría (generación con interpretabilidad en navegador) para establecer una tabla numérica.

## Limitaciones y advertencias

- Modelo de completado puro: no está ajustado para seguir instrucciones ni para mantener diálogos; el comportamiento en formato chat es imprevisible.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; no asumir buen rendimiento en castellano.
- Riesgo de alucinación: como modelo base de 275M, es alto; no debe usarse como fuente de hechos sin verificación.
- Licencia por componentes (`mixed-artifact-licenses`): los términos pueden variar entre pesos, tokenizador y packs; consultar LICENSES.md antes de cualquier uso comercial o redistribución.
- Los packs de lentes y neuronas se ajustaron sobre FineWeb-Edu (sample-10BT): pueden heredar sesgos de ese corpus. No contienen texto del corpus, pero sí estadísticas derivadas.
- Instalación esperada vía drowse.ai con revisión inmutable y verificación SHA-256; descargar artefactos manualmente rompe ese contrato.
- No hay benchmarks ni datos de latencia publicados; cualquier estimación de rendimiento en WebGPU es una suposición.
- La etiqueta `custom_code` implica que la carga requiere código del autor; revisar el runtime antes de ejecutarlo en entornos sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base
- Modelo base: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Licencias: https://huggingface.co/stdlogits/drowse-web-olmicro-275m-base/blob/main/LICENSES.md
- Aplicación: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Corpus de ajuste de las lentes: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
